# -*- coding: utf-8 -*-
"""Lex Luger (Lawrence Pfohl) - dossier data.

Compiled November 9, 2026 from data/lex-luger.md, which carries a source URL for every
claim (Wikipedia biography, title-history and event pages, WWE.com profile, Hall of Fame
recap and Lex Express interview, Wrestling Inc, Fightful, TJR Wrestling, Wrestleview,
F4W, CFL News Hub, ESPN, WrestleZone, Slam Wrestling, SEScoops, The SmackDown Hotel).

He is alive. Status as of November 9, 2026: WWE Hall of Fame Class of 2025, retired
from the ring since August 2006, wheelchair user since an October 2007 spinal injury,
training weekly with Diamond Dallas Page. Nothing beyond the sourced items is claimed.

The old page (about 604 words) was harvested and checked. Claims it made that the
sources do not support, all dropped here and corrected in the overview:
  * a WWF Tag Team Championship with Davey Boy Smith in 1997 (the Allied Powers lost
    their one title match at In Your House 2 in 1995, and Luger was in WCW in 1997)
  * the 1997 WCW title won from Goldberg (it was won from Hollywood Hogan on Nitro 100)
  * three US title reigns and one TV title reign (five and two)
  * a 612-287 record, a 66% win rate and a finish-method breakdown (no source)
  * a 1990 Clash of the Champions title match with Sting and a Bash at the Beach 1993
    match with Ric Flair (Luger was in the WWF in July 1993; neither row was verified)

Deliberate omissions:
  * No walk-out theme band. No track title, composer or https listen link was verified.
  * No career win-loss total. None was verified; record.total is the row count.
  * Signature grades are this dossier's editorial grades, labelled as such. No
    Wrestling Observer rating was verified.
  * No social links in the identity bar. A verified handle was not confirmed.
  * The last match (TNA, August 26, 2006) has no record row because the source did not
    give the result. It is in the career timeline and the tale of the tape.
  * Legal history is stated in one plain sentence, because it is well sourced and he
    has discussed it publicly as part of his faith story. The count of charges is
    flagged in the .md (13 vs 14) and not printed.
  * The Four Horsemen faction page is linked by the prose auto-linker at its first
    mention. The Allied Powers and Totally Buff have no pages.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="D", date="1986-09-01", promo="IND",
         event="Battle of the Belts III, Florida", opponent="Ric Flair",
         stip="60-minute draw against the NWA World Heavyweight Champion, about a year into his career",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="1987-07-11", promo="NWA", landmark=True,
         event="Great American Bash tour, Greensboro", opponent="Nikita Koloff",
         stip="Steel cage. First of five US title reigns",
         title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1987-11-26", promo="NWA",
         event="Starrcade, Chicago", opponent="Dusty Rhodes",
         stip="Steel cage. Rhodes hit a DDT onto a chair. Ended a 138-day reign",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1988-03-27", promo="NWA", type="tag",
         event="Clash of the Champions I, Greensboro", opponent="Arn Anderson & Tully Blanchard",
         stip="Tag, with Barry Windham. J.J. Dillon's chair backfired",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1988-07-10", promo="NWA",
         event="The Great American Bash, Baltimore", opponent="Ric Flair",
         stip="Stopped by the referee for Luger's bleeding, 23:13",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="1989-02-20", promo="NWA",
         event="Chi-Town Rumble, Chicago", opponent="Barry Windham",
         stip="Reversed a pin attempt after a superplex, 10:43",
         title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1989-05-07", promo="NWA",
         event="WrestleWar, Nashville", opponent="Michael Hayes",
         stip="Singles. He won it back on May 22 and held it 523 days",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1989-10-28", promo="NWA",
         event="Halloween Havoc, Philadelphia", opponent="Brian Pillman",
         stip="Title defense, 16:49",
         title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1990-10-27", promo="WCW",
         event="Halloween Havoc, Chicago", opponent="Stan Hansen",
         stip="Ended the 523-day reign WWE.com calls record-setting",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1990-12-16", promo="WCW",
         event="Starrcade, St. Louis", opponent="Stan Hansen",
         stip="Texas Lariat match. A replacement referee's call was overruled",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1991-07-14", promo="WCW", landmark=True,
         event="The Great American Bash, Baltimore", opponent="Barry Windham",
         stip="Steel cage for the vacant title, 12:25. Piledriver on Harley Race's call; heel turn",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1992-02-29", promo="WCW",
         event="SuperBrawl II, Milwaukee", opponent="Sting",
         stip="Diving crossbody, 13:02. Ended a 230-day reign",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1993-08-30", promo="WWF", landmark=True,
         event="SummerSlam, Auburn Hills", opponent="Yokozuna",
         stip="Won by count-out, 17:58. Titles changed only by pin or submission, so Yokozuna kept it",
         title="WWF Championship"),
    dict(result="W", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series, Boston", opponent="The Foreign Fanatics",
         stip="Four-on-four elimination. Sole survivor, pinned Ludvig Borga with the forearm",
         title=""),
    dict(result="W", date="1994-01-22", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble, Providence", opponent="The 30-man Rumble field",
         stip="Entrant No. 23. Hit the floor with Bret Hart at the same time; declared co-winners",
         title=""),
    dict(result="L", date="1994-03-20", promo="WWF",
         event="WrestleMania X, Madison Square Garden", opponent="Yokozuna",
         stip="Disqualified for shoving referee Mr. Perfect, 14:40",
         title="WWF Championship"),
    dict(result="W", date="1995-04-02", promo="WWF", type="tag",
         event="WrestleMania XI, Hartford", opponent="Jacob & Eli Blu",
         stip="Tag, with British Bulldog as the Allied Powers, 6:34", title=""),
    dict(result="L", date="1995-07-23", promo="WWF", type="tag",
         event="In Your House 2, Nashville", opponent="Owen Hart & Yokozuna",
         stip="Tag, with British Bulldog. The Allied Powers' only title match",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1996-01-22", promo="WCW", type="tag",
         event="Nitro, Las Vegas", opponent="Harlem Heat",
         stip="Tag, with Sting. Held 154 days",
         title="WCW World Tag Team Championship"),
    dict(result="W", date="1996-02-17", promo="WCW",
         event="Live event, Baltimore", opponent="Johnny B. Badd",
         stip="Singles. Badd took it back the next night",
         title="WCW World Television Championship"),
    dict(result="W", date="1996-03-06", promo="WCW",
         event="Saturday Night, Macon", opponent="Johnny B. Badd",
         stip="Singles. Held 167 days",
         title="WCW World Television Championship"),
    dict(result="W", date="1997-02-23", promo="WCW", type="tag",
         event="SuperBrawl VII, Daly City", opponent="The Outsiders",
         stip="Tag, with The Giant. Eric Bischoff handed the belts back the next night",
         title="WCW World Tag Team Championship"),
    dict(result="W", date="1997-07-13", promo="WCW", type="tag",
         event="Bash at the Beach, Daytona Beach", opponent="Hollywood Hogan & Dennis Rodman",
         stip="Tag, with The Giant. Hogan tapped to the Torture Rack, 22:19", title=""),
    dict(result="W", date="1997-08-04", promo="WCW", landmark=True,
         event="Nitro 100, Auburn Hills", opponent="Hollywood Hogan",
         stip="Torture Rack submission after fighting off the nWo",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1997-08-09", promo="WCW",
         event="Road Wild, Sturgis", opponent="Hollywood Hogan",
         stip="Main event, 16:15. Ended a five-day reign",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1998-08-10", promo="WCW",
         event="Nitro, Rapid City", opponent="Bret Hart",
         stip="Fifth US title reign",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1998-08-13", promo="WCW",
         event="Thunder, Fargo", opponent="Bret Hart",
         stip="Singles. Ended a three-day reign",
         title="WCW United States Heavyweight Championship"),
    dict(result="W", date="2001-01-14", promo="WCW", type="tag", landmark=True,
         event="Sin, Indianapolis", opponent="Goldberg & DeWayne Bruce",
         stip="No DQ, with Buff Bagwell as Totally Buff. Luger pinned Goldberg, who had to leave WCW",
         title=""),
    dict(result="L", date="2003-11-12", promo="TNA", type="tag",
         event="TNA", opponent="AJ Styles & Sting",
         stip="Tag, with Jeff Jarrett", title=""),
]

DATA = dict(
    slug="lex-luger",
    name="Lex Luger",
    realname="Lawrence Pfohl",
    epithet="The Total Package",
    hook="Record & Titles",
    art="lex-luger",

    meta_desc=("Lex Luger, The Total Package: two WCW World titles, five US titles, the 1993 "
               "Yokozuna bodyslam, the 1994 Royal Rumble co-win, the Nitro jump and the 2025 "
               "Hall of Fame. Full record, titles and career."),
    og_desc=("Lex Luger: Four Horsemen, a 523-day US title reign, WCW World Champion in 1991 and "
             "1997, the Lex Express, the Allied Powers, the Nitro premiere, and WWE Hall of Fame "
             "Class of 2025."),
    tw_desc="Lex Luger: 2x WCW World Champion, 5x US Champion, the Intrepid slam, Hall of Fame 2025.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="6&#8242;6&#8243;",
    weight_lb="275",
    world_titles="2",
    vitals_tagline="The Total Package",
    support_note="Shop &middot; Read &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Shop", sub="Legends merchandise",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K25", sub="Playable legend · overall 87",
             tag="Play", href="https://www.thesmackdownhotel.com/roster/wwe2k25/lex-luger"),
        dict(ic="BK", title="Wrestling with the Devil", sub="His 2013 memoir · foreword by Sting",
             tag="Read", href="https://www.wrestlinginc.com/news/2013/09/lex-luger-releases-book-wrestling-with-the-devil-565792"),
        dict(ic="HOF", title="Official Profile", sub="WWE.com · Hall of Fame 2025", tag="Visit",
             charity=True, href="https://www.wwe.com/superstars/lex-luger"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Four Horsemen &middot; 5&times; US Champion &middot; the Intrepid slam &middot; Hall of Fame 2025",
    hero_tag="Buffalo, New York &middot; billed from Chicago &middot; "
             "<em>Florida &middot; JCP &middot; WCW &middot; WWF &middot; TNA &middot; 1985&ndash;2006</em>",
    now_label="RETIRED",
    now_bold="WWE Hall of Fame, Class of 2025",
    now_tail=(" &middot; out of the ring since 2006 &middot; training weekly with Diamond Dallas "
              "Page and, in September 2026, &ldquo;feeling great&rdquo;"),
    hstats=[
        dict(value="2",    x=True,  label="WCW World Titles"),
        dict(value="5",    x=True,  label="US Title Reigns"),
        dict(value="523",  x=False, label="Day US Title Reign"),
        dict(value="2025", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a CFL offensive line to the WWE Hall of Fame",
    vlabel="Born 1958 &middot; Buffalo, New York",
    mono="LL",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Lex Luger</b> was built to be a champion before he could wrestle. He was a CFL "
        "offensive lineman, a Green Bay Packers reserve and a USFL player before he debuted in "
        "Florida in 1985. Within two years he was in Jim Crockett Promotions as The Total "
        "Package, running with the Four Horsemen. He held the US title five times, once for "
        "523 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">523</span>'
        '<span class="pull-cap">days in his third US title reign, May 1989 to October 1990. WWE.com calls it record-setting</span></span>'
        "He won the WCW World Heavyweight Championship twice. The first came in a steel cage "
        "against Barry Windham at The Great American Bash in 1991. The second came from "
        "Hollywood Hogan on the 100th Nitro in 1997. In between he was the WWF's red, white "
        "and blue hero who never got the belt. WWE inducted him into the Hall of Fame as part "
        "of the Class of 2025.",

        "The old version of this page got several facts wrong. Luger never held the WWF Tag "
        "Team Championship. The Allied Powers team with British Bulldog had one title match, "
        "at In Your House 2 in July 1995, and lost it. In 1997 Luger was in WCW. He won the "
        "1997 WCW title from Hollywood Hogan, not Goldberg. He held the US title five times, "
        "not three, and the WCW Television title twice, not once. The old page also printed a "
        "612&ndash;287 record. No source supports that number, and this page does not use it.",

        "He was born Lawrence Pfohl on June 2, 1958 in Buffalo, New York. Barry Windham, Bob "
        "Roop and Hiro Matsuda trained him. In September 1986, about a year in, he went 60 "
        "minutes with Ric Flair in Florida. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">60:00</span>'
        '<span class="pull-cap">his draw with NWA World Champion Ric Flair at Battle of the Belts III, September 1, 1986</span></span>'
        "In 1987 he took the US title from Nikita Koloff in a cage, then broke from the "
        "Horsemen that December. He chased Flair for the world title through 1988. When Flair "
        "left WCW in 1991, Luger won the vacant belt and turned heel with Harley Race as his "
        "manager. Sting took it from him at SuperBrawl II on February 29, 1992.",

        "The WWF unveiled him at the 1993 Royal Rumble as the Narcissist, with Bobby Heenan "
        "beside him. On July 4, 1993 he arrived on the deck of the USS Intrepid and bodyslammed "
        "Yokozuna. The Lex Express bus toured the country for about six weeks. At SummerSlam he "
        "won by count-out, so Yokozuna kept the title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">17:58</span>'
        '<span class="pull-cap">SummerSlam 1993 against Yokozuna. A count-out win, and no title change</span></span>'
        "He was sole survivor at Survivor Series, co-won the 1994 Royal Rumble with Bret Hart, "
        "and was disqualified in his WrestleMania X title match. On September 4, 1995, the "
        "night after his last WWF match, he walked out on the first Nitro. In WCW he won tag "
        "titles with Sting and The Giant, made Hogan tap at Bash at the Beach 1997, and later "
        "joined the nWo Wolfpac. He and Buff Bagwell, as Totally Buff, beat Goldberg at Sin in "
        "January 2001.",

        "His personal life fell apart after WCW closed. Miss Elizabeth died at their home on "
        "May 1, 2003; the death was ruled accidental. He pleaded guilty to steroid possession "
        "in 2005 and served jail time in 2006 for a probation violation. That year he declared on "
        "TBN that he had been born again. On October 19, 2007 a nerve impingement in his neck left him "
        "paralyzed, and he has used a wheelchair since. From 2011 he worked with WWE's "
        "wellness program. With Diamond Dallas Page and DDP Yoga he learned to stand again, "
        "and on April 18, 2025 he rose from his wheelchair to accept his Hall of Fame "
        "induction. As of November 9, 2026 he trains with Page every Tuesday.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "NWA", "WCW", "WWF", "TNA"],
        promo_labels={"IND": "Florida", "NWA": "NWA / JCP", "WCW": "WCW",
                      "WWF": "WWF", "TNA": "TNA"},
        stats=[
            ("2&times;", "WCW World titles"),
            ("5&times;", "US titles"),
            ("3&times;", "World tag titles"),
            ("2&times;", "TV titles"),
            ("3",        "WWF title shots"),
            ("2006",     "Last match"),
        ],
        lead=("Twenty-nine documented bouts from 1986 to 2003. This is a highlight set, not a "
              "career count. No career win&ndash;loss total is published because none was "
              "verified. The 1986 Flair match is logged as a draw. The SummerSlam 1993 count-out "
              "is a win that did not change the title. The 1994 Rumble co-win and the 1993 "
              "Survivor Series elimination match are filed under multi-man bouts. Matches "
              "through October 1990 are filed as NWA / JCP. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Four matches the reputation rests on. The grades are this dossier's own "
                    "editorial placeholders, not Wrestling Observer ratings. No Observer rating "
                    "was verified for this page and none is quoted."),
    signature=[
        dict(rating="4.0", event="Battle of the Belts III 1986", opponent="Ric Flair",
             stip="A one-year rookie goes the full 60 minutes with the world champion"),
        dict(rating="4.0", event="Great American Bash 1988", opponent="Ric Flair",
             stip="NWA World title in Baltimore, 23:13, stopped by the referee for his bleeding"),
        dict(rating="3.5", event="Nitro 100, 1997", opponent="Hollywood Hogan",
             stip="Torture Rack in Auburn Hills. The WCW title, live on free television"),
        dict(rating="3.0", event="SummerSlam 1993", opponent="Yokozuna",
             stip="The Lex Express pays off with a count-out, balloons and no belt"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WCW World reigns"),
            ("5&times;", "US reigns"),
            ("3&times;", "World tag reigns"),
            ("2025",     "Hall of Fame"),
        ],
        lead=("Twelve reigns across four NWA and WCW titles, plus Florida gold and a European "
              "world title. He never held a WWF title of any kind. Reign lengths come from the "
              "title histories cited in the research file."),
        rows=[
            dict(ic="W", name="WCW World Heavyweight Championship", count="2",
                 sub="Won the vacant title from Barry Windham in a steel cage at The Great "
                     "American Bash, Baltimore, July 14, 1991, held 230 days, lost to Sting at "
                     "SuperBrawl II, February 29, 1992 &middot; Won from Hollywood Hogan on Nitro "
                     "100, Auburn Hills, August 4, 1997, held 5 days, lost to Hogan at Road Wild, "
                     "August 9, 1997"),
            dict(ic="US", name="NWA / WCW United States Heavyweight Championship", count="5",
                 sub="From Nikita Koloff, July 11, 1987 (138 days) &middot; from Barry Windham at "
                     "Chi-Town Rumble, February 20, 1989 (76 days) &middot; May 22, 1989, after "
                     "losing to Michael Hayes (523 days) &middot; from Stan Hansen at Starrcade, "
                     "December 16, 1990 (210 days, vacated when he won the world title) &middot; "
                     "from Bret Hart on Nitro, August 10, 1998 (3 days)"),
            dict(ic="T", name="NWA / WCW World Tag Team Championship", count="3",
                 sub="With Barry Windham: from Arn Anderson &amp; Tully Blanchard at Clash of the "
                     "Champions I, March 27, 1988, 24 days &middot; With Sting: from Harlem Heat "
                     "on Nitro, January 22, 1996, 154 days &middot; With The Giant: from The "
                     "Outsiders at SuperBrawl VII, February 23, 1997, 1 day"),
            dict(ic="TV", name="WCW World Television Championship", count="2",
                 sub="Both from Johnny B. Badd: February 17, 1996 in Baltimore (1 day) and March "
                     "6, 1996 in Macon (167 days, lost to Lord Steven Regal, August 20, 1996). He "
                     "was the second WCW Triple Crown winner"),
            dict(ic="FL", name="Florida and other titles", count="6",
                 sub="NWA Southern Heavyweight, Florida version (3) &middot; NWA Florida "
                     "Television (1) &middot; NWA Bahamas (1) &middot; WWA World Heavyweight (1, "
                     "lost to Sting in Zurich, December 13, 2002) &middot; 1988 Jim Crockett Sr. "
                     "Memorial Cup with Sting"),
            dict(ic="HOF", name="WWE Hall of Fame", count="2025",
                 sub="Announced March 7, 2025, after Cody Rhodes told him in person &middot; "
                     "inducted by Diamond Dallas Page in Las Vegas, April 18, 2025"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Teams &amp; Factions",
        lead="He joined the biggest groups of two eras and left most of them on bad terms.",
        cards=[
            dict(era="JCP &middot; 1987",
                 name="The Four Horsemen",
                 members="Ric Flair, Arn Anderson, Tully Blanchard, Lex Luger, with J.J. Dillon",
                 desc="He arrived in January 1987 as an associate of Flair's group and became a "
                      "full member after Ole Anderson was pushed out. He won the US title that "
                      "July. On December 2, 1987 in Miami he eliminated Dillon from a battle "
                      "royal and left, which set up a year of chasing Flair."),
            dict(era="WWF &middot; 1995",
                 name="The Allied Powers",
                 members="Lex Luger, British Bulldog",
                 desc="An American and a Briton as a babyface tag team. They beat the Blu "
                      "Brothers at WrestleMania XI and lost their one title match to Owen Hart "
                      "and Yokozuna at In Your House 2. Bulldog turned on Diesel that August, "
                      "and Luger was gone by September. They never held the tag titles."),
            dict(era="WCW &middot; 1996&ndash;1997",
                 name="Luger &amp; Sting",
                 members="Lex Luger, Sting",
                 desc="Friends since the 1988 Crockett Cup. They took the WCW tag titles from "
                      "Harlem Heat on January 22, 1996 and held them 154 days. Sting later wrote "
                      "the foreword to Luger's memoir."),
            dict(era="WCW &middot; 1998",
                 name="nWo Wolfpac",
                 members="Lex Luger and the Wolfpac side of the nWo split",
                 desc="Luger joined the red-and-black side of the nWo split on May 25, 1998, "
                      "and won his fifth US title that August."),
            dict(era="WCW &middot; 2000&ndash;2001",
                 name="Totally Buff",
                 members="Lex Luger, Buff Bagwell",
                 desc="Two bodybuilder heels in WCW's last months. At Sin on January 14, 2001 "
                      "they beat Goldberg and DeWayne Bruce in a match Goldberg had to win to "
                      "stay in WCW. The pair teamed again in Luger's last match, in TNA in "
                      "August 2006."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The same physique under five different sales pitches.",
        cards=[
            dict(mono="TP", era="JCP &middot; WCW &middot; 1987&ndash;1992", name="The Total Package",
                 desc="The nickname he brought into Crockett in 1987, with the Human Torture Rack "
                      "as his finish. A Horseman, then a babyface challenger, then a heel world "
                      "champion with Harley Race."),
            dict(mono="NA", era="WWF &middot; 1993", name="The Narcissist",
                 desc="Unveiled by Bobby Heenan at the 1993 Royal Rumble, first as Narcissus. His "
                      "forearm was billed as carrying a steel plate. TV debut February 13, 1993."),
            dict(mono="US", era="WWF &middot; 1993&ndash;1995", name="Made in the USA",
                 desc="The All-American babyface of 1993 and 1994. The Intrepid slam, "
                      "the Lex Express, the Survivor Series win and the Rumble co-win, but never "
                      "the WWF title."),
            dict(mono="WC", era="WCW &middot; 1995&ndash;1998", name="The Nitro defector",
                 desc="A surprise on the first Nitro, then a babyface who made Hollywood Hogan "
                      "tap twice in one summer. The 1997 title win was the loudest pop he said "
                      "he ever heard."),
            dict(mono="T2", era="WCW &middot; 1999&ndash;2001", name="The Total Package, revived",
                 desc="Back as a heel on September 27, 1999 with a Terminator-style entrance and "
                      "Miss Elizabeth as his manager. It ended with Totally Buff and the sale of "
                      "WCW."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Football, Florida, two companies at war, and a long way back.",
        rows=[
            dict(year="1979", title="Pro football",
                 desc="Montreal Alouettes offensive lineman through 1981. Plays in the 67th Grey "
                      "Cup as a rookie."),
            dict(year="1982", title="Packers, then the USFL",
                 desc="On Green Bay's injured reserve, then released. Plays for the Tampa Bay "
                      "Bandits, Memphis Showboats and Jacksonville Bulls, 1984&ndash;1985."),
            dict(year="1985", title="Florida debut",
                 desc="Debuts in Championship Wrestling from Florida and soon wins the Southern "
                      "Heavyweight title from Wahoo McDaniel."),
            dict(year="1986", title="An hour with Flair",
                 desc="A 60-minute draw with the world champion at Battle of the Belts III on "
                      "September 1."),
            dict(year="1987", title="The Total Package",
                 desc="Joins Crockett in January, beats Nikita Koloff for the US title July 11, "
                      "loses it to Dusty Rhodes at Starrcade, and leaves the Horsemen December 2."),
            dict(year="1988", title="Chasing Flair",
                 desc="Tag titles with Barry Windham on March 27, lost when Windham turns on him. "
                      "The July 10 Bash title match is stopped for blood."),
            dict(year="1989", title="The 523-day reign",
                 desc="US title from Windham on February 20. Lost to Michael Hayes May 7, won "
                      "back May 22, and held until October 1990."),
            dict(year="1991", title="World champion",
                 desc="Wins the vacant WCW title in a cage at The Great American Bash on July 14 "
                      "and turns heel."),
            dict(year="1992", title="Out of WCW",
                 desc="Loses to Sting at SuperBrawl II on February 29. Moves to the WBF; a "
                      "motorcycle accident sidelines him."),
            dict(year="1993", title="The Intrepid",
                 desc="WWF debut as the Narcissist. Slams Yokozuna on July 4, tours on the Lex "
                      "Express, wins by count-out at SummerSlam, and survives Survivor Series."),
            dict(year="1994", title="Co-winner",
                 desc="Shares the Royal Rumble with Bret Hart on January 22. Disqualified against "
                      "Yokozuna at WrestleMania X."),
            dict(year="1995", title="The jump",
                 desc="The Allied Powers win at WrestleMania XI and lose at In Your House 2. Last "
                      "WWF match September 3; on the first Nitro September 4."),
            dict(year="1996", title="Tag and TV gold",
                 desc="Tag champion with Sting from January 22 to June 24. Two TV title reigns."),
            dict(year="1997", title="Champion again",
                 desc="Makes Hogan tap at Bash at the Beach on July 13. Wins the WCW title on "
                      "Nitro August 4 and loses it at Road Wild on August 9."),
            dict(year="1998", title="Wolfpac",
                 desc="Joins the nWo Wolfpac May 25. Fifth US title from Bret Hart, August 10 to "
                      "August 13."),
            dict(year="2001", title="WCW's last months",
                 desc="Totally Buff beat Goldberg at Sin on January 14. WCW is sold in March."),
            dict(year="2003", title="Loss and TNA",
                 desc="Miss Elizabeth dies at their home on May 1. He debuts in TNA in November."),
            dict(year="2006", title="Faith and a last match",
                 desc="Declares his faith on TBN on September 28. Last match August 26, in TNA "
                      "with Buff Bagwell."),
            dict(year="2007", title="The injury",
                 desc="A nerve impingement in his neck on October 19 leaves him paralyzed."),
            dict(year="2013", title="Wrestling with the Devil",
                 desc="His memoir, written with John D. Hollis and with a foreword by Sting."),
            dict(year="2025", title="Hall of Fame",
                 desc="Announced March 7. Rises from his wheelchair at the ceremony on April 18, "
                      "a day after a fall at the Atlanta airport."),
            dict(year="2026", title="Feeling great",
                 desc="Shoots down a hospitalization rumor on March 8. In September he describes "
                      "weekly workouts with Diamond Dallas Page."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="His best opponents were mostly friends, partners or the man he was meant to replace.",
        cards=[
            dict(name="Ric Flair", slug="ric-flair",
                 desc="The rival that made him. A 60-minute draw in 1986, the Horsemen in 1987, "
                      "and a 1988 world title chase that ended with the Bash match stopped for "
                      "blood. Luger finally won the title only after Flair left WCW in 1991."),
            dict(name="Sting", slug="sting",
                 desc="Best friend and frequent opponent. Sting beat him for the WCW title at "
                      "SuperBrawl II, teamed with him for the 1996 tag titles, and interviewed "
                      "him when he declared his faith on TBN in 2006."),
            dict(name="Yokozuna", slug="yokozuna",
                 desc="The 1993 story in one man. The Intrepid slam, the SummerSlam count-out, "
                      "Survivor Series against Yokozuna's team, and the WrestleMania X "
                      "disqualification."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="He stood face to face with Hogan on the first Nitro. Two years later he "
                      "made Hollywood Hogan tap at Bash at the Beach and again on Nitro 100 for "
                      "the title, then lost it back five days later."),
            dict(name="Barry Windham",
                 desc="Trainer, tag partner and betrayer. Windham turned on him in April 1988, "
                      "lost the US title to him in 1989, and stood across the cage when Luger "
                      "won the world title in 1991."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A memoir, a documentary and a playable legend.",
        rows=[
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="A playable legend with an overall rating of 87, bought from the in-game "
                      "store."),
            dict(when="2022", title="Biography: WWE Legends, \"Lex Luger\"", kind="TV",
                 desc="A&amp;E's episode on his life, from Buffalo and football to his faith and "
                      "paralysis. Aired August 7, 2022."),
            dict(when="2013", title="Wrestling with the Devil", kind="Book",
                 desc="His memoir of the reign, the ruin and the redemption, with John D. Hollis. "
                      "Sting wrote the foreword."),
            dict(when="2013", title="The Lex Express, revisited", kind="Web",
                 desc="WWE.com's interview on the Intrepid slam and the six-week bus tour. "
                      "&ldquo;I was holding on for dear life,&rdquo; he said of the helicopter."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records and firsts, each with a source behind it.",
        stats=[
            ("523", "Days, third US title reign"),
            ("5&times;", "US title reigns"),
            ("1994", "Royal Rumble co-winner"),
        ],
        rows=[
            dict(name="A 523-day US title reign",
                 sub="May 22, 1989 to October 27, 1990. WWE.com calls it record-setting."),
            dict(name="Five United States Championship reigns",
                 sub="From 1987 to 1998, matching the record for most reigns at the time."),
            dict(name="Second WCW Triple Crown winner",
                 sub="He held the WCW World, United States, World Tag Team and Television titles."),
            dict(name="Royal Rumble co-winner, 1994",
                 sub="He entered at No. 23 and lasted 21:58. He and Bret Hart hit the floor together, and "
                     "WWF President Jack Tunney declared them co-winners."),
            dict(name="Sole survivor, Survivor Series 1993",
                 sub="Pinned Ludvig Borga to win the main event for the All-Americans."),
            dict(name="Bodyslammed Yokozuna on the USS Intrepid",
                 sub="July 4, 1993, live, after a helicopter arrival."),
            dict(name="Pro Wrestling Illustrated awards",
                 sub="Wrestler of the Year 1997, Most Popular 1993, Rookie of the Year 1986, "
                     "Match of the Year 1991 with Sting against the Steiner Brothers."),
            dict(name="WWE Hall of Fame, Class of 2025",
                 sub="Inducted by Diamond Dallas Page, the friend who helped him stand again."),
        ],
        footnote=("No career win-loss total appears on this page. None was verified. The 612-287 "
                  "record on the old version of this page had no source."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/lex-luger"),
        dict(k="WWE.com", v="Hall of Fame 2025 recap",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/2025/article/recap"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Lex_Luger"),
        dict(k="Wikipedia", v="WCW United States title history",
             href="https://en.wikipedia.org/wiki/List_of_WCW_United_States_Heavyweight_Champions"),
        dict(k="WWE.com", v="The Lex Express interview, 2013",
             href="https://www.wwe.com/article/lex-luger-lex-express-interview"),
        dict(k="Fightful", v="Health update, September 2026",
             href="https://www.fightful.com/wrestling-news/lex-luger-says-hes-feeling-great-teases-a-big-reveal-for-the-future/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/lex-luger.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Lex Luger in the WWE Hall of Fame?",
            a="Yes. WWE announced him for the <b>Class of 2025</b> on March 7, 2025, after Cody "
              "Rhodes told him in person. Diamond Dallas Page inducted him in Las Vegas on April "
              "18, 2025, and Luger rose from his wheelchair to accept.",
            q_ld="Is Lex Luger in the WWE Hall of Fame?",
            a_ld="Yes. Lex Luger was inducted into the WWE Hall of Fame as part of the Class of "
                 "2025, on April 18, 2025 in Las Vegas. Diamond Dallas Page inducted him."),
        dict(
            q="What happened to Lex Luger? Is he paralyzed?",
            a="On <b>October 19, 2007</b> a nerve impingement in his neck left him paralyzed, "
              "and he has used a wheelchair since. Working with Diamond Dallas Page and DDP Yoga, "
              "he could stand on his own by early 2025. In September 2026 he said he was "
              "&ldquo;feeling great&rdquo; and still trains with Page weekly.",
            q_ld="What happened to Lex Luger?",
            a_ld="Lex Luger suffered a nerve impingement in his neck on October 19, 2007 that "
                 "left him paralyzed, and he has used a wheelchair since. With Diamond Dallas Page "
                 "and DDP Yoga he regained the ability to stand, and in September 2026 he said he "
                 "was feeling great."),
        dict(
            q="Did Lex Luger ever win the WWF Championship?",
            a="No. He beat <b>Yokozuna</b> by count-out at SummerSlam 1993, and the title could "
              "only change on a pin or submission. He was disqualified in their WrestleMania X "
              "rematch. He never held any WWF title, including the tag titles.",
            q_ld="Did Lex Luger ever win the WWF Championship?",
            a_ld="No. Lex Luger beat Yokozuna by count-out at SummerSlam 1993, so the title did "
                 "not change hands, and he was disqualified in their WrestleMania X match. He "
                 "never held a WWF championship."),
        dict(
            q="How many times was Lex Luger WCW World Heavyweight Champion?",
            a="Twice. He beat <b>Barry Windham</b> in a steel cage for the vacant title at The "
              "Great American Bash on July 14, 1991 and held it 230 days. He beat <b>Hollywood "
              "Hogan</b> on the 100th Nitro, August 4, 1997, and lost it back at Road Wild five "
              "days later.",
            q_ld="How many times was Lex Luger WCW World Heavyweight Champion?",
            a_ld="Lex Luger was WCW World Heavyweight Champion twice: from July 14, 1991, when he "
                 "beat Barry Windham at The Great American Bash, to February 29, 1992, and from "
                 "August 4, 1997, when he beat Hollywood Hogan on Nitro, to August 9, 1997."),
        dict(
            q="Did Lex Luger and the British Bulldog win the tag titles?",
            a="No. As the <b>Allied Powers</b> they beat the Blu Brothers at WrestleMania XI and "
              "lost their only title match to Owen Hart and Yokozuna at In Your House 2 on July "
              "23, 1995. Claims that they won the WWF tag titles are wrong.",
            q_ld="Did Lex Luger and the British Bulldog win the WWF Tag Team Championship?",
            a_ld="No. Lex Luger and the British Bulldog, the Allied Powers, lost their only WWF "
                 "Tag Team Championship match to Owen Hart and Yokozuna at In Your House 2 on "
                 "July 23, 1995."),
        dict(
            q="When did Lex Luger bodyslam Yokozuna?",
            a="On <b>July 4, 1993</b>, on the deck of the USS Intrepid in New York. He arrived by "
              "helicopter and slammed the WWF Champion live. The Lex Express bus tour followed, "
              "building to SummerSlam.",
            q_ld="When did Lex Luger bodyslam Yokozuna?",
            a_ld="Lex Luger bodyslammed Yokozuna on July 4, 1993 aboard the USS Intrepid in New "
                 "York, which launched his All-American push and the Lex Express tour."),
        dict(
            q="Why did Lex Luger leave the WWF for WCW?",
            a="His WWF contract had expired. He worked his last WWF match on September 3, 1995 in "
              "Saint John, New Brunswick, and appeared on the first <b>Nitro</b> the next night "
              "at the Mall of America. In 2026 he said he regrets leaving.",
            q_ld="When did Lex Luger leave the WWF for WCW?",
            a_ld="Lex Luger left the WWF when his contract expired in 1995. His last WWF match was "
                 "September 3, 1995, and he appeared on the first episode of WCW Monday Nitro on "
                 "September 4, 1995."),
        dict(
            q="Was Lex Luger in the Four Horsemen?",
            a="Yes, in 1987. He joined Crockett as an associate of <b>Ric Flair</b>'s group in "
              "January and became a full member. He left on December 2, 1987 after eliminating "
              "J.J. Dillon from a battle royal.",
            q_ld="Was Lex Luger a member of the Four Horsemen?",
            a_ld="Yes. Lex Luger was a member of the Four Horsemen in 1987, first as an associate "
                 "and then as a full member, before leaving the group on December 2, 1987."),
        dict(
            q="What was Lex Luger's finishing move?",
            a="The <b>Human Torture Rack</b>, an Argentine backbreaker rack. Hollywood Hogan "
              "tapped to it twice in 1997. In the WWF he also won with a running forearm.",
            q_ld="What was Lex Luger's finishing move?",
            a_ld="Lex Luger's finishing move was the Human Torture Rack, an Argentine backbreaker "
                 "rack submission."),
        dict(
            q="Did Lex Luger play in the NFL?",
            a="He was on the <b>Green Bay Packers</b> roster in 1982 but spent the year on "
              "injured reserve and never played a regular-season game. He played three CFL "
              "seasons with Montreal, including the 67th Grey Cup, and then in the USFL.",
            q_ld="Did Lex Luger play in the NFL?",
            a_ld="Lex Luger was signed by the Green Bay Packers but never played a regular-season "
                 "game. He played in the CFL for the Montreal Alouettes from 1979 to 1981 and "
                 "later in the USFL."),
        dict(
            q="What is Lex Luger's real name?",
            a="<b>Lawrence Wendell Pfohl</b>. He was born June 2, 1958 in Buffalo, New York. WWE "
              "bills him from Chicago.",
            q_ld="What is Lex Luger's real name?",
            a_ld="Lex Luger's real name is Lawrence Wendell Pfohl. He was born on June 2, 1958 in "
                 "Buffalo, New York."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Lawrence Pfohl"),
        dict(label="Born", value="June 2, 1958", sub="Buffalo, New York"),
        dict(label="Billed from", value="Chicago, Illinois", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm &middot; billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; billed"),
        dict(label="Football", value="Alouettes &middot; Packers &middot; USFL", sub="1979&ndash;1985"),
        dict(label="Debut", value="1985", sub="Championship Wrestling from Florida"),
        dict(label="Trained by", value="Barry Windham &middot; Bob Roop &middot; Hiro Matsuda"),
        dict(label="Finisher", value="Human Torture Rack"),
        dict(label="Factions", value="Four Horsemen &middot; Allied Powers &middot; nWo Wolfpac"),
        dict(label="Last match", value="August 26, 2006", sub="TNA, with Buff Bagwell"),
        dict(label="Hall of Fame", value="Class of 2025", sub="inducted by Diamond Dallas Page"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-06-02",
    bornplace="Buffalo, New York, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=125,
    ld=dict(
        alternateName=["Lawrence Pfohl", "Lawrence Wendell Pfohl", "The Total Package",
                       "The Narcissist", "Made in the USA"],
        award=["WCW World Heavyweight Championship (2 reigns, 1991 and 1997)",
               "NWA / WCW United States Heavyweight Championship (5 reigns)",
               "NWA / WCW World Tag Team Championship (3 reigns)",
               "WCW World Television Championship (2 reigns)",
               "Royal Rumble co-winner (1994)",
               "WWE Hall of Fame (Class of 2025)",
               "Pro Wrestling Illustrated Wrestler of the Year (1997)"],
        knowsAbout=["Professional wrestling", "WCW", "WWE", "Jim Crockett Promotions",
                    "Canadian football"],
        description="Lex Luger, born Lawrence Pfohl, is an American retired professional wrestler "
                    "and former football player. He was a two-time WCW World Heavyweight Champion "
                    "and five-time United States Champion, a member of the Four Horsemen, the "
                    "1994 Royal Rumble co-winner, and a 2025 WWE Hall of Fame inductee.",
        sameAs=["https://www.wwe.com/superstars/lex-luger",
                "https://en.wikipedia.org/wiki/Lex_Luger"],
    ),
)
