# -*- coding: utf-8 -*-
"""Kevin Nash - dossier data.

Built from data/kevin-nash.md (compiled November 9, 2026). Every row carries a
day-precision date from a source listed there. The page covers the whole career:
Tennessee basketball and Germany, WCW's Steel, Oz and Vinnie Vegas, WWF Diesel,
the Kliq, The Outsiders and the nWo, four recognized WCW World title reigns, WWE
2002-2003 and 2011-2014, TNA 2004-2010, and his last match in 2018.

/wrestlers/diesel/ is a separate persona page owned elsewhere. It is mentioned
and linked from the overview and the personas section, never edited from here.

Deliberate omissions:
  * No career win-loss total. None is verifiable (Cagematch is JS-gated). The old
    page's "534-312, 62%" record and finish-method percentages were fabricated.
  * No walk-out theme band. Neither the Diesel theme nor the Wolfpac / nWo theme
    could be verified with a stable listening link to the band's standard.
  * No social links: none were authenticated this session.
  * The May 19, 1996 Madison Square Garden cage match with Shawn Michaels (the
    Curtain Call night) has no row: the result was not verified.
  * Debut-night rows for Steel (Clash XII, 1990) and Vinnie Vegas (Clash XVIII,
    1992) are omitted: the debuts are sourced, the match results are not.
  * Royal Rumble 2011 and 2014 entry numbers are not stated: Wikipedia's prose
    and results tables disagree on both.
  * The unrecognized January 26, 2000 WCW title "reign" is mentioned in the
    titles sub-line but not counted.
  * The 2022 death of his son Tristen is in the .md for completeness and kept off
    the page as a private family matter.
"""

ROWS = [
    # ------------------------------------------------------------ WCW 1990-1993
    dict(result="L", date="1991-07-14", promo="WCW",
         event="The Great American Bash, Baltimore", opponent="Ron Simmons",
         stip="Singles as Oz, 7:55", title=""),
    # ------------------------------------------------------------ WWF 1993-1996
    dict(result="L", date="1994-01-22", promo="WWF", landmark=True,
         event="Royal Rumble, Providence", opponent="Royal Rumble field",
         stip="Entrant 13, seven eliminations in 17:41 before five men dumped him", title=""),
    dict(result="W", date="1994-04-13", promo="WWF", landmark=True,
         event="Superstars taping, Rochester", opponent="Razor Ramon",
         stip="Singles, Shawn Michaels interferes, aired April 30", title="WWF Intercontinental Championship"),
    dict(result="W", date="1994-08-28", promo="WWF", type="tag",
         event="House show", opponent="The Headshrinkers",
         stip="Tag with Shawn Michaels", title="WWF World Tag Team Championship"),
    dict(result="L", date="1994-08-29", promo="WWF",
         event="SummerSlam, Chicago", opponent="Razor Ramon",
         stip="Singles, Intercontinental reign ends", title="WWF Intercontinental Championship"),
    dict(result="L", date="1994-11-23", promo="WWF", type="tag",
         event="Survivor Series, San Antonio", opponent="The Bad Guys (Razor Ramon and team)",
         stip="5-on-5 elimination, Teamsters counted out after Michaels' superkick hits Diesel", title=""),
    dict(result="W", date="1994-11-26", promo="WWF", landmark=True,
         event="House show, Madison Square Garden", opponent="Bob Backlund",
         stip="Big boot and jackknife powerbomb, about eight seconds as reported", title="WWF Championship"),
    dict(result="D", date="1995-01-22", promo="WWF",
         event="Royal Rumble, Tampa", opponent="Bret Hart",
         stip="Singles, ruled a draw after 27:19, title retained", title="WWF Championship"),
    dict(result="W", date="1995-04-02", promo="WWF", landmark=True,
         event="WrestleMania XI, Hartford", opponent="Shawn Michaels",
         stip="Singles, 20:35, PWI Match of the Year", title="WWF Championship"),
    dict(result="W", date="1995-05-14", promo="WWF",
         event="In Your House, Syracuse", opponent="Sid",
         stip="Won by disqualification when Tatanka ran in", title="WWF Championship"),
    dict(result="W", date="1995-07-23", promo="WWF",
         event="In Your House 2, Nashville", opponent="Sycho Sid",
         stip="Lumberjack match", title="WWF Championship"),
    dict(result="W", date="1995-08-27", promo="WWF",
         event="SummerSlam, Pittsburgh", opponent="King Mabel",
         stip="Singles, 9:14", title="WWF Championship"),
    dict(result="W", date="1995-09-24", promo="WWF", type="tag",
         event="In Your House 3, Saginaw", opponent="Owen Hart & Yokozuna",
         stip="Tag with Michaels, titles returned the next night on Raw", title="WWF World Tag Team Championship"),
    dict(result="L", date="1995-11-19", promo="WWF", landmark=True,
         event="Survivor Series, Landover", opponent="Bret Hart",
         stip="No disqualification, small package at 24:54, 358-day reign ends", title="WWF Championship"),
    dict(result="L", date="1996-02-18", promo="WWF",
         event="In Your House 6, Louisville", opponent="Bret Hart",
         stip="Steel cage, The Undertaker drags him under the ring", title="WWF Championship"),
    dict(result="L", date="1996-03-31", promo="WWF",
         event="WrestleMania XII, Anaheim", opponent="The Undertaker",
         stip="Singles, 16:46", title=""),
    dict(result="L", date="1996-04-28", promo="WWF",
         event="In Your House 7, Omaha", opponent="Shawn Michaels",
         stip="No holds barred, his last WWF pay-per-view until 2002", title="WWF Championship"),
    # ------------------------------------------------------------ WCW 1996-2001
    dict(result="NC", date="1996-07-07", promo="WCW", landmark=True, type="tag",
         event="Bash at the Beach, Daytona Beach", opponent="Randy Savage, Sting & Lex Luger",
         stip="Six-man with Scott Hall and the mystery partner, Hulk Hogan. The nWo is born",
         title=""),
    dict(result="W", date="1996-10-27", promo="WCW", landmark=True, type="tag",
         event="Halloween Havoc, Las Vegas", opponent="Harlem Heat",
         stip="Tag with Scott Hall, first Outsiders reign", title="WCW World Tag Team Championship"),
    dict(result="W", date="1998-02-22", promo="WCW", type="tag",
         event="SuperBrawl VIII, Daly City", opponent="The Steiner Brothers",
         stip="Tag with Hall, Scott Steiner turns on Rick", title="WCW World Tag Team Championship"),
    dict(result="L", date="1998-05-17", promo="WCW", type="tag",
         event="Slamboree, Worcester", opponent="Sting & The Giant",
         stip="Tag with Hall, who hits him with a belt. The Outsiders split", title="WCW World Tag Team Championship"),
    dict(result="W", date="1998-11-22", promo="WCW",
         event="World War 3, Auburn Hills", opponent="59 others, last Lex Luger",
         stip="60-man three-ring battle royal for a Starrcade title shot", title=""),
    dict(result="W", date="1998-12-27", promo="WCW", landmark=True,
         event="Starrcade, Washington, D.C.", opponent="Goldberg",
         stip="No disqualification, Hall's stun gun, ends the streak at 173-0", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1999-01-04", promo="WCW", landmark=True,
         event="Nitro, Georgia Dome, Atlanta", opponent="Hollywood Hogan",
         stip="The Fingerpoke of Doom: one poke, Nash lies down, the nWo reunites", title="WCW World Heavyweight Championship"),
    dict(result="W", date="1999-02-21", promo="WCW", type="tag",
         event="SuperBrawl IX, Oakland", opponent="Konnan & Rey Mysterio",
         stip="Hair vs mask with Hall. Mysterio unmasks", title=""),
    dict(result="W", date="1999-05-09", promo="WCW", landmark=True,
         event="Slamboree, St. Louis", opponent="Diamond Dallas Page",
         stip="Restarted as no disqualification, jackknife powerbomb at 18:23", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1999-07-11", promo="WCW", type="tag",
         event="Bash at the Beach, Fort Lauderdale", opponent="Randy Savage & Sid Vicious",
         stip="Tag with Sting, title goes to whoever scores the fall. Savage pins Nash", title="WCW World Heavyweight Championship"),
    dict(result="W", date="1999-12-13", promo="WCW", type="tag",
         event="Nitro, New Orleans", opponent="Bret Hart & Goldberg",
         stip="Tag with Hall, sixth and last Outsiders reign", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-08-28", promo="WCW",
         event="Nitro, Las Cruces", opponent="Booker T",
         stip="Singles, Jeff Jarrett as special referee", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-09-17", promo="WCW",
         event="Fall Brawl, Buffalo", opponent="Booker T",
         stip="Caged Heat match, 9:02", title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-11-26", promo="WCW", type="tag",
         event="Mayhem, Milwaukee", opponent="Chuck Palumbo & Shawn Stasiak",
         stip="Tag with Diamond Dallas Page as The Insiders, 14:55", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-12-17", promo="WCW", type="tag",
         event="Starrcade, Washington, D.C.", opponent="Chuck Palumbo & Shawn Stasiak",
         stip="Tag with Page, 12:04", title="WCW World Tag Team Championship"),
    dict(result="L", date="2001-01-14", promo="WCW", type="tag",
         event="Sin, Indianapolis", opponent="Sean O'Haire & Chuck Palumbo",
         stip="Tag with Page, pinned after a Seanton Bomb", title="WCW World Tag Team Championship"),
    # ------------------------------------------------------------ WWE 2003
    dict(result="W", date="2003-05-18", promo="WWE",
         event="Judgment\u00a0Day, Charlotte"  # NBSP: stops the autolinker sending the 2003 PPV to /factions/judgment-day/
        , opponent="Triple H",
         stip="Won by disqualification after a sledgehammer shot to the referee, no title change",
         title="World\u00a0Heavyweight Championship"),
    dict(result="L", date="2003-06-15", promo="WWE", landmark=True,
         event="Bad Blood, Houston", opponent="Triple H",
         stip="Hell in a Cell, Mick Foley as special referee, 21:01", title="World\u00a0Heavyweight Championship"),
    dict(result="L", date="2003-08-24", promo="WWE",
         event="SummerSlam, Phoenix", opponent="Triple H, Goldberg, Chris Jericho, Randy Orton & Shawn Michaels",
         stip="Elimination\u00a0Chamber match, first out at 8:05, pinned by Jericho", title="World\u00a0Heavyweight Championship"),
    # ------------------------------------------------------------ TNA 2004-2010
    dict(result="L", date="2004-12-05", promo="TNA", type="tag",
         event="Turning Point, Orlando", opponent="AJ Styles, Jeff Hardy & Randy Savage",
         stip="Six-man with Jeff Jarrett and Scott Hall as the Kings of Wrestling", title=""),
    dict(result="W", date="2009-07-19", promo="TNA",
         event="Victory Road, Orlando", opponent="AJ Styles",
         stip="Singles, 14:07", title="TNA Legends Championship"),
    dict(result="W", date="2009-08-16", promo="TNA",
         event="Hard Justice, Orlando", opponent="Mick Foley",
         stip="Singles, 10:38, second reign", title="TNA Legends Championship"),
    dict(result="L", date="2009-10-18", promo="TNA",
         event="Bound for Glory, Irvine", opponent="Eric Young & Hernandez",
         stip="Three-way, Eric Young wins, 8:50", title="TNA Legends Championship"),
    dict(result="W", date="2010-05-04", promo="TNA", type="tag",
         event="Impact taping (aired May 13)", opponent="Matt Morgan",
         stip="Feast or Fired cash-in with Hall, Eric Young added under the Freebird rule",
         title="TNA World Tag Team Championship"),
    # ------------------------------------------------------------ WWE 2011-2014
    dict(result="L", date="2011-01-30", promo="WWE",
         event="Royal Rumble, Boston", opponent="Royal Rumble field",
         stip="Back as Diesel, eliminated by Wade Barrett after 2:45", title=""),
    dict(result="L", date="2011-12-18", promo="WWE",
         event="TLC, Baltimore", opponent="Triple H",
         stip="Sledgehammer ladder match, 18:13", title=""),
    dict(result="L", date="2014-01-26", promo="WWE",
         event="Royal Rumble, Pittsburgh", opponent="Royal Rumble field",
         stip="Eliminated by Roman Reigns", title=""),
    # ------------------------------------------------------------ final match
    dict(result="W", date="2018-08-10", promo="IND", landmark=True,
         event="Big Time Wrestling", opponent="Flex Armstrong",
         stip="Singles, his last match", title="BTW Heavyweight Championship"),
]

DATA = dict(
    slug="kevin-nash",
    name="Kevin Nash",
    realname="Kevin Scott Nash",
    epithet="Big Daddy Cool",
    hook="Record & Legacy",
    art="kevin-nash",

    meta_desc=("Kevin Nash: Diesel's 358-day WWF Championship reign, nWo co-founder, four "
               "recognized WCW World title reigns, nine WCW tag titles, the Fingerpoke of Doom "
               "and two WWE Hall of Fame inductions. Full record and career."),
    og_desc=("Kevin Nash's whole career on one page: Tennessee basketball, Oz and Vinnie Vegas, "
             "Diesel's year as WWF Champion, The Outsiders, the nWo, Starrcade 1998, the "
             "Fingerpoke of Doom, TNA, Magic Mike and the Kliq This podcast."),
    tw_desc="Kevin Nash: Diesel, the Outsiders, the nWo, Starrcade 1998 and the Fingerpoke of Doom.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1990",
    height_imp="6&#8242;10&#8243;",
    weight_lb="328",
    world_titles="5",
    vitals_tagline="Big Daddy Cool",
    support_note="Merch &middot; Games &middot; Listen",
    sp_items=[
        dict(ic="KN", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable legend in the 2K series",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="KT", title="Kliq This", sub="Weekly podcast with Sean Oliver", tag="Listen",
             charity=True, href="https://www.patreon.com/KliqThisTV/about"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Big Daddy Cool &middot; Diesel &middot; The Outsider",
    hero_tag="Detroit, Michigan &middot; <em>WCW &middot; WWF &middot; nWo &middot; WWE &middot; TNA &middot; 1990&ndash;2018</em>",
    now_label="NOW",
    now_bold="Retired, co-host of Kliq This",
    now_tail=(" &middot; last match August 10, 2018 &middot; WWE Hall of Fame 2015, and again with "
              "the nWo in 2020 &middot; inducted Dennis Rodman with Sean Waltman in April 2026"),
    hstats=[
        dict(value="358", x=False, label="Days as WWF Champion"),
        dict(value="4",   x=True,  label="WCW World title reigns"),
        dict(value="9",   x=True,  label="WCW World Tag reigns"),
        dict(value="2",   x=True,  label="Hall of Fame inductions"),
    ],
    ghost_link="From Asheville in 1990 to his last match in 2018",
    vlabel="Est. 1990 &middot; Detroit, Michigan",
    mono="KN",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Kevin Nash</b> played center for the University of Tennessee from 1977 to 1980, then "
        "took his 6-foot-10 frame to pro basketball in West Germany until a torn ACL ended it in "
        "1981. He stayed in Germany with the U.S. Army as a military policeman through 1983. WCW "
        "put him on television on September 5, 1990 as Steel of the Master Blasters. Then came "
        "Oz, a wizard gimmick the Wrestling Observer named the worst of 1991, and Vinnie Vegas, "
        "a lounge-act heavy who carried Diamond Dallas Page&rsquo;s bags beside a young Scott "
        "Hall. None of it stuck.",

        "The WWF did. He arrived in June 1993 as "
        '<a href="/wrestlers/diesel/">Diesel</a>, Shawn Michaels&rsquo; bodyguard, and in 1994 '
        "he collected titles in a hurry: seven eliminations at the Royal Rumble, the "
        "Intercontinental Championship from Razor Ramon in April, and the tag titles with "
        "Michaels in August. On November 26, 1994 he beat Bob Backlund at Madison Square Garden "
        "for the WWF Championship in about eight seconds, as the match is usually reported. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">358</span>'
        '<span class="pull-cap">days as WWF Champion, the longest reign of the 1990s</span></span>'
        "He held it for 358 days, beat Michaels at WrestleMania XI, and lost it to Bret Hart at "
        "Survivor Series on November 19, 1995. That made him the WWF&rsquo;s third Triple Crown "
        "Champion.",

        "Backstage he ran with Michaels, Hall, Sean Waltman and Triple H as the Kliq. In 1996 "
        "he and Hall left for WCW, where they were The Outsiders. At Bash at the Beach on July 7, "
        "1996 their third man was Hulk Hogan, and the "
        '<a href="/factions/nwo/">nWo</a> was born. Nash won the WCW World Tag Team Championship '
        "nine times: six with Hall, one with Sting and two with Diamond Dallas Page. He won the "
        "1998 World War 3 battle royal, and at Starrcade on December 27, 1998, a stun gun from "
        "Hall and a jackknife powerbomb ended Goldberg&rsquo;s 173-match winning streak. Eight "
        "days later, on Nitro at the Georgia Dome, Hogan poked him in the chest and Nash lay "
        "down. The Fingerpoke of Doom reunited the nWo and is often called the start of "
        "WCW&rsquo;s decline.",

        "Setting the record straight, because the old version of this page got the 1994 title "
        "wrong: Diesel did not beat Bret Hart at Survivor Series 1994. Bob Backlund did, and "
        "Diesel took the belt from Backlund three days later in New York. The old page also "
        "listed an &ldquo;In Your House&rdquo; title defense from 1994, a year before the first "
        "In Your House, and a WrestleMania ladder loss to Michaels that never happened. His "
        "WrestleMania XII match was a loss to The Undertaker. He never held a TNA World title, "
        "and the old 534-312 record had no source.",

        "Nash also had a hand behind the curtain. He has said he offered Eric Bischoff to take "
        "over the WCW book on a temporary basis, and told RF Video his booking started in "
        "February 1999. He held four recognized WCW World titles, the last from Booker T in "
        "August 2000. Back in the WWF in 2002, injuries cost him most of the year, and in 2003 "
        "he lost a Hell in a Cell match to Triple H. TNA followed from 2004 to 2010, with two "
        "Legends title reigns. He went into the WWE Hall of Fame in 2015, inducted by Michaels, "
        "and again with the nWo in the 2020 class. His last match came on August 10, 2018. "
        "Today he co-hosts the weekly podcast <i>Kliq This</i> and has a film career that runs "
        "from <i>Magic Mike</i> to <i>John Wick</i>.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWF", "WCW", "WWE", "TNA", "IND"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "WWE": "WWE", "TNA": "TNA", "IND": "Indies"},
        stats=[
            ("1&times;", "WWF Champion"),
            ("358",      "Days as WWF Champion"),
            ("4&times;", "WCW World"),
            ("9&times;", "WCW World Tag"),
            ("1&times;", "Intercontinental"),
            ("1998",     "World War 3 winner"),
        ],
        lead=("Forty-five documented bouts, from Oz losing to Ron Simmons in 1991 to the 2018 "
              "match that ended the career. Every WWF and WCW World title change, every Diesel "
              "pay-per-view title defense we could date to the night, the nWo&rsquo;s first "
              "match, Starrcade 1998 and the Fingerpoke of Doom. This is a selected ledger, not a "
              "career count: no verified win&ndash;loss total exists, and none is estimated. "
              "Filter by promotion or match type, sort any column, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the legacy rests on. No Dave Meltzer rating was verified for any "
                    "of them, so a dash means no rating is claimed."),
    signature=[
        dict(rating="&mdash;", event="WrestleMania XI, Hartford", opponent="Shawn Michaels",
             stip="WWF Championship, PWI Match of the Year for 1995"),
        dict(rating="&mdash;", event="House show 1994, Madison Square Garden", opponent="Bob Backlund",
             stip="The WWF Championship in about eight seconds"),
        dict(rating="&mdash;", event="Survivor Series 1995, Landover", opponent="Bret Hart",
             stip="No disqualification, the 358-day reign ends"),
        dict(rating="&mdash;", event="Bash at the Beach 1996, Daytona Beach",
             opponent="Randy Savage, Sting and Lex Luger",
             stip="The Outsiders reveal their third man, Hulk Hogan",
             url="/matches/nwo-formation-bash-at-the-beach-1996/"),
        dict(rating="&mdash;", event="Starrcade 1998, Washington, D.C.", opponent="Goldberg",
             stip="No disqualification, the streak ends at 173-0"),
        dict(rating="&mdash;", event="Bad Blood 2003, Houston", opponent="Triple H",
             stip="Hell in a Cell for the World\u00a0Heavyweight Championship"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Champion"),
            ("4&times;", "WCW World"),
            ("9&times;", "WCW World Tag"),
            ("358",      "Days as WWF Champion"),
        ],
        lead=("Five world titles across two companies, and twelve world tag team reigns. Days are "
              "as the title histories count them."),
        rows=[
            dict(ic="W", name="WWF Championship", count="1",
                 sub="November 26, 1994, Madison Square Garden, over Bob Backlund, three days after "
                     "Backlund won it from Bret Hart &middot; lost November 19, 1995, Survivor "
                     "Series, to Hart &middot; 358 days, the longest reign of the 1990s"),
            dict(ic="H", name="WCW World Heavyweight Championship", count="4",
                 sub="December 27, 1998, Starrcade, over Goldberg (8 days) &middot; May 9, 1999, "
                     "Slamboree, over Diamond Dallas Page (63) &middot; May 24, 2000, Thunder (6) "
                     "&middot; August 28, 2000, Nitro, over Booker T (20) &middot; a January 26, "
                     "2000 reign he awarded himself as Commissioner is not recognized"),
            dict(ic="T", name="WCW World Tag Team Championship", count="9",
                 sub="Six with Scott Hall as The Outsiders, October 27, 1996 to December 13, 1999 "
                     "&middot; one with Sting, June 14, 1998 &middot; two with Diamond Dallas Page as "
                     "The Insiders, Mayhem and Starrcade 2000"),
            dict(ic="I", name="WWF Intercontinental Championship", count="1",
                 sub="April 13, 1994, Superstars taping in Rochester, over Razor Ramon &middot; lost "
                     "back to Ramon at SummerSlam on August 29, 1994"),
            dict(ic="P", name="WWF World Tag Team Championship", count="2",
                 sub="With Shawn Michaels &middot; August 28, 1994 over The Headshrinkers (86 days, "
                     "vacated after Survivor Series) &middot; September 24, 1995, In Your House 3, "
                     "returned to Owen Hart and Yokozuna the next night"),
            dict(ic="L", name="TNA Legends Championship", count="2",
                 sub="July 19, 2009, Victory Road, over AJ Styles &middot; August 16, 2009, Hard "
                     "Justice, over Mick Foley &middot; lost at Bound for Glory on October 18, 2009"),
            dict(ic="N", name="TNA World Tag Team Championship", count="1",
                 sub="With Hall and Eric Young under the Freebird rule &middot; taped May 4, 2010 "
                     "&middot; stripped at the June 14, 2010 tapings"),
            dict(ic="B", name="BTW Heavyweight Championship", count="1",
                 sub="August 10, 2018, over Flex Armstrong, in his last match"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Teams and groups across four promotions. The Outsiders and the nWo are the ones history kept.",
        cards=[
            dict(era="WCW &middot; 1990&ndash;1991", name="The Master Blasters",
                 members="Steel (Kevin Nash), Iron, then Blade",
                 desc="His first act, debuted at Clash of the Champions XII on September 5, 1990. "
                      "Iron was replaced by Blade within weeks, and the team broke up in February 1991."),
            dict(era="WCW &middot; 1992", name="The Diamond Mine",
                 members="Vinnie Vegas, The Diamond Studd, Diamond Dallas Page (manager)",
                 desc="Page's stable, where Nash first teamed with Scott Hall, then The Diamond Studd."),
            dict(era="WWF &middot; 1993&ndash;1996", name="The Kliq",
                 members="Kevin Nash, Scott Hall, Shawn Michaels, Sean Waltman, Triple H",
                 desc="The backstage group of friends. After Nash's last WWF match at Madison Square "
                      "Garden on May 19, 1996, four of them hugged in the ring in front of the crowd."),
            dict(era="WCW &middot; 1996&ndash;1999", name="The Outsiders",
                 members="Kevin Nash, Scott Hall (Syxx as a stand-in in 1997)",
                 desc="The Outsiders won six WCW World Tag Team Championships and were PWI Tag Team "
                      "of the Year for 1997. They split at Slamboree 1998 and reunited in 1999."),
            dict(era="WCW &middot; 1996&ndash;2000 &middot; WWF 2002", name="nWo and the Wolfpac",
                 members="Hulk Hogan, Scott Hall, Kevin Nash, later many more",
                 desc="Founded at Bash at the Beach on July 7, 1996. Nash led the Wolfpac split in "
                      "1998, and the Fingerpoke of Doom reunited both sides in 1999. Inducted into "
                      "the WWE Hall of Fame with the 2020 class."),
            dict(era="WCW &middot; 2000&ndash;2001", name="The Insiders",
                 members="Kevin Nash, Diamond Dallas Page",
                 desc="Two WCW World Tag Team Championship reigns at the end of WCW, won at Mayhem "
                      "and Starrcade 2000 and lost at Sin in January 2001."),
            dict(era="TNA &middot; 2004&ndash;2010", name="Kings of Wrestling, Main Event Mafia, The Band",
                 members="With Jeff Jarrett and Hall (2004); the Mafia (2008); Hall, Waltman and Eric Young (2010)",
                 desc="Three TNA groups. The Band held the TNA World Tag Team Championship in 2010 "
                      "until it was stripped that June."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("Five names in six years before the one that worked. Diesel also has its own page on "
              "this site, covering the WWF character alone."),
        cards=[
            dict(mono="ST", era="WCW &middot; 1990&ndash;1991", name="Steel / Master Blaster",
                 desc="Face paint and a tag partner who kept changing. Debuted September 5, 1990 at "
                      "Clash of the Champions XII and went solo as Master Blaster in February 1991."),
            dict(mono="OZ", era="WCW &middot; 1991", name="Oz",
                 desc="A Wizard of Oz gimmick with a wizard as manager. Lost to Ron Simmons at The "
                      "Great American Bash on July 14, 1991, and was voted the Observer's Worst "
                      "Gimmick of the year."),
            dict(mono="VV", era="WCW &middot; 1992&ndash;1993", name="Vinnie Vegas",
                 desc="A Las Vegas lounge type in the Diamond Mine, first seen at Clash of the "
                      "Champions XVIII on January 21, 1992."),
            dict(mono="DZ", era="WWF &middot; 1993&ndash;1996 &middot; 2011", name="Diesel",
                 desc="Shawn Michaels' bodyguard who became WWF Champion for 358 days. The Diesel page "
                      "on this site covers the character in detail. He came back as Diesel for the "
                      "2011 Royal Rumble."),
            dict(mono="KN", era="WCW &middot; 1996&ndash;2001 &middot; WWE &middot; TNA", name="Kevin Nash",
                 desc="His real name and no gimmick. The Outsider, the nWo, the Wolfpac, and four "
                      "recognized WCW World title reigns."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Knoxville to Giessen to Madison Square Garden to Daytona Beach, and out in 2018.",
        rows=[
            dict(year="1977", title="Tennessee basketball",
                 desc="Starts at center for the Volunteers through 1980. He skips a fourth year after "
                      "a confrontation with coach Don DeVoe."),
            dict(year="1981", title="Germany",
                 desc="Tears an ACL playing for the Giessen 46ers, then serves in the U.S. Army as a "
                      "military policeman in Giessen until 1983."),
            dict(year="1990", title="WCW debut",
                 desc="Appears as Steel of the Master Blasters at Clash of the Champions XII on "
                      "September 5."),
            dict(year="1991", title="Oz",
                 desc="Becomes Oz in May and loses to Ron Simmons at The Great American Bash on July 14."),
            dict(year="1992", title="Vinnie Vegas",
                 desc="Debuts as Vinnie Vegas on January 21 in Diamond Dallas Page's Diamond Mine."),
            dict(year="1993", title="Diesel",
                 desc="Joins the WWF in June as Shawn Michaels' bodyguard."),
            dict(year="1994", title="Three titles in one year",
                 desc="Seven eliminations at the Royal Rumble. Wins the Intercontinental title in April, "
                      "the tag titles with Michaels in August, and the WWF Championship from Bob "
                      "Backlund on November 26."),
            dict(year="1995", title="Champion for a year",
                 desc="Draws with Bret Hart at the Royal Rumble, beats Michaels at WrestleMania XI, and "
                      "loses the title to Hart at Survivor Series on November 19."),
            dict(year="1996", title="The Outsider",
                 desc="Loses to The Undertaker at WrestleMania XII, takes part in the Curtain Call on "
                      "May 19, arrives in WCW in June, and forms the nWo with Hall and Hogan on July 7."),
            dict(year="1997", title="Tag champions",
                 desc="The Outsiders hold the tag titles for 231 days in one stretch, Syxx defending in "
                      "Nash's place from October."),
            dict(year="1998", title="The streak ends",
                 desc="Hall turns on him at Slamboree and Nash leads the Wolfpac. Wins World War 3, then "
                      "beats Goldberg for the WCW World title at Starrcade on December 27."),
            dict(year="1999", title="The Fingerpoke of Doom",
                 desc="Lays down for Hogan on Nitro on January 4. Wins the title back from Diamond "
                      "Dallas Page at Slamboree and loses it to Randy Savage in July."),
            dict(year="2000", title="Last WCW world title",
                 desc="Wins it from Booker T on Nitro on August 28 and forms The Insiders with Page."),
            dict(year="2002", title="Back to the WWF",
                 desc="Returns with the nWo at No Way Out on February 17, then tears a quadriceps in July."),
            dict(year="2003", title="Hell in a Cell",
                 desc="Loses to Triple H inside the Cell at Bad Blood on June 15, with Mick Foley as "
                      "referee. Neck surgery follows SummerSlam."),
            dict(year="2004", title="TNA",
                 desc="Debuts at Victory Road on November 7 and teams with Hall and Jeff Jarrett as the "
                      "Kings of Wrestling."),
            dict(year="2009", title="Legends Champion",
                 desc="Wins the TNA Legends title from AJ Styles in July and regains it from Mick Foley "
                      "in August."),
            dict(year="2011", title="WWE return",
                 desc="Enters the Royal Rumble as Diesel, powerbombs CM Punk at SummerSlam, and loses a "
                      "sledgehammer ladder match to Triple H at TLC."),
            dict(year="2015", title="Hall of Fame",
                 desc="Inducted by Shawn Michaels on March 28 in San Jose."),
            dict(year="2018", title="Final match",
                 desc="Beats Flex Armstrong for the Big Time Wrestling title on August 10. He confirms "
                      "his retirement in January 2020."),
            dict(year="2021", title="Hall of Fame, again",
                 desc="Inducted with the nWo as part of the 2020 class, in a ceremony aired April 6, 2021."),
            dict(year="2022", title="Kliq This",
                 desc="Launches a weekly podcast with Sean Oliver on July 11."),
            dict(year="2026", title="Inductor",
                 desc="Inducts Dennis Rodman into the WWE Hall of Fame with Sean Waltman on April 17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Friends, partners and the men who took the belt from him.",
        cards=[
            dict(name="Shawn Michaels",
                 desc="He guarded Michaels, then held tag titles with him, then beat him at "
                      "WrestleMania XI. Michaels also inducted him into the Hall of Fame in 2015."),
            dict(name="Bret Hart",
                 desc="A 27-minute draw at the 1995 Royal Rumble, the title loss at Survivor Series "
                      "1995, and a cage match in February 1996."),
            dict(name="Razor Ramon",
                 desc="Took the Intercontinental title from him in April 1994 and lost it back at "
                      "SummerSlam. Then Scott Hall became the partner of his career."),
            dict(name="Goldberg",
                 desc="Nash ended the 173-0 streak at Starrcade 1998 with help from Hall's stun gun."),
            dict(name="Hulk Hogan",
                 desc="The third man at Bash at the Beach 1996, and the man who poked him for the "
                      "title on January 4, 1999."),
            dict(name="Triple H",
                 desc="A Kliq friend who beat him inside Hell in a Cell in 2003 and in a "
                      "sledgehammer ladder match in 2011."),
            dict(name="Booker T",
                 desc="Lost the WCW World title to Nash on Nitro in August 2000 and took it back in a "
                      "cage at Fall Brawl."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, TV &amp; Podcast",
        lead="Verified entries only.",
        rows=[
            dict(when="1991", title="Teenage Mutant Ninja Turtles II", kind="Film",
                 desc="His first film role, as the Super Shredder in The Secret of the Ooze."),
            dict(when="2004", title="The Punisher", kind="Film",
                 desc="Played The Russian."),
            dict(when="2005", title="The Longest Yard", kind="Film",
                 desc="Played Guard Engleheart."),
            dict(when="2012", title="Magic Mike", kind="Film",
                 desc="Played Tarzan, a role he repeated in Magic Mike XXL (2015) and Magic Mike's "
                      "Last Dance (2023)."),
            dict(when="2014", title="John Wick", kind="Film",
                 desc="Played Francis."),
            dict(when="2017", title="Detroiters", kind="TV",
                 desc="A guest role in the Comedy Central series set in his hometown."),
            dict(when="2022", title="Kliq This", kind="Podcast",
                 desc="Kliq This: The Kevin Nash Podcast, with Sean Oliver, weekly since July 11, 2022, "
                      "and still running in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, and the framing the sources support.",
        stats=[
            ("358", "Days as WWF Champion"),
            ("12",  "World tag team reigns"),
            ("2",   "WWE Hall of Fame inductions"),
        ],
        rows=[
            dict(name="Longest WWF Championship reign of the 1990s",
                 sub="358 days, from November 26, 1994 to November 19, 1995."),
            dict(name="Third WWF Triple Crown Champion",
                 sub="WWF, Intercontinental and World Tag Team titles, all won in 1994."),
            dict(name="Ended Goldberg's streak",
                 sub="Pinned Goldberg at Starrcade on December 27, 1998, after 173 straight wins."),
            dict(name="Nine WCW World Tag Team Championships",
                 sub="Six with Scott Hall, one with Sting and two with Diamond Dallas Page."),
            dict(name="1998 World War 3 winner",
                 sub="Won the 60-man battle royal on November 22, 1998, last eliminating Lex Luger."),
            dict(name="PWI Wrestler of the Year 1995",
                 sub="Also No. 1 in the 1995 PWI 500, and PWI Match of the Year for WrestleMania XI."),
            dict(name="Two WWE Hall of Fame inductions",
                 sub="Individually in 2015 and with the nWo in the 2020 class."),
        ],
        footnote=("No career win-loss total is published: none can be verified across WCW, the WWF, "
                  "TNA and the independents. The old version of this page showed a 534-312 record "
                  "with finish percentages; it had no source and was removed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Kevin Nash, full biography", href="https://en.wikipedia.org/wiki/Kevin_Nash"),
        dict(k="WWE.com", v="WWE Championship title history", href="https://www.wwe.com/classics/titlehistory/wwechampionship"),
        dict(k="Wikipedia", v="WCW World Heavyweight title history", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="WCW World Tag Team title history", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="Starrcade 1998", href="https://en.wikipedia.org/wiki/Starrcade_(1998)"),
        dict(k="Wikipedia", v="The Fingerpoke of Doom", href="https://en.wikipedia.org/wiki/Fingerpoke_of_Doom"),
        dict(k="Wikipedia", v="WWE Hall of Fame", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame"),
        dict(k="Kliq This", v="Podcast, Patreon", href="https://www.patreon.com/KliqThisTV/about"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What was the Fingerpoke of Doom?",
            a="On Nitro on January 4, 1999, at the Georgia Dome in Atlanta, Nash defended the WCW "
              "World title against Hollywood Hogan. Hogan poked him in the chest, Nash fell down and "
              "was pinned, and the two nWo factions reunited. It is often called the start of "
              "WCW&rsquo;s decline.",
            q_ld="What was the Fingerpoke of Doom?",
            a_ld="The Fingerpoke of Doom happened on WCW Monday Nitro on January 4, 1999, at the "
                 "Georgia Dome in Atlanta. Kevin Nash, the WCW World Heavyweight Champion, fell after "
                 "Hollywood Hogan poked him in the chest and let Hogan pin him for the title, reuniting "
                 "the nWo factions."),
        dict(
            q="How long was Diesel WWF Champion?",
            a="358 days. He beat Bob Backlund at Madison Square Garden on November 26, 1994 and lost "
              "to Bret Hart at Survivor Series on November 19, 1995. It was the longest WWF title "
              "reign of the 1990s.",
            q_ld="How long did Kevin Nash hold the WWF Championship as Diesel?",
            a_ld="Kevin Nash, as Diesel, held the WWF Championship for 358 days, from November 26, "
                 "1994, when he defeated Bob Backlund at Madison Square Garden, to November 19, 1995, "
                 "when he lost to Bret Hart at Survivor Series."),
        dict(
            q="Did Diesel really win the WWF title in eight seconds?",
            a="About that. The win over Bob Backlund at Madison Square Garden on November 26, 1994 is "
              "usually reported as eight seconds, and other accounts say under ten. A big boot and "
              "one jackknife powerbomb did it.",
            q_ld="How long did Diesel's WWF Championship win over Bob Backlund last?",
            a_ld="Kevin Nash, as Diesel, defeated Bob Backlund for the WWF Championship at Madison "
                 "Square Garden on November 26, 1994, in a match usually reported as lasting eight "
                 "seconds, with other accounts saying under ten seconds."),
        dict(
            q="Who ended Goldberg&rsquo;s streak?",
            a="Kevin Nash, at Starrcade on December 27, 1998 in Washington, D.C. Scott Hall hit "
              "Goldberg with a stun gun and Nash won the WCW World title with a jackknife powerbomb, "
              "ending the streak at 173-0.",
            q_ld="Who ended Goldberg's undefeated streak in WCW?",
            a_ld="Kevin Nash ended Goldberg's 173-match undefeated streak at WCW Starrcade on "
                 "December 27, 1998, in Washington, D.C., winning the WCW World Heavyweight "
                 "Championship after Scott Hall used a stun gun on Goldberg."),
        dict(
            q="How many world titles did Kevin Nash win?",
            a="Five that the title histories recognize: the WWF Championship once, as Diesel, and the "
              "WCW World Heavyweight Championship four times. A fifth WCW reign, which he awarded "
              "himself as Commissioner in January 2000, is not recognized.",
            q_ld="How many world championships did Kevin Nash win?",
            a_ld="Kevin Nash won five recognized world championships: the WWF Championship once as "
                 "Diesel in 1994 and the WCW World Heavyweight Championship four times between 1998 "
                 "and 2000."),
        dict(
            q="Is Kevin Nash a founding member of the nWo?",
            a="Yes. He and Scott Hall arrived in WCW as The Outsiders in 1996, and at Bash at the "
              "Beach on July 7, 1996 Hulk Hogan was revealed as their third man. Those three are the "
              "founders.",
            q_ld="Was Kevin Nash a founding member of the nWo?",
            a_ld="Yes. Kevin Nash, Scott Hall and Hulk Hogan founded the nWo at WCW Bash at the Beach "
                 "on July 7, 1996. The nWo was inducted into the WWE Hall of Fame as part of the 2020 "
                 "class."),
        dict(
            q="What were Kevin Nash&rsquo;s gimmicks before Diesel?",
            a="In WCW he was Steel of the Master Blasters from 1990, then Master Blaster, then Oz in "
              "1991, then Vinnie Vegas from 1992. Diesel started in the WWF in June 1993.",
            q_ld="What ring names did Kevin Nash use before Diesel?",
            a_ld="Before becoming Diesel in the WWF in 1993, Kevin Nash wrestled in WCW as Steel of "
                 "the Master Blasters, Master Blaster, Oz and Vinnie Vegas."),
        dict(
            q="Did Kevin Nash play college basketball?",
            a="Yes. He was a center for the University of Tennessee from 1977 to 1980, then played "
              "professionally in West Germany until he tore an ACL in 1981.",
            q_ld="Did Kevin Nash play college basketball?",
            a_ld="Yes. Kevin Nash played center for the University of Tennessee from 1977 to 1980 and "
                 "then played professional basketball in West Germany until a torn ACL in 1981."),
        dict(
            q="Is Kevin Nash in the WWE Hall of Fame?",
            a="Twice. Shawn Michaels inducted him on March 28, 2015 in San Jose. He went in again "
              "with the nWo, alongside Hogan, Hall and Sean Waltman, in the 2020 class, whose "
              "ceremony aired April 6, 2021.",
            q_ld="Is Kevin Nash in the WWE Hall of Fame?",
            a_ld="Yes, twice. Kevin Nash was inducted individually on March 28, 2015, in San Jose, by "
                 "Shawn Michaels, and again as a member of the nWo in the 2020 class, whose ceremony "
                 "aired April 6, 2021."),
        dict(
            q="Was Kevin Nash the WCW booker?",
            a="For a time. Nash has said he offered Eric Bischoff to take over the book temporarily, "
              "and told RF Video he did not start booking until February 1999, after the Fingerpoke "
              "of Doom. When the run ended is not documented in the sources used here.",
            q_ld="Was Kevin Nash WCW's booker?",
            a_ld="Kevin Nash took on WCW booking duties in 1999. He told RF Video that he did not "
                 "begin booking until February 1999, and has said he offered to take over the book "
                 "from Eric Bischoff on a temporary basis."),
        dict(
            q="What movies has Kevin Nash been in?",
            a="Among others: Teenage Mutant Ninja Turtles II (1991), The Punisher (2004), The Longest "
              "Yard (2005), all three Magic Mike films as Tarzan, and John Wick (2014) as Francis.",
            q_ld="What movies has Kevin Nash appeared in?",
            a_ld="Kevin Nash's film roles include Teenage Mutant Ninja Turtles II (1991), The Punisher "
                 "(2004), The Longest Yard (2005), Magic Mike (2012), John Wick (2014), Magic Mike XXL "
                 "(2015) and Magic Mike's Last Dance (2023)."),
        dict(
            q="What is Kevin Nash doing now?",
            a="He is retired from the ring; his last match was on August 10, 2018. He co-hosts the "
              "weekly podcast Kliq This with Sean Oliver, and in April 2026 he and Sean Waltman "
              "inducted Dennis Rodman into the WWE Hall of Fame.",
            q_ld="What is Kevin Nash doing now?",
            a_ld="As of November 2026, Kevin Nash is retired from wrestling, with his last match on "
                 "August 10, 2018. He co-hosts the weekly podcast Kliq This with Sean Oliver and "
                 "inducted Dennis Rodman into the WWE Hall of Fame with Sean Waltman in April 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kevin Scott Nash"),
        dict(label="Born", value="July 9, 1959", sub="Detroit, Michigan"),
        dict(label="Height", value="6&#8242;10&#8243;", sub="208 cm (billed)"),
        dict(label="Weight", value="328 lb", sub="149 kg (billed)"),
        dict(label="College", value="Tennessee", sub="basketball, center, 1977&ndash;1980"),
        dict(label="Debut", value="1990", sub="September 5, Clash of the Champions XII, as Steel"),
        dict(label="Trained by", value="Jody Hamilton", sub="and the WCW Power Plant"),
        dict(label="Ring names", value="Steel &middot; Oz &middot; Vinnie Vegas &middot; Diesel",
             sub="also Master Blaster and Big Daddy Cool"),
        dict(label="Finisher", value="Jackknife powerbomb", sub="big boot and snake eyes as setups"),
        dict(label="Last match", value="August 10, 2018", sub="Big Time Wrestling, over Flex Armstrong"),
        dict(label="Podcast", value="Kliq This", sub="with Sean Oliver, since July 2022"),
        dict(label="Hall of Fame", value="2015 &middot; 2020",
             sub="individually, inducted by Shawn Michaels &middot; then with the nWo"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-07-09",
    bornplace="Detroit, Michigan",
    nationality="United States",
    alumni="University of Tennessee",
    height_cm=208,
    weight_kg=149,
    ld=dict(
        alternateName=["Kevin Scott Nash", "Diesel", "Big Daddy Cool", "Oz", "Vinnie Vegas",
                       "Steel", "Master Blaster", "The Outsider"],
        award=["WWF Championship (1 reign)",
               "WCW World Heavyweight Championship (4 recognized reigns)",
               "WCW World Tag Team Championship (9 reigns)",
               "WWF Intercontinental Championship (1 reign)",
               "WWF World Tag Team Championship (2 reigns, with Shawn Michaels)",
               "TNA Legends Championship (2 reigns)",
               "TNA World Tag Team Championship (1 reign)",
               "WCW World War 3 winner (1998)",
               "PWI Wrestler of the Year (1995)",
               "WWE Hall of Fame (2015)",
               "WWE Hall of Fame (2020, as a member of the nWo)"],
        knowsAbout=["Professional wrestling", "nWo", "The Outsiders", "WWF", "WCW", "TNA",
                    "WWF Championship"],
        description="Kevin Nash is an American retired professional wrestler and actor. As Diesel "
                    "he held the WWF Championship for 358 days in 1994 and 1995. In WCW he "
                    "co-founded the nWo with Scott Hall and Hulk Hogan in 1996, won the WCW World "
                    "Heavyweight Championship four times, ended Goldberg's undefeated streak at "
                    "Starrcade 1998, and lost the title to Hogan in the Fingerpoke of Doom. He was "
                    "inducted into the WWE Hall of Fame in 2015 and again with the nWo in 2020.",
        sameAs=["https://en.wikipedia.org/wiki/Kevin_Nash"],
    ),
)
