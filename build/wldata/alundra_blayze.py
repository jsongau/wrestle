# -*- coding: utf-8 -*-
"""Alundra Blayze - dossier data.

Compiled November 30, 2026, from data/alundra-blayze.md (every fact there carries
a URL). New page, nothing harvested. Debrah Miceli wrestled as Madusa in the AWA,
Japan and WCW, and as Alundra Blayze in the WWF. The page uses the WWE Hall of
Fame name; Madusa is a persona card and an alternateName. The "now" fields: retired
from the ring, Hall of Famer, monster truck champion; Wikipedia lists her as an NWA
producer (undated, flagged in the .md).

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * The November 18, 1992 Clash XXI match with Paul E. Dangerously is not in the
    table: Wikipedia's Madusa article says she won by count-out, data/paul-heyman.md
    says it went to a time limit. It is in the prose without a result.
  * Undated bouts stay in prose: the 1989 IWA title win over Chigusa Nagayo, the
    1991 TWA hair match, the 1996 Nitro loss to Sherri, the 2018 Evolution battle
    royal.
  * No Signature section. No star rating was verified.
  * No walk-out band. No entrance theme was verified.
  * No social links. No official account was verified.
"""

ROWS = [
    # ---- AWA
    dict(result="W", date="1987-12-27", promo="AWA", landmark=True,
         event="AWA", opponent="Candi Devine",
         stip="Title change", title="AWA World Women's Championship"),
    dict(result="L", date="1988-11-26", promo="AWA",
         event="AWA", opponent="Wendi Richter",
         stip="Title change", title="AWA World Women's Championship"),
    # ---- WWF, as Alundra Blayze
    dict(result="W", date="1993-12-13", promo="WWF", landmark=True,
         event="Tournament final", opponent="Heidi Lee Morgan",
         stip="Pinfall, six-woman tournament for the revived title", title="WWF Women's Championship"),
    dict(result="W", date="1994-08-29", promo="WWF",
         event="SummerSlam", opponent="Bull Nakano",
         stip="Title defense", title="WWF Women's Championship"),
    dict(result="L", date="1994-11-20", promo="AJW", landmark=True,
         event="Big Egg Wrestling Universe, Japan", opponent="Bull Nakano",
         stip="Title change", title="WWF Women's Championship"),
    dict(result="W", date="1995-04-03", promo="WWF", landmark=True,
         event="Monday Night Raw", opponent="Bull Nakano",
         stip="Title change, second reign", title="WWF Women's Championship"),
    dict(result="L", date="1995-08-27", promo="WWF",
         event="SummerSlam", opponent="Bertha Faye",
         stip="Title change", title="WWF Women's Championship"),
    dict(result="W", date="1995-10-23", promo="WWF",
         event="WWF", opponent="Bertha Faye",
         stip="Title change, third reign", title="WWF Women's Championship"),
    # ---- WCW, as Madusa
    dict(result="W", date="1996-08-10", promo="WCW",
         event="Hog Wild", opponent="Bull Nakano",
         stip="Singles; she wrecked Nakano's motorcycle after", title=""),
    dict(result="L", date="1996-12-29", promo="WCW", landmark=True,
         event="Starrcade", opponent="Akira Hokuto",
         stip="Tournament final for the new title", title="WCW Women's Championship"),
    dict(result="L", date="1997-06-15", promo="WCW",
         event="The Great American Bash", opponent="Akira Hokuto",
         stip="Title vs career", title="WCW Women's Championship"),
    dict(result="W", date="1999-12-19", promo="WCW", landmark=True,
         event="Starrcade", opponent="Evan Karagias",
         stip="Title change, after a low blow from Spice; the first woman to hold it",
         title="WCW World Cruiserweight Championship"),
    dict(result="W", date="2000-01-12", promo="WCW",
         event="WCW Thunder", opponent="Oklahoma", stip="Evening gown match", title=""),
    dict(result="L", date="2000-01-16", promo="WCW",
         event="Souled Out", opponent="Oklahoma",
         stip="Title change", title="WCW World Cruiserweight Championship"),
    dict(result="W", date="2000-01-19", promo="WCW",
         event="WCW Thunder", opponent="Sensational Sherri", stip="Singles", title=""),
    dict(result="L", date="2000-09-17", promo="WCW", type="tag",
         event="Fall Brawl", opponent="Torrie Wilson & Shane Douglas",
         stip="Mixed tag scaffold match, with Billy Kidman, 5:01", title=""),
    # ---- WWE
    dict(result="W", date="2019-07-22", promo="WWE", landmark=True,
         event="Raw Reunion", opponent="Candice Michelle",
         stip="Submission; she sold the belt to Ted DiBiase the same night",
         title="WWE 24/7 Championship"),
]

DATA = dict(
    slug="alundra-blayze",
    name="Alundra Blayze",
    realname="Debrah Miceli",
    epithet="Madusa",
    hook="Record, Titles & the Trash Can",
    art="alundra-blayze",

    meta_desc=("Alundra Blayze, also Madusa: AWA Women's Champion, PWI Rookie of the Year 1988, "
               "three-time WWF Women's Champion, the 1995 Nitro trash can, first woman to hold the "
               "WCW Cruiserweight title, Monster Jam World Finals champion, WWE Hall of Fame 2015. "
               "Full sourced record and career."),
    og_desc=("Alundra Blayze and Madusa: the revived WWF Women's title, Bull Nakano, the belt in the "
             "trash, the WCW Cruiserweight title and the monster truck, all sourced."),
    tw_desc="Alundra Blayze: threw the WWF Women's title in a trash can in 1995, then got it back from one at the Hall of Fame 20 years later.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1984",
    height_imp="5&#8242;10&#8243;",
    weight_lb="150",
    vitals_tagline="Made in the USA",
    support_note="Hall of Fame &middot; Monster Jam &middot; Watch",
    sp_items=[
        dict(ic="HOF", title="Hall of Fame 2015", sub="WWE.com announcement", tag="Read",
             href="https://wwe.com/classics/wwe-hall-of-fame/alundra-blayze-wwe-hall-of-fame-class-2015"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Madusa"),
        dict(ic="$", title="Legends merch", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2015 &middot; three-time WWF Women&rsquo;s Champion &middot; Monster Jam World Finals champion",
    hero_tag="Minneapolis, Minnesota &middot; <em>AWA &middot; All Japan Women&rsquo;s &middot; WCW "
             "&middot; WWF &middot; 1984&ndash;2000 in the ring &middot; Monster Jam from 1999</em>",
    now_label="NOW",
    now_bold="Retired from the ring, Hall of Famer",
    now_tail=(" &middot; listed by Wikipedia as an NWA producer, as last reported; inducted Bull "
              "Nakano into the WWE Hall of Fame in 2024"),
    hstats=[
        dict(value="3",    x=True,  label="WWF Women's Titles"),
        dict(value="2",    x=False, label="Monster Jam World Finals Titles"),
        dict(value="1988", x=False, label="PWI Rookie of the Year"),
        dict(value="2015", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the trash can to the Hall of Fame",
    vlabel="Est. 1984 &middot; Minneapolis, Minnesota",
    mono="AB",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Debrah Miceli</b> held the WWF Women's Championship for most of its 1993&ndash;1995 revival. As "
        "<b>Alundra Blayze</b> she pinned Heidi Lee Morgan on December 13, 1993 to win the "
        "revived WWF Women's Championship, and held it three times before the end of 1995. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Women&rsquo;s Championship reigns, December 1993 to December 1995</span></span>'
        "Bull Nakano took it from her at Big Egg Wrestling Universe in Japan on November "
        "20, 1994. Blayze won it back on Raw on April 3, 1995, lost it to Bertha Faye at "
        "SummerSlam and regained it on October 23. She used the name Alundra Blayze because Vince "
        "McMahon would not pay for Madusa, which she had trademarked.",

        "She was born in Minneapolis on February 9, 1963, trained with Eddie Sharkey and Brad "
        "Rheingans, and started in 1984 for $5 a match. As <b>Madusa</b>, short for Made in the "
        "USA, she won the AWA World Women's Championship from Candi Devine on December 27, 1987. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1988</span>'
        '<span class="pull-cap">PWI Rookie of the Year, the first woman to win it</span></span>'
        "In 1988 she managed AWA World Champion Curt Hennig, and Pro Wrestling Illustrated named "
        "her Rookie of the Year. She then signed a three-year deal with All Japan Women's, the "
        "first non-Japanese wrestler to do so. In WCW she helped Paul E. Dangerously form the "
        "Dangerous Alliance until he threw her out at Halloween Havoc 1992.",

        "In December 1995 she left the WWF for WCW while still champion. On the December 18 Monday "
        "Nitro she dropped the WWF Women's Championship belt in a trash can on live TV. She later "
        "said she regretted it and that Eric Bischoff pressured her. WWE kept her away for about "
        "20 years. In WCW she lost the 1996 Women's title tournament final to Akira Hokuto, and on "
        "December 19, 1999, at Starrcade, she pinned Evan Karagias for the Cruiserweight title. "
        "She was the first woman to hold it. She also trained Torrie Wilson, Stacy Keibler and "
        "Molly Holly at the Power Plant.",

        "She left the ring after 2000 and drove monster trucks. Her truck was named Madusa. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2005</span>'
        '<span class="pull-cap">Monster Jam World Finals racing champion, Las Vegas, the first woman to win it</span></span>'
        "She was a freestyle co-champion at the 2004 Monster Jam World Finals, in the first "
        "three-way tie, and in March 2005 she beat Dennis Anderson in Las Vegas for the World "
        "Finals racing title. WWE.com credits her with two World Finals championships.",

        "WWE inducted her into its Hall of Fame as Alundra Blayze on March 28, 2015. Natalya "
        "wheeled a trash can onto the stage, and Miceli pulled the belt out of it. She said it was "
        "back home where it belongs. She won the 24/7 Championship at Raw Reunion on July 22, "
        "2019 and sold it to Ted DiBiase. In 2024 she inducted Bull Nakano, her old rival, into "
        "the Hall of Fame. Wikipedia lists her as a producer for the National Wrestling Alliance.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["AWA", "WWF", "AJW", "WCW", "WWE"],
        promo_labels={"AWA": "AWA", "WWF": "WWF", "AJW": "Japan", "WCW": "WCW", "WWE": "WWE"},
        stats=[
            ("3&times;", "WWF Women's titles"),
            ("1&times;", "AWA Women's title"),
            ("1&times;", "WCW Cruiserweight"),
            ("1&times;", "WWE 24/7"),
            ("1999",     "First woman Cruiserweight champ"),
            ("2015",     "Hall of Fame"),
        ],
        lead=("Seventeen dated matches and title changes from 1987 to 2019, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. The 1992 match with Paul E. Dangerously is left out because sources "
              "disagree on the result. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "WWF Women's"),
            ("1&times;", "WCW Cruiserweight"),
            ("2",        "Monster Jam World Finals"),
            ("2015",     "Hall of Fame"),
        ],
        lead=("Women's titles in the AWA, Japan and the WWF, a men's division title in WCW, a "
              "novelty belt in 2019, and two championships that had nothing to do with wrestling."),
        rows=[
            dict(ic="W", name="WWF Women's Championship", count="3",
                 sub="December 13, 1993 over Heidi Lee Morgan, tournament final; lost to Bull Nakano November "
                     "20, 1994, in Japan &middot; April 3, 1995, Raw; lost to Bertha Faye at SummerSlam August "
                     "27 &middot; October 23, 1995 from Faye; stripped when she left in December 1995"),
            dict(ic="AW", name="AWA World Women's Championship", count="1",
                 sub="December 27, 1987 from Candi Devine &middot; lost to Wendi Richter November 26, 1988"),
            dict(ic="IW", name="IWA Women's Championship (All Japan Women's)", count="1",
                 sub="Early 1989, from Chigusa Nagayo; dropped back the next day"),
            dict(ic="CW", name="WCW World Cruiserweight Championship", count="1",
                 sub="Starrcade, December 19, 1999, over Evan Karagias, the first woman champion &middot; "
                     "lost to Oklahoma at Souled Out, January 16, 2000"),
            dict(ic="24", name="WWE 24/7 Championship", count="1",
                 sub="July 22, 2019, Raw Reunion, from Candice Michelle &middot; sold to Ted DiBiase"),
            dict(ic="MJ", name="Monster Jam World Finals", count="2",
                 sub="Freestyle co-champion 2004 &middot; racing champion, March 2005, Las Vegas, over "
                     "Dennis Anderson"),
            dict(ic="RY", name="PWI Rookie of the Year", count="1", sub="1988, the first woman"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2015 &middot; March 28, 2015 &middot; inducted by Natalya"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Three groups, each run by a man she worked for.",
        cards=[
            dict(era="AWA &middot; 1988",
                 name="Diamond Exchange",
                 members="Madusa; manager of Curt Hennig",
                 desc="She managed AWA World Champion Curt Hennig and joined the Diamond Exchange "
                      "stable in her PWI Rookie of the Year season."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The Dangerous Alliance",
                 members="Paul E. Dangerously, Rick Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin, Madusa",
                 desc="She helped Dangerously form the group and was Rick Rude's valet. He threw her out "
                      "at Halloween Havoc on October 25, 1992."),
            dict(era="WCW &middot; 1999",
                 name="Team Madness",
                 members="Randy Savage, Madusa, Gorgeous George, Miss Madness",
                 desc="Savage's valets on her return in April 1999. Miss Madness was Nora Greenwald, "
                      "later Molly Holly."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two names, a trademark dispute between them.",
        cards=[
            dict(mono="MM", era="AWA &middot; Japan &middot; 1984&ndash;1991", name="Madusa Miceli",
                 desc="AWA Women's Champion, Curt Hennig's manager, and the first non-Japanese wrestler "
                      "signed to All Japan Women's."),
            dict(mono="MD", era="WCW &middot; 1991&ndash;1992", name="Madusa",
                 desc="Short for Made in the USA. Rick Rude's valet in the Dangerous Alliance."),
            dict(mono="AB", era="WWF &middot; 1993&ndash;1995", name="Alundra Blayze",
                 desc="The name the WWF used because McMahon would not pay for Madusa. Three Women's "
                      "Championship reigns."),
            dict(mono="MW", era="WCW &middot; 1995&ndash;2000", name="Madusa, in WCW again",
                 desc="The trash can, Bull Nakano, Akira Hokuto, Team Madness and the Cruiserweight title."),
            dict(mono="MJ", era="Monster Jam &middot; 1999&ndash;", name="Madusa, the driver",
                 desc="A star-spangled truck with her name on it, and two World Finals titles."),
            dict(mono="HOF", era="WWE &middot; 2015&ndash;", name="Alundra Blayze, Hall of Famer",
                 desc="Inducted in 2015; Evolution in 2018; the 24/7 title in 2019."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Five dollars a match to the Hall of Fame, by way of a monster truck.",
        rows=[
            dict(year="1984", title="Debut",
                 desc="Trains with Eddie Sharkey in Minneapolis and works the independents for $5 a match."),
            dict(year="1987", title="AWA Women's Champion",
                 desc="Beats Candi Devine on December 27."),
            dict(year="1988", title="Rookie of the Year",
                 desc="Manages Curt Hennig; loses the title to Wendi Richter November 26; PWI Rookie of "
                      "the Year, the first woman."),
            dict(year="1989", title="All Japan Women's",
                 desc="Six weeks in Japan, then a three-year contract."),
            dict(year="1991", title="The Dangerous Alliance",
                 desc="Helps Paul E. Dangerously form the group in WCW."),
            dict(year="1992", title="Thrown out",
                 desc="Dangerously ejects her at Halloween Havoc on October 25."),
            dict(year="1993", title="Alundra Blayze",
                 desc="Wins the revived WWF Women's title over Heidi Lee Morgan on December 13."),
            dict(year="1994", title="Bull Nakano",
                 desc="Beats Nakano at SummerSlam, loses the title to her in Japan on November 20."),
            dict(year="1995", title="Two more reigns, then the trash can",
                 desc="Regains the title April 3 and October 23; jumps to WCW and drops the belt in a "
                      "trash can on Nitro December 18."),
            dict(year="1996", title="WCW Women's tournament",
                 desc="Beats Nakano at Hog Wild August 10; loses the tournament final to Akira Hokuto at "
                      "Starrcade December 29."),
            dict(year="1997", title="Title vs career",
                 desc="Loses to Hokuto at The Great American Bash June 15, then a long break."),
            dict(year="1999", title="Cruiserweight champion",
                 desc="Team Madness in April; first woman to win the WCW Cruiserweight title, at Starrcade "
                      "December 19. Starts in monster trucks."),
            dict(year="2000", title="Last WCW matches",
                 desc="Loses the Cruiserweight title January 16; a scaffold mixed tag at Fall Brawl "
                      "September 17."),
            dict(year="2005", title="Monster Jam champion",
                 desc="Wins the World Finals racing title in Las Vegas in March, a year after a freestyle "
                      "co-championship."),
            dict(year="2015", title="Hall of Fame",
                 desc="Inducted March 28 by Natalya; takes the belt back out of a trash can."),
            dict(year="2019", title="24/7 champion",
                 desc="Wins it at Raw Reunion July 22 and sells it to Ted DiBiase."),
            dict(year="2024", title="Inducts Bull Nakano",
                 desc="Presents her old rival to the WWE Hall of Fame."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Her best opponents came from Japan.",
        cards=[
            dict(name="Bull Nakano",
                 desc="Blayze beat her at SummerSlam 1994, lost the title to her in Japan that November, "
                      "won it back on Raw in April 1995, and beat her again in WCW at Hog Wild 1996. In "
                      "2024 she inducted Nakano into the Hall of Fame."),
            dict(name="Bertha Faye",
                 desc="Broke Blayze's nose after the April 1995 title win, took the title at SummerSlam "
                      "1995 and lost it back on October 23."),
            dict(name="Akira Hokuto",
                 desc="Beat her in the 1996 WCW Women's title tournament final and again in a title vs "
                      "career match on June 15, 1997."),
            dict(name="Sensational Sherri", slug="sensational-sherri",
                 desc="An AWA feud from 1986. In WCW she attacked Sherri at her wedding in 1996 and "
                      "beat her on Thunder in January 2000."),
            dict(name="Wendi Richter", slug="wendi-richter",
                 desc="Took the AWA Women's title from her on November 26, 1988."),
            dict(name="Paul E. Dangerously", slug="paul-heyman",
                 desc="Her Dangerous Alliance boss, who threw her out in October 1992 and faced her at "
                      "Clash of the Champions XXI that November."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Monster Trucks",
        lead="Films, a record, a documentary and a truck with her name on it.",
        rows=[
            dict(when="1995", title="Films", kind="Film",
                 desc="Shootfighter II, Death Match and Intersanction II."),
            dict(when="Japan", title="Who's Madusa", kind="Music",
                 desc="A Japanese-language CD."),
            dict(when="1999&ndash;", title="Monster Jam", kind="Racing",
                 desc="Drove her own truck, Madusa; 2004 freestyle co-champion and 2005 racing champion at "
                      "the World Finals."),
            dict(when="2017", title="TrailBlayzer", kind="Film",
                 desc="WWE Network documentary on her wrestling and monster truck careers, September 2017."),
            dict(when="Games", title="Video games", kind="Game",
                 desc="WCW Nitro, WCW Backstage Assault, WWE 2K16 through 2K19, and WWE 2K25."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st", "Woman PWI Rookie of the Year"),
            ("1st", "Woman WCW Cruiserweight champ"),
            ("1st", "Woman Monster Jam racing champ"),
        ],
        rows=[
            dict(name="First woman to win PWI Rookie of the Year",
                 sub="1988, the year after her AWA Women's title win."),
            dict(name="First non-Japanese wrestler signed by All Japan Women's",
                 sub="A three-year contract after her 1989 tour."),
            dict(name="Three WWF Women's Championship reigns in two years",
                 sub="December 1993 to December 1995."),
            dict(name="First woman to hold the WCW Cruiserweight title",
                 sub="Starrcade, December 19, 1999, over Evan Karagias."),
            dict(name="First woman to win the Monster Jam World Finals racing title",
                 sub="March 2005, Las Vegas, over Dennis Anderson."),
            dict(name="Second woman to hold both the Women's and 24/7 titles",
                 sub="July 22, 2019, Raw Reunion."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography (Madusa)", href="https://en.wikipedia.org/wiki/Madusa"),
        dict(k="WWE.com", v="Hall of Fame Class of 2015 announcement",
             href="https://wwe.com/classics/wwe-hall-of-fame/alundra-blayze-wwe-hall-of-fame-class-2015"),
        dict(k="Fightful", v="Alundra Blayze news tag", href="https://www.fightful.com/tag/alundra-blayze/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/alundra-blayze.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Are Alundra Blayze and Madusa the same person?",
            a="Yes. Debrah Miceli wrestled as Madusa in the AWA, Japan and WCW, and as Alundra Blayze "
              "in the WWF from 1993 to 1995. She also drives monster trucks as Madusa.",
            q_ld="Are Alundra Blayze and Madusa the same person?",
            a_ld="Yes. Debrah Miceli wrestled as Madusa in the AWA, in Japan and in WCW, and as Alundra "
                 "Blayze in the WWF from 1993 to 1995."),
        dict(
            q="Why did she wrestle as Alundra Blayze in the WWF?",
            a="She had trademarked the name Madusa, and Vince McMahon would not pay to use it.",
            q_ld="Why did Madusa wrestle as Alundra Blayze in the WWF?",
            a_ld="Debrah Miceli had trademarked the name Madusa, and Vince McMahon would not pay to use "
                 "it, so the WWF named her Alundra Blayze."),
        dict(
            q="Why did Madusa throw the WWF Women's title in the trash?",
            a="She had left the WWF for WCW while still champion. On the December 18, 1995 Monday Nitro "
              "she dropped the belt in a trash can on live TV. She later said she regretted it and that "
              "Eric Bischoff pressured her into it.",
            q_ld="Why did Madusa throw the WWF Women's Championship in the trash?",
            a_ld="After leaving the WWF for WCW in December 1995, Madusa threw the WWF Women's "
                 "Championship belt in a trash can on WCW Monday Nitro on December 18, 1995. She later "
                 "said she regretted it and that Eric Bischoff had pressured her."),
        dict(
            q="How many times was Alundra Blayze WWF Women's Champion?",
            a="Three. She won it on December 13, 1993, April 3, 1995 and October 23, 1995.",
            q_ld="How many times was Alundra Blayze WWF Women's Champion?",
            a_ld="Alundra Blayze won the WWF Women's Championship three times: December 13, 1993, April "
                 "3, 1995 and October 23, 1995."),
        dict(
            q="Was Madusa the first woman to hold the WCW Cruiserweight Championship?",
            a="Yes. She pinned Evan Karagias at Starrcade on December 19, 1999, and lost the title to "
              "Oklahoma at Souled Out on January 16, 2000.",
            q_ld="Was Madusa the first woman to win the WCW Cruiserweight Championship?",
            a_ld="Yes. Madusa became the first woman to hold the WCW World Cruiserweight Championship by "
                 "beating Evan Karagias at Starrcade on December 19, 1999."),
        dict(
            q="Did Madusa drive monster trucks?",
            a="Yes, from 1999, in her own truck named Madusa. She was a freestyle co-champion at the "
              "2004 Monster Jam World Finals and won the racing title in March 2005, the first woman to "
              "do so.",
            q_ld="Did Madusa drive monster trucks?",
            a_ld="Yes. Debrah Miceli drove a monster truck named Madusa from 1999. She was a freestyle "
                 "co-champion at the 2004 Monster Jam World Finals and won the World Finals racing "
                 "championship in 2005, the first woman to do so."),
        dict(
            q="When was Alundra Blayze inducted into the WWE Hall of Fame?",
            a="March 28, 2015, as part of the Class of 2015. Natalya inducted her and wheeled out a "
              "trash can, and Blayze pulled the old belt out of it.",
            q_ld="When was Alundra Blayze inducted into the WWE Hall of Fame?",
            a_ld="Alundra Blayze was inducted into the WWE Hall of Fame on March 28, 2015, by Natalya, "
                 "as part of the Class of 2015."),
        dict(
            q="Who did Madusa train?",
            a="At the WCW Power Plant she trained Torrie Wilson, Stacy Keibler and Nora Greenwald, who "
              "became Molly Holly.",
            q_ld="Who did Madusa train at the WCW Power Plant?",
            a_ld="Madusa trained Torrie Wilson, Stacy Keibler and Nora Greenwald (Molly Holly) at the "
                 "WCW Power Plant."),
        dict(
            q="Did Alundra Blayze win the 24/7 Championship?",
            a="Yes, at Raw Reunion on July 22, 2019, from Candice Michelle. She sold it to Ted DiBiase "
              "that night.",
            q_ld="Did Alundra Blayze win the WWE 24/7 Championship?",
            a_ld="Yes. Alundra Blayze won the WWE 24/7 Championship from Candice Michelle at Raw Reunion "
                 "on July 22, 2019, then sold it to Ted DiBiase."),
        dict(
            q="What is Alundra Blayze doing now?",
            a="She is retired from the ring. Wikipedia lists her as a producer for the National Wrestling "
              "Alliance. In 2024 she inducted Bull Nakano into the WWE Hall of Fame.",
            q_ld="What is Alundra Blayze doing now?",
            a_ld="As of November 30, 2026, Alundra Blayze is retired from wrestling. Wikipedia lists her "
                 "as a producer for the National Wrestling Alliance, and she inducted Bull Nakano into "
                 "the WWE Hall of Fame in 2024."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Debrah Miceli"),
        dict(label="Born", value="February 9, 1963", sub="Minneapolis, Minnesota &middot; age 63"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="150 lb", sub="68 kg &middot; as billed"),
        dict(label="Trained by", value="Eddie Sharkey &middot; Brad Rheingans"),
        dict(label="Debut", value="1984"),
        dict(label="Last match", value="September 17, 2000", sub="Fall Brawl, mixed tag scaffold match"),
        dict(label="Hall of Fame", value="Class of 2015", sub="inducted by Natalya"),
        dict(label="Also known as", value="Madusa &middot; Madusa Miceli"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-02-09",
    bornplace="Minneapolis, Minnesota, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=68,
    ld=dict(
        alternateName=["Madusa", "Madusa Miceli", "Debrah Miceli"],
        award=["WWF Women's Championship (3 reigns, 1993-1995)",
               "AWA World Women's Championship (1 reign, 1987-1988)",
               "WCW World Cruiserweight Championship (1 reign, 1999-2000)",
               "WWE 24/7 Championship (1 reign, 2019)",
               "Monster Jam World Finals Racing Champion (2005)",
               "PWI Rookie of the Year (1988)",
               "WWE Hall of Fame (Class of 2015)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "AWA", "Monster truck racing"],
        description="Alundra Blayze (Debrah Miceli), also known as Madusa, is an American retired "
                    "professional wrestler and monster truck driver. She won the AWA World Women's "
                    "Championship in 1987, was PWI Rookie of the Year in 1988, held the WWF Women's "
                    "Championship three times between 1993 and 1995, and became the first woman to hold "
                    "the WCW Cruiserweight Championship in 1999. She won the Monster Jam World Finals "
                    "racing championship in 2005 and was inducted into the WWE Hall of Fame in 2015.",
        sameAs=["https://en.wikipedia.org/wiki/Madusa"],
    ),
)
