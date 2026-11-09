# -*- coding: utf-8 -*-
"""Ted DiBiase - dossier data.

Compiled November 9, 2026, from data/ted-dibiase.md (every fact there carries a
URL). He is a legend, retired from the ring since November 15, 1993. The "now"
fields describe his actual standing: Hall of Famer, minister, podcast host, and a
named defendant in the Mississippi Department of Human Services civil suit, which
was still described as ongoing on March 20, 2026. He was never criminally
charged. The federal criminal trial in the welfare case was his son Ted Jr.'s,
and it ended in acquittal on all 13 counts on March 20, 2026.

Deliberate omissions:
  * No career win-loss total. The old page's 62-41 and its "method breakdown"
    percentages were invented and are gone.
  * No Signature section. No star rating for any DiBiase match was verified,
    and the old page's ratings were unsourced.
  * No walk-out band. His entrance theme's title and credits were not confirmed
    in an opened source.
  * No social links. No official X or Instagram account was verified.
  * Undated bouts (the Mid-South loser-leaves-town match with Junkyard Dog) are
    in the prose, not the record table.
"""

ROWS = [
    # ---- Mid-South / territories & indies
    dict(result="W", date="1980-02-01", promo="IND",
         event="Mid-South, Shreveport", opponent="Mike George",
         stip="Title change, second North American reign", title="North American Heavyweight"),
    dict(result="W", date="1982-06-23", promo="IND", landmark=True,
         event="Mid-South, Shreveport", opponent="Junkyard Dog",
         stip="Takes the title two days into JYD's reign, after turning on his friend",
         title="North American Heavyweight"),
    dict(result="L", date="1982-11-25", promo="IND",
         event="Mid-South, New Orleans", opponent="Stagger Lee",
         stip="Loses to the masked man everyone suspected was JYD", title="North American Heavyweight"),
    dict(result="W", date="1985-01-16", promo="IND",
         event="Mid-South, Shreveport", opponent="Brad Armstrong",
         stip="Title change, his sixth and final North American reign", title="North American Heavyweight"),
    # ---- All Japan
    dict(result="L", date="1986-12-12", promo="AJPW", type="tag",
         event="All Japan, Tokyo", opponent="Jumbo Tsuruta & Genichiro Tenryu",
         stip="Tag, with Stan Hansen, at the close of the 1986 tag league", title=""),
    # ---- WWF
    dict(result="W", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Jim Duggan",
         stip="Tournament first round, pinfall, 5:02", title="WWF Championship (vacant)"),
    dict(result="W", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Don Muraco",
         stip="Tournament quarterfinal, pinfall, 5:44; bye through the semifinal",
         title="WWF Championship (vacant)"),
    dict(result="L", date="1988-03-27", promo="WWF", landmark=True,
         event="WrestleMania IV", opponent="Randy Savage",
         stip="Tournament final, 9:27, Hogan's chair shot then Savage's elbow",
         title="WWF Championship (vacant)"),
    dict(result="L", date="1988-08-29", promo="WWF", type="tag", landmark=True,
         event="SummerSlam", opponent="Hulk Hogan & Randy Savage",
         stip="The Mega Bucks, with Andre the Giant, vs the Mega Powers; Jesse Ventura refereed; 14:43",
         title=""),
    dict(result="W", date="1988-10-16", promo="WWF", landmark=True,
         event="King of the Ring 1988", opponent="Randy Savage",
         stip="Tournament final, wins the 1988 King of the Ring", title=""),
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Mega Powers' team",
         stip="5-on-5 elimination; pinned Hercules, then Savage pinned him with a schoolboy", title=""),
    dict(result="L", date="1989-01-15", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1989 Rumble field",
         stip="Bought the No. 30 spot from Slick; eliminated by Big John Studd", title=""),
    dict(result="NC", date="1989-04-02", promo="WWF",
         event="WrestleMania V", opponent="Brutus Beefcake",
         stip="Double countout, 10:01", title=""),
    dict(result="W", date="1989-08-28", promo="WWF",
         event="SummerSlam", opponent="Jimmy Snuka",
         stip="Countout, 6:27", title=""),
    dict(result="W", date="1990-04-01", promo="WWF", landmark=True,
         event="WrestleMania VI", opponent="Jake Roberts",
         stip="Countout, 11:50, Virgil rolled him back in to beat the count",
         title="Million Dollar Championship"),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag", landmark=True,
         event="Survivor Series", opponent="The Dream Team (Dusty Rhodes, Bret Hart, Jim Neidhart, Koko B. Ware)",
         stip="Million Dollar Team captain, sole survivor; The Undertaker's debut", title=""),
    dict(result="L", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Hulk Hogan, Ultimate Warrior & Tito Santana",
         stip="Grand Finale Match of Survival, pinned by Hogan", title=""),
    dict(result="W", date="1991-01-19", promo="WWF", type="tag",
         event="Royal Rumble", opponent="Dusty Rhodes & Dustin Rhodes",
         stip="Tag, with Virgil, who hit him with the belt after the match", title=""),
    dict(result="L", date="1991-03-24", promo="WWF",
         event="WrestleMania VII", opponent="Virgil",
         stip="Countout, 7:41, Roddy Piper in Virgil's corner", title=""),
    dict(result="L", date="1991-08-26", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Virgil",
         stip="Pinfall, 13:11, ends a 922-day reign", title="Million Dollar Championship"),
    dict(result="W", date="1991-11-11", promo="WWF",
         event="Survivor Series Showdown", opponent="Virgil",
         stip="Regains the belt in Utica with Repo Man's help", title="Million Dollar Championship"),
    dict(result="W", date="1992-02-07", promo="WWF", type="tag", landmark=True,
         event="House show, Denver", opponent="Legion of Doom",
         stip="Money Inc.'s debut, with IRS; first tag title reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1992-04-05", promo="WWF", type="tag",
         event="WrestleMania VIII", opponent="Earthquake & Typhoon",
         stip="Countout after Money Inc. walked out, 8:38; titles retained",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1992-08-29", promo="WWF", type="tag",
         event="SummerSlam", opponent="Legion of Doom",
         stip="Animal pinned DiBiase", title=""),
    dict(result="W", date="1992-10-13", promo="WWF", type="tag", landmark=True,
         event="Wrestling Challenge taping", opponent="Earthquake & Typhoon",
         stip="Earthquake submits to the Million Dollar Dream; second tag title reign",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1993-01-24", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1993 Rumble field",
         stip="Entered No. 13, eliminated by The Undertaker after 24:55", title=""),
    dict(result="W", date="1993-04-04", promo="WWF", type="tag",
         event="WrestleMania IX", opponent="Hulk Hogan & Brutus Beefcake",
         stip="Disqualification, 18:27; titles retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1993-06-14", promo="WWF", type="tag",
         event="Columbus, Ohio", opponent="The Steiner Brothers",
         stip="Tag titles change hands", title="WWF Tag Team Championship"),
    dict(result="W", date="1993-06-16", promo="WWF", type="tag",
         event="House show, Rockford", opponent="The Steiner Brothers",
         stip="Third tag title reign, two days later", title="WWF Tag Team Championship"),
    dict(result="L", date="1993-06-19", promo="WWF", type="tag",
         event="House show, St. Louis", opponent="The Steiner Brothers",
         stip="The third reign ends after three days", title="WWF Tag Team Championship"),
    dict(result="L", date="1993-08-30", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Razor Ramon",
         stip="Pinfall, 7:32; his last WWF match", title=""),
    dict(result="W", date="1993-10-30", promo="IND",
         event="NWA Bensalem Bash", opponent="Terry Funk",
         stip="Countout over his trainer; his last singles match", title=""),
    dict(result="W", date="1993-11-15", promo="AJPW", type="tag", landmark=True,
         event="All Japan", opponent="Abdullah the Butcher & Giant Kimala",
         stip="Tag, with Stan Hansen; his last match before a neck injury retired him", title=""),
    # ---- WWE, nonwrestling-era appearances
    dict(result="W", date="2007-12-10", promo="WWE", type="tag",
         event="Raw 15th Anniversary", opponent="15-man legends battle royal",
         stip="Won by paying IRS to eliminate himself", title=""),
    dict(result="W", date="2019-07-22", promo="WWE",
         event="Raw Reunion", opponent="Alundra Blayze",
         stip="Bought the title, then lost it to Drake Maverick the same night",
         title="WWE 24/7 Championship"),
]

DATA = dict(
    slug="ted-dibiase",
    name="Ted DiBiase",
    realname="Theodore Marvin DiBiase Sr.",
    epithet="The Million Dollar Man",
    hook="Record, Titles & the Price",
    art="ted-dibiase",

    meta_desc=("Ted DiBiase, the Million Dollar Man: Mid-South North American champion, Stan "
               "Hansen's partner in All Japan, the man who bought the WWF title in 1988, "
               "WrestleMania IV finalist, three-time tag champion with IRS, 2010 Hall of Famer. "
               "Full sourced record and career."),
    og_desc=("The Million Dollar Man: the 1988 title purchase, the WrestleMania IV final, the "
             "Million Dollar Championship, Money Inc., the Million Dollar Corporation and the nWo "
             "checkbook, all sourced."),
    tw_desc="Ted DiBiase: bought a world title on live TV, never held one, and became the heel everyone measures greed against.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1974",
    height_imp="6&#8242;1&#8243;",
    weight_lb="260",
    vitals_tagline="Everybody has a price",
    support_note="Merch &middot; Podcast &middot; Watch",
    sp_items=[
        dict(ic="$", title="Million Dollar Man Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="EP", title="Everybody's Got A Pod", sub="His podcast",
             tag="Listen", href="https://podcasts.apple.com/us/podcast/everybodys-got-a-pod/id1683194273"),
        dict(ic="MD", title="milliondollarman.com", sub="Official site",
             tag="Visit", href="http://milliondollarman.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/million-dollar-man"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2010 &middot; King of the Ring 1988 &middot; the heel who bought the belt",
    hero_tag="Omaha, Nebraska &middot; billed from Palm Beach, Florida &middot; <em>Mid-South &middot; "
             "All Japan &middot; WWF &middot; WCW &middot; 1974&ndash;1993 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer, minister",
    now_tail=(" &middot; out of the ring since November 15, 1993; hosts the podcast Everybody&rsquo;s "
              "Got A Pod; never criminally charged in the Mississippi welfare case, and named in the "
              "state&rsquo;s civil suit, still pending as last reported"),
    hstats=[
        dict(value="3",    x=True,  label="WWF Tag Titles"),
        dict(value="922",  x=False, label="Day Million Dollar Reign"),
        dict(value="2010", x=False, label="Hall of Fame Class"),
        dict(value="33",   x=False, label="Million Watched the 1988 Angle"),
    ],
    ghost_link="From Iron Mike's son to the man with the price tag on everyone",
    vlabel="Est. 1974 &middot; Omaha, Nebraska",
    mono="$",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ted DiBiase</b> built the most complete rich-villain act in wrestling history and "
        "never held the title he paid for. As the <b>Million Dollar Man</b> from 1987 to 1993 he "
        "stuffed $100 bills into beaten opponents' mouths, bought a Royal Rumble spot, bought "
        "Sapphire, bought a referee, and on February 5, 1988 bought the WWF Championship itself "
        "from Andre the Giant on a live NBC special watched by 33 million people. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">33M</span>'
        '<span class="pull-cap">viewers for The Main Event, February 5, 1988, a record for American televised wrestling</span></span>'
        "WWF President Jack Tunney ruled that a title cannot be handed over and declared it "
        "vacant. DiBiase reached the final of the WrestleMania IV tournament to fill it and lost "
        "to Randy Savage. So he had a jeweler make his own: the Million Dollar Championship, "
        "unveiled in February 1989 and held for 922 days.",

        "Before the money there was a long apprenticeship. He was born Theodore Marvin Willis "
        "in Omaha on January 18, 1954, and took the name of his adoptive father, the wrestler "
        "&ldquo;Iron&rdquo; Mike DiBiase, who died of a heart attack in the ring when Ted was 15. "
        "The Funks trained him in Amarillo, where he started as a referee in June 1974. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&times;</span>'
        '<span class="pull-cap">North American Heavyweight Championship reigns in the Tri-State and Mid-South territory, 1976&ndash;1985</span></span>'
        "In Bill Watts' Mid-South he turned on his friend Junkyard Dog in 1982, took the North "
        "American title from him on June 23, hid a loaded black glove in his tights, and won "
        "the Wrestling Observer's Feud of the Year. He won it again in 1985 against Jim Duggan. "
        "In All Japan he became Stan Hansen's partner and won the 1985 World's Strongest Tag "
        "Determination League with him.",

        "The WWF years supplied everything else. Virgil carried his bags until the bodyguard "
        "turned on him at the 1991 Royal Rumble and took the Million Dollar belt at SummerSlam. "
        "He won the 1988 King of the Ring and was the sole survivor at Survivor Series 1990, the "
        "night he introduced The Undertaker. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns with IRS as Money Inc., 1992&ndash;1993</span></span>'
        "With IRS as Money Inc. he won the WWF Tag Team Championship three times between "
        "February 1992 and June 1993. He lost his last WWF match to Razor Ramon at SummerSlam "
        "1993 and wrestled his last match of all in All Japan on November 15, 1993, beside "
        "Hansen, before a neck injury ended his career. After that he managed the Million "
        "Dollar Corporation, including a young Steve Austin as the Ringmaster, then bankrolled "
        "the nWo in WCW as &ldquo;Trillionaire Ted&rdquo; before managing the Steiner Brothers "
        "to two WCW tag title reigns. WWE made him the first inductee of its 2010 Hall of Fame "
        "class.",

        "His name appears in coverage of the Mississippi welfare scandal, and the details are "
        "often blurred. Ted DiBiase Sr. was never criminally charged; Mississippi Today wrote on "
        "January 6, 2026 that he &ldquo;has not been accused of a crime.&rdquo; He is named, "
        "with his sons Ted Jr. and Brett, in the civil lawsuit the Mississippi Department of "
        "Human Services filed in May 2022 to recover misspent federal welfare money, including "
        "grants paid to his Heart of David Ministry. That suit was still described as ongoing on "
        "March 20, 2026, and no ruling involving him had been reported as of November 9, 2026. "
        "The federal criminal trial was his son's: Ted DiBiase Jr. was found not guilty on all "
        "13 counts on March 20, 2026. Brett DiBiase pleaded guilty to a federal conspiracy count "
        "in 2023. In August 2025 Ted Sr. sued State Auditor Shad White for defamation over a "
        "book about the scandal; White moved to dismiss, and no ruling had been reported.",

        "He founded Heart of David Ministry in 1999 and has spent most of his life since the ring "
        "speaking at churches and conferences. He wrote two books, Every Man Has His Price "
        "(1997) and The Million Dollar Man (2008), and now hosts a podcast, Everybody's Got A "
        "Pod. In 2019 he bought the 24/7 Championship on Raw at 65, and in 2021 the Million "
        "Dollar belt became an official NXT prize that LA Knight and Cameron Grimes fought over. "
        "His three sons all wrestled. The gimmick he made famous still works, he said in 2025, "
        "because &ldquo;everybody hates someone who, by virtue of their wealth, bullies "
        "people.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "AJPW", "WWF", "WWE"],
        promo_labels={"IND": "Mid-South &amp; indies", "AJPW": "All Japan", "WWF": "WWF", "WWE": "WWE"},
        stats=[
            ("6&times;", "N. American titles"),
            ("3&times;", "WWF Tag titles"),
            ("922",      "Day Million Dollar reign"),
            ("1988",     "King of the Ring"),
            ("1985",     "Tag League winner"),
            ("1993",     "Last match"),
        ],
        lead=("Thirty-five documented bouts and title changes from 1980 to 2019, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. The famous February 5, 1988 title purchase is not in this table "
              "because DiBiase did not wrestle that night; Andre the Giant did. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("3&times;", "WWF Tag Team"),
            ("6&times;", "N. American (Mid-South)"),
            ("2010",     "Hall of Fame"),
        ],
        lead=("He never held a recognized world championship. Tunney vacated the one he paid for. "
              "The belts he did hold tell the rest: a territory champion, a tag champion on two "
              "continents, and the owner of the most famous title the WWF did not sanction."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="3",
                 sub="With IRS as Money Inc. &middot; won February 7, 1992 from the Legion of Doom at a "
                     "Denver house show; lost to Earthquake and Typhoon in summer 1992 &middot; won "
                     "October 13, 1992 from the Natural Disasters; lost to the Steiner Brothers June 14, "
                     "1993 &middot; won back June 16, 1993; lost June 19, 1993"),
            dict(ic="$", name="Million Dollar Championship", count="2",
                 sub="Self-created and unsanctioned in his era &middot; unveiled February 15, 1989 at a "
                     "Superstars taping (aired on Saturday Night&rsquo;s Main Event in March) &middot; "
                     "<b>922 days</b> until Virgil won it at SummerSlam, August 26, 1991 &middot; "
                     "regained November 11, 1991 in Utica &middot; abandoned February 7, 1992 when "
                     "Money Inc. won the tag titles"),
            dict(ic="NA", name="North American Heavyweight Championship (Tri-State / Mid-South)", count="6",
                 sub="December 1976 &middot; February 1, 1980 &middot; November 1, 1981 &middot; "
                     "January 6, 1982 &middot; June 23, 1982, from Junkyard Dog, lost to Stagger Lee "
                     "November 25 &middot; January 16, 1985, lost to Terry Taylor March 13"),
            dict(ic="NA", name="WWF North American Heavyweight Championship", count="1",
                 sub="Awarded on signing with the WWWF, February 13, 1979, as its first champion; "
                     "lost to Pat Patterson June 19, 1979"),
            dict(ic="UN", name="NWA United National Championship (All Japan)", count="1",
                 sub="October 14, 1983, Sasebo, by forfeit over Jerry Lawler in a tournament final; "
                     "106 days"),
            dict(ic="PW", name="PWF World Tag Team Championship", count="2",
                 sub="With Stan Hansen &middot; August 1985, replacing Bruiser Brody as Hansen&rsquo;s "
                     "partner &middot; July 11, 1987, Yonago, vacated that month when he left for the WWF"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="1988 &middot; beat Randy Savage in the final on October 16"),
            dict(ic="TL", name="World's Strongest Tag Determination League", count="1",
                 sub="1985, with Stan Hansen, 7 points"),
            dict(ic="24", name="WWE 24/7 Championship", count="1",
                 sub="July 22, 2019, Raw Reunion &middot; bought from Alundra Blayze, lost to Drake "
                     "Maverick the same night"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2010, first inductee announced &middot; March 27, 2010, Phoenix, "
                     "inducted by his sons Ted Jr. and Brett"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was always the one signing the checks.",
        cards=[
            dict(era="Mid-South &middot; 1980s",
                 name="The Rat Pack",
                 members="Ted DiBiase, Jim Duggan, Matt Borne",
                 desc="The heel unit he formed after turning on Junkyard Dog. It ran Mid-South for "
                      "months until DiBiase lost a loser-leaves-town match."),
            dict(era="WWF &middot; 1988",
                 name="The Mega Bucks",
                 members="Ted DiBiase, Andre the Giant; Virgil",
                 desc="The pairing built from the title purchase. They headlined the first "
                      "SummerSlam against Hulk Hogan and Randy Savage and lost when Hogan pinned "
                      "DiBiase."),
            dict(era="WWF &middot; 1992&ndash;1993",
                 name="Money Inc.",
                 members="Ted DiBiase, Irwin R. Schyster; managed by Jimmy Hart",
                 desc="Three WWF Tag Team Championship reigns between February 1992 and June 1993, "
                      "including a WrestleMania IX disqualification win over Hogan and Brutus "
                      "Beefcake. They split on August 30, 1993."),
            dict(era="WWF &middot; 1994&ndash;1996",
                 name="The Million Dollar Corporation",
                 members="Nikolai Volkoff, Bam Bam Bigelow, IRS, Tatanka, King Kong Bundy, Kama, Sycho Sid, the 1-2-3 Kid, the Ringmaster",
                 desc="His stable as a manager, from Volkoff's purchase on May 16, 1994 to Savio "
                      "Vega's strap match win in May 1996 that forced DiBiase out. Its last project "
                      "was Steve Austin as the Ringmaster, awarded the Million Dollar belt on "
                      "December 18, 1995."),
            dict(era="WCW &middot; 1996&ndash;1998",
                 name="nWo, then the Steiner Brothers",
                 members="Financier of the nWo; manager of Rick and Scott Steiner",
                 desc="He debuted on August 26, 1996 as the nWo's money man, \"Trillionaire Ted.\" "
                      "He turned face on August 4, 1997 and managed The Steiner Brothers to WCW "
                      "World Tag Team titles on October 13, 1997 and February 9, 1998."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name, from referee to minister. The price tag came in the middle.",
        cards=[
            dict(mono="TD", era="Amarillo &middot; Mid-South &middot; 1974&ndash;1982", name="The second-generation babyface",
                 desc="Iron Mike's son, trained by the Funks, starting as a referee in June 1974. "
                      "The WWWF made him its first North American champion in 1979."),
            dict(mono="LG", era="Mid-South &middot; 1982&ndash;1985", name="The man with the loaded glove",
                 desc="The heel turn on Junkyard Dog, the Rat Pack, and two Observer Feud of the "
                      "Year awards. This is where the talking and the cheating came together."),
            dict(mono="AJ", era="All Japan &middot; 1983&ndash;1987", name="Stan Hansen's partner",
                 desc="Two PWF tag title reigns and the 1985 tag league win. He went back for "
                      "Japanese tours until his final match in November 1993."),
            dict(mono="$", era="WWF &middot; 1987&ndash;1993", name="The Million Dollar Man",
                 desc="Introduced in vignettes from June 27, 1987. Everybody has a price: the "
                      "bought title, the jeweled belt, Virgil, the Dream, and the money in the "
                      "mouth."),
            dict(mono="MC", era="WWF &middot; 1994&ndash;1996", name="The Corporation boss",
                 desc="Commentator and manager after the neck injury. He bought wrestlers instead "
                      "of belts and gave Steve Austin his first WWF act."),
            dict(mono="TT", era="WCW &middot; 1996&ndash;1998", name="Trillionaire Ted",
                 desc="The nWo's financier, then the Steiners' manager. The last time he played "
                      "the money for a full-time run."),
            dict(mono="HD", era="1999&ndash;present", name="The minister",
                 desc="Founder of Heart of David Ministry in 1999, author, speaker, Hall of Famer "
                      "in 2010, and now a podcast host."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Referee in Amarillo to the most famous unrecognized champion in the WWF.",
        rows=[
            dict(year="1974", title="Starts as a referee",
                 desc="Trained by Dory Funk Jr. and Terry Funk, he referees in Amarillo in June 1974, "
                      "then wrestles in Bill Watts' territory from 1975."),
            dict(year="1979", title="First WWWF North American champion",
                 desc="Awarded the title on signing, February 13, 1979; loses it to Pat Patterson "
                      "on June 19."),
            dict(year="1982", title="Turns on Junkyard Dog",
                 desc="Takes the North American title from JYD on June 23, wins the loser-leaves-"
                      "town match with a loaded glove, and loses the belt to the masked Stagger Lee "
                      "on November 25. Observer Feud of the Year."),
            dict(year="1983", title="All Japan",
                 desc="Joins All Japan and is awarded the NWA United National title on October 14 "
                      "by forfeit over Jerry Lawler."),
            dict(year="1985", title="Duggan, then Hansen",
                 desc="A second Observer Feud of the Year, against Jim Duggan, and the World's "
                      "Strongest Tag Determination League win with Stan Hansen."),
            dict(year="1987", title="The Million Dollar Man arrives",
                 desc="Debuts at a Houston house show on May 15 and turns heel in June; the "
                      "Million Dollar Man vignettes begin on WWF Superstars on June 27."),
            dict(year="1988", title="Buys the WWF title",
                 desc="On February 5 Andre the Giant beats Hulk Hogan with a hired referee and "
                      "hands DiBiase the belt; Tunney vacates it. DiBiase loses the WrestleMania IV "
                      "final to Randy Savage on March 27, headlines the first SummerSlam, and wins "
                      "the King of the Ring on October 16."),
            dict(year="1989", title="The Million Dollar Championship",
                 desc="Unveils his own jeweled title in February, after failing to win or buy the "
                      "real one."),
            dict(year="1990", title="Introduces The Undertaker",
                 desc="Retains the belt against Jake Roberts at WrestleMania VI; at Survivor Series "
                      "on November 22 he is the sole survivor of the team that debuts The "
                      "Undertaker."),
            dict(year="1991", title="Virgil's revolt",
                 desc="Virgil turns on him at the Royal Rumble, beats him at WrestleMania VII by "
                      "countout and takes the belt at SummerSlam on August 26. DiBiase wins it back "
                      "on November 11."),
            dict(year="1992", title="Money Inc.",
                 desc="Wins the WWF Tag Team Championship with IRS on February 7 and again on "
                      "October 13."),
            dict(year="1993", title="Last matches",
                 desc="Third tag title reign in June; loses to Razor Ramon at SummerSlam on August "
                      "30; beats Terry Funk on October 30; wrestles his last match beside Hansen "
                      "on November 15 before a neck injury."),
            dict(year="1994", title="The Million Dollar Corporation",
                 desc="Returns as a commentator and manager and buys Nikolai Volkoff on May 16."),
            dict(year="1996", title="Out of the WWF, into the nWo",
                 desc="Leaves after Savio Vega's strap match win in May and debuts in WCW on August "
                      "26 as the nWo's financier."),
            dict(year="1997", title="Manager of the Steiners",
                 desc="Turns face on August 4 and manages the Steiner Brothers to WCW tag titles on "
                      "October 13 and, again, February 9, 1998."),
            dict(year="1999", title="Heart of David Ministry",
                 desc="Founds the ministry. His first book, Every Man Has His Price, came out in 1997."),
            dict(year="2010", title="Hall of Fame",
                 desc="Announced February 8 as the first inductee of the class; inducted March 27 "
                      "in Phoenix by his sons Ted Jr. and Brett."),
            dict(year="2019", title="24/7 champion at 65",
                 desc="Buys the title from Alundra Blayze at Raw Reunion on July 22 and loses it to "
                      "Drake Maverick that night."),
            dict(year="2022", title="Named in the state's civil suit",
                 desc="The Mississippi Department of Human Services sues 38 defendants in May, "
                      "including the DiBiases, to recover misspent welfare money."),
            dict(year="2026", title="Son acquitted; civil case pending",
                 desc="Ted Jr. is found not guilty on all 13 federal counts on March 20. Ted Sr. "
                      "was never criminally charged. The civil suit naming him was still ongoing as "
                      "last reported, as was his defamation suit against the state auditor."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people he could not buy.",
        cards=[
            dict(name="Junkyard Dog",
                 desc="His friend and former partner until the 1982 heel turn. DiBiase took his "
                      "North American title on June 23, beat him in a loser-leaves-town match with "
                      "the loaded glove, then lost the belt to the masked Stagger Lee. Wrestling "
                      "Observer Feud of the Year, 1982."),
            dict(name="Randy Savage", slug="randy-savage",
                 desc="Beat him for the vacant WWF title in the WrestleMania IV final, teamed with "
                      "Hulk Hogan to beat the Mega Bucks at SummerSlam, and pinned him at Survivor "
                      "Series 1988. DiBiase got one back in the King of the Ring final on October "
                      "16, 1988."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The champion he tried to buy out. The February 5, 1988 Andre angle, the "
                      "chair shot in the WrestleMania IV final, the first SummerSlam main event, "
                      "and a WrestleMania IX tag match that Money Inc. won by disqualification."),
            dict(name="Virgil",
                 desc="The bodyguard who quit. Virgil hit him with the Million Dollar belt after "
                      "the 1991 Royal Rumble, beat him by countout at WrestleMania VII with Roddy "
                      "Piper in his corner, and pinned him for the belt at SummerSlam 1991."),
            dict(name="Jake Roberts", slug="jake-roberts",
                 desc="Stole the Million Dollar belt in early 1990. DiBiase kept it at WrestleMania "
                      "VI on a countout after Virgil threw him back in the ring."),
            dict(name="Dusty Rhodes", slug="dusty-rhodes",
                 desc="DiBiase bought Sapphire out from under him at SummerSlam 1990, beat his Dream "
                      "Team at Survivor Series, and beat Dusty and Dustin with Virgil at the 1991 "
                      "Royal Rumble."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Ministry",
        lead="The second career is the longer one.",
        rows=[
            dict(when="1997", title="Every Man Has His Price", kind="Book",
                 desc="Part autobiography, part testimony, from Multnomah Publishers."),
            dict(when="1999&ndash;", title="Heart of David Ministry", kind="Ministry",
                 desc="Founded in 1999. He speaks at churches, camps and conferences, including "
                      "Promise Keepers."),
            dict(when="2008", title="The Million Dollar Man", kind="Book",
                 desc="His second book, from Pocket Books."),
            dict(when="2010&ndash;17", title="Documentaries", kind="Film",
                 desc="Wrestling with Faith (production began 2010) and The Price of Fame (2017), "
                      "which also features Ted Jr."),
            dict(when="2023&ndash;", title="Everybody's Got A Pod", kind="Podcast",
                 desc="His podcast. In June 2023 he said on it that he was dealing with severe "
                      "brain trauma; in May 2025 he said the Million Dollar Man gimmick still works."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="Playable in WWE Legends of WrestleMania, and a hidden character in WWE SmackDown vs. Raw "
                      "2010 and WWE 2K14."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("33M", "Watched the title purchase"),
            ("922", "Day Million Dollar reign"),
            ("2",   "Observer Feuds of the Year"),
        ],
        rows=[
            dict(name="The title purchase drew 33 million viewers",
                 sub="The Main Event, February 5, 1988, NBC: a 15.2 rating, a record audience for "
                     "American televised wrestling. DiBiase did not wrestle; Andre the Giant did."),
            dict(name="First WWWF North American Heavyweight Champion",
                 sub="Awarded February 13, 1979; held 126 days."),
            dict(name="1988 King of the Ring",
                 sub="Beat Randy Savage in the final on October 16, 1988."),
            dict(name="Sole survivor in The Undertaker's debut",
                 sub="Survivor Series, November 22, 1990: eliminated Jim Neidhart and Bret Hart."),
            dict(name="A 922-day reign with his own belt",
                 sub="February 15, 1989 to August 26, 1991, per Wikipedia's count; WWE recognizes "
                     "905 days."),
            dict(name="Three WWF tag title reigns in 17 months",
                 sub="With IRS as Money Inc., February 1992 to June 1993."),
            dict(name="Two Wrestling Observer Feuds of the Year",
                 sub="1982 against Junkyard Dog and 1985 against Jim Duggan."),
            dict(name="1985 World's Strongest Tag Determination League",
                 sub="With Stan Hansen, in All Japan's top tag tournament."),
            dict(name="Five halls of fame named on his record",
                 sub="Wrestling Observer (1996), George Tragos/Lou Thesz (2007), WWE (2010), "
                     "Nebraska Pro Wrestling (2019), and others listed by Wikipedia."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia "
                  "credits him with about thirty titles, which this page does not adopt as a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/million-dollar-man"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ted_DiBiase"),
        dict(k="Wikipedia", v="Million Dollar Championship", href="https://en.wikipedia.org/wiki/Million_Dollar_Championship"),
        dict(k="Mississippi Today", v="Ted Jr. not guilty on all counts, March 20, 2026",
             href="https://mississippitoday.org/2026/03/20/ex-wrestler-not-guilty-welfare-trial/"),
        dict(k="Mississippi Today", v="Trial preview: Ted Sr. not accused of a crime",
             href="https://mississippitoday.org/2026/01/06/former-wwe-wrestler-mississippi-welfare-scandal-trial/"),
        dict(k="POST Wrestling", v="Verdict report",
             href="https://www.postwrestling.com/2026/03/20/ted-dibiase-jr-found-not-guilty-on-all-counts-in-mississippi-welfare-fraud-case/"),
        dict(k="Ringside News", v="Defamation suit against the state auditor",
             href="https://www.ringsidenews.com/ted-dibiase-sr-sues-mississippi-state-auditor-book-linking-him-welfare-scandal/"),
        dict(k="Podcast", v="Everybody's Got A Pod",
             href="https://podcasts.apple.com/us/podcast/everybodys-got-a-pod/id1683194273"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ted-dibiase.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Ted DiBiase ever win the WWF Championship?",
            a="Not officially. On February 5, 1988 Andre the Giant beat Hulk Hogan with a hired "
              "referee and handed DiBiase the belt, but WWF President Jack Tunney declared the "
              "title vacant because it cannot be handed over. DiBiase then lost the WrestleMania "
              "IV tournament final to Randy Savage on March 27, 1988. He never held a recognized "
              "world title.",
            q_ld="Did Ted DiBiase ever win the WWF Championship?",
            a_ld="No. Ted DiBiase was handed the WWF Championship by Andre the Giant after Andre "
                 "beat Hulk Hogan on The Main Event on February 5, 1988, but WWF President Jack "
                 "Tunney declared the title vacant. DiBiase lost the WrestleMania IV tournament "
                 "final to Randy Savage on March 27, 1988 and never held a recognized world "
                 "championship."),
        dict(
            q="Was Ted DiBiase charged in the Mississippi welfare case?",
            a="No. Ted DiBiase Sr. was never criminally charged; Mississippi Today reported on "
              "January 6, 2026 that he &ldquo;has not been accused of a crime.&rdquo; He is named, "
              "with sons Ted Jr. and Brett, in the civil lawsuit the Mississippi Department of "
              "Human Services filed in May 2022, which was still described as ongoing on March 20, "
              "2026. No ruling involving him had been reported as of November 9, 2026.",
            q_ld="Was Ted DiBiase Sr. charged in the Mississippi welfare fraud case?",
            a_ld="No. Ted DiBiase Sr. was not criminally charged in the Mississippi welfare case. "
                 "He is named, along with his sons Ted DiBiase Jr. and Brett DiBiase, in a civil "
                 "lawsuit filed in May 2022 by the Mississippi Department of Human Services to "
                 "recover misspent welfare funds. That suit was described as ongoing in March 2026, "
                 "and no ruling involving Ted DiBiase Sr. had been reported as of November 9, 2026."),
        dict(
            q="What happened in Ted DiBiase Jr.'s welfare fraud trial?",
            a="A federal jury found Ted DiBiase Jr. not guilty on all 13 counts, including "
              "conspiracy, wire fraud, theft and money laundering, on March 20, 2026, after about "
              "four hours of deliberation. U.S. District Judge Carlton Reeves presided. His brother "
              "Brett pleaded guilty to a federal conspiracy count in 2023.",
            q_ld="What was the verdict in Ted DiBiase Jr.'s welfare fraud trial?",
            a_ld="On March 20, 2026, a federal jury in Mississippi found Ted DiBiase Jr., son of "
                 "Ted DiBiase, not guilty on all 13 counts, which included conspiracy, wire fraud, "
                 "theft and money laundering. U.S. District Judge Carlton Reeves presided."),
        dict(
            q="What is the Million Dollar Championship?",
            a="DiBiase's own title, unveiled in February 1989 after he failed to win or buy the WWF "
              "Championship. Designed by a Connecticut jeweler with cubic zirconia dollar signs, it "
              "was billed at $1,000,000; DiBiase said it cost about $40,000. He held it for 922 "
              "days until Virgil won it at SummerSlam 1991. It later went to Steve Austin (1995), "
              "Ted Jr. (2010), and became an official NXT title in 2021.",
            q_ld="What is the Million Dollar Championship?",
            a_ld="The Million Dollar Championship is a jeweled title belt Ted DiBiase created for "
                 "himself in February 1989. It was billed as worth one million dollars, though "
                 "DiBiase said it cost about $40,000. He held it for 922 days until Virgil won it "
                 "at SummerSlam on August 26, 1991. Steve Austin, Ted DiBiase Jr., LA Knight and "
                 "Cameron Grimes later held it."),
        dict(
            q="Who beat Ted DiBiase at WrestleMania IV?",
            a="Randy Savage, in the tournament final for the vacant WWF Championship on March 27, "
              "1988 in Atlantic City. DiBiase had beaten Jim Duggan and Don Muraco and received a "
              "semifinal bye. Hulk Hogan hit him with a chair and Savage won with the elbow drop.",
            q_ld="Who beat Ted DiBiase at WrestleMania IV?",
            a_ld="Randy Savage beat Ted DiBiase in the WWF Championship tournament final at "
                 "WrestleMania IV on March 27, 1988, after Hulk Hogan hit DiBiase with a chair. "
                 "DiBiase had beaten Jim Duggan and Don Muraco in earlier rounds."),
        dict(
            q="How many tag titles did Money Inc. win?",
            a="Three WWF Tag Team Championship reigns, with IRS: February 7, 1992 from the Legion of "
              "Doom, October 13, 1992 from the Natural Disasters, and June 16, 1993 from the Steiner "
              "Brothers, which lasted three days.",
            q_ld="How many times did Money Inc. win the WWF Tag Team Championship?",
            a_ld="Money Inc., Ted DiBiase and Irwin R. Schyster, won the WWF Tag Team Championship "
                 "three times: February 7, 1992, October 13, 1992, and June 16, 1993."),
        dict(
            q="Did Ted DiBiase manage Steve Austin?",
            a="Yes. Austin's first WWF character, the Ringmaster, was the last member of the "
              "Million Dollar Corporation, and DiBiase awarded him the Million Dollar belt on Raw on "
              "December 18, 1995. DiBiase left the WWF in May 1996.",
            q_ld="Did Ted DiBiase manage Steve Austin?",
            a_ld="Yes. Ted DiBiase managed Steve Austin as The Ringmaster in the Million Dollar "
                 "Corporation and gave him the Million Dollar Championship on Raw on December 18, "
                 "1995. DiBiase left the WWF in May 1996."),
        dict(
            q="Was Ted DiBiase in the nWo?",
            a="Yes, as its financier. He debuted in WCW on August 26, 1996 as &ldquo;Trillionaire "
              "Ted.&rdquo; He left the group, turned face on August 4, 1997, and managed the Steiner "
              "Brothers to two WCW World Tag Team title reigns.",
            q_ld="Was Ted DiBiase a member of the nWo?",
            a_ld="Yes. Ted DiBiase joined WCW on August 26, 1996 as the financier of the nWo, "
                 "nicknamed Trillionaire Ted. He turned face on August 4, 1997 and managed the "
                 "Steiner Brothers to WCW World Tag Team Championships in October 1997 and "
                 "February 1998."),
        dict(
            q="When was Ted DiBiase inducted into the WWE Hall of Fame?",
            a="Class of 2010. WWE announced him first, on February 8, 2010, and he headlined the "
              "ceremony on March 27, 2010 in Phoenix, inducted by his sons Ted Jr. and Brett.",
            q_ld="When was Ted DiBiase inducted into the WWE Hall of Fame?",
            a_ld="Ted DiBiase was inducted into the WWE Hall of Fame on March 27, 2010 in Phoenix, "
                 "Arizona, as the headliner of the Class of 2010. His sons Ted DiBiase Jr. and Brett "
                 "DiBiase inducted him."),
        dict(
            q="What is Ted DiBiase doing in 2026?",
            a="He has been retired from the ring since November 15, 1993. He hosts the podcast "
              "Everybody's Got A Pod, remains a minister and speaker, and is named in the pending "
              "Mississippi civil suit. His defamation suit against State Auditor Shad White, filed "
              "in August 2025, faced a motion to dismiss, with no ruling reported as of November 9, "
              "2026.",
            q_ld="What is Ted DiBiase doing in 2026?",
            a_ld="As of November 9, 2026, Ted DiBiase is retired from wrestling, his last match "
                 "having been on November 15, 1993. He hosts the podcast Everybody's Got A Pod and "
                 "works as a minister and speaker. He is named in a pending Mississippi civil "
                 "lawsuit over welfare funds and has a pending defamation suit against State "
                 "Auditor Shad White."),
        dict(
            q="What was Ted DiBiase's finishing move?",
            a="The Million Dollar Dream, a cobra clutch. In Mid-South his calling card was a "
              "loaded black glove.",
            q_ld="What was Ted DiBiase's finishing move?",
            a_ld="Ted DiBiase's finishing move was the Million Dollar Dream, a cobra clutch hold."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Theodore Marvin DiBiase Sr.",
             sub="born Theodore Marvin Willis; took his adoptive father's name"),
        dict(label="Born", value="January 18, 1954",
             sub="Omaha, Nebraska &middot; age 72 &middot; older listings say Miami, Florida"),
        dict(label="Billed from", value="Palm Beach, Florida", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;",
             sub="185 cm, as billed by WWE.com and Wikipedia; the old page's 6&#8242;3&#8243; is unsupported"),
        dict(label="Weight", value="260 lb", sub="118 kg &middot; as billed"),
        dict(label="Trained by", value="Dory Funk Jr. &middot; Terry Funk"),
        dict(label="Debut", value="June 1974", sub="as a referee in Amarillo; wrestling from 1975"),
        dict(label="WWF debut", value="May 15, 1987", sub="Houston house show"),
        dict(label="Last match", value="November 15, 1993",
             sub="W with Stan Hansen over Abdullah the Butcher &amp; Giant Kimala, All Japan"),
        dict(label="Finisher", value="Million Dollar Dream", sub="cobra clutch"),
        dict(label="Hall of Fame", value="Class of 2010", sub="inducted by sons Ted Jr. and Brett"),
        dict(label="Also known as", value="The Million Dollar Man &middot; Trillionaire Ted"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1954-01-18",
    bornplace="Omaha, Nebraska, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=118,
    ld=dict(
        alternateName=["The Million Dollar Man", "Theodore Marvin DiBiase", "Trillionaire Ted",
                       "Ted DiBiase Sr."],
        award=["WWF Tag Team Championship (3 reigns, with Irwin R. Schyster as Money Inc., 1992-1993)",
               "Million Dollar Championship (2 reigns, 1989-1992)",
               "King of the Ring (1988)",
               "WWF North American Heavyweight Championship (1 reign, 1979)",
               "Mid-South North American Heavyweight Championship (6 reigns)",
               "NWA United National Championship (1 reign, 1983)",
               "PWF World Tag Team Championship (2 reigns, with Stan Hansen)",
               "World's Strongest Tag Determination League (1985, with Stan Hansen)",
               "WWE 24/7 Championship (1 reign, 2019)",
               "WWE Hall of Fame (Class of 2010)",
               "Wrestling Observer Newsletter Hall of Fame (1996)"],
        knowsAbout=["Professional wrestling", "WWE", "Mid-South Wrestling", "All Japan Pro Wrestling",
                    "Wrestling management", "Christian ministry"],
        description="Ted DiBiase is an American retired professional wrestler known as the Million "
                    "Dollar Man. A Mid-South North American champion and All Japan tag team "
                    "champion with Stan Hansen, he joined the WWF in 1987, was handed the WWF "
                    "Championship by Andre the Giant in 1988 before it was vacated, lost the "
                    "WrestleMania IV tournament final to Randy Savage, created the Million Dollar "
                    "Championship, and won three WWF Tag Team Championships with IRS as Money Inc. "
                    "He later managed the Million Dollar Corporation, financed the nWo in WCW, and "
                    "was inducted into the WWE Hall of Fame in 2010. He founded Heart of David "
                    "Ministry in 1999.",
        sameAs=["https://en.wikipedia.org/wiki/Ted_DiBiase",
                "https://www.wwe.com/superstars/million-dollar-man"],
    ),
)
