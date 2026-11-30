# -*- coding: utf-8 -*-
"""Jacques Rougeau - dossier data.

Compiled November 30, 2026, FROM data/jacques-rougeau.md (every claim is
sourced there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: Wikipedia credits him with a battle royal
win in Gatineau on May 30, 2026 (a preview article confirms the show and the
Harry Smith angle), and Fightful and Wrestling Inc. report the July 26, 2026
AEW Redemption salute to the Rougeau family in Montreal with Raymond.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Rougeau match was confirmed.
  * No walk-out band: "All-American Boys" and the Mountie theme are sourced
    as songs, but no recording link was verified. Covered in media.
  * No finisher line, no x_url / ig_url: not verified.
  * Not printed: the Dynamite Kid backstage altercation detail (violence),
    the reported AEW backstage dispute (newsletter only), and 2026 headlines
    about a bankruptcy filing and a cancer diagnosis (private, not opened).
  * Rows whose result or date is not in an opened source (Survivor Series
    1987, WrestleMania IV battle royal, SummerSlam 1992, No Way Out 1998,
    WrestleMania XIV battle royal) stay in prose only.
  * The 1997 Hogan win is undated in the source, so it is prose, not a row.
  * No career win-loss total. record.total is the honest row count.
  * No team page exists for the Fabulous Rougeaus or the Quebecers, so the
    factions lead links Raymond's page directly.
"""

ROWS = [
    # ---- WWF: the Fabulous Rougeau Brothers
    dict(result="L", date="1986-02-26", promo="WWF", type="singles", landmark=True,
         event="WWF tour of Australia", opponent="Moondog Rex",
         stip="WWF debut; Raymond won his debut the same night", title=""),
    dict(result="W", date="1986-08-28", promo="WWF", type="tag",
         event="The Big Event, Toronto", opponent="Greg Valentine & Brutus Beefcake",
         stip="With Raymond, over the Dream Team", title=""),
    dict(result="L", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III, Pontiac Silverdome", opponent="Greg Valentine & Brutus Beefcake",
         stip="With Raymond, 4:03; Dino Bravo jumped on Raymond", title=""),
    dict(result="L", date="1987-08-10", promo="WWF", type="tag", landmark=True,
         event="House show, Montreal Forum", opponent="The Hart Foundation",
         stip="Announced as a title win, then reversed to a DQ over the megaphone",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1988-07-01", promo="WWF", type="tag",
         event="WWF house show", opponent="Demolition",
         stip="With Raymond; Demolition retained", title="WWF Tag Team Championship"),
    dict(result="W", date="1988-07-31", promo="WWF", type="tag",
         event="WrestleFest 1988", opponent="The Killer Bees",
         stip="With Raymond", title=""),
    dict(result="D", date="1988-08-29", promo="WWF", type="tag",
         event="SummerSlam 1988", opponent="The British Bulldogs",
         stip="With Raymond; time-limit draw", title=""),
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series 1988", opponent="Bret Hart",
         stip="10-team elimination; Rougeaus out first when Hart pinned Raymond", title=""),
    dict(result="W", date="1988-11-26", promo="WWF", type="tag",
         event="Saturday Night's Main Event", opponent="The Young Stallions",
         stip="With Raymond", title=""),
    dict(result="L", date="1989-01-15", promo="WWF", type="tag",
         event="Royal Rumble 1989", opponent="Jim Duggan & The Hart Foundation",
         stip="Six-man with Raymond and Dino Bravo, two out of three falls", title=""),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="The Bushwhackers",
         stip="With Raymond and Jimmy Hart", title=""),
    dict(result="W", date="1989-08-28", promo="WWF", type="tag", landmark=True,
         event="SummerSlam 1989", opponent="The Rockers & Tito Santana",
         stip="Six-man with Raymond and Rick Martel", title=""),
    dict(result="W", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series 1989", opponent="Roddy's Rowdies",
         stip="The Rude Brood, with Raymond, Rick Rude and Mr. Perfect", title=""),
    dict(result="L", date="1990-01-21", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble 1990", opponent="The Bushwhackers",
         stip="Raymond's last WWF match", title=""),
    # ---- The Mountie
    dict(result="W", date="1991-01-19", promo="WWF", type="singles", landmark=True,
         event="Royal Rumble 1991, Miami", opponent="Koko B. Ware",
         stip="Pay-per-view debut as The Mountie", title=""),
    dict(result="W", date="1991-03-24", promo="WWF", type="singles",
         event="WrestleMania VII, Los Angeles", opponent="Tito Santana",
         stip="About a minute, with the shock stick", title=""),
    dict(result="L", date="1991-08-26", promo="WWF", type="singles",
         event="SummerSlam 1991, Madison Square Garden", opponent="Big Boss Man",
         stip="Jailhouse Match; a storyline night in jail", title=""),
    dict(result="W", date="1991-11-27", promo="WWF", type="tag",
         event="Survivor Series 1991", opponent="Roddy Piper, Bret Hart, Virgil & Davey Boy Smith",
         stip="Four-on-four elimination, with Ric Flair, Ted DiBiase and the Warlord", title=""),
    dict(result="W", date="1992-01-17", promo="WWF", type="singles", landmark=True,
         event="WWF event", opponent="Bret Hart",
         stip="Upset; storyline said Hart had the flu", title="Intercontinental Championship"),
    dict(result="L", date="1992-01-19", promo="WWF", type="singles", landmark=True,
         event="Royal Rumble 1992, Albany", opponent="Roddy Piper",
         stip="Submission, 5:21; reign of two days", title="Intercontinental Championship"),
    dict(result="L", date="1992-02-08", promo="WWF", type="singles",
         event="Saturday Night's Main Event XXX", opponent="Roddy Piper",
         stip="Rematch; Piper wore a Shock Proof vest", title="Intercontinental Championship"),
    dict(result="L", date="1992-04-05", promo="WWF", type="tag",
         event="WrestleMania VIII", opponent="Jim Duggan, Sgt. Slaughter, Big Boss Man & Virgil",
         stip="Eight-man, with the Nasty Boys and Repo Man", title=""),
    dict(result="L", date="1992-10-26", promo="WWF", type="singles",
         event="WWF event", opponent="Bret Hart",
         stip="75 seconds against the WWF Champion; left the WWF after", title=""),
    # ---- The Quebecers
    dict(result="W", date="1993-09-13", promo="WWF", type="tag", landmark=True,
         event="Monday Night Raw", opponent="The Steiner Brothers",
         stip="With Pierre; Province of Quebec rules, titles change on a DQ",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series 1993", opponent="Lex Luger, The Undertaker & The Steiner Brothers",
         stip="Main event, the Foreign Fanatics with Yokozuna, Ludvig Borga and Crush", title=""),
    dict(result="L", date="1994-01-10", promo="WWF", type="tag",
         event="Monday Night Raw", opponent="1-2-3 Kid & Marty Jannetty",
         stip="With Pierre; upset title change", title="WWF Tag Team Championship"),
    dict(result="W", date="1994-01-17", promo="WWF", type="tag",
         event="Madison Square Garden", opponent="1-2-3 Kid & Marty Jannetty",
         stip="With Pierre; second reign (date per a recap headline)", title="WWF Tag Team Championship"),
    dict(result="W", date="1994-01-22", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble 1994, Providence", opponent="Bret Hart & Owen Hart",
         stip="Referee stoppage; Owen turned on Bret afterward", title="WWF Tag Team Championship"),
    dict(result="W", date="1994-03-20", promo="WWF", type="tag",
         event="WrestleMania X, Madison Square Garden", opponent="Men on a Mission",
         stip="Count-out; titles retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-03-29", promo="WWF", type="tag",
         event="House show, London", opponent="Men on a Mission",
         stip="With Pierre; title change on the UK tour", title="WWF Tag Team Championship"),
    dict(result="W", date="1994-03-31", promo="WWF", type="tag",
         event="House show, Sheffield", opponent="Men on a Mission",
         stip="With Pierre; third reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-04-26", promo="WWF", type="tag",
         event="Raw taping, Burlington, VT (aired May 2)", opponent="The Headshrinkers",
         stip="With Pierre; last reign ends", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-06-25", promo="WWF", type="tag",
         event="House show, Montreal Forum", opponent="The Headshrinkers",
         stip="Pierre and Johnny Polo turn on Jacques", title=""),
    dict(result="W", date="1994-10-21", promo="IND", type="singles", landmark=True,
         event="Montreal Forum, 16,843", opponent="Pierre Ouellet",
         stip="Retirement match; seated tombstone piledriver, Raymond at ringside", title=""),
    # ---- WCW and the WWF return
    dict(result="L", date="1996-09-09", promo="WCW", type="tag",
         event="WCW debut", opponent="The Nasty Boys",
         stip="Amazing French Canadians, with Carl Ouellet", title=""),
    dict(result="L", date="1996-11-24", promo="WCW", type="tag",
         event="World War 3 1996", opponent="Harlem Heat",
         stip="With Ouellet and Col. Robert Parker", title=""),
    dict(result="L", date="1997-01-21", promo="WCW", type="tag",
         event="Clash of the Champions XXXIV", opponent="The Steiner Brothers",
         stip="With Ouellet; last WCW match listed for the team", title=""),
    dict(result="W", date="1998-03-30", promo="WWF", type="tag",
         event="Shotgun Saturday Night dark match", opponent="Edge, Shawn Stasiak & Tom Brandi",
         stip="Six-man with Pierre and Raymond", title=""),
    dict(result="L", date="1998-08-02", promo="WWF", type="tag",
         event="WWF, Montreal", opponent="The New Age Outlaws",
         stip="Three-way with Mark Henry and the Godfather; last Quebecers match", title=""),
    # ---- later
    dict(result="W", date="2011-12-27", promo="IND", type="tag",
         event="Repentigny, Quebec", opponent="Kurrgan & Frank The Machine",
         stip="With son Jean-Jacques", title=""),
    dict(result="W", date="2026-05-30", promo="IND", type="multi", landmark=True,
         event="GPW Royal Rumble, Gatineau", opponent="Harry Smith",
         stip="Battle royal, aged 65 (result per Wikipedia)", title=""),
]

DATA = dict(
    slug="jacques-rougeau",
    name="Jacques Rougeau",
    realname="Jacques Rougeau Jr.",
    epithet="The Mountie",
    hook="Rougeau Brother, Mountie, Quebecer",
    art="jacques-rougeau",

    meta_desc=("Jacques Rougeau: the Fabulous Rougeau Brothers with Raymond, The Mountie and his "
               "two-day Intercontinental title reign in 1992, three WWF Tag Team title reigns as a "
               "Quebecer, the 1994 Montreal Forum farewell and his 2026 return. Dated and sourced."),
    og_desc=("All-American Boy, Mountie, Quebecer. Every Jacques Rougeau title change, dated and "
             "sourced, from the Montreal Forum to AEW in 2026."),
    tw_desc="Jacques Rougeau: Rougeau Brother, The Mountie, three-time WWF Tag Team Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;1&#8243;",
    weight_lb="257",
    vitals_tagline="The Mountie",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Jacques_Rougeau"),
        dict(ic="Q", title="The Quebecers", sub="Team history", tag="Read",
             href="https://en.wikipedia.org/wiki/The_Quebecers"),
        dict(ic="WWE", title="Where Are They Now? The Mountie", sub="WWE.com, 2011", tag="Read", charity=True,
             href="https://www.wwe.com/classics/wherearetheynow/mountiepart1"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Intercontinental Champion 1992 &middot; 3&times; WWF Tag Team Champion &middot; Fabulous Rougeau Brothers",
    hero_tag="Saint-Sulpice, Quebec &middot; billed from Montreal &middot; <em>Stampede &middot; Lutte "
             "Internationale &middot; WWF &middot; WCW &middot; 1977&ndash;2026</em>",
    now_label="NOW",
    now_bold="Semi-retired",
    now_tail=(" &middot; battle royal in Gatineau May 30, 2026; saluted with Raymond at AEW "
              "Redemption in Montreal July 26, 2026"),
    hstats=[
        dict(value="1",  x=True,  label="Intercontinental Reign"),
        dict(value="3",  x=True,  label="WWF Tag Team Reigns"),
        dict(value="2",  x=False, label="Days as IC Champion"),
        dict(value="16,843", x=False, label="Forum farewell, 1994"),
    ],
    ghost_link="The family name in Montreal, the villain everywhere else",
    vlabel="Est. 1977 &middot; Saint-Sulpice, Quebec",
    mono="JR",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Jacques Rougeau</b> is the son of Jacques Rougeau Sr., who trained him, and the nephew "
        "of Johnny Rougeau. His father and uncle were the original Rougeau Brothers, heroes in "
        "Quebec. Jacques debuted for Stu Hart's Stampede Wrestling in Calgary on October 14, 1977. "
        "He then teamed with his older brother Raymond in the family's Montreal promotion and "
        "worked in Alabama and Tennessee.",

        "The brothers signed with the WWF in February 1986 as clean-cut babyfaces. On August 10, "
        "1987 they beat the Hart Foundation for the tag titles at the Montreal Forum, but the "
        "decision was reversed over Jimmy Hart's megaphone. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1988</span>'
        '<span class="pull-cap">The heel turn: tiny flags, failed USA chants and a song called &ldquo;All-American Boys&rdquo;</span></span>'
        "A year later they turned heel under Jimmy Hart as the Fabulous Rougeau Brothers, fake "
        "patriots billed as soon to move to Memphis. They feuded with the Hart Foundation, the "
        "Rockers and the Bushwhackers. Raymond retired with a bad back in early 1990.",

        "Jacques came back in January 1991 as The Mountie, a crooked Royal Canadian Mounted Police "
        "parody with a real shock stick. He beat Tito Santana at WrestleMania VII and lost a "
        "Jailhouse Match to the Big Boss Man at SummerSlam. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">days as Intercontinental Champion, January 17&ndash;19, 1992</span></span>'
        "On January 17, 1992 he upset Bret Hart for the Intercontinental Championship. Roddy Piper "
        "took it two days later at the Royal Rumble.",

        "In July 1993 he returned with Pierre Ouellet as the Quebecers, managed by Johnny Polo. "
        "They took the WWF Tag Team Championship from the Steiner Brothers on September 13, 1993 "
        "and held it three times before the Headshrinkers won it in April 1994. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns with Pierre, 1993&ndash;1994</span></span>'
        "Pierre turned on him, and Jacques beat Pierre in a retirement match at the Montreal "
        "Forum on October 21, 1994 before 16,843 fans. He kept coming back: WCW in 1996, the WWF "
        "in 1998, his own school and promotion, a farewell with his sons in 2018 and a battle "
        "royal in Gatineau in 2026.",

        "Some records disagree. Wikipedia calls both a December 27, 2011 tag match and an August "
        "18, 2018 match with his sons his last match. WWE.com puts the move to Jimmy Hart in 1987, "
        "while the team article dates the heel turn to 1988. The Quebecers' second title win is "
        "dated January 17, 1994 only by a recap headline. The 2026 battle royal result comes from "
        "Wikipedia alone.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "IND"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "IND": "Montreal &amp; independents"},
        stats=[
            ("1&times;", "Intercontinental"),
            ("3&times;", "WWF Tag Team"),
            ("1986",     "WWF debut"),
            ("1991",     "The Mountie"),
            ("1993",     "The Quebecers"),
            ("2026",     "Latest match"),
        ],
        lead=("Forty-one dated bouts and title changes from 1986 to 2026, a highlight set and not a "
              "career count. No career win&ndash;loss total is published because none was verified. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",   "Intercontinental reign"),
            ("3",   "WWF Tag Team reigns"),
            ("2",   "days as IC Champion"),
            ("41",  "PWI 500, 1992"),
        ],
        lead="One singles belt for two days, three tag belts with Pierre, and a Montreal title the WWF never counted.",
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="January 17, 1992, from Bret Hart &middot; lost to Roddy Piper at the Royal Rumble, "
                     "January 19, 1992, by submission"),
            dict(ic="T", name="WWF Tag Team Championship", count="3",
                 sub="With Pierre Ouellet &middot; September 13, 1993, Raw, from the Steiner Brothers "
                     "&middot; regained from the 1-2-3 Kid and Marty Jannetty about a week after "
                     "January 10, 1994 &middot; March 31, 1994, Sheffield, from Men on a Mission "
                     "&middot; lost to the Headshrinkers, April 26, 1994"),
            dict(ic="MT", name="Montreal tag titles", count="&mdash;",
                 sub="With Raymond &middot; one list gives IWA International Tag Team wins in August "
                     "1983, July 2, 1984 and June 11, 1985; Wikipedia lists a Johnny Rougeau Tag Team "
                     "title &middot; sources disagree on name and count"),
            dict(ic="X", name="WWF Tag Team Championship (unrecognized)", count="0",
                 sub="August 10, 1987, Montreal Forum, over the Hart Foundation, announced and then "
                     "reversed to a disqualification"),
            dict(ic="PWI", name="Pro Wrestling Illustrated", count="3",
                 sub="PWI 500 No. 41, 1992 &middot; PWI Years No. 222 singles, 2003 &middot; No. 83 tag "
                     "team with Ouellet, 2003"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His first partner was his brother, '
              '<a class="opp-link" href="/wrestlers/raymond-rougeau/">Raymond Rougeau</a>. '
              'Neither of his WWF teams has its own page yet.'),
        cards=[
            dict(era="Late 1970s&ndash;1990",
                 name="The Fabulous Rougeau Brothers",
                 members="Jacques Rougeau, Raymond Rougeau; managed by Jimmy Hart from the heel turn",
                 desc="Montreal stars, then WWF babyfaces from February 1986. Turned into the "
                      "All-American Boys around 1988. Ended when Raymond retired in early 1990."),
            dict(era="1993&ndash;1994 &middot; 1996&ndash;1998",
                 name="The Quebecers",
                 members="Jacques Rougeau, Pierre Ouellet; managed by Johnny Polo",
                 desc="Three WWF Tag Team title reigns. Billed as the Amazing French Canadians in "
                      "WCW with Col. Robert Parker. Last match together August 2, 1998."),
            dict(era="SummerSlam 1989 &middot; Survivor Series 1989",
                 name="Six-man and elimination partners",
                 members="With Rick Martel; the Rude Brood with Rick Rude and Mr. Perfect",
                 desc="Beat the Rockers and Tito Santana at SummerSlam, then Roddy's Rowdies at "
                      "Survivor Series."),
            dict(era="WCW &middot; 2000",
                 name="Team Canada",
                 members="Lance Storm's group, with Carl Ouellet",
                 desc="Enforcer for Storm's Canadian Rules match at New Blood Rising, August 13, 2000."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A hometown hero in Quebec and a heel nearly everywhere else.",
        cards=[
            dict(mono="RB", era="1986&ndash;1988", name="Rougeau Brother",
                 desc="Clean-cut babyface tag team with Raymond in the WWF's first two years."),
            dict(mono="AA", era="1988&ndash;1990", name="All-American Boy",
                 desc="Mock patriot with tiny flags, a self-sung theme and a fake move to Memphis."),
            dict(mono="MT", era="1991&ndash;1992", name="The Mountie",
                 desc="Crooked RCMP parody with a shock stick. He used his real name in Canada after "
                      "the real RCMP sued."),
            dict(mono="QJ", era="1993&ndash;1998", name="Quebecer Jacques",
                 desc="Tag champion with Pierre; the theme was a jab at the Mountie gimmick."),
            dict(mono="JR", era="Listed name", name="Jerry Roberts",
                 desc="A ring name Wikipedia lists for him."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Calgary, Montreal, the WWF, WCW and back to Quebec.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="Stampede Wrestling, Calgary, October 14."),
            dict(year="1983&ndash;85", title="Montreal tag champions",
                 desc="Montreal tag title wins with Raymond in 1983, 1984 and 1985."),
            dict(year="1986", title="WWF",
                 desc="Debuts in Australia February 26; beats the Dream Team at The Big Event."),
            dict(year="1987", title="WrestleMania III and the Forum",
                 desc="Loses to the Dream Team March 29; the August 10 title win is reversed."),
            dict(year="1988", title="Heel turn",
                 desc="All-American Boys under Jimmy Hart; draw with the British Bulldogs at SummerSlam."),
            dict(year="1989", title="Rockers and Bushwhackers",
                 desc="Loses at WrestleMania V; wins the SummerSlam six-man and the Survivor Series match."),
            dict(year="1990", title="Raymond retires",
                 desc="Royal Rumble loss to the Bushwhackers January 21 ends the team."),
            dict(year="1991", title="The Mountie",
                 desc="Royal Rumble debut, WrestleMania VII win, SummerSlam Jailhouse Match."),
            dict(year="1992", title="Intercontinental Champion",
                 desc="Wins it January 17, loses it January 19; leaves the WWF in October."),
            dict(year="1993", title="The Quebecers",
                 desc="Debut July 24; tag champions September 13; Survivor Series main event."),
            dict(year="1994", title="Three reigns, then the Forum",
                 desc="Title changes in January and March; retirement match October 21."),
            dict(year="1996", title="WCW",
                 desc="Amazing French Canadians debut September 9."),
            dict(year="1998", title="WWF return and school",
                 desc="WrestleMania XIV battle royal; last Quebecers match August 2; opens his school."),
            dict(year="2018", title="Farewell with his sons",
                 desc="August 18; closes the school."),
            dict(year="2026", title="Back again",
                 desc="Gatineau battle royal May 30; AEW Redemption salute July 26."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of his feuds were with teams, and most went through Jimmy Hart's megaphone.",
        cards=[
            dict(name="The Hart Foundation",
                 desc="Beaten in 1986, beaten and then not beaten at the Forum in 1987, feuded with in "
                      "1988 and 1989. Bret lost the Intercontinental title to him in 1992."),
            dict(name="Roddy Piper",
                 desc="Took the Intercontinental title at the 1992 Royal Rumble and won the rematch in a "
                      "Shock Proof vest."),
            dict(name="The Bushwhackers",
                 desc="Beat the Rougeaus at WrestleMania V and in Raymond's last WWF match."),
            dict(name="The Rockers",
                 desc="The 1989 feud, including a megaphone shot to Shawn Michaels' throat."),
            dict(name="The Steiner Brothers",
                 desc="Lost the tag titles to the Quebecers on Raw in 1993 and beat them at Clash XXXIV in 1997."),
            dict(name="Men on a Mission",
                 desc="Lost at WrestleMania X, then traded the titles on the 1994 UK tour."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Theme Songs &amp; Appearances",
        lead="He sang his own heel theme and his partner's later theme mocked his old one.",
        rows=[
            dict(when="1988", title="&ldquo;All-American Boys&rdquo;", kind="Song",
                 desc="Upbeat rock theme sung by the Rougeaus themselves."),
            dict(when="1991", title="The Mountie theme", kind="Song",
                 desc="Later reworked for the Quebecers as a jab at the Mountie gimmick."),
            dict(when="1994", title="&ldquo;We Are the Champions&rdquo;", kind="Entrance",
                 desc="Queen's song played for his October 21, 1994 retirement match."),
            dict(when="2011", title="Where Are They Now? The Mountie", kind="Web",
                 desc="WWE.com feature, January 25, 2011."),
            dict(when="2026", title="AEW Redemption Buy In", kind="TV",
                 desc="Montreal salute to 80 years of the Rougeau family, with Raymond and Matt Menard, "
                      "July 26, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("16,843", "Forum farewell crowd"),
            ("2", "Days with the IC title"),
            ("3&times;", "Tag reigns in 8 months"),
        ],
        rows=[
            dict(name="Retirement match sellout",
                 sub="16,843 at the Montreal Forum, October 21, 1994."),
            dict(name="One of the shortest Intercontinental reigns",
                 sub="January 17 to January 19, 1992."),
            dict(name="Three WWF Tag Team reigns",
                 sub="September 13, 1993 to April 26, 1994, with Pierre Ouellet."),
            dict(name="Beat Hollywood Hogan in Montreal",
                 sub="1997, at the Molson Centre, on a show Rougeau says he organized."),
            dict(name="Matches from 1977 to 2026",
                 sub="From his Stampede debut to the May 30, 2026 battle royal in Gatineau."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 2026 "
                  "battle royal result is from Wikipedia alone."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Jacques Rougeau", href="https://en.wikipedia.org/wiki/Jacques_Rougeau"),
        dict(k="Wikipedia", v="The Fabulous Rougeaus", href="https://en.wikipedia.org/wiki/The_Fabulous_Rougeaus"),
        dict(k="Wikipedia", v="The Quebecers", href="https://en.wikipedia.org/wiki/The_Quebecers"),
        dict(k="WWE.com", v="Where Are They Now? The Mountie, 2011",
             href="https://www.wwe.com/classics/wherearetheynow/mountiepart1"),
        dict(k="Online World of Wrestling", v="Fabulous Rougeau Brothers",
             href="https://www.onlineworldofwrestling.com/profile/fabulous-rougeau-brothers"),
        dict(k="Fightful", v="Rougeau family at AEW Redemption, July 26, 2026",
             href="https://www.fightful.com/wrestling-news/rougeau-family-honored-at-aew-redemption-take-out-rocky-romero/"),
        dict(k="Wrestling Inc.", v="Redemption appearance details, July 31, 2026",
             href="https://www.wrestlinginc.com/2228345/aew-redemption-2026-jacques-rougeau-raymond-appearance-tantrum/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jacques-rougeau.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who are the Fabulous Rougeau Brothers?",
            a="Jacques and Raymond Rougeau, brothers from a Montreal wrestling family. They teamed in "
              "the WWF from 1986 to 1990 and became fake-patriot heels under Jimmy Hart around 1988.",
            q_ld="Who were the Fabulous Rougeau Brothers?",
            a_ld="The Fabulous Rougeau Brothers were Jacques and Raymond Rougeau, a WWF tag team from "
                 "1986 to 1990 managed by Jimmy Hart after their heel turn."),
        dict(
            q="Did the Rougeaus ever win the WWF tag titles?",
            a="Not officially. They beat the Hart Foundation at the Montreal Forum on August 10, 1987, "
              "but the decision was reversed because the megaphone was used. The WWF never recognized it.",
            q_ld="Did Jacques and Raymond Rougeau win the WWF Tag Team Championship?",
            a_ld="Jacques and Raymond Rougeau were announced as winners over the Hart Foundation on "
                 "August 10, 1987, but the result was reversed and the WWF never recognized the title change."),
        dict(
            q="Who was The Mountie?",
            a="Jacques Rougeau, from 1991 to 1992. The character was a crooked Mountie with a shock "
              "stick, managed by Jimmy Hart.",
            q_ld="Which wrestler played The Mountie in the WWF?",
            a_ld="Jacques Rougeau played The Mountie in the WWF in 1991 and 1992, managed by Jimmy Hart."),
        dict(
            q="How long was The Mountie Intercontinental Champion?",
            a="Two days. He beat Bret Hart on January 17, 1992 and lost to Roddy Piper at the Royal "
              "Rumble on January 19, 1992.",
            q_ld="How long did Jacques Rougeau hold the Intercontinental Championship?",
            a_ld="Jacques Rougeau held the WWF Intercontinental Championship for two days, from January "
                 "17, 1992 to January 19, 1992."),
        dict(
            q="How many times did the Quebecers win the WWF Tag Team titles?",
            a="Three. First from the Steiner Brothers on September 13, 1993, then from the 1-2-3 Kid and "
              "Marty Jannetty in January 1994, then from Men on a Mission on March 31, 1994.",
            q_ld="How many WWF Tag Team Championships did Jacques Rougeau win?",
            a_ld="Jacques Rougeau won the WWF Tag Team Championship three times with Pierre Ouellet as "
                 "the Quebecers in 1993 and 1994."),
        dict(
            q="Who managed the Quebecers?",
            a="Johnny Polo, who later wrestled as Raven. In WCW the team was managed by Col. Robert Parker.",
            q_ld="Who was the manager of the Quebecers?",
            a_ld="Johnny Polo managed the Quebecers in the WWF. Col. Robert Parker managed them in WCW."),
        dict(
            q="What was Jacques Rougeau's retirement match?",
            a="He beat his former partner Pierre at the Montreal Forum on October 21, 1994 before a "
              "sellout crowd of 16,843. He has come back several times since.",
            q_ld="When was Jacques Rougeau's retirement match at the Montreal Forum?",
            a_ld="Jacques Rougeau beat Pierre Ouellet in a retirement match at the Montreal Forum on "
                 "October 21, 1994, before 16,843 fans."),
        dict(
            q="Did Jacques Rougeau beat Hulk Hogan?",
            a="Yes, in 1997 at the Molson Centre in Montreal, on a show Rougeau says he paid for and "
              "organized. Hogan was WCW Champion at the time.",
            q_ld="When did Jacques Rougeau beat Hulk Hogan?",
            a_ld="Jacques Rougeau beat Hollywood Hogan at the Molson Centre in Montreal in 1997."),
        dict(
            q="How is Jacques related to Raymond Rougeau?",
            a="Raymond is his older brother and was his tag partner from the 1970s until 1990. Their "
              "father and uncle were the first Rougeau Brothers.",
            q_ld="Are Jacques and Raymond Rougeau brothers?",
            a_ld="Yes. Raymond Rougeau is Jacques Rougeau's older brother and his former WWF tag team partner."),
        dict(
            q="What is Jacques Rougeau doing now?",
            a="He wrestled a battle royal in Gatineau on May 30, 2026, aged 65. On July 26, 2026 he and "
              "Raymond were saluted at AEW Redemption in Montreal.",
            q_ld="Is Jacques Rougeau still wrestling?",
            a_ld="Jacques Rougeau, born June 13, 1960, wrestled a battle royal in Gatineau, Quebec on "
                 "May 30, 2026 and appeared at AEW Redemption in Montreal on July 26, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jacques Rougeau Jr."),
        dict(label="Born", value="June 13, 1960", sub="Saint-Sulpice, Quebec &middot; age 66"),
        dict(label="Billed from", value="Montreal, Quebec"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="257 lb", sub="117 kg &middot; as billed"),
        dict(label="Trained by", value="Jacques Rougeau Sr."),
        dict(label="Debut", value="October 14, 1977", sub="Stampede Wrestling"),
        dict(label="Teams", value="Fabulous Rougeau Brothers &middot; The Quebecers"),
        dict(label="Managed by", value="Jimmy Hart &middot; Johnny Polo"),
        dict(label="Also known as", value="The Mountie &middot; Jerry Roberts"),
        dict(label="Family", value="Brother Raymond &middot; uncle Johnny Rougeau"),
        dict(label="Latest match", value="May 30, 2026", sub="Gatineau, Quebec"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1960-06-13",
    bornplace="Saint-Sulpice, Quebec, Canada",
    nationality="Canada",
    height_cm=185,
    weight_kg=117,
    ld=dict(
        alternateName=["Jacques Rougeau Jr.", "The Mountie", "Jerry Roberts", "Quebecer Jacques"],
        award=["WWF Intercontinental Championship (1 reign)",
               "WWF Tag Team Championship (3 reigns, with Pierre Ouellet)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Montreal wrestling"],
        description="Jacques Rougeau is a Canadian professional wrestler from a Montreal wrestling "
                    "family. He teamed with his brother Raymond as the Fabulous Rougeau Brothers in "
                    "the WWF from 1986 to 1990, held the Intercontinental Championship as The Mountie "
                    "in 1992, and won the WWF Tag Team Championship three times with Pierre Ouellet "
                    "as the Quebecers.",
        sameAs=["https://en.wikipedia.org/wiki/Jacques_Rougeau"],
    ),
)
