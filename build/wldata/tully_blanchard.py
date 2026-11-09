# -*- coding: utf-8 -*-
"""Tully Blanchard - dossier data.

Compiled November 9, 2026, from data/tully-blanchard.md (every fact there carries
a URL). New page: there was no old Wrestle Lore page to harvest. He is alive and
retired. His last match was March 3, 2021 on AEW Dynamite, and he confirmed on
January 10, 2023 that he had left AEW and ROH and was "probably done." The latest
item found on November 9, 2026 is the April 2026 report of his third marriage.

Deliberate omissions:
  * No career win-loss total. None was verified (Cagematch is JS-gated).
  * No Signature section. Only one Meltzer-rated match (WarGames, July 4, 1987,
    a loss) was verified, and no match page exists for it on disk.
  * No walk-out band. No entrance theme was confirmed in an opened source.
  * No social links. No official X or Instagram account was verified (the
    Instagram marriage post is reported second-hand).
  * Undated bouts stay in the prose, not the record table: the 1984 TV title
    win over Mark Youngblood, the 1987 and 1988 Crockett Cup finals (partners
    unverified), Slamboree 1994 with Terry Funk, the January 1995 ECW draw with
    Shane Douglas, and the October 1998 Brotherhood title win.
"""

ROWS = [
    # ---- Southwest Championship Wrestling
    dict(result="W", date="1979-01-12", promo="SCW",
         event="SCW, San Antonio", opponent="Dale Valentine",
         stip="Title change, two days after an earlier switch", title="SCW Southwest Television"),
    dict(result="W", date="1983-01-03", promo="SCW",
         event="SCW", opponent="Bob Sweetan",
         stip="Tournament final", title="SCW Southwest Heavyweight"),
    dict(result="W", date="1983-06-13", promo="SCW",
         event="SCW", opponent="Bob Sweetan",
         stip="Title change, his last SCW singles title", title="SCW Southwest Heavyweight"),
    # ---- Jim Crockett Promotions
    dict(result="W", date="1984-11-22", promo="JCP", landmark=True,
         event="Starrcade 1984", opponent="Ricky Steamboat",
         stip="Title defense", title="NWA Television"),
    dict(result="L", date="1985-03-16", promo="JCP",
         event="Greensboro", opponent="Dusty Rhodes",
         stip="Ends a 353-day reign", title="NWA Television"),
    dict(result="W", date="1985-04-28", promo="JCP",
         event="Charlotte", opponent="Dusty Rhodes",
         stip="Regains the title", title="NWA Television"),
    dict(result="L", date="1985-07-06", promo="JCP", landmark=True,
         event="Great American Bash 1985", opponent="Dusty Rhodes",
         stip="Steel cage; Baby Doll sent to Rhodes for 30 days", title="NWA Television"),
    dict(result="W", date="1985-07-21", promo="JCP", landmark=True,
         event="House show, Charlotte", opponent="Magnum T.A.",
         stip="Baby Doll, dressed as a security guard, slipped him a foreign object",
         title="NWA United States Heavyweight"),
    dict(result="L", date="1985-11-28", promo="JCP", landmark=True,
         event="Starrcade 1985", opponent="Magnum T.A.",
         stip="I Quit, steel cage; ends a 130-day reign", title="NWA United States Heavyweight"),
    dict(result="W", date="1986-11-27", promo="JCP", landmark=True,
         event="Starrcade 1986", opponent="Dusty Rhodes",
         stip="First blood; third TV title reign", title="NWA Television"),
    dict(result="L", date="1987-07-04", promo="JCP", type="tag", landmark=True,
         event="Great American Bash 1987, Omni", opponent="The Super Powers & The Road Warriors",
         stip="The first WarGames, for the Four Horsemen; Meltzer five stars", title=""),
    dict(result="L", date="1987-07-18", promo="JCP",
         event="Great American Bash 1987, Charlotte", opponent="Dusty Rhodes",
         stip="$100,000 anything-goes match", title=""),
    dict(result="L", date="1987-08-17", promo="JCP",
         event="Fayetteville", opponent="Nikita Koloff",
         stip="Title change; date single-source", title="NWA Television"),
    dict(result="W", date="1987-09-29", promo="JCP", type="tag", landmark=True,
         event="TV taping, Misenheimer", opponent="Rock 'n' Roll Express",
         stip="With Arn Anderson; the Midnight Express hurt Ricky Morton first",
         title="NWA World Tag Team"),
    dict(result="W", date="1987-11-26", promo="JCP", type="tag",
         event="Starrcade 1987", opponent="The Road Warriors",
         stip="With Arn Anderson; decision reversed to a DQ win, titles kept",
         title="NWA World Tag Team"),
    dict(result="L", date="1988-03-27", promo="JCP", type="tag",
         event="Clash of the Champions I", opponent="Lex Luger & Barry Windham",
         stip="With Arn Anderson; ends a 180-day reign", title="NWA World Tag Team"),
    dict(result="W", date="1988-04-20", promo="JCP", type="tag",
         event="Jacksonville", opponent="Lex Luger & Barry Windham",
         stip="With Arn Anderson; Windham turned on Luger", title="NWA World Tag Team"),
    dict(result="L", date="1988-09-10", promo="JCP", type="tag",
         event="House show, Philadelphia", opponent="The Midnight Express",
         stip="With Arn Anderson; dropped the belts on the way out of JCP", title="NWA World Tag Team"),
    # ---- WWF
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series 1988", opponent="Ten-team elimination field",
         stip="The Brain Busters' team lost", title=""),
    dict(result="L", date="1989-01-15", promo="WWF",
         event="Royal Rumble 1989", opponent="The 1989 Rumble field",
         stip="Entered 16th or 17th with Arn Anderson; both eliminated by Hulk Hogan", title=""),
    dict(result="W", date="1989-04-02", promo="WWF", type="tag", landmark=True,
         event="WrestleMania V", opponent="Strike Force",
         stip="With Arn Anderson; Rick Martel walked out on Tito Santana; 9:17", title=""),
    dict(result="W", date="1989-04-25", promo="WWF", type="tag",
         event="Saturday Night's Main Event XXI", opponent="Demolition",
         stip="With Arn Anderson; DQ, 9:15, no title change", title=""),
    dict(result="W", date="1989-07-18", promo="WWF", type="tag", landmark=True,
         event="Saturday Night's Main Event XXII", opponent="Demolition",
         stip="With Arn Anderson; two out of three falls, 12:33; ends Demolition's 478-day reign",
         title="WWF Tag Team"),
    dict(result="W", date="1989-08-28", promo="WWF", type="tag", landmark=True,
         event="SummerSlam 1989", opponent="The Hart Foundation",
         stip="With Arn Anderson; non-title, 16:23", title=""),
    dict(result="L", date="1989-10-02", promo="WWF", type="tag",
         event="Superstars taping", opponent="Demolition",
         stip="With Arn Anderson; titles change hands", title="WWF Tag Team"),
    dict(result="L", date="1989-11-25", promo="WWF", type="tag",
         event="Saturday Night's Main Event XXIV", opponent="The Rockers",
         stip="With Arn Anderson; two out of three falls; air date; his last WWF match", title=""),
    # ---- AWA, NWA and indies
    dict(result="W", date="1990-04-08", promo="AWA",
         event="SuperClash IV", opponent="Tommy Jammer",
         stip="Singles", title=""),
    dict(result="W", date="1998-09-12", promo="NWA", type="tag",
         event="NWA", opponent="The Border Patrol",
         stip="With Barry Windham", title="NWA World Tag Team"),
    dict(result="W", date="1999-10-10", promo="IND",
         event="Heroes of Wrestling", opponent="Stan Lane",
         stip="Singles", title=""),
    dict(result="L", date="2005-01-29", promo="IND",
         event="WrestleReunion", opponent="Jeff Jarrett",
         stip="Singles", title=""),
    dict(result="L", date="2007-08-10", promo="NWA",
         event="NWA Legends Fanfest, Charlotte", opponent="Dustin Rhodes",
         stip="Singles", title=""),
    # ---- AEW
    dict(result="W", date="2021-03-03", promo="AEW", type="tag", landmark=True,
         event="AEW Dynamite, The Crossroads", opponent="Jurassic Express",
         stip="With FTR, J.J. Dillon in the corner; his first match in 14 years and his last",
         title=""),
]

DATA = dict(
    slug="tully-blanchard",
    name="Tully Blanchard",
    realname="Tully Arthur Blanchard",
    epithet="The Brain Buster",
    hook="Record, Titles & the Horsemen",
    art="tully-blanchard",

    meta_desc=("Tully Blanchard: Joe Blanchard's son out of Southwest Championship Wrestling, "
               "three-time NWA TV champion, US champion, the Starrcade 1985 I Quit cage match with "
               "Magnum T.A., a founding Four Horseman, WWF tag champion with Arn Anderson, 2012 "
               "Hall of Famer. Full sourced record."),
    og_desc=("The Horseman who did the dirty work: the TV title wars with Dusty Rhodes, the I Quit "
             "cage, the Brain Busters ending Demolition's 478-day reign, the ministry, and FTR in "
             "AEW, all sourced."),
    tw_desc="Tully Blanchard: the I Quit cage, the Four Horsemen, the Brain Busters, and FTR's manager forty years later.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1975",
    height_imp="5&#8242;10&#8243;",
    weight_lb="225",
    vitals_tagline="Four Horseman &middot; Brain Buster",
    support_note="Merch &middot; Cameo &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Legends gear", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="4H", title="The Four Horsemen", sub="Hall of Fame profile · WWE.com",
             tag="Visit", href="https://www.wwe.com/superstars/the-four-horsemen"),
        dict(ic="TB", title="Personal video", sub="Cameo", tag="Book",
             href="https://www.cameo.com/tullyblanchard"),
        dict(ic="HOF", title="Hall of Fame 2012", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2012)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2012 &middot; Four Horseman &middot; Brain Buster &middot; the I Quit cage",
    hero_tag="Calgary, Alberta &middot; billed from San Antonio, Texas &middot; <em>SCW &middot; "
             "Jim Crockett Promotions &middot; WWF &middot; NWA &middot; AEW &middot; 1975&ndash;2021</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer, prison minister",
    now_tail=(" &middot; last match March 3, 2021 beside FTR; out of AEW and ROH since 2022 and "
              "&ldquo;probably done,&rdquo; he said in January 2023; married for a third time in "
              "April 2026"),
    hstats=[
        dict(value="3",    x=True,  label="NWA TV Title Reigns"),
        dict(value="2",    x=True,  label="NWA World Tag Reigns"),
        dict(value="478",  x=False, label="Day Reign the Busters Ended"),
        dict(value="2012", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From his father's San Antonio territory to the Horsemen and back to the corner",
    vlabel="Est. 1975 &middot; San Antonio, Texas",
    mono="TB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Tully Blanchard</b> was the Four Horseman who did not need the belt to be the "
        "problem. Ric Flair held the world title, Arn Anderson held the door, and Blanchard held "
        "whatever was left: the NWA Television Championship three times, the NWA United States "
        "Championship once, and the NWA World tag titles twice with Anderson. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">353</span>'
        '<span class="pull-cap">days in his first TV title reign, 1984&ndash;1985</span></span>'
        "He was 5 feet 10 and 225 pounds as billed, and he worked like a man who knew it. The "
        "slingshot suplex, the piledriver and a short, sour promo carried him through a decade "
        "of feuds with bigger men. On November 28, 1985, at Starrcade, he lost the US title to "
        "Magnum T.A. in an &ldquo;I Quit&rdquo; match inside a steel cage, after Magnum drove a "
        "piece of a broken chair into his already bleeding forehead.",

        "He was born Tully Arthur Blanchard in Calgary on January 22, 1954, the son of Joe "
        "Blanchard, the wrestler who ran Southwest Championship Wrestling out of San Antonio. "
        "He played quarterback at West Texas State alongside Tito Santana and Ted DiBiase, then "
        "debuted in his father's promotion in 1975, trained by Joe and José Lothario. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">SCW Southwest Television and Heavyweight title reigns, 1978&ndash;1983</span></span>'
        "He began as a babyface teaming with his father against the Funks. As a heel he formed "
        "the Dynamic Duo with Gino Hernandez and won the Texas All-Star USA tag titles five "
        "times. He arrived in Jim Crockett Promotions in March 1984 and won the TV title from "
        "Mark Youngblood. With Baby Doll as his valet from February 1985 he traded that belt "
        "with Dusty Rhodes for two years.",

        "In early 1986 he joined Flair and Ole and Arn Anderson in the Four Horsemen, with J.J. "
        "Dillon as manager. He took the TV title from Rhodes in a first blood match at Starrcade "
        "1986 and the NWA World tag titles with Anderson on September 29, 1987. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">478</span>'
        '<span class="pull-cap">days of Demolition&rsquo;s first WWF tag title reign, ended by the Brain Busters on July 18, 1989</span></span>'
        "In September 1988, after a pay dispute with Rhodes, he and Anderson left for the WWF. "
        "Bobby Heenan named them the Brain Busters. They beat Strike Force at WrestleMania V and "
        "took the WWF Tag Team Championship from Demolition, becoming the first team to hold "
        "both the WWF and NWA World tag titles. In late 1989 Blanchard failed a drug test for "
        "cocaine. The WWF run ended, and WCW's Jim Herd withdrew an offer. On November 13, 1989 "
        "he became a born-again Christian.",

        "A few things are often printed wrong. The Brain Busters did not win the WWF tag titles "
        "at Saturday Night's Main Event XXI in April 1989. They beat Demolition by "
        "disqualification there, and a disqualification does not change a title. The change "
        "came on July 18, 1989. The I Quit cage match was for the United States title, not the "
        "TV title. Sources split on when the Horsemen formed: Anderson named them on Crockett TV "
        "in 1985, while Wikipedia dates the group to early 1986. And Tully Blanchard Enterprises "
        "was his 2022 Ring of Honor stable of Brian Cage and the Gates of Agony. It was not FTR, "
        "whom he managed separately in AEW.",

        "He spent most of the next three decades as a minister, running a prison ministry and "
        "joining the International Network of Prison Ministries' advisory board in 2010. He "
        "wrestled when it suited him: the AWA in 1990, ECW in 1995, and an NWA tag title with "
        "Barry Windham in 1998. In 1993 he turned down WCW's offer to re-form the Horsemen. The "
        "Horsemen entered the WWE Hall of Fame on March 31, 2012. In 2019 AEW brought him back "
        "as Shawn Spears's advisor. He then managed FTR to the AEW World Tag Team Championship "
        "in 2020 and wrestled beside them on March 3, 2021, his first match in 14 years. FTR "
        "fired him in March 2022, ROH's Prince Nana bought his stable that July, and in January "
        "2023 he said he was &ldquo;probably done.&rdquo; His daughter Tessa Blanchard wrestles.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["SCW", "JCP", "WWF", "AWA", "NWA", "IND", "AEW"],
        promo_labels={"SCW": "Southwest", "JCP": "Crockett / NWA", "WWF": "WWF", "AWA": "AWA",
                      "NWA": "NWA (1998&ndash;)", "IND": "Indies", "AEW": "AEW"},
        stats=[
            ("3&times;", "NWA TV titles"),
            ("1&times;", "NWA US title"),
            ("2&times;", "NWA World Tag"),
            ("1&times;", "WWF Tag title"),
            ("1985",     "I Quit cage"),
            ("2021",     "Last match"),
        ],
        lead=("Thirty-two documented bouts and title changes from 1979 to 2021, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Undated matches, such as the 1984 TV title win over Mark Youngblood "
              "and the 1995 ECW draw with Shane Douglas, are in the career timeline instead. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "NWA Television"),
            ("1&times;", "NWA United States"),
            ("2&times;", "NWA World Tag (JCP)"),
            ("2012",     "Hall of Fame"),
        ],
        lead=("No world title. He was a secondary-belt champion in the years when the secondary "
              "belts in Crockett territory mattered, and a tag champion in two companies with the "
              "same partner."),
        rows=[
            dict(ic="TV", name="NWA Television Championship", count="3",
                 sub="1984, from Mark Youngblood, held 353 days until Dusty Rhodes won it March 16, "
                     "1985 &middot; April 28, 1985, from Rhodes; lost to Rhodes in a cage at the "
                     "Great American Bash, July 6, 1985 &middot; November 27, 1986, from Rhodes at "
                     "Starrcade, first blood; lost to Nikita Koloff, dated August 17, 1987 by one source"),
            dict(ic="US", name="NWA United States Heavyweight Championship", count="1",
                 sub="July 21, 1985, Charlotte, from Magnum T.A. &middot; <b>130 days</b> &middot; "
                     "lost to Magnum in the I Quit cage match at Starrcade, November 28, 1985"),
            dict(ic="NT", name="NWA National Heavyweight Championship", count="1",
                 sub="Won March 1986 &middot; lost to Wahoo McDaniel in August 1986"),
            dict(ic="T", name="NWA World Tag Team Championship (Crockett)", count="2",
                 sub="With Arn Anderson &middot; September 29, 1987, over the Rock 'n' Roll Express, "
                     "180 days, lost to Lex Luger and Barry Windham at Clash I &middot; April 20, "
                     "1988, back from Luger and Windham, 143 days, lost to the Midnight Express "
                     "September 10, 1988"),
            dict(ic="W", name="WWF Tag Team Championship", count="1",
                 sub="The Brain Busters with Arn Anderson &middot; July 18, 1989, Saturday Night&rsquo;s "
                     "Main Event XXII taping, from Demolition, two out of three falls &middot; lost "
                     "back to Demolition October 2, 1989"),
            dict(ic="T", name="NWA World Tag Team Championship (1998)", count="1",
                 sub="With Barry Windham, September 12, 1998, over the Border Patrol &middot; Wikipedia "
                     "also credits a win with Tom Prichard as The Brotherhood in October 1998"),
            dict(ic="SW", name="SCW Southwest Television / Heavyweight Championship", count="7",
                 sub="1978&ndash;1983 in his father&rsquo;s promotion &middot; the TV title was renamed "
                     "Heavyweight in February 1979"),
            dict(ic="DD", name="Texas All-Star USA Tag Team Championship", count="5",
                 sub="With Gino Hernandez as the Dynamic Duo, early 1980s &middot; plus one SCW World "
                     "Tag Team title reign"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2012 with the Four Horsemen &middot; March 31, 2012, Miami, inducted by "
                     "Dusty Rhodes"),
            dict(ic="NWA", name="NWA Hall of Fame", count="1", sub="2009"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Always the second man in, always the first one cheating.",
        cards=[
            dict(era="SCW &middot; early 1980s",
                 name="The Dynamic Duo",
                 members="Tully Blanchard, Gino Hernandez",
                 desc="His heel team in his father's San Antonio promotion. Five Texas All-Star USA "
                      "tag title reigns and one SCW World tag reign. He said in 2022 that FTR "
                      "reminded him more of this team than of the Brain Busters."),
            dict(era="JCP &middot; 1986&ndash;1988",
                 name="The Four Horsemen",
                 members="Ric Flair, Arn Anderson, Ole Anderson, Tully Blanchard; J.J. Dillon; later Lex Luger and Barry Windham",
                 desc="Crockett's top heel group. Blanchard was a founding "
                      "member and stayed until September 1988. The four entered the WWE Hall of "
                      "Fame together in 2012."),
            dict(era="WWF &middot; 1988&ndash;1989",
                 name="The Brain Busters",
                 members="Tully Blanchard, Arn Anderson; managed by Bobby Heenan",
                 desc="One WWF Tag Team Championship reign, won from Demolition on July 18, 1989. "
                      "PWI's Tag Team of the Year for 1989. The team ended when Blanchard failed a "
                      "drug test that fall."),
            dict(era="AEW &middot; 2020&ndash;2022",
                 name="FTR and The Pinnacle",
                 members="Manager of Cash Wheeler and Dax Harwood; with Shawn Spears and MJF",
                 desc="He aligned with FTR on August 22, 2020, and they won the AEW World Tag Team "
                      "Championship at All Out that September. The group joined MJF's Pinnacle on "
                      "March 10, 2021. FTR fired him on March 9, 2022."),
            dict(era="ROH &middot; 2022",
                 name="Tully Blanchard Enterprises",
                 members="Brian Cage, the Gates of Agony (Toa Liona, Kaun)",
                 desc="His Ring of Honor stable, introduced in April 2022. Prince Nana announced he "
                      "had bought it at Death Before Dishonor on July 23, 2022, and Blanchard left "
                      "AEW and ROH."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of fifty years. The cornerman never changed.",
        cards=[
            dict(mono="SW", era="SCW &middot; 1975&ndash;1983", name="The promoter's son",
                 desc="Debuted in his father's territory, worked production and creative there, "
                      "and teamed with Joe against the Funks before turning heel. Wikipedia also "
                      "lists the names The Midnight Stallion and The Outlaw, without dates."),
            dict(mono="TV", era="JCP &middot; 1984&ndash;1985", name="The TV champion with Baby Doll",
                 desc="The cheating champion with a valet who passed him the foreign object. He "
                      "fired and slapped her on TV after Starrcade 1985."),
            dict(mono="4H", era="JCP &middot; 1986&ndash;1988", name="The Horseman",
                 desc="J.J. Dillon's client and Arn Anderson's partner. The fourth man in a "
                      "group built around Ric Flair's world title."),
            dict(mono="BB", era="WWF &middot; 1988&ndash;1989", name="The Brain Buster",
                 desc="Heenan's tag team. A WrestleMania win, a WWF tag title and a SummerSlam "
                      "win over the Hart Foundation in one year."),
            dict(mono="PM", era="1989&ndash;present", name="The minister",
                 desc="Born-again on November 13, 1989. A prison ministry and a seat on the "
                      "International Network of Prison Ministries' advisory board from 2010."),
            dict(mono="AE", era="AEW / ROH &middot; 2019&ndash;2022", name="The advisor",
                 desc="Shawn Spears's advisor, then FTR's manager, then the boss of Tully Blanchard "
                      "Enterprises. He handed Spears a black glove on June 3, 2020."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="San Antonio to Charlotte to Stamford, then the long way back to ringside.",
        rows=[
            dict(year="1975", title="Debut in SCW",
                 desc="Trained by his father Joe Blanchard and José Lothario, he starts in "
                      "Southwest Championship Wrestling."),
            dict(year="1978", title="Southwest champion",
                 desc="The first of seven SCW TV and Heavyweight title reigns through 1983, and "
                      "later the Dynamic Duo with Gino Hernandez."),
            dict(year="1984", title="Into Crockett country",
                 desc="Joins Jim Crockett Promotions in March, wins the TV title from Mark "
                      "Youngblood, and beats Ricky Steamboat at Starrcade on November 22."),
            dict(year="1985", title="Dusty, Magnum and the cage",
                 desc="Trades the TV title with Dusty Rhodes, takes the US title from Magnum T.A. "
                      "on July 21, and loses it in the I Quit cage match at Starrcade on "
                      "November 28. J.J. Dillon becomes his manager."),
            dict(year="1986", title="The Four Horsemen",
                 desc="Joins Flair and the Andersons. Holds the National title from March to "
                      "August, and wins the TV title back at Starrcade in a first blood match."),
            dict(year="1987", title="WarGames and the tag titles",
                 desc="Loses the first WarGames on July 4. Wins the NWA World tag titles with Arn "
                      "Anderson on September 29."),
            dict(year="1988", title="Out of JCP",
                 desc="Loses and regains the tag titles in March and April, drops them to the "
                      "Midnight Express on September 10 after a pay dispute with Rhodes, and "
                      "debuts in the WWF in October as a Brain Buster."),
            dict(year="1989", title="WWF tag champion, then out",
                 desc="Beats Strike Force at WrestleMania V, takes the titles from Demolition on "
                      "July 18, and beats the Hart Foundation at SummerSlam. A failed drug test "
                      "ends the run. He becomes a born-again Christian on November 13."),
            dict(year="1990", title="AWA",
                 desc="Wrestles in the AWA from March to May and beats Tommy Jammer at SuperClash "
                      "IV on April 8."),
            dict(year="1995", title="ECW",
                 desc="Draws with Shane Douglas in January and loses rematches in February and "
                      "March."),
            dict(year="1998", title="NWA tag champion again",
                 desc="Wins the NWA World tag titles with Barry Windham on September 12, and with "
                      "Tom Prichard as The Brotherhood in October."),
            dict(year="2005", title="Producer and occasional match",
                 desc="Briefly a WWE producer in the mid-2000s. Loses to Jeff Jarrett at "
                      "WrestleReunion on January 29, 2005 and to Dustin Rhodes in 2007."),
            dict(year="2012", title="Hall of Fame",
                 desc="Inducted with the Four Horsemen on March 31 in Miami. Dusty Rhodes inducts "
                      "them. The NWA Hall of Fame had taken him in 2009."),
            dict(year="2019", title="AEW",
                 desc="Appears on Road to All Out on July 17 and becomes Shawn Spears's advisor."),
            dict(year="2020", title="FTR's manager",
                 desc="Aligns with FTR on August 22. They win the AEW World Tag Team Championship "
                      "from Kenny Omega and Hangman Page on September 5."),
            dict(year="2021", title="One more match",
                 desc="Teams with FTR to beat Jurassic Express on March 3, his first match in 14 "
                      "years. Joins The Pinnacle on March 10."),
            dict(year="2022", title="Fired, sold, gone",
                 desc="FTR fire him on March 9. Tully Blanchard Enterprises debuts in ROH in April "
                      "and is bought by Prince Nana on July 23. He leaves AEW and ROH."),
            dict(year="2023", title="Probably done",
                 desc="Confirms on January 10 that he is out of AEW and ROH and says he turned down "
                      "a spot in Ricky Steamboat's comeback match."),
            dict(year="2026", title="Married again",
                 desc="Announces his third marriage on Instagram, reported April 2. Nothing newer "
                      "was found as of November 9."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he cheated, and the men who made him pay.",
        cards=[
            dict(name="Dusty Rhodes",
                 desc="The TV title went back and forth between them from March 1985 to November "
                      "1986: a loss in Greensboro, a win in Charlotte, a cage loss at the 1985 Bash, "
                      "and a first blood win at Starrcade 1986. Rhodes also won a $100,000 "
                      "anything-goes match on July 18, 1987."),
            dict(name="Magnum T.A.",
                 desc="Blanchard stole the US title from him on July 21, 1985 with Baby Doll's "
                      "help. Magnum took it back at Starrcade on November 28 in an I Quit "
                      "match inside a steel cage."),
            dict(name="Ricky Steamboat",
                 desc="Blanchard beat him at Starrcade 1984 to keep the TV title. In 2022 he was "
                      "asked to take part in Steamboat's comeback match and declined."),
            dict(name="The Rock 'n' Roll Express",
                 desc="The team he and Arn Anderson beat for the NWA World tag titles on September "
                      "29, 1987, after the Midnight Express hurt Ricky Morton on the way to the ring."),
            dict(name="Lex Luger",
                 desc="His replacement-era Horseman partner turned opponent. Luger and Barry "
                      "Windham took the tag titles at Clash of the Champions I. The Horsemen got them "
                      "back 24 days later when Windham turned on Luger."),
            dict(name="Demolition",
                 desc="The Brain Busters beat them by DQ on Saturday Night's Main Event in April "
                      "1989, ended their 478-day reign on July 18, and lost the belts back to them on "
                      "October 2."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Ministry",
        lead="Mostly on camera as a witness to the Horsemen, and once in a while as a talker.",
        rows=[
            dict(when="1989&ndash;", title="Prison ministry", kind="Ministry",
                 desc="Born-again on November 13, 1989. He joined the International Network of "
                      "Prison Ministries' Board of Advisers in 2010."),
            dict(when="2007", title="Ric Flair and the Four Horsemen", kind="DVD",
                 desc="WWE's documentary on the group, with Blanchard among the interviews."),
            dict(when="2008", title="Essential Starrcade", kind="Video",
                 desc="Hosted part 2 of WWE's Starrcade series in November 2008."),
            dict(when="2016", title="Table for 3", kind="TV",
                 desc="WWE Network episode with Ric Flair and Arn Anderson, April 27, 2016."),
            dict(when="2023", title="Two Man Power Trip of Wrestling", kind="Podcast",
                 desc="The January 10, 2023 interview where he confirmed his AEW and ROH exit."),
            dict(when="Now", title="Cameo and signings", kind="Fans",
                 desc="Takes personal video requests on Cameo and signs at autograph events."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("478", "Day reign the Busters ended"),
            ("353", "Day first TV reign"),
            ("14",  "Years between matches"),
        ],
        rows=[
            dict(name="First team to hold both the WWF and NWA World tag titles",
                 sub="With Arn Anderson, when the Brain Busters beat Demolition on July 18, 1989."),
            dict(name="Ended the longest WWF tag title reign",
                 sub="Demolition's first reign ran 478 days before the Brain Busters took it."),
            dict(name="A 353-day TV title reign",
                 sub="1984&ndash;1985. Wikipedia's WCW TV title page lists it as the longest, while "
                     "its own text gives Paul Jones's 368 days."),
            dict(name="Founding member of the Four Horsemen",
                 sub="Inducted with the group into the WWE Hall of Fame on March 31, 2012."),
            dict(name="Part of the first WarGames",
                 sub="July 4, 1987, the Omni, Atlanta. Dave Meltzer rated it five stars. The "
                     "Horsemen lost."),
            dict(name="PWI Tag Team of the Year, 1989",
                 sub="With Arn Anderson. PWI also gave the Horsemen its 1987 Feud of the Year."),
            dict(name="No. 52 of the PWI Years top 500",
                 sub="PWI's 2003 all-time ranking of singles wrestlers."),
            dict(name="A match after 14 years away",
                 sub="March 3, 2021, AEW Dynamite, with FTR over Jurassic Express, at 67."),
            dict(name="Cauliflower Alley Club Iron Mike Award",
                 sub="2017."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The Wrestling "
                  "Observer also named his 1988 feud with the Midnight Rider the Worst Feud of the "
                  "Year."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tully_Blanchard"),
        dict(k="WWE.com", v="The Four Horsemen, Hall of Fame", href="https://www.wwe.com/superstars/the-four-horsemen"),
        dict(k="Wikipedia", v="The Brain Busters", href="https://en.wikipedia.org/wiki/The_Brain_Busters"),
        dict(k="Wikipedia", v="Starrcade 1985", href="https://en.wikipedia.org/wiki/Starrcade_(1985)"),
        dict(k="Wikipedia", v="WWE Hall of Fame 2012", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2012)"),
        dict(k="Wrestling-Titles", v="NWA TV title history", href="https://www.wrestling-titles.com/nwa/world/nwa-tv.html"),
        dict(k="POST Wrestling", v="AEW/ROH exit, January 10, 2023",
             href="https://www.postwrestling.com/2023/01/10/tully-blanchard-confirms-hes-no-longer-with-aew-roh-reveals-he-was-asked-to-do-ricky-steamboats-last-match/"),
        dict(k="F4W", v="Prince Nana buys Tully Blanchard Enterprises",
             href="https://www.f4wonline.com/news/aew/prince-nana-purchases-tully-blanchard-enterprises-at-roh-death-before-dishonor"),
        dict(k="Ringside News", v="Third marriage, April 2, 2026",
             href="https://www.ringsidenews.com/wwe-hall-famer-tully-blanchard-reveals-hes-married-again"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/tully-blanchard.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is Tully Blanchard's father?",
            a="Joe Blanchard, a wrestler who promoted Southwest Championship Wrestling out of San "
              "Antonio. Tully debuted there in 1975, trained by Joe and José Lothario, and held "
              "the SCW Southwest TV and Heavyweight titles seven times.",
            q_ld="Who is Tully Blanchard's father?",
            a_ld="Tully Blanchard's father is Joe Blanchard, a professional wrestler and the "
                 "promoter of Southwest Championship Wrestling in San Antonio, Texas. Tully "
                 "debuted in his father's promotion in 1975."),
        dict(
            q="What happened in the I Quit match between Tully Blanchard and Magnum T.A.?",
            a="At Starrcade on November 28, 1985, Blanchard defended the NWA United States title "
              "against Magnum T.A. in an I Quit match inside a steel cage. Magnum drove a piece of "
              "a broken chair into Blanchard's bleeding forehead until he gave up, and won the "
              "title back.",
            q_ld="What happened in the Tully Blanchard vs. Magnum T.A. I Quit match?",
            a_ld="At Starrcade on November 28, 1985, Magnum T.A. beat Tully Blanchard in an I Quit "
                 "steel cage match to win the NWA United States Heavyweight Championship. Magnum "
                 "forced Blanchard to quit by driving a piece of a broken chair into his forehead."),
        dict(
            q="Was Tully Blanchard an original Four Horseman?",
            a="Yes. He formed the group with Ric Flair, Ole Anderson and Arn Anderson, with J.J. "
              "Dillon as manager. Wikipedia dates the formation to early 1986; Arn Anderson named "
              "the group on Crockett TV in 1985. Blanchard stayed until September 1988.",
            q_ld="Was Tully Blanchard an original member of the Four Horsemen?",
            a_ld="Yes. Tully Blanchard was an original member of the Four Horsemen with Ric Flair, "
                 "Ole Anderson and Arn Anderson, managed by J.J. Dillon, in Jim Crockett "
                 "Promotions. He left in September 1988."),
        dict(
            q="When did the Brain Busters win the WWF Tag Team Championship?",
            a="July 18, 1989, at a Saturday Night's Main Event taping in Worcester, aired July 29. "
              "Blanchard and Arn Anderson beat Demolition two falls to one and ended their 478-day "
              "reign. They lost the titles back to Demolition on October 2, 1989.",
            q_ld="When did the Brain Busters win the WWF Tag Team Championship?",
            a_ld="Tully Blanchard and Arn Anderson, the Brain Busters, won the WWF Tag Team "
                 "Championship from Demolition on July 18, 1989, at a Saturday Night's Main Event "
                 "taping, ending Demolition's 478-day reign. They lost the titles back to "
                 "Demolition on October 2, 1989."),
        dict(
            q="Why did Tully Blanchard leave the WWF in 1989?",
            a="He tested positive for cocaine late in 1989, which ended his WWF run. Bobby Heenan "
              "took his place at Survivor Series, and WCW's Jim Herd withdrew the offer he had "
              "made. His last WWF match was a loss to the Rockers on Saturday Night's Main Event.",
            q_ld="Why did Tully Blanchard leave the WWF?",
            a_ld="Tully Blanchard left the WWF in late 1989 after testing positive for cocaine. "
                 "WCW then withdrew a contract offer. Bobby Heenan replaced him at Survivor Series "
                 "1989."),
        dict(
            q="Is Tully Blanchard in the WWE Hall of Fame?",
            a="Yes, as part of the Four Horsemen, Class of 2012. The ceremony was March 31, 2012 "
              "in Miami, and Dusty Rhodes inducted the group. The NWA Hall of Fame took him in 2009.",
            q_ld="Is Tully Blanchard in the WWE Hall of Fame?",
            a_ld="Yes. Tully Blanchard was inducted into the WWE Hall of Fame on March 31, 2012 in "
                 "Miami as a member of the Four Horsemen, alongside Ric Flair, Arn Anderson, Barry "
                 "Windham and J.J. Dillon."),
        dict(
            q="Did Tully Blanchard manage FTR in AEW?",
            a="Yes. He aligned with FTR on August 22, 2020, and they won the AEW World Tag Team "
              "Championship at All Out on September 5, 2020. He teamed with them on March 3, 2021 "
              "and joined The Pinnacle with them. FTR fired him on March 9, 2022.",
            q_ld="Did Tully Blanchard manage FTR?",
            a_ld="Yes. Tully Blanchard managed FTR in AEW from August 2020. They won the AEW World "
                 "Tag Team Championship at All Out on September 5, 2020. FTR fired him as manager "
                 "on March 9, 2022."),
        dict(
            q="What was Tully Blanchard Enterprises?",
            a="His Ring of Honor stable in 2022: Brian Cage and the Gates of Agony. Prince Nana "
              "announced he had bought it at Death Before Dishonor on July 23, 2022, renaming it "
              "The Embassy, and Blanchard left AEW and ROH.",
            q_ld="What was Tully Blanchard Enterprises?",
            a_ld="Tully Blanchard Enterprises was a 2022 Ring of Honor stable of Brian Cage and the "
                 "Gates of Agony, managed by Tully Blanchard. Prince Nana bought it at ROH Death "
                 "Before Dishonor on July 23, 2022."),
        dict(
            q="When was Tully Blanchard's last match?",
            a="March 3, 2021, on AEW Dynamite's Crossroads episode. He teamed with FTR to beat "
              "Jurassic Express, with J.J. Dillon in his corner. It was his first match in 14 "
              "years.",
            q_ld="When was Tully Blanchard's last match?",
            a_ld="Tully Blanchard's last match was on March 3, 2021 on AEW Dynamite, where he "
                 "teamed with FTR to defeat Jurassic Express. It was his first match in 14 years."),
        dict(
            q="Is Tully Blanchard related to Tessa Blanchard?",
            a="Yes. Tessa Blanchard, also a wrestler, is his daughter, one of four children with "
              "his second wife, Courtney Shattuck. That makes Joe Blanchard her grandfather.",
            q_ld="Is Tessa Blanchard Tully Blanchard's daughter?",
            a_ld="Yes. Wrestler Tessa Blanchard is the daughter of Tully Blanchard and the "
                 "granddaughter of promoter Joe Blanchard."),
        dict(
            q="What is Tully Blanchard doing in 2026?",
            a="He is retired, with no promotion contract since leaving AEW and ROH in 2022. He "
              "announced his third marriage on Instagram in April 2026. He takes Cameo requests "
              "and does autograph signings. Nothing newer was found as of November 9, 2026.",
            q_ld="What is Tully Blanchard doing in 2026?",
            a_ld="As of November 9, 2026, Tully Blanchard is retired from wrestling. He left AEW "
                 "and Ring of Honor in 2022, and his last match was on March 3, 2021. He announced "
                 "his third marriage in April 2026."),
        dict(
            q="What was Tully Blanchard's finishing move?",
            a="The slingshot suplex and the piledriver, plus the spike piledriver with Arn "
              "Anderson, per Online World of Wrestling. Wikipedia does not list a finisher.",
            q_ld="What was Tully Blanchard's finishing move?",
            a_ld="Tully Blanchard's finishing moves were the slingshot suplex and the piledriver."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Tully Arthur Blanchard"),
        dict(label="Born", value="January 22, 1954",
             sub="Calgary, Alberta, Canada &middot; age 72"),
        dict(label="Billed from", value="San Antonio, Texas", sub="also Charlotte, North Carolina"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm, as billed"),
        dict(label="Weight", value="225 lb", sub="102 kg &middot; as billed"),
        dict(label="Father", value="Joe Blanchard", sub="SCW promoter, San Antonio"),
        dict(label="Trained by", value="Joe Blanchard &middot; José Lothario"),
        dict(label="Debut", value="1975", sub="Southwest Championship Wrestling"),
        dict(label="Last match", value="March 3, 2021",
             sub="W with FTR over Jurassic Express, AEW Dynamite"),
        dict(label="Finisher", value="Slingshot suplex", sub="and piledriver, per OWW"),
        dict(label="Hall of Fame", value="WWE 2012", sub="with the Four Horsemen; NWA 2009"),
        dict(label="Also known as", value="The Midnight Stallion &middot; The Outlaw"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1954-01-22",
    bornplace="Calgary, Alberta, Canada",
    nationality="Canada",
    height_cm=178,
    weight_kg=102,
    ld=dict(
        alternateName=["Tully Arthur Blanchard", "The Midnight Stallion", "The Outlaw"],
        award=["NWA Television Championship (3 reigns)",
               "NWA United States Heavyweight Championship (1 reign, 1985)",
               "NWA National Heavyweight Championship (1 reign, 1986)",
               "NWA World Tag Team Championship (2 reigns, with Arn Anderson, 1987-1988)",
               "WWF Tag Team Championship (1 reign, with Arn Anderson, 1989)",
               "NWA World Tag Team Championship (1998, with Barry Windham)",
               "SCW Southwest Television/Heavyweight Championship (7 reigns)",
               "WWE Hall of Fame (Class of 2012, Four Horsemen)",
               "NWA Hall of Fame (2009)",
               "Cauliflower Alley Club Iron Mike Award (2017)",
               "PWI Tag Team of the Year (1989, with Arn Anderson)"],
        knowsAbout=["Professional wrestling", "Jim Crockett Promotions", "WWE", "AEW",
                    "Wrestling management", "Prison ministry"],
        description="Tully Blanchard is a retired professional wrestler and manager, the son of "
                    "Southwest Championship Wrestling promoter Joe Blanchard. In Jim Crockett "
                    "Promotions he held the NWA Television Championship three times and the NWA "
                    "United States Championship, losing the latter to Magnum T.A. in an I Quit "
                    "cage match at Starrcade 1985. He was an original member of the Four Horsemen "
                    "and, with Arn Anderson, won the NWA World and WWF Tag Team Championships, the "
                    "latter as the Brain Busters in 1989. He was inducted into the WWE Hall of Fame "
                    "with the Horsemen in 2012 and later managed FTR in AEW.",
        sameAs=["https://en.wikipedia.org/wiki/Tully_Blanchard"],
    ),
)
