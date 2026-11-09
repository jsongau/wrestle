# -*- coding: utf-8 -*-
"""Mark Henry - dossier data.

Compiled November 9, 2026, from data/mark-henry.md (every fact there carries a
URL). New page: there was no old Wrestle Lore page to harvest. He is retired
from the ring; his last match was the Greatest Royal Rumble on April 27, 2018.
The "now" fields describe what he said on August 28, 2026: he does not work for
WWE, he has a nostalgia (likeness) deal, and he is heard on WWE Radio on SiriusXM.

Slot 5 is "before" rather than "factions": his Olympic and powerlifting career
is the story that sets him apart, and the Nation of Domination, Sexual Chocolate
and Hall of Pain eras are covered in Personas.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any Mark Henry match was verified.
  * No social links. No official account was opened and verified.
  * No contract dollar figure for the 1996 deal. No source gives one.
  * NBC Sports' unlabeled lift list (squat 985 and so on) is not printed; it
    does not match Wikipedia's dated raw figures.
"""

ROWS = [
    # ---- WWF, 1996-2002
    dict(result="W", date="1996-09-21", promo="WWF", landmark=True,
         event="House show, Baltimore Arena", opponent="Jerry Lawler",
         stip="Pro debut, per Wikipedia", title=""),
    dict(result="W", date="1996-09-22", promo="WWF", landmark=True,
         event="In Your House 10: Mind Games", opponent="Jerry Lawler",
         stip="First pay-per-view match; WWE.com calls it his debut", title=""),
    dict(result="W", date="1997-12-15", promo="WWF",
         event="Raw", opponent="Brooklyn Brawler",
         stip="Return after injury", title=""),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV", opponent="Tag team battle royal field",
         stip="Battle royal, teamed with D'Lo Brown for the Nation", title=""),
    dict(result="W", date="1998-10-18", promo="WWF",
         event="Judgment Day", opponent="The Rock",
         stip="Won with D'Lo Brown's help", title=""),
    dict(result="W", date="1999-08-23", promo="WWF", landmark=True,
         event="Raw", opponent="Jeff Jarrett",
         stip="Awarded the title by Jarrett, the night after turning on D'Lo Brown at SummerSlam",
         title="WWF European Championship"),
    dict(result="L", date="1999-09-26", promo="WWF",
         event="Unforgiven", opponent="D'Lo Brown",
         stip="Loses the title to his former Nation partner", title="WWF European Championship"),
    # ---- WWE, 2002-2018
    dict(result="L", date="2003-12-14", promo="WWE",
         event="Armageddon", opponent="Booker T",
         stip="Singles", title=""),
    dict(result="L", date="2006-01-29", promo="WWE",
         event="Royal Rumble", opponent="Kurt Angle",
         stip="Title match", title="World Heavyweight\u00a0Championship"),
    dict(result="L", date="2006-04-02", promo="WWE", landmark=True,
         event="WrestleMania 22", opponent="The Undertaker",
         stip="Casket match", title=""),
    dict(result="L", date="2007-09-16", promo="WWE",
         event="Unforgiven", opponent="The Undertaker",
         stip="Singles, Last Ride", title=""),
    dict(result="W", date="2007-12-16", promo="WWE", type="tag",
         event="Armageddon", opponent="Kane & CM Punk",
         stip="Tag, with Big Daddy V", title=""),
    dict(result="W", date="2008-06-29", promo="WWE", type="tag", landmark=True,
         event="Night of Champions", opponent="Kane & Big Show",
         stip="Triple threat, his first match on the ECW brand", title="ECW Championship"),
    dict(result="L", date="2008-08-17", promo="WWE",
         event="SummerSlam", opponent="Matt Hardy",
         stip="Disqualification; Henry keeps the title", title="ECW Championship"),
    dict(result="L", date="2008-09-07", promo="WWE", type="tag", landmark=True,
         event="Unforgiven", opponent="Championship Scramble field",
         stip="Championship Scramble, won by Matt Hardy", title="ECW Championship"),
    dict(result="L", date="2008-10-05", promo="WWE",
         event="No Mercy", opponent="Matt Hardy",
         stip="Rematch", title="ECW Championship"),
    dict(result="L", date="2008-12-14", promo="WWE",
         event="Armageddon", opponent="Finlay",
         stip="Belfast Brawl", title=""),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="Money in the Bank field",
         stip="Ladder match, won by CM Punk", title=""),
    dict(result="L", date="2009-09-13", promo="WWE", type="tag",
         event="Breaking Point", opponent="Chris Jericho & Big Show",
         stip="Tag, with MVP", title="Unified Tag Team Championship"),
    dict(result="W", date="2011-07-17", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Big Show",
         stip="Chair to the leg after the bell; the Hall of Pain begins", title=""),
    dict(result="W", date="2011-08-14", promo="WWE",
         event="SummerSlam", opponent="Sheamus",
         stip="Countout", title=""),
    dict(result="W", date="2011-09-18", promo="WWE", landmark=True,
         event="Night of Champions", opponent="Randy Orton",
         stip="Wins his first world title, 15 years after his debut",
         title="World Heavyweight\u00a0Championship"),
    dict(result="W", date="2011-10-02", promo="WWE",
         event="Hell in a Cell", opponent="Randy Orton",
         stip="Hell in a Cell match, retains", title="World Heavyweight\u00a0Championship"),
    dict(result="NC", date="2011-10-23", promo="WWE", landmark=True,
         event="Vengeance", opponent="Big Show",
         stip="Top-rope superplex collapses the ring; no contest",
         title="World Heavyweight\u00a0Championship"),
    dict(result="L", date="2011-11-20", promo="WWE",
         event="Survivor Series", opponent="Big Show",
         stip="Disqualification for a low blow; Henry retains", title="World Heavyweight\u00a0Championship"),
    dict(result="W", date="2011-11-29", promo="WWE",
         event="SmackDown", opponent="Daniel Bryan",
         stip="Steel cage, retains", title="World Heavyweight\u00a0Championship"),
    dict(result="L", date="2011-12-18", promo="WWE", landmark=True,
         event="TLC", opponent="Big Show",
         stip="Chairs match; Daniel Bryan cashes in on Big Show minutes later",
         title="World Heavyweight\u00a0Championship"),
    dict(result="L", date="2012-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Daniel Bryan & Big Show",
         stip="Triple threat steel cage; Bryan escapes to retain", title="World Heavyweight\u00a0Championship"),
    dict(result="L", date="2012-04-16", promo="WWE",
         event="Raw", opponent="CM Punk",
         stip="No disqualification, no countout", title="WWE Championship"),
    dict(result="L", date="2013-02-17", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Elimination Chamber field",
         stip="Eliminated Daniel Bryan and Kane, then eliminated by Randy Orton", title=""),
    dict(result="W", date="2013-04-07", promo="WWE", landmark=True,
         event="WrestleMania 29", opponent="Ryback",
         stip="Singles", title=""),
    dict(result="L", date="2013-05-19", promo="WWE",
         event="Extreme Rules", opponent="Sheamus",
         stip="Strap match", title=""),
    dict(result="L", date="2013-07-14", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="John Cena",
         stip="Submits to the STF, four weeks after the fake retirement", title="WWE Championship"),
    dict(result="W", date="2013-08-16", promo="WWE", type="tag",
         event="SmackDown", opponent="The Shield",
         stip="Six-man, with Big Show and Rob Van Dam", title=""),
    dict(result="W", date="2013-11-24", promo="WWE",
         event="Survivor Series", opponent="Ryback",
         stip="Singles", title=""),
    dict(result="L", date="2014-09-21", promo="WWE",
         event="Night of Champions", opponent="Rusev",
         stip="Submission", title=""),
    dict(result="L", date="2014-11-23", promo="WWE", type="tag",
         event="Survivor Series", opponent="Team Cena",
         stip="Team Authority; eliminated first, after about 50 seconds", title=""),
    dict(result="W", date="2016-01-24", promo="WWE", type="tag",
         event="Royal Rumble kickoff", opponent="Fatal four-way field",
         stip="Fatal four-way tag, with Jack Swagger", title=""),
    dict(result="L", date="2016-01-24", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2016 Rumble field",
         stip="Entered No. 22, out in 47 seconds to The Wyatt Family", title=""),
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32", opponent="Andre the Giant Memorial Battle Royal field",
         stip="Final six; eliminated by Kane and Darren Young", title=""),
    dict(result="L", date="2016-08-01", promo="WWE",
         event="Raw", opponent="Rusev",
         stip="Submission", title="United States Championship"),
    dict(result="L", date="2017-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2017 Rumble field",
         stip="Entered No. 6; eliminated by Braun Strowman", title=""),
    dict(result="L", date="2017-04-02", promo="WWE", type="tag",
         event="WrestleMania 33", opponent="Andre the Giant Memorial Battle Royal field",
         stip="Battle royal", title=""),
    dict(result="L", date="2018-04-27", promo="WWE", type="tag", landmark=True,
         event="Greatest Royal Rumble", opponent="The 50-man Rumble field",
         stip="Three eliminations; out to Daniel Bryan and Dolph Ziggler; his last match", title=""),
]

DATA = dict(
    slug="mark-henry",
    name="Mark Henry",
    realname="Mark Jerrold Henry",
    epithet="The World's Strongest Man",
    hook="Record, Titles & the Hall of Pain",
    art="mark-henry",

    meta_desc=("Mark Henry, the World's Strongest Man: two-time Olympian, 1995 Pan Am medalist, "
               "WDFPF world powerlifting champion, the 10-year WWF contract, Sexual Chocolate, "
               "ECW and World Heavyweight champion, the 2013 fake retirement, Hall of Fame 2018. "
               "Full sourced record and career."),
    og_desc=("Olympian, powerlifter, strongman, then 22 years with WWE: the Nation, Sexual "
             "Chocolate, the ECW title, the Hall of Pain, Night of Champions 2011 and the fake "
             "retirement that fooled John Cena, all sourced."),
    tw_desc="Mark Henry: two Olympics, a 10-year WWF deal, and a world title 15 years after his debut.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1996",
    height_imp="6&#8242;4&#8243;",
    weight_lb="360",
    world_titles="1",
    vitals_tagline="Hall of Pain",
    support_note="Merch &middot; Radio &middot; Watch",
    sp_items=[
        dict(ic="MH", title="Mark Henry Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="OLY", title="Olympedia", sub="His Olympic record",
             tag="Visit", href="https://www.olympedia.org/athletes/56984"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/mark-henry"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time Olympian &middot; World Heavyweight Champion 2011 &middot; Hall of Fame 2018",
    hero_tag="Silsbee, Texas &middot; <em>Barcelona 1992 &middot; Atlanta 1996 &middot; WWF &middot; "
             "WWE &middot; 1996&ndash;2018 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; out of the ring since April 27, 2018; said on August 28, 2026 that he does "
              "not work for WWE, holds a nostalgia deal for figures and games, hosts on WWE Radio "
              "through SiriusXM, and mentors 25 wrestlers for free"),
    hstats=[
        dict(value="1",    x=True,  label="World Heavyweight Title"),
        dict(value="2",    x=False, label="Olympic Games"),
        dict(value="3",    x=False, label="Pan Am Medals, 1995"),
        dict(value="2018", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Silsbee's strongest teenager to the Hall of Pain",
    vlabel="Est. 1996 &middot; Silsbee, Texas",
    mono="MH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Mark Henry</b> was the strongest man in American lifting before he was a wrestler. "
        "At 19 he set world teen powerlifting records in the squat and total, and the Los "
        "Angeles Times called him the world&rsquo;s strongest teenager. He lifted for the "
        "United States at two Olympics, finishing 10th in Barcelona in 1992 and 14th in "
        "Atlanta in 1996. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">medals at the 1995 Pan American Games: snatch gold, total silver, clean and jerk bronze</span></span>'
        "In between he won three medals at the 1995 Pan American Games in Mar del Plata, "
        "Argentina, and the 1995 WDFPF world powerlifting title with a 2,336.9 lb raw total. "
        "In Atlanta he was team captain, and a back injury ended his day after his first clean "
        "and jerk.",

        "The WWF signed him to a 10-year contract in 1996, around the Atlanta Games. WWE.com "
        "calls him the company&rsquo;s first developmental talent. He beat Jerry Lawler in his "
        "first match in September 1996, then spent years as a project: the Nation of "
        "Domination in 1998, a European title handed to him by Jeff Jarrett in August 1999, "
        "and the ladies&rsquo; man act Sexual Chocolate, with Mae Young as his storyline "
        "partner. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2002</span>'
        '<span class="pull-cap">won the first Arnold Strongman Classic, February 22, in Columbus, Ohio</span></span>'
        "While he was in Ohio Valley Wrestling he won the first Arnold Strongman Classic on "
        "February 22, 2002.",

        "The payoff came late. He won the ECW Championship in his first match on that brand, "
        "a triple threat over Kane and Big Show at Night of Champions on June 29, 2008. In 2011 "
        "he became the Hall of Pain, crushing opponents&rsquo; legs with steel chairs, starting "
        "with Big Show at Money in the Bank. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15</span>'
        '<span class="pull-cap">years from his September 1996 debut to his first world title, September 18, 2011</span></span>'
        "On September 18, 2011 he beat Randy Orton for the World Heavyweight\u00a0Championship. He "
        "held it until a chairs match with Big Show at TLC on December 18, after a reign that "
        "included a superplex at Vengeance that collapsed the ring. PWI named him its Most "
        "Improved Wrestler of 2011, his 16th year in the company.",

        "His most famous segment was not a retirement. On Raw on June 17, 2013 he gave a "
        "tearful farewell speech in the ring, John Cena came out to thank him, and Henry "
        "dropped him with the World&rsquo;s Strongest Slam. Cena beat him for the WWE "
        "Championship at Money in the Bank on July 14. His real last match came almost five "
        "years later, at the Greatest Royal Rumble on April 27, 2018, three weeks after Big "
        "Show inducted him into the WWE Hall of Fame.",

        "After WWE he spent three years in AEW, from Double or Nothing on May 30, 2021 until his "
        "contract ended on May 28, 2024, as a Rampage commentator and coach. In March 2025 he "
        "signed what he insists is a nostalgia deal with WWE, not a Legends contract, covering "
        "his likeness on Mattel figures and in video games. On August 28, 2026 he said his only "
        "WWE work is WWE Radio on SiriusXM, and that he mentors 25 wrestlers at no charge.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WWE"],
        promo_labels={"WWF": "WWF 1996&ndash;2002", "WWE": "WWE 2002&ndash;2018"},
        stats=[
            ("1&times;", "World Heavyweight"),
            ("1&times;", "ECW Championship"),
            ("1&times;", "European title"),
            ("91",       "Day world title reign"),
            ("1996",     "Debut"),
            ("2018",     "Last match"),
        ],
        lead=("Forty-four documented bouts and title changes from 1996 to 2018, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. The June 17, 2013 retirement speech is in the career timeline, not "
              "this table, because no match took place. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "World Heavyweight"),
            ("1&times;", "ECW"),
            ("1&times;", "European"),
            ("2018",     "Hall of Fame"),
        ],
        lead=("Three WWE championships in 22 years, and a shelf of medals from the sports before "
              "it. WWE presented the ECW Championship as a world title in its era; this page "
              "counts one world title and lists ECW on its own line."),
        rows=[
            dict(ic="W", name="World Heavyweight\u00a0Championship", count="1",
                 sub="Won September 18, 2011, Night of Champions, from Randy Orton &middot; "
                     "retained at Hell in a Cell, Survivor Series and in a SmackDown cage match "
                     "&middot; lost December 18, 2011 to Big Show in a chairs match at TLC &middot; "
                     "91 days"),
            dict(ic="E", name="ECW Championship", count="1",
                 sub="WWE&rsquo;s 2006&ndash;2010 brand title &middot; won June 29, 2008 at Night of "
                     "Champions in a triple threat over Kane and Big Show &middot; lost September 7, "
                     "2008 in the Unforgiven Championship Scramble, won by Matt Hardy &middot; 70 days"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="Awarded by Jeff Jarrett on Raw, August 23, 1999 &middot; lost to D&rsquo;Lo "
                     "Brown at Unforgiven, September 26, 1999"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2018 &middot; April 6, 2018, Smoothie King Center, New Orleans "
                     "&middot; inducted by Big Show"),
            dict(ic="S", name="Slammy Awards", count="3",
                 sub="2011 Holy Move of the Year (the Vengeance ring collapse) &middot; 2013 Feat of "
                     "Strength (pulling two trucks) &middot; 2014 Match of the Year (Team Cena vs. "
                     "Team Authority)"),
            dict(ic="PA", name="Pan American Games medals (weightlifting)", count="3",
                 sub="1995, Mar del Plata, Argentina &middot; gold in the snatch, silver in the "
                     "total, bronze in the clean and jerk"),
            dict(ic="US", name="U.S. National Weightlifting Championship", count="3",
                 sub="1993, 1994, 1996 &middot; plus the 1991 junior title and the 1996 NACAC title"),
            dict(ic="PL", name="WDFPF World Powerlifting Championship", count="1",
                 sub="1995 &middot; 2,336.9 lb raw total"),
            dict(ic="PL", name="U.S. National Powerlifting Championship", count="2",
                 sub="1995 ADFPA/USAPL, 2,314.8 lb raw total &middot; 1997 USAPL super heavyweight"),
            dict(ic="AS", name="Arnold Strongman Classic", count="1",
                 sub="The first edition, February 22, 2002, Columbus, Ohio &middot; won a Hummer, "
                     "a cruise and $10,000"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Two Olympics, a world powerlifting title and a strongman crown. Wrestling was the fourth sport.",
        cards=[
            dict(era="1990",
                 name="The world's strongest teenager",
                 members="National High School Powerlifting Championships",
                 desc="World teen records in the squat, 832 lb, and the total, 2,033 lb. He was "
                      "second at the 1990 USPF Senior Nationals behind Kirk Karwoski."),
            dict(era="1992",
                 name="Barcelona Olympics",
                 members="Weightlifting, super heavyweight",
                 desc="Tenth place at age 21, a year after winning the U.S. junior title and the "
                      "International Junior powerlifting championship."),
            dict(era="1995",
                 name="Pan American Games",
                 members="Mar del Plata, Argentina",
                 desc="Gold in the snatch, silver in the total and bronze in the clean and jerk. "
                      "Some WWE material dates these medals to 1993; the 1995 Games are the ones "
                      "in Mar del Plata."),
            dict(era="1995",
                 name="World powerlifting champion",
                 members="WDFPF Worlds and USAPL Nationals",
                 desc="A 2,336.9 lb raw total at the WDFPF Worlds and 2,314.8 lb at Nationals. "
                      "Wikipedia dates a 903.9 lb raw deadlift to July 16 and a 953.5 lb raw "
                      "squat to October 29 that year."),
            dict(era="1996",
                 name="Atlanta Olympics",
                 members="U.S. team captain",
                 desc="A back injury forced him out after his first clean and jerk attempt, and "
                      "he finished 14th. He weighed 411 lb and retired from weightlifting after "
                      "the Games."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for 22 years. The act around it kept changing.",
        cards=[
            dict(mono="OL", era="WWF &middot; 1996&ndash;1997", name="The Olympian",
                 desc="Introduced with a press slam on Jerry Lawler on Raw in March 1996, then "
                      "beat Lawler at In Your House in September. An injury pulled him from "
                      "Survivor Series that November."),
            dict(mono="ND", era="WWF &middot; 1998", name="Nation of Domination",
                 desc="Joined January 12, 1998, beside The Rock, Faarooq, D'Lo Brown and Owen "
                      "Hart. Beat The Rock at Judgment Day with Brown's help."),
            dict(mono="SC", era="WWF &middot; 1999&ndash;2000", name="Sexual Chocolate",
                 desc="The ladies' man, with Ivory, then Mae Young, as his storyline partners. The "
                      "Mae Young angle ran as far as a storyline pregnancy."),
            dict(mono="TB", era="WWE &middot; 2003", name="Thuggin' and Buggin'",
                 desc="Muscle for Theodore Long's Raw group. A torn quadriceps in February 2004 "
                      "kept him out for more than a year."),
            dict(mono="HP", era="WWE &middot; 2011", name="The Hall of Pain",
                 desc="Steel chairs to the legs of Big Show and Kane, then the World Heavyweight\u00a0"
                      "Championship. PWI's Most Improved Wrestler of 2011."),
            dict(mono="WS", era="WWE &middot; 2013&ndash;2018", name="The World's Strongest Man",
                 desc="The fake retirement, a face turn after The Shield attacked him, and the "
                      "veteran's last runs through Royal Rumbles and battle royals."),
            dict(mono="MT", era="2017&ndash;present", name="The mentor",
                 desc="WWE talent scout and coach, then AEW from 2021 to 2024. He says he mentors "
                      "25 wrestlers for free."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Silsbee to Barcelona to a world title, with a long detour in the middle.",
        rows=[
            dict(year="1990", title="World teen records",
                 desc="Squat 832 lb, total 2,033 lb at the National High School Powerlifting "
                      "Championships."),
            dict(year="1992", title="Barcelona Olympics",
                 desc="Tenth in super heavyweight weightlifting, at 21."),
            dict(year="1995", title="Pan Am medals, world powerlifting title",
                 desc="Three medals in Mar del Plata, and the WDFPF world title with a 2,336.9 lb "
                      "raw total."),
            dict(year="1996", title="Atlanta, then the WWF",
                 desc="Team captain in Atlanta, 14th after a back injury. Signs a 10-year WWF "
                      "contract and beats Jerry Lawler at In Your House on September 22."),
            dict(year="1998", title="The Nation",
                 desc="Joins the Nation of Domination on January 12 and beats The Rock at "
                      "Judgment Day on October 18."),
            dict(year="1999", title="European champion, Sexual Chocolate",
                 desc="Turns on D'Lo Brown at SummerSlam, is handed the European title the next "
                      "night and loses it to Brown at Unforgiven on September 26."),
            dict(year="2000", title="Ohio Valley Wrestling",
                 desc="Sent to developmental. His mother died later that year."),
            dict(year="2002", title="Arnold Strongman Classic",
                 desc="Wins the first edition on February 22 and returns to SmackDown in April."),
            dict(year="2006", title="Kurt Angle and The Undertaker",
                 desc="Loses a World Heavyweight title match to Kurt Angle at the Royal Rumble and "
                      "a casket match to The Undertaker at WrestleMania 22."),
            dict(year="2008", title="ECW champion",
                 desc="Drafted to ECW on June 25; wins the title on June 29; loses it to Matt Hardy "
                      "in the Unforgiven scramble on September 7."),
            dict(year="2011", title="The Hall of Pain, World Heavyweight Champion",
                 desc="Beats Big Show at Money in the Bank, beats Randy Orton for the title on "
                      "September 18, collapses the ring at Vengeance and loses the belt to Big Show "
                      "at TLC on December 18."),
            dict(year="2013", title="The retirement that wasn't",
                 desc="Beats Ryback at WrestleMania 29, fakes his retirement on Raw on June 17 and "
                      "loses to John Cena for the WWE Championship on July 14."),
            dict(year="2014", title="Rusev and Team Authority",
                 desc="Loses to Rusev at Night of Champions and is the first man out at Survivor "
                      "Series."),
            dict(year="2017", title="Last WrestleMania",
                 desc="The Andre the Giant battle royal at WrestleMania 33 on April 2."),
            dict(year="2018", title="Hall of Fame, last match",
                 desc="Inducted by Big Show on April 6 in New Orleans; wrestles the Greatest Royal "
                      "Rumble on April 27."),
            dict(year="2021", title="AEW",
                 desc="Last WWE appearance on Raw Legends Night, January 4. Debuts at AEW Double or "
                      "Nothing on May 30 as a commentator and coach."),
            dict(year="2024", title="Leaves AEW",
                 desc="Announces on May 27 that he will leave when his deal expires the next day."),
            dict(year="2025", title="Nostalgia deal",
                 desc="Signs a likeness deal with WWE in March, with a new Mattel figure line."),
            dict(year="2026", title="WWE Radio and mentoring",
                 desc="Says on August 28 that he does not work for WWE, hosts on WWE Radio through "
                      "SiriusXM, and mentors 25 wrestlers."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The big men he fought, and the champions he chased.",
        cards=[
            dict(name="Big Show", slug="big-show",
                 desc="The first Hall of Pain victim at Money in the Bank 2011, the Vengeance ring "
                      "collapse, and the chairs match at TLC that cost Henry the world title. Big "
                      "Show also inducted him into the Hall of Fame in 2018."),
            dict(name="Randy Orton", slug="randy-orton",
                 desc="Henry took the World Heavyweight\u00a0Championship from him at Night of "
                      "Champions 2011 and kept it inside the cell at Hell in a Cell. Orton "
                      "confronted him again on Raw Legends Night in 2021."),
            dict(name="Daniel Bryan", slug="daniel-bryan",
                 desc="Bryan's first cash-in on Henry was voided in November 2011. Henry beat him in "
                      "a cage, and Bryan escaped the Royal Rumble 2012 cage match as champion."),
            dict(name="John Cena", slug="john-cena",
                 desc="The man who came out to thank him for his career on June 17, 2013 and ate a "
                      "World's Strongest Slam for it. Cena kept the WWE Championship at Money in "
                      "the Bank."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="A casket match at WrestleMania 22, then two more losses in the fall of "
                      "2007."),
            dict(name="Matt Hardy", slug="matt-hardy",
                 desc="Chased Henry's ECW title through SummerSlam 2008 and took it in the "
                      "Unforgiven Championship Scramble."),
            dict(name="D'Lo Brown",
                 desc="His Nation partner. Henry turned on him at SummerSlam 1999, and Brown took "
                      "the European title from him at Unforgiven."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Talk shows before Atlanta, movies and video games after.",
        rows=[
            dict(when="1996", title="Leno, Conan, Oprah, Life", kind="TV",
                 desc="Guest spots on The Tonight Show, Late Night and The Oprah Winfrey Show, "
                      "and a Life magazine feature, before the Atlanta Games."),
            dict(when="2006", title="Some Bodies Gonna Get It", kind="Music",
                 desc="His Three 6 Mafia entrance theme, on the album WWE Wreckless Intent."),
            dict(when="2010", title="MacGruber", kind="Film",
                 desc="As Tut Beemer."),
            dict(when="2014&ndash;16", title="Films", kind="Film",
                 desc="A Haunted House 2 (2014), The Flintstones &amp; WWE: Stone Age SmackDown! "
                      "(2015) and Incarnate (2016)."),
            dict(when="2021&ndash;24", title="AEW Rampage", kind="TV",
                 desc="Commentator and coach, from Double or Nothing 2021 to May 2024."),
            dict(when="1999&ndash;2026", title="WWE video games", kind="Game",
                 desc="From WWF Attitude (1999) to WWE 2K Battlegrounds (2020), then WWE 2K25 and "
                      "WWE 2K26 under his nostalgia deal."),
            dict(when="2026", title="WWE Radio", kind="Radio",
                 desc="On SiriusXM. He calls it his only working connection to WWE."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="WWE Wreckless Intent &middot; 2006",
        track="Some Bodies Gonna Get It",
        artist="Three 6 Mafia",
        meta="WWE Wreckless Intent &middot; Columbia &middot; May 23, 2006 &middot; track 11 &middot; 3:35",
        note=("<b>The album debuted at No. 8 on the Billboard 200.</b> Three 6 Mafia recorded his "
              "theme for it, and WWE.com still sells the song from his profile."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Wikipedia", sub="The album and track list",
                 href="https://en.wikipedia.org/wiki/WWE_Wreckless_Intent"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Some%20Bodies%20Gonna%20Get%20It%20Three%206%20Mafia"),
            dict(svc="YouTube", sub="Search the entrance",
                 href="https://www.youtube.com/results?search_query=Mark+Henry+entrance+Some+Bodies+Gonna+Get+It"),
        ],
        lineage=[
            dict(date="2006", title="Some Bodies Gonna Get It",
                 who="Three 6 Mafia &middot; WWE Wreckless Intent", now=True),
        ],
        foot=('Sources: <a href="https://en.wikipedia.org/wiki/WWE_Wreckless_Intent" target="_blank" '
              'rel="noopener">Wikipedia, WWE Wreckless Intent</a>, '
              '<a href="https://www.wwe.com/superstars/mark-henry" target="_blank" '
              'rel="noopener">WWE.com profile</a>.'),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Champion in four sports, by the record.",
        stats=[
            ("2",   "Olympics"),
            ("3",   "Pan Am medals"),
            ("15",  "Years to a world title"),
        ],
        rows=[
            dict(name="World teen powerlifting records, 1990",
                 sub="Squat 832 lb and total 2,033 lb at the National High School Powerlifting "
                     "Championships."),
            dict(name="Two-time Olympian",
                 sub="Tenth at Barcelona 1992 and 14th at Atlanta 1996, in super heavyweight "
                     "weightlifting. U.S. team captain in Atlanta."),
            dict(name="Three Pan American Games medals",
                 sub="1995, Mar del Plata: snatch gold, total silver, clean and jerk bronze."),
            dict(name="WDFPF world powerlifting champion",
                 sub="1995, with a 2,336.9 lb raw total."),
            dict(name="First Arnold Strongman Classic winner",
                 sub="February 22, 2002, Columbus. First man to clean and push press the 172 lb "
                     "Thomas Inch dumbbell."),
            dict(name="A 10-year WWF contract in 1996",
                 sub="WWE.com calls him its first developmental talent, under contract for more "
                     "than two decades."),
            dict(name="ECW champion in his first brand match",
                 sub="Night of Champions, June 29, 2008, over Kane and Big Show."),
            dict(name="World champion 15 years after his debut",
                 sub="Night of Champions, September 18, 2011, over Randy Orton."),
            dict(name="The ring that broke",
                 sub="His superplex on Big Show collapsed the ring at Vengeance 2011, the 2011 "
                     "Slammy for Holy Move of the Year."),
            dict(name="PWI 500 No. 9",
                 sub="2012, after PWI named him 2011's Most Improved Wrestler."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Powerlifting "
                  "figures are Wikipedia's dated raw lifts; the page does not claim any is a "
                  "standing record."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/mark-henry"),
        dict(k="WWE.com", v="Hall of Fame Class of 2018",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2018/article/mark-henry-wwe-hall-of-fame-2018-inductee"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Mark_Henry"),
        dict(k="Olympedia", v="Olympic results", href="https://www.olympedia.org/athletes/56984"),
        dict(k="NBC Sports", v="Catching up with Mark Henry, 2014",
             href="https://www.nbcsports.com/olympics/news/catching-up-with-mark-henry-wwe-wrestling-weightlifting-olympics"),
        dict(k="WWE.com", v="Night of Champions 2011 recap",
             href="https://www.wwe.com/shows/nightofchampions/2011/randy-orton-mark-henry"),
        dict(k="WrestleTalk", v="Contract status, August 28, 2026",
             href="https://wrestletalk.com/news/wwe-contract-status-mark-henry/"),
        dict(k="Slam Wrestling", v="Leaving AEW, 2024", href="https://slamwrestling.net/news/mark-henry-leaves-aew/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/mark-henry.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Mark Henry compete in the Olympics?",
            a="Twice, in super heavyweight weightlifting. He finished 10th at Barcelona in 1992 "
              "at age 21 and 14th at Atlanta in 1996, where he was U.S. team captain and a back "
              "injury forced him out after his first clean and jerk attempt.",
            q_ld="Did Mark Henry compete in the Olympics?",
            a_ld="Yes. Mark Henry competed in super heavyweight weightlifting for the United States "
                 "at the 1992 Barcelona Olympics, finishing 10th, and the 1996 Atlanta Olympics, "
                 "finishing 14th after a back injury."),
        dict(
            q="What medals did Mark Henry win at the Pan American Games?",
            a="Three, at the 1995 Games in Mar del Plata, Argentina: gold in the snatch, silver in "
              "the total and bronze in the clean and jerk. One WWE.com article dates them to "
              "1993, but his WWE.com profile, Wikipedia and Olympedia all say 1995.",
            q_ld="What medals did Mark Henry win at the Pan American Games?",
            a_ld="Mark Henry won three weightlifting medals at the 1995 Pan American Games in Mar "
                 "del Plata, Argentina: gold in the snatch, silver in the total and bronze in the "
                 "clean and jerk."),
        dict(
            q="Did Mark Henry really sign a 10-year contract?",
            a="Yes. The WWF signed him to a 10-year deal in 1996. NBC Sports says he signed before "
              "his final Olympic lift in Atlanta; Wikipedia places it after the Games. No source "
              "gives the money. WWE.com calls him its first developmental talent.",
            q_ld="Did Mark Henry sign a 10-year contract with the WWF?",
            a_ld="Yes. Mark Henry signed a 10-year contract with the WWF in 1996, around the time "
                 "of the Atlanta Olympics. WWE describes him as its first developmental talent."),
        dict(
            q="When did Mark Henry win the World Heavyweight\u00a0Championship?",
            a="At Night of Champions on September 18, 2011, beating Randy Orton. He "
              "lost it to Big Show in a chairs match at TLC on December 18, 2011, and Daniel "
              "Bryan cashed in Money in the Bank on Big Show minutes later.",
            q_ld="When did Mark Henry win the World Heavyweight\u00a0Championship?",
            a_ld="Mark Henry won the World Heavyweight\u00a0Championship by beating Randy Orton at Night "
                 "of Champions on September 18, 2011. He lost it to Big Show in a chairs match at "
                 "TLC on December 18, 2011."),
        dict(
            q="What was the Hall of Pain?",
            a="His 2011 heel run. After beating Big Show at Money in the Bank he crushed Big "
              "Show's leg with a steel chair, then did the same to Kane on SmackDown. The run "
              "ended with him as World Heavyweight Champion.",
            q_ld="What was Mark Henry's Hall of Pain?",
            a_ld="The Hall of Pain was Mark Henry's 2011 WWE character, built on steel-chair "
                 "attacks to opponents' legs, starting with Big Show at Money in the Bank 2011 and "
                 "then Kane. It led to his World Heavyweight\u00a0Championship win that September."),
        dict(
            q="Was Mark Henry's 2013 retirement real?",
            a="No. On Raw on June 17, 2013 he gave a farewell speech, John Cena came out to thank "
              "him, and Henry hit him with the World's Strongest Slam. Henry later said Cena did "
              "not know it was coming. Cena beat him for the WWE Championship at Money in the Bank "
              "on July 14.",
            q_ld="Was Mark Henry's 2013 retirement speech real?",
            a_ld="No. Mark Henry's retirement speech on Raw on June 17, 2013 was a ruse that ended "
                 "with him attacking John Cena with the World's Strongest Slam. Cena beat him for "
                 "the WWE Championship at Money in the Bank on July 14, 2013."),
        dict(
            q="When did Mark Henry win the ECW Championship?",
            a="At Night of Champions on June 29, 2008, in a triple threat with Kane and Big Show, "
              "his first match after being drafted to ECW on June 25. He lost it in the "
              "Championship Scramble at Unforgiven on September 7, 2008, won by Matt Hardy.",
            q_ld="When did Mark Henry win the ECW Championship?",
            a_ld="Mark Henry won WWE's ECW Championship at Night of Champions on June 29, 2008, "
                 "beating Kane and Big Show. He lost it at Unforgiven on September 7, 2008 in a "
                 "Championship Scramble won by Matt Hardy."),
        dict(
            q="Who was Sexual Chocolate?",
            a="Mark Henry's ladies' man character from 1999. It included a storyline with Mae "
              "Young that ran as far as a storyline pregnancy. Before it he was part of the "
              "Nation of Domination with The Rock.",
            q_ld="Who was Sexual Chocolate in WWE?",
            a_ld="Sexual Chocolate was Mark Henry's ladies' man character in the WWF from 1999, "
                 "known for a storyline relationship with Mae Young."),
        dict(
            q="When was Mark Henry inducted into the WWE Hall of Fame?",
            a="Class of 2018. Big Show inducted him on April 6, 2018 at the Smoothie King Center in "
              "New Orleans, in a class with Goldberg, The Dudley Boyz, Ivory, Jeff Jarrett, "
              "Hillbilly Jim and Kid Rock.",
            q_ld="When was Mark Henry inducted into the WWE Hall of Fame?",
            a_ld="Mark Henry was inducted into the WWE Hall of Fame on April 6, 2018 in New "
                 "Orleans as part of the Class of 2018. Big Show inducted him."),
        dict(
            q="Did Mark Henry work for AEW?",
            a="Yes, from his debut at Double or Nothing on May 30, 2021 until his contract expired "
              "on May 28, 2024. He was a commentator on Rampage and a coach.",
            q_ld="Did Mark Henry work for AEW?",
            a_ld="Yes. Mark Henry joined AEW at Double or Nothing on May 30, 2021 as a commentator "
                 "for AEW Rampage and a coach, and left when his contract expired on May 28, "
                 "2024."),
        dict(
            q="What is Mark Henry doing in 2026?",
            a="He is retired from the ring. On August 28, 2026 he said he does not work for WWE "
              "and is not on a Legends deal; he has a nostalgia deal that lets WWE use his name "
              "for figures and games, hosts on WWE Radio through SiriusXM, and mentors 25 "
              "wrestlers for free.",
            q_ld="What is Mark Henry doing in 2026?",
            a_ld="As of November 2026, Mark Henry is retired from wrestling. In August 2026 he said "
                 "he does not work for WWE, holds a nostalgia deal covering action figures and "
                 "video games, appears on WWE Radio through SiriusXM, and mentors 25 wrestlers."),
        dict(
            q="What was Mark Henry's last match?",
            a="The Greatest Royal Rumble on April 27, 2018. He eliminated three men "
              "before Daniel Bryan and Dolph Ziggler put him out. His last WrestleMania was the "
              "Andre the Giant battle royal at WrestleMania 33.",
            q_ld="What was Mark Henry's last match?",
            a_ld="Mark Henry's last match was the Greatest Royal Rumble on April 27, 2018, where he "
                 "was eliminated by Daniel Bryan and Dolph Ziggler after three eliminations."),
        dict(
            q="What was Mark Henry's finishing move?",
            a="The World's Strongest Slam.",
            q_ld="What was Mark Henry's finishing move?",
            a_ld="Mark Henry's finishing move was the World's Strongest Slam."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Mark Jerrold Henry",
             sub="Olympedia lists Marcus Jerrold Henry"),
        dict(label="Born", value="June 12, 1971", sub="Silsbee, Texas &middot; age 55"),
        dict(label="Billed from", value="Silsbee, Texas", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;4&#8243;",
             sub="193 cm as billed; Olympedia lists 190 cm"),
        dict(label="Weight", value="360 lb", sub="163 kg as billed &middot; 411 lb at Atlanta 1996"),
        dict(label="Trained by", value="Leo Burke &middot; Tom Prichard"),
        dict(label="Debut", value="September 21, 1996", sub="house show, Baltimore, vs. Jerry Lawler"),
        dict(label="Last match", value="April 27, 2018", sub="Greatest Royal Rumble"),
        dict(label="Finisher", value="World's Strongest Slam"),
        dict(label="Olympics", value="1992 &middot; 1996", sub="10th and 14th, super heavyweight"),
        dict(label="Hall of Fame", value="Class of 2018", sub="inducted by Big Show"),
        dict(label="Also known as", value="Sexual Chocolate &middot; the Hall of Pain"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1971-06-12",
    bornplace="Silsbee, Texas, United States",
    nationality="United States",
    height_cm=193,
    weight_kg=163,
    ld=dict(
        alternateName=["The World's Strongest Man", "Mark Jerrold Henry", "Sexual Chocolate"],
        award=["World Heavyweight\u00a0Championship (1 reign, 2011)",
               "ECW Championship (1 reign, 2008)",
               "WWF European Championship (1 reign, 1999)",
               "WWE Hall of Fame (Class of 2018)",
               "Pan American Games weightlifting: gold, silver and bronze (1995)",
               "WDFPF World Powerlifting Champion (1995)",
               "Arnold Strongman Classic (2002)",
               "PWI Most Improved Wrestler of the Year (2011)",
               "Slammy Awards (3)"],
        knowsAbout=["Professional wrestling", "WWE", "Olympic weightlifting", "Powerlifting",
                    "Strongman"],
        description="Mark Henry is an American retired professional wrestler, weightlifter and "
                    "powerlifter known as the World's Strongest Man. He competed in weightlifting "
                    "at the 1992 and 1996 Olympics, won three medals at the 1995 Pan American "
                    "Games and the 1995 WDFPF world powerlifting title, and signed a 10-year WWF "
                    "contract in 1996. He won the WWF European Championship in 1999, the ECW "
                    "Championship in 2008 and the World Heavyweight\u00a0Championship in 2011, and was "
                    "inducted into the WWE Hall of Fame in 2018.",
        sameAs=["https://en.wikipedia.org/wiki/Mark_Henry",
                "https://www.wwe.com/superstars/mark-henry",
                "https://www.olympedia.org/athletes/56984"],
    ),
)
