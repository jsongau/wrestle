# -*- coding: utf-8 -*-
"""Jake 'The Snake' Roberts - dossier data.

Compiled November 9, 2026 from data/jake-roberts.md (every fact there carries a URL).
Sources: Wikipedia (biography, DDT article, two championship lists, and the event pages
for every dated WWF/WCW row), WWE.com profile and its 2014 Hall of Fame feature,
thehistoryofwwe.com (King of the Ring 1996 tournament), Wrestling Inc, Fightful, F4W,
Cultaholic, Sports Illustrated and Ringside News.

He is a retired legend. Status lines describe what was verified as of November 9, 2026:
last match September 2, 2018 (single source, flagged); AEW exit announced July 2026;
limited WWE autograph and Topps work with no contract; hip revision surgery in January
2026; on oxygen for COPD and emphysema, and five weeks off cigarettes as of his November 3,
2026 post. Nothing else is implied.

Deliberate omissions:
  * No Signature section. No match of his appears on Meltzer's five-star list and no
    other star rating was verified, so the generator renumbers 01-11 (as with Orton).
  * No walk-out theme band. Neither WWE.com nor Wikipedia names an entrance theme.
  * No career win-loss total. Cagematch is JS-gated and no total is published elsewhere.
  * slot5 is "before" (the territories, 1974-1986). His only faction-like groups were
    Paul Ellering's Georgia stable and his AEW clients, both covered in the timeline.
  * Record promo keys: Mid-South rows use IND (the chip set has no Mid-South class and
    the NWA chip would mislabel it); Georgia rows use NWA, since those were NWA titles.
  * The 2018 last match has no event row: Wikipedia is the only source and gives no
    result. It appears in the tape with a flag.
  * The old page's errors (a 312-201 record, invented finish percentages, a CM Punk Hall
    of Fame induction, a WrestleMania VII match with Big Boss Man, an Undertaker match at
    This Tuesday in Texas, a 2015 "AEW era", a 1991 babyface turn) are removed; see the .md.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="1981-06-30", promo="IND",
         event="Mid-South Wrestling, Shreveport", opponent="The Grappler",
         stip="Title change. The Grappler was the prior champion in Wikipedia's title list. A four-day reign",
         title="Mid-South North American Heavyweight Championship"),
    dict(result="L", date="1981-07-04", promo="IND",
         event="Mid-South Wrestling, New Orleans", opponent="Paul Orndorff",
         stip="Singles", title="Mid-South North American Heavyweight Championship"),
    dict(result="W", date="1983-11-06", promo="NWA", landmark=True,
         event="Georgia Championship Wrestling", opponent="Ron Garvin",
         stip="Singles. A 153-day reign", title="NWA National Television Championship"),
    dict(result="L", date="1984-04-07", promo="NWA",
         event="Georgia Championship Wrestling", opponent="Ron Garvin",
         stip="Singles", title="NWA National Television Championship"),
    dict(result="W", date="1984-06-17", promo="NWA",
         event="Georgia Championship Wrestling", opponent="Ron Garvin",
         stip="He won with a foreign object and the title was vacated the same day, the shortest reign in its history",
         title="NWA National Television Championship"),
    dict(result="W", date="1986-02-14", promo="IND", landmark=True,
         event="Mid-South Wrestling, Houston", opponent="Dick Slater",
         stip="Rematch after the title was held up on January 31", title="Mid-South North American Heavyweight Championship"),
    dict(result="L", date="1986-02-23", promo="IND",
         event="Mid-South Wrestling, Oklahoma City", opponent="Dick Slater",
         stip="Singles. His last Mid-South title match", title="Mid-South North American Heavyweight Championship"),
    dict(result="W", date="1986-03-08", promo="WWE", landmark=True,
         event="Boston Garden", opponent="Jose Luis Rivera",
         stip="WWF debut", title=""),
    dict(result="W", date="1986-04-07", promo="WWE",
         event="WrestleMania 2, Uniondale", opponent="George Wells",
         stip="DDT, 3:15", title=""),
    dict(result="L", date="1986-08-28", promo="WWE",
         event="The Big Event, Toronto", opponent="Ricky Steamboat",
         stip="Snake Pit match, no disqualification, 10:17. 61,470 paid", title=""),
    dict(result="L", date="1986-10-04", promo="WWE",
         event="Saturday Night's Main Event VII", opponent="Ricky Steamboat",
         stip="Taped September 13 in Richfield, Ohio; aired October 4. 6:19", title=""),
    dict(result="L", date="1987-03-29", promo="WWE", landmark=True,
         event="WrestleMania III, Pontiac Silverdome", opponent="The Honky Tonk Man",
         stip="Alice Cooper in his corner. Jimmy Hart pulled his legs and Honky pinned him with his feet on the ropes, 7:04",
         title=""),
    dict(result="D", date="1988-03-27", promo="WWE",
         event="WrestleMania IV, Atlantic City", opponent="Rick Rude",
         stip="Time-limit draw, 15:00. Tournament first round; both men eliminated",
         title="WWF Championship"),
    dict(result="W", date="1988-08-29", promo="WWE",
         event="SummerSlam, Madison Square Garden", opponent="Hercules",
         stip="DDT out of a slam attempt, 10:06", title=""),
    dict(result="W", date="1989-04-02", promo="WWE", landmark=True,
         event="WrestleMania V, Atlantic City", opponent="Andre the Giant",
         stip="Disqualification, 9:44. Big John Studd was the special referee", title=""),
    dict(result="L", date="1990-04-01", promo="WWE",
         event="WrestleMania VI, SkyDome, Toronto", opponent="Ted DiBiase",
         stip="Count-out, 11:50", title="Million Dollar Championship"),
    dict(result="W", date="1991-03-24", promo="WWE", landmark=True,
         event="WrestleMania VII, Los Angeles", opponent="Rick Martel",
         stip="Blindfold match. DDT, 8:34", title=""),
    dict(result="L", date="1991-12-03", promo="WWE", landmark=True,
         event="This Tuesday in Texas, San Antonio", opponent="Randy Savage",
         stip="Elbow drop, 6:25. Roberts slapped Miss Elizabeth afterward", title=""),
    dict(result="L", date="1992-04-05", promo="WWE", landmark=True,
         event="WrestleMania VIII, Hoosier Dome", opponent="The Undertaker",
         stip="Tombstone on the floor, 6:36. The second man to lose to Undertaker at WrestleMania", title=""),
    dict(result="W", date="1992-08-08", promo="WCW",
         event="WCW house show, Chicago", opponent="Marcus Alexander Bagwell",
         stip="His first WCW match", title=""),
    dict(result="L", date="1992-10-25", promo="WCW", landmark=True,
         event="Halloween Havoc, Philadelphia", opponent="Sting",
         stip="Coal Miner's Glove match, picked by Spin the Wheel, Make the Deal. Bitten by his own snake, 10:34",
         title=""),
    dict(result="L", date="1994-05-27", promo="IND",
         event="AAA Triplemania II-C, Tijuana", opponent="Konnan",
         stip="Hair vs. hair. His head was shaved", title=""),
    dict(result="W", date="1996-06-03", promo="WWE",
         event="Raw (taped May 27, Fayetteville)", opponent='<a class="opp-link" href="/wrestlers/triple-h/">Hunter Hearst Helmsley</a>', opponent_html=True,
         stip="King of the Ring qualifier, DDT", title=""),
    dict(result="W", date="1996-06-16", promo="WWE",
         event="Superstars (taped May 28, North Charleston)", opponent="Justin Bradshaw",
         stip="King of the Ring quarterfinal, DDT", title=""),
    dict(result="W", date="1996-06-23", promo="WWE",
         event="King of the Ring, Milwaukee", opponent="Vader",
         stip="Semifinal. Disqualification at 3:34 when Vader pulled the referee into the DDT. Vader then bombed his ribs",
         title=""),
    dict(result="L", date="1996-06-23", promo="WWE", landmark=True,
         event="King of the Ring, Milwaukee", opponent="Stone Cold Steve Austin",
         stip="Final. Stunner, 4:28. Austin's coronation promo coined Austin 3:16", title=""),
    dict(result="L", date="1996-08-18", promo="WWE",
         event="SummerSlam, Cleveland", opponent="Jerry Lawler",
         stip="Lawler hit him with a bottle of Jim Beam, 4:07", title=""),
    dict(result="W", date="1997-01-25", promo="WWE",
         event="Shotgun Saturday Night", opponent="Salvatore Sincere",
         stip="His last WWF match. Released in March 1997", title=""),
]

DATA = dict(
    slug="jake-roberts",
    name="Jake 'The Snake' Roberts",
    realname="Aurelian Smith Jr.",
    epithet="Inventor of the DDT",
    hook="Record & Legacy",
    art="jake-roberts",

    meta_desc=("Jake 'The Snake' Roberts: credited inventor of the DDT, seven straight WrestleManias "
               "with Damien, the King of the Ring 1996 final that gave Austin 3:16, recovery with "
               "Diamond Dallas Page, and the 2014 WWE Hall of Fame."),
    og_desc=("The DDT, Damien, the Steamboat ambush, the cobra and Savage, the Austin 3:16 night, and "
             "the comeback at DDP's house. Every row sourced."),
    tw_desc="Jake Roberts: the DDT, Damien, Austin 3:16, recovery with DDP, Hall of Fame 2014.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1975",
    height_imp="6&#8242;6&#8243;",
    weight_lb="249",
    vitals_tagline="The Snake",
    x_url="https://x.com/JakeSnakeDDT",
    support_note="Watch &middot; Games &middot; Profile",
    sp_items=[
        dict(ic="JR", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable legend, most recently in WWE 2K25",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://wwe.com/superstars/jakeroberts"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2014 &middot; the DDT &middot; the quietest voice in the loudest era",
    hero_tag="Stone Mountain, Georgia (billed) &middot; <em>Mid-South &middot; Georgia &middot; WWF &middot; WCW &middot; AEW &middot; 1975&ndash;2026</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; left AEW in 2026; signs for WWE without a contract; on oxygen for COPD and "
              "posted on November 3, 2026 that he had quit smoking five weeks earlier"),
    hstats=[
        dict(value="7",    x=False, label="Straight WrestleManias"),
        dict(value="1996", x=False, label="The Austin 3:16 Night"),
        dict(value="2012", x=False, label="Moved In With DDP"),
        dict(value="2014", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Louisiana referee's shirt to WrestleMania and the Hall of Fame",
    vlabel="Est. 1975 &middot; Gainesville, Texas",
    mono="JR",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Jake 'The Snake' Roberts</b> did more with a whisper than most wrestlers did with a "
        "scream. He is widely credited with inventing the DDT, and he made it one of the most "
        "feared finishes in the WWF. He carried Damien, a Burmese python, to the ring in a canvas bag. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7</span>'
        '<span class="pull-cap">straight WrestleManias wrestled, 2 through VIII</span></span>'
        "He wrestled at seven straight WrestleManias, from WrestleMania 2 in 1986 through "
        "WrestleMania VIII in 1992. He never held a WWF title. He did lose the 1996 King of the Ring "
        "final to Steve Austin, the night Austin said \"Austin 3:16 says I just whipped your ass.\" "
        "Diamond Dallas Page inducted him into the WWE Hall of Fame in 2014.",

        "The old version of this page got several things wrong, and they are fixed here. Diamond "
        "Dallas Page inducted him into the Hall of Fame, not CM Punk. His WrestleMania VII opponent "
        "was Rick Martel, in a blindfold match, not Big Boss Man. At This Tuesday in Texas in 1991 "
        "he wrestled Randy Savage, not The Undertaker. He turned heel in 1991; he did not turn face. "
        "The 312-201 record the page showed had no source and is gone. One more point needs care: "
        "Roberts is credited with the DDT, but Mexican wrestler Black Gordman used the move in the "
        "1970s, earlier than Roberts did.",

        "He was born Aurelian Smith Jr. on May 30, 1955, in Gainesville, Texas. His father was the "
        "wrestler Grizzly Smith. He refereed in Louisiana in 1974 and wrestled his first match in "
        "1975, trained by Buck Robley and Moose Morowski. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1983</span>'
        '<span class="pull-cap">NWA National TV title from Ron Garvin, in Georgia, November 6</span></span>'
        "He worked Stampede, Mid-South, Georgia and World Class. He won the Mid-South North American "
        "title in 1981 and 1986, and took the NWA National Television title from Ron Garvin in "
        "Georgia on November 6, 1983. By his own account the DDT was an accident: \"The Grappler\" "
        "Len Denton stepped on his foot out of a front facelock and both men fell backward.",

        "The WWF debuted him on March 8, 1986. Two months later, on Saturday Night's Main Event, he "
        "DDT'd Ricky Steamboat on the concrete floor and left him concussed. He faced The Honky Tonk "
        "Man at WrestleMania III, Rick Rude at WrestleMania IV and Andre the Giant at WrestleMania V. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6:36</span>'
        '<span class="pull-cap">his WrestleMania VIII loss to The Undertaker, Tombstone on the floor</span></span>'
        "In 1991 he turned heel, let a cobra bite Randy Savage on TV, and slapped Miss Elizabeth at "
        "This Tuesday in Texas. The Undertaker beat him at WrestleMania VIII in 6:36. He left for WCW "
        "and lost to Sting in a Coal Miner's Glove match at Halloween Havoc 1992.",

        "He came back to the WWF in January 1996 as a born-again preacher. Austin beat him in the "
        "King of the Ring final on June 23, 1996, and mocked his Bible in the promo that followed. "
        "He relapsed into drugs and alcohol and was released in March 1997. WWE paid for rehab in "
        "December 2007. In October 2012 he moved in with Diamond Dallas Page in Atlanta, weighing "
        "more than 300 pounds, and he credits Page and DDP Yoga with saving his life. That comeback "
        "led to the Hall of Fame on April 5, 2014, and the 2015 film The Resurrection of Jake the "
        "Snake. He managed Lance Archer and then LFI in AEW from 2020, left AEW in 2026, and has "
        "been on oxygen for COPD. On November 3, 2026, he posted that he had quit smoking.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "NWA", "WWE", "WCW"],
        promo_labels={"IND": "Mid-South/AAA", "NWA": "Georgia (NWA)", "WWE": "WWF", "WCW": "WCW"},
        stats=[
            ("7",        "WrestleMania matches"),
            ("2&times;", "N. American title reigns"),
            ("0",        "WWF titles"),
            ("1996",     "KOTR finalist"),
            ("1997",     "Last WWF match"),
            ("2018",     "Last match"),
        ],
        lead=("Twenty-eight documented bouts from Mid-South in 1981 to his last WWF match in 1997. "
              "This is a highlight set, not a career count, and no win&ndash;loss total is shown "
              "because none could be verified. Every WrestleMania he wrestled is here. Every date "
              "comes from a title history or an event page, and where a taping date and an air "
              "date differ, the row says so. Filter by promotion or match type, sort any column, "
              "and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "WWF championships"),
            ("2&times;", "Mid-South N. American"),
            ("2014",     "WWE Hall of Fame"),
            ("2020",     "Pro Wrestling HOF"),
        ],
        lead=("All of his gold came outside the WWF. Counts follow Wikipedia's championship list "
              "and title histories. Where the two disagree, the row says so."),
        rows=[
            dict(ic="NA", name="Mid-South North American Heavyweight Championship", count="2",
                 sub="June 30, 1981 in Shreveport, lost to Paul Orndorff July 4 &middot; February 14, "
                     "1986 in Houston from Dick Slater after a held-up title, lost back to Slater "
                     "February 23 in Oklahoma City"),
            dict(ic="TV", name="NWA National Television Championship", count="1",
                 sub="November 6, 1983 from Ron Garvin, lost to Garvin April 7, 1984 (153 days) "
                     "&middot; the title list adds a second reign on June 17, 1984, vacated the same "
                     "day because he used a foreign object; Wikipedia's biography counts one"),
            dict(ic="GA", name="NWA World Television Championship (Georgia)", count="2",
                 sub="Two reigns in Georgia; the dates were not verified for this page"),
            dict(ic="MS", name="Mid-South Louisiana and Television Championships", count="2",
                 sub="One Louisiana Heavyweight reign and one Television reign, plus the 1986 Mid-South "
                     "Television Championship Tournament"),
            dict(ic="WC", name="WCCW Television and Six-Man Tag Team Championships", count="2",
                 sub="1984 in World Class; the six-man title with Chris Adams and Gino Hernandez"),
            dict(ic="SM", name="SMW Heavyweight Championship", count="1",
                 sub="May 2, 1994 from Tony Anthony &middot; returned to Anthony July 5, 1994 after "
                     "he missed several defenses"),
            dict(ic="UK", name="NWA UK Hammerlock Heavyweight Championship", count="1",
                 sub="October 20, 2002 in Maidstone, Kent, from Johnny Moss, who won it back the next night"),
            dict(ic="AW", name="AWF Heavyweight Championship", count="1",
                 sub="March 4, 1993, from Don Muraco"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Eleven years in the territories before the WWF called.",
        cards=[
            dict(era="Louisiana &middot; 1974&ndash;75",
                 name="Referee, then wrestler",
                 members="Trained by Buck Robley and Moose Morowski",
                 desc="Grizzly Smith's son started in stripes in 1974 and wrestled his first match "
                      "in 1975. His half-brother Sam Houston and half-sister Rockin' Robin also wrestled."),
            dict(era="Stampede &middot; late 1970s",
                 name="Calgary",
                 members="Big Daddy Ritter",
                 desc="A run in Canada feuding with Big Daddy Ritter, who became the Junkyard Dog."),
            dict(era="Mid-South &middot; 1981",
                 name="First singles gold",
                 members="Paul Orndorff",
                 desc="Won the Mid-South North American title on June 30, 1981 in Shreveport and lost "
                      "it to Paul Orndorff in New Orleans four days later."),
            dict(era="Georgia &middot; 1983&ndash;84",
                 name="Ellering's stable and Ron Garvin",
                 members="Paul Ellering &middot; Ron Garvin",
                 desc="Joined Paul Ellering's group and traded the NWA National Television title with "
                      "Ron Garvin from November 1983 to June 1984."),
            dict(era="World Class &middot; 1984",
                 name="Against the Von Erichs",
                 members="Chris Adams &middot; Gino Hernandez",
                 desc="Teamed with Adams and Hernandez against the Von Erichs and won the WCCW "
                      "Television and Six-Man Tag titles."),
            dict(era="Mid-South &middot; 1985&ndash;86",
                 name="Dick Slater, then New York",
                 members="Dick Slater",
                 desc="Won the North American title back from Slater in Houston on February 14, 1986, "
                      "lost it nine days later, and left that month for the WWF."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One voice, five costumes.",
        cards=[
            dict(mono="JS", era="1975&ndash;86", name="Jake Smith Jr. / The Snake",
                 desc="The territory heel. He said he took the Snake nickname from quarterback Ken "
                      "Stabler, years before the WWF."),
            dict(mono="JR", era="WWF &middot; 1986&ndash;91", name="Jake 'The Snake' Roberts",
                 desc="Damien in the bag, the DDT, and the Snake Pit interview segment. A babyface "
                      "the crowd trusted because he never raised his voice."),
            dict(mono="HL", era="WWF &middot; 1991&ndash;92", name="The heel with the cobra",
                 desc="Turned in the Ultimate Warrior storyline in summer 1991, then brought out "
                      "Lucifer, a de-venomized cobra, for Randy Savage."),
            dict(mono="RV", era="WWF &middot; 1996&ndash;97", name="The preacher",
                 desc="Back at the 1996 Royal Rumble with an albino python named Revelations and a "
                      "Bible, reflecting his real conversion. Austin made the Bible the joke."),
            dict(mono="MG", era="AEW &middot; 2020&ndash;24", name="The manager",
                 desc="Lance Archer's mouthpiece from March 2020, then the leader of LFI after an "
                      "October 2024 trade with Don Callis."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a referee's shirt in 1974 to an AEW exit in 2026.",
        rows=[
            dict(year="1974", title="Referee", desc="Starts as a referee in Louisiana and debuts as a wrestler in 1975."),
            dict(year="1981", title="North American champion", desc="Wins the Mid-South North American title in Shreveport on June 30 and loses it to Paul Orndorff on July 4."),
            dict(year="1983", title="Georgia TV gold", desc="Takes the NWA National Television title from Ron Garvin on November 6. They trade it into June 1984."),
            dict(year="1984", title="World Class", desc="Teams with Chris Adams and Gino Hernandez against the Von Erichs and wins two WCCW titles."),
            dict(year="1986", title="WWF debut and the Steamboat ambush", desc="Wins the North American title back from Dick Slater in February, debuts in the WWF on March 8, beats George Wells at WrestleMania 2, and DDTs Ricky Steamboat on the concrete in May."),
            dict(year="1987", title="WrestleMania III", desc="Loses to The Honky Tonk Man with Alice Cooper in his corner. Cooper puts Damien on Jimmy Hart afterward."),
            dict(year="1988", title="Rude and SummerSlam", desc="Draws with Rick Rude in the WrestleMania IV title tournament, feuds with Rude over Rude's advances toward his wife Cheryl, and beats Hercules at the first SummerSlam."),
            dict(year="1989", title="Andre", desc="Beats Andre the Giant by disqualification at WrestleMania V, with Big John Studd refereeing."),
            dict(year="1990", title="The Million Dollar Belt", desc="Loses to Ted DiBiase by count-out at WrestleMania VI in Toronto."),
            dict(year="1991", title="Blindfold, cobra, heel turn", desc="Beats Rick Martel in a blindfold match at WrestleMania VII. Earthquake squashes Damien in April. Turns heel in the summer, sets a cobra on Randy Savage, and loses to Savage at This Tuesday in Texas on December 3."),
            dict(year="1992", title="Undertaker, then WCW", desc="Loses to The Undertaker at WrestleMania VIII on April 5, leaves the WWF, debuts on WCW TV attacking Sting, and loses to Sting at Halloween Havoc on October 25."),
            dict(year="1993", title="On the road", desc="Tours Australia, Europe and New Japan, wins the AWF title from Don Muraco, and debuts for AAA at Triplemania I."),
            dict(year="1994", title="SMW and a shaved head", desc="Wins the SMW title on May 2 and loses a hair match to Konnan in Tijuana on May 27."),
            dict(year="1996", title="Austin 3:16", desc="Returns as a preacher at the Royal Rumble, reaches the King of the Ring final with injured ribs, and loses to Steve Austin on June 23. Lawler hits him with a whiskey bottle at SummerSlam. PWI names him Inspirational Wrestler of the Year."),
            dict(year="1997", title="Relapse and release", desc="Wrestles his last WWF match on January 25 and is released in March after relapsing. Appears in ECW that summer."),
            dict(year="1999", title="Beyond the Mat", desc="The documentary shows him at his lowest. He later said it was \"not the real Jake Roberts.\""),
            dict(year="2007", title="Rehab", desc="Enters a 14-week WWE-funded rehab program in December. Jim Ross reports him doing well in May 2008."),
            dict(year="2012", title="DDP's house", desc="Moves in with Diamond Dallas Page in Atlanta in October, over 300 pounds and relapsing. He loses more than 50 pounds in 18 months."),
            dict(year="2014", title="Hall of Fame", desc="Appears on Old School Raw on January 6 and is inducted by Diamond Dallas Page in New Orleans on April 5. Announces a cancer diagnosis in February and that he is cancer-free in July."),
            dict(year="2015", title="The documentary", desc="The Resurrection of Jake the Snake tells the story of the DDP years."),
            dict(year="2018", title="Last match", desc="Wrestles IamThePROVIDER on September 2, per Wikipedia, the only source found."),
            dict(year="2020", title="AEW", desc="Debuts on Dynamite on March 4 to confront Cody Rhodes, introduces Lance Archer a week later, and stands in Archer's corner for the TNT title final at Double or Nothing on May 23. Diagnosed with COPD in November."),
            dict(year="2022", title="DDP Snakepit", desc="Launches a podcast with Diamond Dallas Page on January 4."),
            dict(year="2024", title="LFI", desc="Trades Archer to the Don Callis Family on October 8 and leads LFI: Rush, The Beast Mortos and Dralistico."),
            dict(year="2026", title="A quieter year", desc="Hip revision surgery in January. Says he has finished with AEW, reported July 6. Signs for WWE, including at SummerSlam, with no contract. Posts on November 3 that he quit smoking five weeks earlier."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he got inside the heads of.",
        cards=[
            dict(name="Ricky Steamboat", slug="ricky-steamboat",
                 desc="The DDT on the concrete at a May 1986 Saturday Night's Main Event taping left "
                      "Steamboat concussed. Steamboat won the Snake Pit match at The Big Event in "
                      "Toronto and the October rematch. In 2026 Roberts named him his favorite opponent."),
            dict(name="Randy Savage", slug="randy-savage",
                 desc="In fall 1991 Roberts tied Savage in the ropes on WWF Superstars and let a cobra "
                      "bite his arm, which put Savage back on the active roster. Savage won at This "
                      "Tuesday in Texas. Roberts hit a third DDT afterward and slapped Miss Elizabeth."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="WrestleMania VIII, April 5, 1992, in the Hoosier Dome. Undertaker Tombstoned "
                      "him on the floor and won in 6:36, his second WrestleMania win."),
            dict(name="Stone Cold Steve Austin", slug="stone-cold-steve-austin",
                 desc="King of the Ring final, June 23, 1996. Roberts wrestled with ribs Vader had "
                      "hurt in the semifinal and lost in 4:28. Austin's promo mocking his Bible gave "
                      "the Attitude Era its slogan."),
            dict(name="Rick Rude", slug="rick-rude",
                 desc="A 15-minute draw in the WrestleMania IV title tournament, then a feud built on "
                      "Rude's advances toward Roberts' real wife, Cheryl."),
            dict(name="Andre the Giant", slug="andre-the-giant",
                 desc="Andre's storyline fear of snakes carried the feud. Roberts won by disqualification "
                      "at WrestleMania V."),
            dict(name="Ted DiBiase", slug="ted-dibiase",
                 desc="A 1990 feud over the Million Dollar Belt. DiBiase kept it by count-out at "
                      "WrestleMania VI."),
            dict(name="Sting", slug="sting",
                 desc="Roberts' WCW run was this feud. It ended at Halloween Havoc 1992 with a Coal "
                      "Miner's Glove and a snake bite."),
            dict(name="The Honky Tonk Man",
                 desc="Honky cracked a guitar over his neck on the Snake Pit and beat him at "
                      "WrestleMania III with help from Jimmy Hart."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Two documentaries that tell the same man's story from opposite ends.",
        rows=[
            dict(when="1986&ndash;91", title="The Snake Pit", kind="TV",
                 desc="His WWF interview segment. Honky Tonk Man's guitar shot on it set up WrestleMania III."),
            dict(when="1999", title="Beyond the Mat", kind="Film",
                 desc="Barry Blaustein's documentary. Roberts later said he was misled about its purpose."),
            dict(when="2015", title="The Resurrection of Jake the Snake", kind="Film",
                 desc="The documentary of his recovery at Diamond Dallas Page's house."),
            dict(when="2016&ndash;22", title="Film roles", kind="Film",
                 desc="The Bet (2016), Parts Unknown (2018), The Peanut Butter Falcon (2019) and Out of Exile (2022)."),
            dict(when="2022&ndash;", title="DDP Snakepit", kind="Podcast",
                 desc="Launched January 4, 2022, with Diamond Dallas Page."),
            dict(when="2025", title="The Skies Are Watching", kind="Audio",
                 desc="A BBC Radio 4 production that won an Ambie award in 2025."),
            dict(when="Undated", title="Pick Your Poison", kind="DVD",
                 desc="WWE's career DVD, where he discusses where the DDT name came from."),
            dict(when="1987&ndash;2025", title="Video games", kind="Game",
                 desc="From MicroLeague Wrestling in 1987 to WWE 2K25."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What he did that holds up, with the counting rules.",
        stats=[
            ("7",    "Straight WrestleManias"),
            ("2",    "Halls of fame"),
            ("23",   "PWI 500 rank, 1991"),
        ],
        rows=[
            dict(name="Widely credited with inventing the DDT",
                 sub="Wikipedia's DDT article, citing WWE, credits him. Black Gordman used the move in the 1970s, before him. Roberts says it began as an accident with The Grappler."),
            dict(name="Seven consecutive WrestleManias, 1986 to 1992",
                 sub="WrestleMania 2 through VIII: 3 wins, 3 losses and a draw."),
            dict(name="The opponent in the Austin 3:16 promo",
                 sub="King of the Ring, June 23, 1996, Milwaukee. WWE.com credits the match with inspiring the catchphrase."),
            dict(name="The second man to lose to The Undertaker at WrestleMania",
                 sub="WrestleMania VIII, April 5, 1992, after Jimmy Snuka at WrestleMania VII."),
            dict(name="WWE Hall of Fame 2014 and Professional Wrestling Hall of Fame 2020",
                 sub="Inducted into WWE's by Diamond Dallas Page in New Orleans."),
            dict(name="PWI Inspirational Wrestler of the Year, 1996",
                 sub="Plus the Cauliflower Alley Club Men's Wrestling Award in 2013."),
        ],
        footnote=("No career win-loss total appears on this page; none could be verified. He never "
                  "held a WWF or WWE championship."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jake_Roberts"),
        dict(k="WWE.com", v="Hall of Fame profile", href="https://wwe.com/superstars/jakeroberts"),
        dict(k="WWE.com", v="Roberts and DDP on the Hall of Fame",
             href="https://www.wwe.com/classics/wwe-hall-of-fame/jake-roberts-diamond-dallas-page-wwe-hall-of-fame"),
        dict(k="Wikipedia", v="The DDT", href="https://en.wikipedia.org/wiki/DDT_(professional_wrestling)"),
        dict(k="Wikipedia", v="King of the Ring 1996", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1996)"),
        dict(k="Fightful", v="November 2026 health update", href="https://www.fightful.com/?p=337251"),
        dict(k="Wrestling Inc", v="WWE contract status, 2026",
             href="https://www.wrestlinginc.com/2306251/jake-the-snake-roberts-wwe-contract-health-issues/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jake-roberts.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Jake Roberts invent the DDT?",
            a="He is widely credited with it and made it famous. By his account it was an accident: "
              "&ldquo;The Grappler&rdquo; Len Denton stepped on his foot out of a front facelock and "
              "both men fell backward. Mexican wrestler Black Gordman used the move earlier, in the 1970s.",
            q_ld="Did Jake Roberts invent the DDT?",
            a_ld="Jake Roberts is widely credited with inventing the DDT and made it famous in the WWF. "
                 "He has said it began by accident in a match with The Grappler, Len Denton. Mexican "
                 "wrestler Black Gordman is the earliest known practitioner of the move, in the 1970s."),
        dict(
            q="What does DDT stand for?",
            a="Roberts has said the name comes from the pesticide DDT. Asked once what it stood for, "
              "he answered, &ldquo;The End.&rdquo;",
            q_ld="What does DDT stand for in wrestling?",
            a_ld="Jake Roberts has said the DDT takes its name from the pesticide DDT "
                 "(dichlorodiphenyltrichloroethane). Asked what it stood for, he once answered \"The End.\""),
        dict(
            q="Did Jake Roberts ever win a WWF title?",
            a="No. He never held a WWF or WWE championship. His title wins came in Mid-South, Georgia, "
              "World Class, Smoky Mountain and on the independents.",
            q_ld="Did Jake Roberts ever win a championship in WWE?",
            a_ld="No. Jake Roberts never held a WWF or WWE championship. His titles came in Mid-South "
                 "Wrestling, Georgia Championship Wrestling, World Class, Smoky Mountain Wrestling and "
                 "independent promotions."),
        dict(
            q="What was the name of Jake Roberts' snake?",
            a="Damien, a Burmese python he carried in a canvas bag. He also used Lucifer, a de-venomized "
              "cobra, in the 1991 Savage feud, and Revelations, an albino python, in 1996.",
            q_ld="What was the name of Jake Roberts' snake?",
            a_ld="Jake Roberts' best-known snake was Damien, a Burmese python. He also used a de-venomized "
                 "cobra named Lucifer and an albino python named Revelations."),
        dict(
            q="How is Jake Roberts connected to Austin 3:16?",
            a="Steve Austin beat him in the King of the Ring final on <b>June 23, 1996</b>. Roberts was "
              "playing a born-again preacher, and Austin said in his promo: &ldquo;Austin 3:16 says I "
              "just whipped your ass!&rdquo;",
            q_ld="How did Jake Roberts inspire Austin 3:16?",
            a_ld="Stone Cold Steve Austin beat Jake Roberts in the 1996 King of the Ring final on June "
                 "23, 1996 in Milwaukee. Roberts was playing a born-again preacher, and Austin mocked "
                 "him in his coronation promo, saying \"Austin 3:16 says I just whipped your ass.\""),
        dict(
            q="Who inducted Jake Roberts into the WWE Hall of Fame?",
            a="Diamond Dallas Page, at the Smoothie King Center in New Orleans on April 5, 2014. Page "
              "had taken him into his Atlanta home in October 2012.",
            q_ld="Who inducted Jake Roberts into the WWE Hall of Fame?",
            a_ld="Diamond Dallas Page inducted Jake Roberts into the WWE Hall of Fame on April 5, 2014, "
                 "at the Smoothie King Center in New Orleans."),
        dict(
            q="How did Diamond Dallas Page help Jake Roberts?",
            a="Roberts moved in with Page in Atlanta in October 2012, relapsing and over 300 pounds. "
              "Page put him on DDP Yoga and a clean diet and talked him through bad days. Roberts lost "
              "more than 50 pounds in 18 months and credits Page with saving his life. The 2015 film "
              "The Resurrection of Jake the Snake covers it.",
            q_ld="How did Diamond Dallas Page help Jake Roberts recover?",
            a_ld="Jake Roberts moved into Diamond Dallas Page's home in Atlanta in October 2012 while "
                 "struggling with addiction. Page's DDP Yoga program and support helped him lose more "
                 "than 50 pounds in 18 months, and Roberts credits Page with saving his life. The "
                 "documentary The Resurrection of Jake the Snake (2015) covers the period."),
        dict(
            q="What happened when Jake Roberts DDT'd Ricky Steamboat on the floor?",
            a="At a May 1986 Saturday Night's Main Event taping in Providence, Roberts ambushed "
              "Steamboat before their match and DDT'd him on the concrete. Steamboat was concussed. "
              "Steamboat won the Snake Pit match at The Big Event that August.",
            q_ld="What happened when Jake Roberts DDT'd Ricky Steamboat on the concrete?",
            a_ld="On Saturday Night's Main Event VI, taped May 1, 1986 in Providence and aired May 3, "
                 "Jake Roberts ambushed Ricky Steamboat and gave him a DDT on the concrete floor, "
                 "leaving him concussed. Steamboat won their Snake Pit match at The Big Event in "
                 "Toronto on August 28, 1986."),
        dict(
            q="What were Jake Roberts' WrestleMania matches?",
            a="Seven in a row: beat George Wells (WrestleMania 2), lost to The Honky Tonk Man (III), "
              "drew with Rick Rude (IV), beat Andre the Giant by DQ (V), lost to Ted DiBiase by "
              "count-out (VI), beat Rick Martel in a blindfold match (VII), lost to The Undertaker (VIII).",
            q_ld="What WrestleMania matches did Jake Roberts have?",
            a_ld="Jake Roberts wrestled at seven consecutive WrestleManias: he beat George Wells at "
                 "WrestleMania 2, lost to The Honky Tonk Man at WrestleMania III, drew with Rick Rude at "
                 "WrestleMania IV, beat Andre the Giant by disqualification at WrestleMania V, lost to "
                 "Ted DiBiase by count-out at WrestleMania VI, beat Rick Martel in a blindfold match at "
                 "WrestleMania VII, and lost to The Undertaker at WrestleMania VIII."),
        dict(
            q="Is Jake Roberts still with AEW or WWE in 2026?",
            a="Neither, under contract. He said he had finished with AEW, reported July 6, 2026. He "
              "signs autographs for WWE, including at SummerSlam, and does Topps card work, but said "
              "in November 2026, &ldquo;I'm not under contract.&rdquo; He is on oxygen for COPD and "
              "emphysema and posted on November 3 that he had quit smoking five weeks earlier.",
            q_ld="Is Jake Roberts still with AEW or WWE in 2026?",
            a_ld="As of November 9, 2026, Jake Roberts is not under contract with AEW or WWE. His AEW "
                 "departure was reported on July 6, 2026. He does limited autograph and trading-card "
                 "work for WWE without a contract. He uses supplemental oxygen for COPD and emphysema "
                 "and said on November 3, 2026 that he had quit smoking five weeks earlier."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Aurelian Smith Jr."),
        dict(label="Born", value="May 30, 1955", sub="Gainesville, Texas &middot; age 71"),
        dict(label="Billed from", value="Stone Mountain, Georgia"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm (billed)"),
        dict(label="Weight", value="249 lb", sub="113 kg (billed)"),
        dict(label="Debut", value="1975", sub="refereed in Louisiana from 1974"),
        dict(label="Trained by", value="Buck Robley &middot; Moose Morowski"),
        dict(label="Last match", value="September 2, 2018",
             sub="vs. IamThePROVIDER, BBOW &middot; single source (Wikipedia)"),
        dict(label="Finisher", value="DDT", sub="credited inventor; Black Gordman used it first"),
        dict(label="Family", value="Son of Grizzly Smith", sub="half-brother of Sam Houston and Rockin' Robin"),
        dict(label="Hall of Fame", value="WWE Class of 2014",
             sub="inducted by Diamond Dallas Page &middot; WWE.com dates it April 6"),
        dict(label="Also known as", value="The Snake &middot; Jake Roberts &middot; Jake Smith Jr."),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1955-05-30",
    bornplace="Gainesville, Texas",
    nationality="United States",
    height_cm=198,
    weight_kg=113,
    ld=dict(
        alternateName=["Aurelian Smith Jr.", "Jake Roberts", "Jake The Snake Roberts", "The Snake"],
        award=["WWE Hall of Fame (Class of 2014)",
               "Professional Wrestling Hall of Fame (Class of 2020)",
               "Mid-South North American Heavyweight Championship (2 reigns)",
               "NWA National Television Championship",
               "SMW Heavyweight Championship (1 reign, 1994)",
               "PWI Inspirational Wrestler of the Year (1996)",
               "Cauliflower Alley Club Men's Wrestling Award (2013)"],
        knowsAbout=["Professional wrestling", "DDT", "WWF", "WCW", "WrestleMania", "AEW"],
        description="Jake 'The Snake' Roberts, born Aurelian Smith Jr., is an American retired "
                    "professional wrestler widely credited with inventing the DDT. He wrestled at "
                    "seven consecutive WrestleManias for the WWF from 1986 to 1992 with his python "
                    "Damien, lost the 1996 King of the Ring final to Stone Cold Steve Austin on the "
                    "night of the Austin 3:16 promo, recovered from addiction with Diamond Dallas Page, "
                    "and was inducted into the WWE Hall of Fame in 2014.",
        sameAs=["https://en.wikipedia.org/wiki/Jake_Roberts",
                "https://wwe.com/superstars/jakeroberts"],
    ),
)
