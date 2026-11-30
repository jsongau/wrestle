# -*- coding: utf-8 -*-
"""Rick Martel - dossier data.

Compiled November 30, 2026, FROM data/rick-martel.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. The biography was
read from WikiMili, a mirror of the English Wikipedia article (flagged in the
.md), and cross-checked against the Strike Force and SuperBrawl VIII articles and
the sourced Tito Santana, Booker T, Demolition, Jake Roberts, Don Muraco, Razor
Ramon and Fabulous Rougeaus dossiers already in data/.

Status was searched, not recalled: as of 2026-11-30 he is retired, made his first
WrestleCon appearance over SummerSlam weekend 2026, and is not in the WWE Hall of
Fame. Reports that he turned the Hall of Fame down were followed by his own
clarification that he never did (both headline-only, flagged).

Deliberate omissions:
  * No Signature section: no star rating verified for any Martel match.
  * No walk-out band: Strike Force's "Girls in Cars" is named in data/tito-santana.md,
    but no solo theme, credit or listen link was verified.
  * No social links: none verified.
  * Survivor Series 1992 (lost to Tatanka) has no dated source in hand, so it is
    prose only. The July 13, 1998 Nitro match with Stevie Ray has no stated result.
  * The last match is disputed in the source (1998 vs March 23, 1999). The table
    prints the 1999 HIWF match and the copy says the record is disputed.
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    # ---- WWF, first run
    dict(result="W", date="1980-11-08", promo="WWF", type="tag", landmark=True,
         event="WWF", opponent="The Wild Samoans",
         stip="With Tony Garea; first WWF tag title reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1981-03-17", promo="WWF", type="tag",
         event="WWF", opponent="The Moondogs",
         stip="With Garea; titles lost", title="WWF Tag Team Championship"),
    dict(result="W", date="1981-07-21", promo="WWF", type="tag",
         event="WWF", opponent="The Moondogs",
         stip="With Garea; titles regained", title="WWF Tag Team Championship"),
    dict(result="L", date="1981-10-13", promo="WWF", type="tag",
         event="WWF", opponent="Mr. Fuji & Mr. Saito",
         stip="With Garea; titles lost", title="WWF Tag Team Championship"),
    # ---- AWA
    dict(result="L", date="1982-08-29", promo="AWA", type="tag",
         event="AWA, St. Paul", opponent="The High Flyers",
         stip="First match with Tito Santana; Brunzell pinned Santana", title="AWA World Tag Team Championship"),
    dict(result="W", date="1984-05-13", promo="AWA", landmark=True,
         event="AWA", opponent="Jumbo Tsuruta",
         stip="Wins the world title", title="AWA World Heavyweight Championship"),
    dict(result="L", date="1985-12-29", promo="AWA", landmark=True,
         event="AWA", opponent="Stan Hansen",
         stip="Submits to the Brazos Valley Backbreaker; 595-day reign ends",
         title="AWA World Heavyweight Championship"),
    # ---- WWF, second run
    dict(result="W", date="1987-03-29", promo="WWF", type="tag",
         event="WrestleMania III", opponent="Bob Orton & Don Muraco",
         stip="Can-Am Connection with Tom Zenk; opening match, 5:37", title=""),
    dict(result="W", date="1987-10-27", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Syracuse", opponent="The Hart Foundation",
         stip="Strike Force; Neidhart submits to the Boston crab", title="WWF Tag Team Championship"),
    dict(result="L", date="1988-03-27", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IV", opponent="Demolition",
         stip="12:33; Ax used Mr. Fuji's cane, Smash pinned Martel", title="WWF Tag Team Championship"),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag", landmark=True,
         event="WrestleMania V", opponent="The Brain Busters",
         stip="Martel walks out on Santana; the heel turn; 9:17", title=""),
    dict(result="W", date="1989-08-28", promo="WWF", type="tag",
         event="SummerSlam", opponent="The Rockers & Tito Santana",
         stip="Six-man, with Jacques and Raymond Rougeau", title=""),
    dict(result="L", date="1989-10-14", promo="WWF",
         event="King of the Ring 1989", opponent="Tito Santana",
         stip="Tournament final, Providence", title=""),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Dream Team",
         stip="Pinned Santana for the first elimination; his team lost", title=""),
    dict(result="W", date="1990-04-01", promo="WWF",
         event="WrestleMania VI", opponent="Koko B. Ware",
         stip="Boston crab", title=""),
    dict(result="W", date="1990-10-30", promo="WWF",
         event="The Main Event IV", opponent="Tito Santana",
         stip="Submission; taped, aired November 23", title=""),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Vipers",
         stip="Captains the Visionaries; 4-0 clean sweep (flagged in the .md)", title=""),
    dict(result="L", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Grand Finale Match of Survival",
         stip="Eliminated by countout", title=""),
    dict(result="L", date="1991-01-19", promo="WWF",
         event="Royal Rumble", opponent="The 1991 Rumble field",
         stip="Lasted 53 minutes; eliminated by Davey Boy Smith", title=""),
    dict(result="L", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="Jake Roberts",
         stip="Blindfold match; DDT, 8:34", title=""),
    dict(result="L", date="1992-04-05", promo="WWF",
         event="WrestleMania VIII", opponent="Tatanka",
         stip="Singles", title=""),
    dict(result="NC", date="1992-08-29", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Shawn Michaels",
         stip="Double countout; Wembley Stadium, 80,355", title=""),
    dict(result="L", date="1992-11-28", promo="WWF",
         event="Madison Square Garden", opponent="Bob Backlund",
         stip="Backlund's first MSG match in more than eight years", title=""),
    dict(result="L", date="1993-09-27", promo="WWF",
         event="Raw, New Haven", opponent="Razor Ramon",
         stip="Battle royal final for the vacant title; taped, aired October 11",
         title="Intercontinental Championship (vacant)"),
    dict(result="L", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="The 1-2-3 Kid's team",
         stip="Four-on-four elimination; eliminated by the 1-2-3 Kid", title=""),
    dict(result="L", date="1994-01-22", promo="WWF",
         event="Royal Rumble", opponent="The 1994 Rumble field",
         stip="Entered No. 26; eliminated by Tatanka", title=""),
    # ---- WCW
    dict(result="W", date="1998-01-05", promo="WCW",
         event="WCW Nitro", opponent="Brad Armstrong",
         stip="WCW debut", title=""),
    dict(result="W", date="1998-02-16", promo="WCW", landmark=True,
         event="WCW Nitro", opponent="Booker T",
         stip="Wins the TV title (opponent derived, flagged in the .md)", title="WCW World Television Championship"),
    dict(result="L", date="1998-02-22", promo="WCW", landmark=True,
         event="SuperBrawl VIII", opponent="Booker T",
         stip="10:33; Martel tears a knee ligament during the match", title="WCW World Television Championship"),
    # ---- last recorded match
    dict(result="W", date="1999-03-23", promo="IND",
         event="HIWF, Kailua, Hawaii", opponent="The Metal Maniac",
         stip="Last recorded match (disputed, see the .md)", title=""),
]

DATA = dict(
    slug="rick-martel",
    name="Rick Martel",
    realname="Richard Vigneault",
    epithet="The Model",
    hook="Record, Titles & Strike Force",
    art="rick-martel",

    meta_desc=("Rick Martel: AWA World Heavyweight Champion from May 1984 to December 1985, three-time "
               "WWF Tag Team Champion with Tony Garea and Tito Santana as Strike Force, The Model and "
               "Arrogance, the WrestleMania VII blindfold match, WCW TV champion 1998. Sourced record."),
    og_desc=("From Quebec City to the AWA World title: Strike Force with Tito Santana, the WrestleMania V "
             "walkout, The Model, Arrogance and the Jake Roberts blindfold match. All sourced."),
    tw_desc="Rick Martel: AWA World champion, Strike Force with Tito Santana, then The Model with a cologne called Arrogance.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1973",
    height_imp="6&#8242;0&#8243;",
    weight_lb="230",
    world_titles="1",
    vitals_tagline="Arrogance",
    support_note="Classics &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Where Are They Now?", sub="WWE.com classics", tag="Read",
             href="https://wwe.com/classics/wherearetheynow/rickmartel"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Rick_Martel"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="AWA World Heavyweight Champion &middot; 3&times; WWF Tag Team Champion &middot; Strike Force",
    hero_tag="Quebec City, Quebec &middot; billed from Montreal &middot; <em>WWF &middot; AWA &middot; "
             "WCW &middot; Pacific Northwest &middot; 1973&ndash;1999</em>",
    now_label="NOW",
    now_bold="Retired",
    now_tail=(" &middot; made his first WrestleCon appearance over SummerSlam weekend 2026; not in the WWE "
              "Hall of Fame, and he has denied reports that he turned it down"),
    hstats=[
        dict(value="1",    x=True,  label="AWA World Title"),
        dict(value="595",  x=False, label="Day World Title Reign"),
        dict(value="3",    x=True,  label="WWF Tag Title Reigns"),
        dict(value="1973", x=False, label="Pro Debut"),
    ],
    ghost_link="From Quebec City to the AWA World title, then a bottle of Arrogance",
    vlabel="Est. 1973 &middot; Quebec City, Quebec",
    mono="RM",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Rick Martel</b> was born Richard Vigneault in Quebec City on March 18, 1956, and wrestled "
        "his first match on June 7, 1973, at 17. His brother Michel Martel got him into the business. "
        "He worked the Pacific Northwest, where he held the NWA tag titles three times with Roddy "
        "Piper, plus New Zealand and Hawaii. He reached the WWF in July 1980. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">595</span>'
        '<span class="pull-cap">days as AWA World Heavyweight Champion, May 13, 1984 to December 29, 1985</span></span>'
        "With Tony Garea he won the WWF Tag Team Championship on November 8, 1980 and again on July "
        "21, 1981. In the AWA he beat Jumbo Tsuruta for the AWA World Heavyweight Championship on May "
        "13, 1984 and held it until Stan Hansen made him submit on December 29, 1985.",

        "Back in the WWF he formed the Can-Am Connection with Tom Zenk and opened WrestleMania III with "
        "a win over Bob Orton and Don Muraco. In August 1987 he joined Tito Santana as Strike Force. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">152</span>'
        '<span class="pull-cap">days as WWF Tag Team Champions with Tito Santana, October 27, 1987 to WrestleMania IV</span></span>'
        "On October 27, 1987 Jim Neidhart submitted to Martel's Boston crab and Strike Force took the "
        "tag titles from the Hart Foundation. Demolition took them at WrestleMania IV. The team split "
        "on April 2, 1989 at WrestleMania V, when Santana's flying forearm hit Martel by accident and "
        "Martel walked out on him.",

        "Late in 1989 he became The Model, a narcissist from Cocoa Beach who sprayed opponents with his "
        "cologne, Arrogance. In October 1990 he blinded Jake Roberts with it, which led to the "
        "WrestleMania VII blindfold match that Roberts won with a DDT. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">53</span>'
        '<span class="pull-cap">minutes in the 1991 Royal Rumble before Davey Boy Smith eliminated him</span></span>'
        "He lost to Tatanka at WrestleMania VIII and went to a double countout with Shawn Michaels "
        "before 80,355 at Wembley Stadium at SummerSlam 1992. In WCW he won the World Television "
        "Championship on Nitro on February 16, 1998, then tore a knee ligament while losing it to "
        "Booker T at SuperBrawl VIII six days later.",

        "Two things about his record are disputed in the sources. His last match: the biography says "
        "he retired after a Nitro match with Stevie Ray on July 13, 1998, while its summary lists a "
        "win over The Metal Maniac in Hawaii on March 23, 1999. This page prints the 1999 date and "
        "flags it. The Hall of Fame: Martel is not in the WWE Hall of Fame, and when 2026 reports "
        "said he had turned down an induction, he said he never had.",

        "He is in the Professional Wrestling Hall of Fame (class of 2015) and received the "
        "Cauliflower Alley Club's Lou Thesz Award in 2011. After the ring he trained wrestlers and "
        "hosted WCW programming in French. He appeared at WWE Vengeance 2007 with Tony Garea, was "
        "playable in WWE 2K18 and WWE 2K19, and signed for fans at his first WrestleCon over "
        "SummerSlam weekend in 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "AWA", "WCW", "IND"],
        promo_labels={"WWF": "WWF", "AWA": "AWA", "WCW": "WCW", "IND": "Independents"},
        stats=[
            ("1&times;", "AWA World title"),
            ("595",      "Day reign"),
            ("3&times;", "WWF Tag titles"),
            ("1&times;", "WCW TV title"),
            ("1987",     "Strike Force"),
            ("1999",     "Last recorded match"),
        ],
        lead=("Thirty documented bouts and title changes from 1980 to 1999, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was verified. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on to "
              "see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "AWA World"),
            ("3&times;", "WWF Tag Team"),
            ("1&times;", "WCW Television"),
            ("2015",     "Pro Wrestling HOF"),
        ],
        lead=("One world title, three WWF tag reigns across two partners and seven years, and a long "
              "list of territory belts from Portland to Auckland."),
        rows=[
            dict(ic="AWA", name="AWA World Heavyweight Championship", count="1",
                 sub="Won May 13, 1984 from Jumbo Tsuruta &middot; lost December 29, 1985 to Stan Hansen "
                     "by submission &middot; <b>595 days</b>"),
            dict(ic="T", name="WWF Tag Team Championship", count="3",
                 sub="With Tony Garea: November 8, 1980 from the Wild Samoans, lost March 17, 1981 to the "
                     "Moondogs; July 21, 1981 from the Moondogs, lost October 13, 1981 to Mr. Fuji and Mr. "
                     "Saito &middot; With Tito Santana: October 27, 1987 from the Hart Foundation, lost to "
                     "Demolition at WrestleMania IV, March 27, 1988"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="Won February 16, 1998 on Nitro &middot; lost February 22, 1998 to Booker T at "
                     "SuperBrawl VIII"),
            dict(ic="PNW", name="NWA Pacific Northwest Tag Team Championship", count="3",
                 sub="All three with Roddy Piper. Also NWA Pacific Northwest Heavyweight (1) and NWA "
                     "Canadian Tag Team, Vancouver, with Piper"),
            dict(ic="BC", name="NWA British Commonwealth Heavyweight Championship", count="3",
                 sub="New Zealand &middot; also the NWA Austra-Asian Tag Team title with Larry O&rsquo;Dea"),
            dict(ic="NA", name="NWA North American Heavyweight Championship (Hawaii)", count="1",
                 sub="Hawaii"),
            dict(ic="CI", name="Canadian International Heavyweight Championship", count="1",
                 sub="Lutte Internationale, Montreal"),
            dict(ic="TG", name="Territory tag titles", count="4",
                 sub="NWA Georgia Tag Team with Tommy Rich &middot; Stampede International Tag Team with "
                     "Lennie Hurst &middot; WWC North American Tag Team with Pierre Martel &middot; "
                     "NWA Austra-Asian Tag Team with Larry O&rsquo;Dea"),
            dict(ic="US", name="USA Heavyweight Championship", count="1",
                 sub="Universal Superstars of America"),
            dict(ic="HOF", name="Professional Wrestling Hall of Fame", count="1",
                 sub="Class of 2015 &middot; also New England Pro Wrestling Hall of Fame, 2011, and the "
                     "Cauliflower Alley Club Lou Thesz Award, 2011"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('A tag wrestler first. His best-known partner has his own page: '
              '<a class="opp-link" href="/wrestlers/tito-santana/">Tito Santana</a>. Strike Force took '
              'the titles from <a class="opp-link" href="/tag-teams/the-hart-foundation/">The Hart Foundation</a> '
              'and lost them to <a class="opp-link" href="/tag-teams/demolition/">Demolition</a>.'),
        cards=[
            dict(era="WWF &middot; 1980&ndash;1981",
                 name="Rick Martel &amp; Tony Garea",
                 members="Rick Martel, Tony Garea",
                 desc="Two WWF Tag Team Championship reigns, first from the Wild Samoans, then back from "
                      "the Moondogs."),
            dict(era="Pacific Northwest &middot; 1970s&ndash;1980",
                 name="Martel &amp; Piper",
                 members="Rick Martel, Roddy Piper",
                 desc="Three NWA Pacific Northwest tag title reigns and the NWA Canadian tag title in "
                      "Vancouver."),
            dict(era="WWF &middot; 1986&ndash;1987",
                 name="The Can-Am Connection",
                 members="Rick Martel, Tom Zenk",
                 desc="Opened WrestleMania III with a win over Bob Orton and Don Muraco. The 1986 "
                      "Fighting Spirit Award in Japan came with Zenk."),
            dict(era="AWA 1982 &middot; WWF 1987&ndash;1989",
                 name="Strike Force",
                 members="Rick Martel, Tito Santana",
                 desc="First teamed on August 29, 1982 in the AWA. As Strike Force they won the WWF tag "
                      "titles on October 27, 1987 and split at WrestleMania V."),
            dict(era="WWF &middot; 1990",
                 name="The Visionaries",
                 members="Rick Martel, The Warlord, Power and Glory",
                 desc="His Survivor Series 1990 team against Jake Roberts' Vipers, a 4-0 win."),
            dict(era="Canada &middot; 1997",
                 name="The Supermodels",
                 members="Rick Martel, Don Callis",
                 desc="A late-career team on the Canadian circuit before WCW."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names. The Model is the one people quote.",
        cards=[
            dict(mono="GG", era="Early career", name="Gus Griffin &middot; Pat Kelly",
                 desc="Ring names from his first years, listed in his biography."),
            dict(mono="RM", era="1973&ndash;1989", name="Rick Martel, the babyface",
                 desc="Territory champion, WWF tag champion with Tony Garea, AWA World champion, and half "
                      "of Strike Force."),
            dict(mono="M", era="WWF &middot; 1989&ndash;1995", name="The Model",
                 desc="Billed from Cocoa Beach. Sprayed Arrogance in opponents' eyes, including Jake "
                      "Roberts' in October 1990."),
            dict(mono="QC", era="WCW &middot; 1998", name="Rick Martel of Quebec City",
                 desc="Billed from his hometown. Won the TV title on February 16, 1998 and lost it six days "
                      "later."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty-six years, from Quebec City to Kailua.",
        rows=[
            dict(year="1973", title="Debut", desc="First match June 7, at 17, trained by Pierre Martel."),
            dict(year="1980", title="WWF tag champion",
                 desc="Debuts in the WWF in July and wins the tag titles with Tony Garea on November 8."),
            dict(year="1981", title="Second reign",
                 desc="Loses to the Moondogs March 17, wins the belts back July 21, loses to Mr. Fuji and "
                      "Mr. Saito October 13."),
            dict(year="1982", title="To the AWA",
                 desc="Leaves the WWF in April. First teams with Tito Santana on August 29."),
            dict(year="1984", title="AWA World champion",
                 desc="Beats Jumbo Tsuruta on May 13."),
            dict(year="1985", title="The reign ends",
                 desc="Stan Hansen makes him submit on December 29, after 595 days."),
            dict(year="1987", title="Can-Am, then Strike Force",
                 desc="Opens WrestleMania III with Tom Zenk. Joins Santana in August. Wins the WWF tag "
                      "titles October 27."),
            dict(year="1988", title="Demolition, then leave",
                 desc="Loses the titles at WrestleMania IV. In July he is written off TV and takes leave "
                      "to care for his seriously ill wife."),
            dict(year="1989", title="The walkout and The Model",
                 desc="Walks out on Santana at WrestleMania V, loses the King of the Ring final to him "
                      "October 14, and becomes The Model late in the year."),
            dict(year="1990", title="Arrogance",
                 desc="Beats Koko B. Ware at WrestleMania VI and blinds Jake Roberts with his cologne in "
                      "October."),
            dict(year="1991", title="Blindfold match",
                 desc="Lasts 53 minutes in the Royal Rumble and loses to Roberts at WrestleMania VII. Tours "
                      "Japan for SWS."),
            dict(year="1992", title="Wembley",
                 desc="Loses to Tatanka at WrestleMania VIII; double countout with Shawn Michaels at "
                      "SummerSlam."),
            dict(year="1993", title="Battle royal final",
                 desc="Razor Ramon beats him in the final for the vacant Intercontinental title."),
            dict(year="1995", title="Last WWF run",
                 desc="Works the 1995 Royal Rumble as a substitute for Jim Neidhart."),
            dict(year="1998", title="WCW TV champion",
                 desc="Debuts January 5, wins the TV title February 16, and tears a knee ligament at "
                      "SuperBrawl VIII on February 22."),
            dict(year="1999", title="Last recorded match",
                 desc="Beats The Metal Maniac in Kailua, Hawaii, on March 23 (disputed in the sources)."),
            dict(year="2015", title="Hall of Fame",
                 desc="Inducted into the Professional Wrestling Hall of Fame."),
            dict(year="2026", title="First WrestleCon",
                 desc="Appears at WrestleCon over SummerSlam weekend. Says he never turned down the WWE "
                      "Hall of Fame."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners, then targets.",
        cards=[
            dict(name="Tito Santana", slug="tito-santana",
                 desc="Partner in 1982 and as Strike Force. Martel walked out on him at WrestleMania V. "
                      "Santana won the 1989 King of the Ring final; Martel pinned him at Survivor Series "
                      "1989 and made him submit at The Main Event IV."),
            dict(name="Jake Roberts", slug="jake-roberts",
                 desc="Blinded with Arrogance in October 1990. They captained rival Survivor Series teams, "
                      "and Roberts won the WrestleMania VII blindfold match with a DDT."),
            dict(name="Tatanka",
                 desc="Beat Martel at WrestleMania VIII and Survivor Series 1992 and eliminated him from the "
                      "1994 Royal Rumble."),
            dict(name="Booker T", slug="booker-t",
                 desc="The WCW TV title went from Booker to Martel on February 16, 1998 and back to Booker at "
                      "SuperBrawl VIII, the night Martel's knee gave out."),
            dict(name="Stan Hansen",
                 desc="Ended the AWA reign on December 29, 1985 with the Brazos Valley Backbreaker."),
            dict(name="Demolition",
                 desc="Took the tag titles from Strike Force at WrestleMania IV with Mr. Fuji's cane."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Appearances",
        lead="A short list. The cologne did most of the talking.",
        rows=[
            dict(when="1989&ndash;", title="Arrogance", kind="Prop",
                 desc="The Model's cologne, sprayed in opponents' eyes and used to blind Jake Roberts."),
            dict(when="1998&ndash;", title="WCW in French", kind="TV",
                 desc="French-language WCW host and a WCW trainer after his injury."),
            dict(when="2003", title="Quebec City house show", kind="Live",
                 desc="Appeared on May 3, 2003, introduced by Brock Lesnar."),
            dict(when="2007", title="WWE Vengeance", kind="Live",
                 desc="Appeared with his old partner Tony Garea."),
            dict(when="2017&ndash;18", title="WWE 2K18 &middot; WWE 2K19", kind="Game",
                 desc="Playable legend in both games."),
            dict(when="2026", title="WrestleCon", kind="Live",
                 desc="His first WrestleCon appearance, over WWE SummerSlam weekend."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("595", "Day AWA World reign"),
            ("53",  "Minutes, 1991 Rumble"),
            ("80,355", "Wembley crowd, 1992"),
        ],
        rows=[
            dict(name="AWA World Heavyweight Champion for 595 days",
                 sub="May 13, 1984 to December 29, 1985, computed from the title-change dates."),
            dict(name="WWF tag champion with two partners, seven years apart",
                 sub="Tony Garea in 1980 and 1981, Tito Santana in 1987."),
            dict(name="Opened WrestleMania III with a win",
                 sub="With Tom Zenk over Bob Orton and Don Muraco, March 29, 1987, 5:37."),
            dict(name="53 minutes in the 1991 Royal Rumble",
                 sub="Eliminated by Davey Boy Smith."),
            dict(name="Main-card match before 80,355 at Wembley",
                 sub="Double countout with Shawn Michaels, SummerSlam 1992."),
            dict(name="Professional Wrestling Hall of Fame, 2015",
                 sub="Also the Lou Thesz Award and the New England Pro Wrestling Hall of Fame, both 2011."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Where Are They Now?", href="https://wwe.com/classics/wherearetheynow/rickmartel"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rick_Martel"),
        dict(k="Wikipedia", v="Strike Force", href="https://en.wikipedia.org/wiki/Strike_Force_(professional_wrestling)"),
        dict(k="Wikipedia", v="SuperBrawl VIII", href="https://en.wikipedia.org/wiki/SuperBrawl_VIII"),
        dict(k="F4W", v="May 13, 1984: Martel wins the AWA World title",
             href="https://www.f4wonline.com/news/other-wrestling/daily-pro-wrestling-history-rick-martel-wins-awa-world-title"),
        dict(k="Fightful", v="Martel: he never turned down the Hall of Fame", href="https://www.fightful.com/?p=309723"),
        dict(k="PWInsider", v="First WrestleCon appearance",
             href="https://pwinsider.com/article/208734/rick-martel-to-make-firstever-wrestlecon-appearance.html?p=1"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/rick-martel.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="Was Rick Martel a world champion?",
             a="Yes. He beat Jumbo Tsuruta for the AWA World Heavyweight Championship on May 13, 1984 and "
               "held it until Stan Hansen beat him by submission on December 29, 1985, a reign of 595 days.",
             q_ld="Was Rick Martel a world champion?",
             a_ld="Yes. Rick Martel won the AWA World Heavyweight Championship from Jumbo Tsuruta on May 13, "
                  "1984 and lost it to Stan Hansen on December 29, 1985."),
        dict(q="Who was in Strike Force?",
             a="Rick Martel and Tito Santana. They first teamed in the AWA in 1982, formed Strike Force in the "
               "WWF in August 1987, won the tag titles from the Hart Foundation on October 27, 1987, and lost "
               "them to Demolition at WrestleMania IV.",
             q_ld="Who was in the tag team Strike Force?",
             a_ld="Strike Force was Rick Martel and Tito Santana. They won the WWF Tag Team Championship from "
                  "the Hart Foundation on October 27, 1987 and lost it to Demolition at WrestleMania IV on "
                  "March 27, 1988."),
        dict(q="Why did Strike Force break up?",
             a="At WrestleMania V on April 2, 1989, Santana's flying forearm hit Martel by accident during a "
               "match with the Brain Busters. Martel walked out, and Arn Anderson pinned Santana. Earlier, in "
               "July 1988, Martel had left TV to care for his seriously ill wife.",
             q_ld="Why did Strike Force break up?",
             a_ld="Strike Force split at WrestleMania V on April 2, 1989, when Tito Santana accidentally hit "
                  "Rick Martel with a flying forearm and Martel walked out on him during a match with the "
                  "Brain Busters."),
        dict(q="What was Rick Martel's cologne called?",
             a="Arrogance. As The Model, from late 1989, he sprayed it in opponents' eyes. He blinded Jake "
               "Roberts with it in October 1990.",
             q_ld="What was the name of Rick Martel's cologne?",
             a_ld="Rick Martel's cologne as The Model was called Arrogance. He used it to blind Jake Roberts "
                  "in October 1990."),
        dict(q="Who won the blindfold match at WrestleMania VII?",
             a="Jake Roberts, with a DDT at 8:34 on March 24, 1991.",
             q_ld="Who won the blindfold match between Jake Roberts and Rick Martel?",
             a_ld="Jake Roberts beat Rick Martel in a blindfold match at WrestleMania VII on March 24, 1991, "
                  "with a DDT."),
        dict(q="How many tag titles did Rick Martel win in the WWF?",
             a="Three WWF Tag Team Championship reigns: two with Tony Garea (November 8, 1980 and July 21, "
               "1981) and one with Tito Santana (October 27, 1987).",
             q_ld="How many times did Rick Martel win the WWF Tag Team Championship?",
             a_ld="Rick Martel won the WWF Tag Team Championship three times: twice with Tony Garea in 1980 "
                  "and 1981 and once with Tito Santana in 1987."),
        dict(q="Did Rick Martel wrestle in WCW?",
             a="Yes, in 1998. He debuted on Nitro on January 5, won the World Television Championship on "
               "February 16, and lost it to Booker T at SuperBrawl VIII on February 22, when he tore a knee "
               "ligament during the match.",
             q_ld="Did Rick Martel wrestle in WCW?",
             a_ld="Yes. Rick Martel wrestled in WCW in 1998 and held the WCW World Television Championship from "
                  "February 16 to February 22, 1998, losing it to Booker T at SuperBrawl VIII."),
        dict(q="Is Rick Martel in the WWE Hall of Fame?",
             a="No, not as of November 30, 2026. In 2026 some outlets reported that he had turned down an "
               "induction; he then said he never turned it down. He is in the Professional Wrestling Hall of "
               "Fame, class of 2015.",
             q_ld="Is Rick Martel in the WWE Hall of Fame?",
             a_ld="As of November 30, 2026, Rick Martel has not been inducted into the WWE Hall of Fame. He "
                  "has said he never turned down an induction. He is a 2015 inductee of the Professional "
                  "Wrestling Hall of Fame."),
        dict(q="What is Rick Martel's real name?",
             a="Richard Vigneault. He was born on March 18, 1956 in Quebec City. His brother is the wrestler "
               "Michel Martel.",
             q_ld="What is Rick Martel's real name?",
             a_ld="Rick Martel's real name is Richard Vigneault. He was born on March 18, 1956 in Quebec City, "
                  "Quebec, Canada."),
        dict(q="When was Rick Martel's last match?",
             a="The sources disagree. His biography says he retired after a Nitro match with Stevie Ray on "
               "July 13, 1998, while its summary lists a win over The Metal Maniac in Kailua, Hawaii, on "
               "March 23, 1999.",
             q_ld="When was Rick Martel's last match?",
             a_ld="Rick Martel's last recorded match is listed as a win over The Metal Maniac in Kailua, "
                  "Hawaii, on March 23, 1999, though other accounts say he retired after a WCW match in July "
                  "1998."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Richard Vigneault"),
        dict(label="Born", value="March 18, 1956", sub="Quebec City, Quebec &middot; age 70"),
        dict(label="Billed from", value="Montreal, Quebec", sub="Cocoa Beach, Florida as The Model"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="Weight", value="230 lb", sub="104 kg &middot; as billed"),
        dict(label="Trained by", value="Pierre Martel"),
        dict(label="Debut", value="June 7, 1973", sub="at 17"),
        dict(label="Last match", value="March 23, 1999", sub="disputed; some accounts end in July 1998"),
        dict(label="Finisher", value="Slingshot splash", sub="also the Boston crab and an atomic drop and back suplex"),
        dict(label="Partners", value="Tito Santana &middot; Tony Garea &middot; Tom Zenk"),
        dict(label="Hall of Fame", value="Pro Wrestling HOF 2015", sub="not in the WWE Hall of Fame"),
        dict(label="Also known as", value="The Model &middot; Gus Griffin &middot; Pat Kelly"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1956-03-18",
    bornplace="Quebec City, Quebec, Canada",
    nationality="Canada",
    height_cm=183,
    weight_kg=104,
    ld=dict(
        alternateName=["Richard Vigneault", "The Model", "Gus Griffin", "Pat Kelly"],
        award=["AWA World Heavyweight Championship (1 reign, 1984-1985)",
               "WWF Tag Team Championship (3 reigns: 2 with Tony Garea, 1 with Tito Santana)",
               "WCW World Television Championship (1 reign, 1998)",
               "NWA Pacific Northwest Tag Team Championship (3 reigns, with Roddy Piper)",
               "NWA British Commonwealth Heavyweight Championship (3 reigns)",
               "Professional Wrestling Hall of Fame (2015)",
               "Cauliflower Alley Club Lou Thesz Award (2011)"],
        knowsAbout=["Professional wrestling", "AWA", "WWF", "Tag team wrestling"],
        description="Rick Martel is a retired Canadian professional wrestler from Quebec City. He held the "
                    "AWA World Heavyweight Championship from 1984 to 1985, won the WWF Tag Team Championship "
                    "twice with Tony Garea and once with Tito Santana as Strike Force, wrestled as The Model "
                    "with the cologne Arrogance, and held the WCW World Television Championship in 1998.",
        sameAs=["https://en.wikipedia.org/wiki/Rick_Martel"],
    ),
)
