# -*- coding: utf-8 -*-
"""Road Dogg - dossier data.

Compiled November 9, 2026, from data/road-dogg.md (every fact there carries a
URL). New page; there was no old Wrestle Lore page to harvest. Team facts agree
with data/new-age-outlaws.md.

Status: he left his WWE creative role (SmackDown co-head writer) in March 2026.
TNA was reported in June 2026 to be adding him to its creative team; the
Wrestling Observer reported on July 31, 2026 that talks had stalled, and no
signed deal was found as of November 9, 2026. Wikipedia's claim that he holds a
WWE Legends contract conflicts with SI's March 2026 report, so the page asserts
neither.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any of his matches was verified.
  * No walk-out band. The New Age Outlaws theme's title and credits were not
    confirmed in an opened source.
  * No X or Instagram link. No official handle was verified.
  * Rows without a sourced opponent or result are kept out of the table and
    told in prose: the November 26, 2003 vacant NWA tag win, the 2004 Victory
    Road and Turning Point tag changes, the Survivor Series 2000 loss, the
    October 2001 WWA title, and his last televised WWF match on Jakked.
  * The 2001 disorderly conduct arrest (in Wikipedia) is not career-defining
    and is left out of the copy.
"""

ROWS = [
    # ---- territories, WCW, Smoky Mountain
    dict(result="W", date="1986-12-01", promo="IND", landmark=True,
         event="NWA Southeast Championship Wrestling", opponent="Kevin Sullivan",
         stip="Pro debut, as Brian Armstrong", title=""),
    dict(result="L", date="1991-07-07", promo="WCW",
         event="Great American Bash tour, house show", opponent="Terry Taylor",
         stip="Singles, as Brian Armstrong", title=""),
    dict(result="L", date="1992-11-20", promo="IND",
         event="Smoky Mountain Wrestling", opponent="Tracy Smothers",
         stip="Debut under a mask as The Dark Secret", title=""),
    dict(result="L", date="1994-03-05", promo="WCW",
         event="WCW", opponent="Terra Ryzing (Triple H)",
         stip="Singles, before either man reached the WWF", title=""),
    dict(result="L", date="1994-11-14", promo="WCW",
         event="WCW", opponent="Jean-Paul Lévesque (Triple H)",
         stip="Singles, a rematch with the future DX leader", title=""),
    # ---- WWF, the Roadie
    dict(result="W", date="1994-08-16", promo="WWF",
         event="Wrestling Challenge taping (dark match)", opponent="Barry Hardy",
         stip="Tryout win that earned his WWF deal", title=""),
    dict(result="L", date="1995-06-25", promo="WWF",
         event="King of the Ring 1995", opponent="Savio Vega",
         stip="Tournament semifinal, after wins over Doink and Bob Holly", title=""),
    dict(result="W", date="1995-07-23", promo="WWF", landmark=True,
         event="In Your House 2", opponent="1-2-3 Kid",
         stip="The Roadie's PPV win, his last WWF night before leaving with Jeff Jarrett", title=""),
    # ---- WWF, New Age Outlaws and DX
    dict(result="W", date="1997-11-24", promo="WWF", type="tag", landmark=True,
         event="Raw Is War, Fayetteville", opponent="Legion of Doom",
         stip="With Billy Gunn; first tag title reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania XIV", opponent="Cactus Jack & Chainsaw Charlie",
         stip="Dumpster match, 10:01; titles held up over the wrong dumpster", title="WWF Tag Team Championship"),
    dict(result="W", date="1998-03-30", promo="WWF", type="tag",
         event="Raw Is War, Albany", opponent="Cactus Jack & Chainsaw Charlie",
         stip="Steel cage rematch with the DX Army's help; second reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-05-31", promo="WWF", type="tag",
         event="Over the Edge 1998", opponent="The Nation",
         stip="Six-man with Triple H and Billy Gunn; Owen Hart pinned Triple H", title=""),
    dict(result="W", date="1998-08-30", promo="WWF", type="tag", landmark=True,
         event="SummerSlam 1998", opponent="Kane & Mankind",
         stip="Mankind wrestled alone after Kane left him; third reign", title="WWF Tag Team Championship"),
    dict(result="W", date="1998-12-15", promo="WWF", landmark=True,
         event="Raw Is War, Spokane", opponent="Big Boss Man",
         stip="Takes the title from the reigning champion; aired December 21", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-03-15", promo="WWF", landmark=True,
         event="Raw, San Jose", opponent="Val Venis",
         stip="Takes the title from the reigning champion", title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-03-28", promo="WWF", landmark=True,
         event="WrestleMania XV", opponent="Goldust, Ken Shamrock & Val Venis",
         stip="Four-corners elimination, 9:47; title retained", title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-03-29", promo="WWF",
         event="Raw, East Rutherford", opponent="Goldust",
         stip="Title change after 14 days", title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-06-27", promo="WWF",
         event="King of the Ring 1999", opponent="Chyna",
         stip="Tournament quarterfinal, 13:21; the first woman in the tournament", title=""),
    dict(result="W", date="1999-09-21", promo="WWF", type="tag",
         event="SmackDown, Dallas", opponent="The Rock 'n' Sock Connection",
         stip="With Billy Gunn; fourth reign, aired September 23", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-11-08", promo="WWF", type="tag", landmark=True,
         event="Raw Is War, State College", opponent="Mankind & Al Snow",
         stip="Fifth and last WWF reign, 111 days", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-02-27", promo="WWF", type="tag",
         event="No Way Out 2000", opponent="The Dudley Boyz",
         stip="Titles lost; Billy Gunn's arm injury ends the team's run", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-12-10", promo="WWF", type="tag",
         event="Armageddon 2000", opponent="Edge & Christian, Right to Censor, The Dudley Boyz",
         stip="Four-way tag with K-Kwik; Edge and Christian won", title="WWF Tag Team Championship"),
    # ---- TNA as B.G. James
    dict(result="L", date="2004-01-28", promo="TNA", type="tag",
         event="TNA", opponent="Redshirt Security",
         stip="3 Live Kru reign ends, two months in", title="NWA World Tag Team Championship"),
    dict(result="L", date="2008-02-10", promo="TNA", type="tag",
         event="Against All Odds 2008", opponent="A.J. Styles & Tomko",
         stip="Tag, with his father, Bob Armstrong", title=""),
    dict(result="W", date="2008-04-13", promo="TNA", landmark=True,
         event="Lockdown 2008", opponent="Kip James (Billy Gunn)",
         stip="Six-sides steel, after Kip turned on him in February", title=""),
    dict(result="L", date="2009-01-08", promo="TNA",
         event="TNA Impact", opponent="Kurt Angle",
         stip="Submission", title=""),
    # ---- WWE, producer era
    dict(result="L", date="2012-01-29", promo="WWE",
         event="Royal Rumble 2012", opponent="The 2012 Rumble field",
         stip="Entered No. 23, eliminated by Wade Barrett", title=""),
    dict(result="W", date="2014-01-26", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble 2014 Kickoff", opponent="Cody Rhodes & Goldust",
         stip="6:58; first tag gold in more than 14 years, a WWE record gap", title="WWE Tag Team Championship"),
    dict(result="W", date="2014-02-23", promo="WWE", type="tag",
         event="Elimination Chamber 2014", opponent="The Usos",
         stip="Title defense", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-03-03", promo="WWE", type="tag",
         event="Raw, Rosemont", opponent="The Usos",
         stip="Titles lost after 36 days", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="The Shield",
         stip="Six-man with Kane and Billy Gunn, 2:56", title=""),
    dict(result="L", date="2015-01-25", promo="WWE", type="tag",
         event="Royal Rumble 2015", opponent="The Ascension",
         stip="Tag, with Billy Gunn", title=""),
]

DATA = dict(
    slug="road-dogg",
    name="Road Dogg",
    realname="Brian Girard James",
    epithet="Oh, You Didn't Know?",
    hook="Record, Titles & the Outlaws",
    art="road-dogg",

    meta_desc=("Road Dogg (Brian James): Bob Armstrong's son, Jeff Jarrett's Roadie, five-time WWF "
               "tag champion with Billy Gunn in the New Age Outlaws, DX, Intercontinental and "
               "Hardcore champion, B.G. James in TNA, SmackDown lead writer, 2019 Hall of Famer. "
               "Sourced record and career."),
    og_desc=("The Roadie who really sang the song, the New Age Outlaws, DX, the IC and Hardcore "
             "titles, TNA's 3 Live Kru, and twelve years writing and producing for WWE, all sourced."),
    tw_desc="Road Dogg: the voice behind Jeff Jarrett's song, the mic behind DX, and later the pen behind SmackDown.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1986",
    height_imp="6&#8242;1&#8243;",
    weight_lb="241",
    vitals_tagline="Oh, you didn't know",
    support_note="Merch &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="DX", title="New Age Outlaws Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="YT", title="Oh You Didn't Know", sub="YouTube channel",
             tag="Watch", href="https://www.youtube.com/@DOGG"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/road-dogg"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2019 with DX &middot; five WWF tag reigns &middot; the Outlaws&rsquo; mouthpiece",
    hero_tag="Marietta, Georgia &middot; son of &ldquo;Bullet&rdquo; Bob Armstrong &middot; <em>WWF "
             "&middot; WWE &middot; TNA &middot; WCW &middot; 1986&ndash;2015 in the ring</em>",
    now_label="NOW",
    now_bold="Out of WWE creative since March 2026",
    now_tail=(" &middot; left his SmackDown co-head writer job; TNA talks reported stalled on July 31, "
              "2026, with no deal reported as of November 9, 2026; booked for independent "
              "appearances, including a December date with Billy Gunn"),
    hstats=[
        dict(value="5",    x=True,  label="WWF Tag Titles"),
        dict(value="1",    x=True,  label="Intercontinental"),
        dict(value="2",    x=True,  label="NWA Tag Titles in TNA"),
        dict(value="2019", x=False, label="Hall of Fame with DX"),
    ],
    ghost_link="From the Roadie in the background to the voice in front of DX",
    vlabel="Est. 1986 &middot; Marietta, Georgia",
    mono="RD",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Road Dogg</b> made the most quoted entrance of the Attitude Era out of a backstage "
        "joke. Before every New Age Outlaws match he took the microphone, ran through the "
        "introductions, and asked the crowd, &ldquo;Oh, you didn&rsquo;t know?&rdquo; He said the "
        "line came from ribbing with Brian Lee, and that &ldquo;it fit in our music during the "
        "guitar riffs and just worked out.&rdquo; With Billy Gunn he won the WWF Tag Team "
        "Championship five times between November 24, 1997 and February 2000, and the two of them "
        "became the working half of D-Generation X. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns with Billy Gunn, 1997&ndash;2000</span></span>'
        "WWE.com calls him the group&rsquo;s hype man. He also held the Hardcore Championship for "
        "61 days and the Intercontinental Championship for 14, and he defended the IC title at "
        "WrestleMania XV.",

        "He was born Brian Girard James in Marietta, Georgia, on May 20, 1969, the youngest son of "
        "&ldquo;Bullet&rdquo; Bob Armstrong and the brother of Scott, Brad and Steve. He debuted "
        "as Brian Armstrong on December 1, 1986 by beating Kevin Sullivan, then enlisted in the "
        "Marines in 1987 and served in Operation Desert Storm as a platoon sergeant. The WWF "
        "signed him in 1994 as The Roadie, Jeff Jarrett&rsquo;s assistant. "
        '<span class="pull pull--q" aria-hidden="true"><span class="pull-quote">The plan was to reveal that the Roadie, not Jarrett, sang &ldquo;With My Baby Tonight.&rdquo;</span></span>'
        "Jarrett released &ldquo;With My Baby Tonight&rdquo; in 1995 and said he sang it. Both men "
        "left after In Your House 2 on July 23, 1995, before the reveal. When James came back in "
        "October 1996 as Jesse James, &ldquo;The Real Double J,&rdquo; he played the real singer.",

        "The Outlaws came together in October 1997. On October 11 Rockabilly smashed a guitar over "
        "the Honky Tonk Man and became Billy Gunn, and Jesse James became the Road Dogg. They beat "
        "the Legion of Doom for the tag titles on November 24, lost them at WrestleMania XIV in a "
        "Dumpster match, won them back in a cage the next night, and joined DX that week. After "
        "Gunn&rsquo;s arm injury at No Way Out 2000 the team ended. James teamed with X-Pac and "
        "then K-Kwik, the future R-Truth, until the WWF released him in January 2001 over personal "
        "problems. He has since said he was abusing painkillers in the DX years, went to rehab, "
        "and is sober.",

        "In TNA he was <b>B.G. James</b>, because WWE owned the Road Dogg name. He debuted on "
        "September 18, 2002, formed the 3 Live Kru with Konnan and Ron Killings in 2003, and won "
        "the NWA World Tag Team Championship twice under the Freebird rule. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">14 yrs</span>'
        '<span class="pull-cap">between the Outlaws&rsquo; fifth WWF reign and their 2014 WWE Tag Team title, the longest gap in WWE history</span></span>'
        "Gunn joined him in 2005 as Kip James, and the pair ran as the James Gang and then the "
        "Voodoo Kin Mafia until Kip turned on him in February 2008. B.G. won the blowoff in a "
        "six-sides steel match at Lockdown. WWE rehired him as a producer in October 2011. The "
        "Outlaws won the WWE Tag Team Championship from Cody Rhodes and Goldust on January 26, "
        "2014, more than 14 years after their last reign.",

        "Behind the curtain he lasted longer than he did in front of it. He joined the SmackDown "
        "writing team in December 2016 and became its lead writer, coached promos at the "
        "Performance Center from 2019 to 2022, came back as Senior Vice President of Live Events "
        "in August 2022, and was named SmackDown co-head writer in February 2025. WWE inducted "
        "him into its Hall of Fame with D-Generation X in April 2019. He left the creative job in "
        "March 2026 and told SI it was &ldquo;moving too fast for me.&rdquo; TNA was reported in "
        "June to be bringing him onto its creative team, but the Wrestling Observer reported on "
        "July 31 that talks had stalled, and no deal had been reported as of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WCW", "WWF", "TNA", "WWE"],
        promo_labels={"IND": "Territories &amp; indies", "WCW": "WCW", "WWF": "WWF",
                      "TNA": "TNA", "WWE": "WWE"},
        stats=[
            ("5&times;", "WWF Tag titles"),
            ("1&times;", "WWE Tag title"),
            ("1&times;", "Intercontinental"),
            ("1&times;", "Hardcore"),
            ("2&times;", "NWA Tag (TNA)"),
            ("1986",     "Debut"),
        ],
        lead=("Thirty-two documented bouts and title changes from his 1986 debut to the 2015 Royal "
              "Rumble, a highlight subset and not a career count. No career win&ndash;loss total is "
              "published because none was verified. Bouts with no sourced opponent or result, "
              "including his first NWA tag title win in TNA, are told in the career timeline "
              "instead. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5&times;", "WWF Tag Team"),
            ("1&times;", "WWE Tag Team"),
            ("2&times;", "NWA Tag (TNA)"),
            ("2019",     "Hall of Fame"),
        ],
        lead=("A tag team specialist with two singles belts in the same winter. Every major title "
              "he held with a partner, he held with Billy Gunn or the 3 Live Kru."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="5",
                 sub="With Billy Gunn &middot; November 24, 1997 from the Legion of Doom (125 days) "
                     "&middot; March 30, 1998, steel cage, from Cactus Jack and Chainsaw Charlie (105) "
                     "&middot; August 30, 1998, SummerSlam, from Kane and Mankind (106) &middot; "
                     "September 21, 1999 from the Rock &rsquo;n&rsquo; Sock Connection (21) &middot; "
                     "November 8, 1999 from Mankind and Al Snow (111), lost to the Dudley Boyz at No "
                     "Way Out 2000"),
            dict(ic="WT", name="WWE Tag Team Championship", count="1",
                 sub="With Billy Gunn &middot; January 26, 2014, Royal Rumble Kickoff, from Cody "
                     "Rhodes and Goldust &middot; 36 days, lost to The Usos on Raw, March 3, 2014 "
                     "&middot; more than 14 years after their previous reign"),
            dict(ic="IC", name="Intercontinental Championship", count="1",
                 sub="March 15, 1999, Raw, San Jose, succeeding Val Venis &middot; retained at "
                     "WrestleMania XV in a four-corners match &middot; lost to Goldust on Raw, March "
                     "29, 1999, after 14 days"),
            dict(ic="HC", name="WWF Hardcore Championship", count="1",
                 sub="December 15, 1998, Raw Is War, Spokane, the title&rsquo;s third champion after "
                     "Big Boss Man &middot; 61 days &middot; vacated February 14, 1999 after a "
                     "backstage attack (WWE.com&rsquo;s 302-day figure is an error, per Wikipedia)"),
            dict(ic="NW", name="NWA World Tag Team Championship (TNA)", count="2",
                 sub="As the 3 Live Kru with Konnan and Ron Killings, Freebird rule &middot; won "
                     "the vacant title November 26, 2003, lost to Redshirt Security January 28, 2004 "
                     "&middot; won again at Victory Road, November 7, 2004, lost December 5, 2004"),
            dict(ic="WA", name="WWA World Heavyweight Championship", count="1",
                 sub="World Wrestling All-Stars, inaugural champion, October 23, 2001 &middot; lost "
                     "the tournament final to Jeff Jarrett at The Inception"),
            dict(ic="US", name="USWA titles", count="3",
                 sub="1995&ndash;1996, as Jesse James Armstrong &middot; Memphis Wrestling Southern "
                     "Heavyweight, USWA Television, USWA World Tag Team"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2019, as D-Generation X with Triple H, Shawn Michaels, Chyna, X-Pac "
                     "and Billy Gunn &middot; April 6, 2019, Barclays Center, Brooklyn"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was rarely alone. The question was who held the other microphone.",
        cards=[
            dict(era="WWF &middot; 1994&ndash;1995",
                 name="Jeff Jarrett and The Roadie",
                 members="Jeff Jarrett; The Roadie",
                 desc="His first WWF job was carrying Jarrett's gear and, as the angle was meant to "
                      "reveal, singing his song. Both left after In Your House 2 in July 1995."),
            dict(era="WWF &middot; 1997&ndash;2000 &middot; <a href=\"/tag-teams/new-age-outlaws/\">Team page</a>",
                 name="The New Age Outlaws",
                 members="Road Dogg, Billy Gunn",
                 desc="Formed October 1997. Five WWF tag title reigns, PWI Tag Team of the Year in "
                      "1998, a 2014 WWE Tag Team title, and reunions on Raw 1000 and Raw 25."),
            dict(era="WWF &middot; 1998&ndash;2000 &middot; <a href=\"/factions/d-generation-x/\">Faction page</a>",
                 name="D-Generation X",
                 members="Triple H, Shawn Michaels, Chyna, X-Pac, Road Dogg, Billy Gunn",
                 desc="The Outlaws joined the night after WrestleMania XIV and rejoined the heel DX "
                      "in fall 1999. All six went into the Hall of Fame together in 2019."),
            dict(era="TNA &middot; 2002&ndash;2003",
                 name="Sports Entertainment Xtreme",
                 members="Vince Russo's faction; B.G. James a founding member",
                 desc="His first TNA act, as a heel, on his debut run from September 2002."),
            dict(era="TNA &middot; 2003&ndash;2005",
                 name="3 Live Kru",
                 members="B.G. James, Konnan, Ron Killings (R-Truth)",
                 desc="Formed in July 2003. They sang their own entrance music and held the NWA "
                      "World Tag Team Championship twice under the Freebird rule."),
            dict(era="TNA &middot; 2006&ndash;2008",
                 name="The James Gang, then Voodoo Kin Mafia",
                 members="B.G. James, Kip James (Billy Gunn)",
                 desc="The Outlaws under new names. VKM, from November 2006, was a pun on Vincent "
                      "Kennedy McMahon. It ended when Kip turned on him in February 2008."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Eight names. Two of them stuck.",
        cards=[
            dict(mono="BA", era="1986&ndash;1994", name="Brian Armstrong",
                 desc="Bob Armstrong's youngest son in the family business, around his service in "
                      "the Marines. He lost twice in WCW in 1994 to the man who became Triple H."),
            dict(mono="DS", era="Smoky Mountain &middot; 1992&ndash;1994", name="The Dark Secret",
                 desc="A masked act, debuting November 20, 1992 against Tracy Smothers."),
            dict(mono="RO", era="WWF &middot; 1994&ndash;1995", name="The Roadie",
                 desc="Jeff Jarrett's assistant, and the voice the angle was building toward on "
                      "With My Baby Tonight."),
            dict(mono="JA", era="USWA &middot; 1995&ndash;1996", name="Jesse James Armstrong",
                 desc="Three USWA titles in Memphis, then a loser-leaves-town loss to Jarrett."),
            dict(mono="JJ", era="WWF &middot; 1996&ndash;1997", name="The Real Double J",
                 desc="Jesse James, the man who actually sang the song. The Wrestling Observer "
                      "named it 1996's Worst Gimmick."),
            dict(mono="RD", era="WWF &middot; 1997&ndash;2001", name="Road Dogg Jesse James",
                 desc="Braids, the microphone, and \"Oh, you didn't know?\" The name came the night "
                      "Billy Gunn smashed a guitar over the Honky Tonk Man."),
            dict(mono="BG", era="TNA &middot; 2002&ndash;2009", name="B.G. James",
                 desc="WWE owned Road Dogg, so TNA got B.G. James: 3 Live Kru, James Gang, Voodoo "
                      "Kin Mafia."),
            dict(mono="BJ", era="WWE &middot; 2011&ndash;2026", name="Brian James",
                 desc="Producer, SmackDown lead writer, Performance Center coach, live events "
                      "executive, and Main Event commentator from February 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A second-generation hand who became a catchphrase, then a writer.",
        rows=[
            dict(year="1986", title="Debut as Brian Armstrong",
                 desc="Beats Kevin Sullivan on December 1 in NWA Southeast Championship Wrestling."),
            dict(year="1987", title="The Marines",
                 desc="Enlists. He serves in Operation Desert Storm in 1991 as a platoon sergeant "
                      "over 33 Marines."),
            dict(year="1992", title="The Dark Secret",
                 desc="Debuts masked in Smoky Mountain Wrestling on November 20."),
            dict(year="1994", title="WCW, then the WWF",
                 desc="Loses to Terra Ryzing, the future Triple H, on March 5 and November 14. A dark "
                      "match win over Barry Hardy on August 16 earns a WWF deal as The Roadie."),
            dict(year="1995", title="With My Baby Tonight",
                 desc="Reaches the King of the Ring semifinal on June 25. Leaves with Jeff Jarrett "
                      "after beating the 1-2-3 Kid at In Your House 2 on July 23, before the song "
                      "reveal."),
            dict(year="1996", title="The Real Double J",
                 desc="Returns to the WWF in October as Jesse James, the man who really sang the song."),
            dict(year="1997", title="The New Age Outlaws",
                 desc="Becomes the Road Dogg on October 11 and wins the tag titles with Billy Gunn "
                      "on November 24. On December 15 the Outlaws join DX's attack on the Legion of "
                      "Doom."),
            dict(year="1998", title="DX and two more reigns",
                 desc="Loses the Dumpster match at WrestleMania XIV, wins the cage rematch, joins DX, "
                      "takes the titles again at SummerSlam, and wins the Hardcore title on December 15."),
            dict(year="1999", title="Intercontinental champion",
                 desc="Wins the IC title on March 15, keeps it at WrestleMania XV, loses it to Goldust "
                      "on March 29, and adds tag reigns four and five in September and November."),
            dict(year="2000", title="The team breaks",
                 desc="Gunn's arm injury at No Way Out on February 27 ends the run. James teams with "
                      "X-Pac, then K-Kwik from November."),
            dict(year="2001", title="Released",
                 desc="The WWF suspends and releases him in January. In October he becomes the first "
                      "WWA World Heavyweight Champion in Australia."),
            dict(year="2002", title="B.G. James",
                 desc="Debuts in TNA on September 18 with Vince Russo's Sports Entertainment Xtreme."),
            dict(year="2003", title="3 Live Kru",
                 desc="Forms the Kru with Konnan and Ron Killings in July; they win the vacant NWA "
                      "tag titles on November 26."),
            dict(year="2006", title="Voodoo Kin Mafia",
                 desc="With Kip James as the James Gang from January, renamed VKM on November 16."),
            dict(year="2008", title="Kip turns",
                 desc="Teams with his father at Against All Odds on February 10. Kip turns on him on "
                      "February 21, and B.G. wins their Lockdown match on April 13."),
            dict(year="2009", title="Out of TNA",
                 desc="Released on September 15."),
            dict(year="2011", title="Back in WWE",
                 desc="Inducts his father into the Hall of Fame on April 2 and starts as a producer "
                      "on October 23."),
            dict(year="2014", title="Tag champions again",
                 desc="The Outlaws beat Cody Rhodes and Goldust on January 26 and hold the WWE Tag "
                      "titles for 36 days, until The Usos win them on March 3."),
            dict(year="2016", title="SmackDown writer",
                 desc="Joins the writing team in December and becomes its lead writer."),
            dict(year="2019", title="Hall of Fame",
                 desc="Inducted with D-Generation X in April. Steps down as head writer after "
                      "WrestleMania 35 and coaches at the Performance Center from May."),
            dict(year="2022", title="Released, then rehired",
                 desc="Let go in January; back in August as Senior Vice President of Live Events."),
            dict(year="2025", title="Co-head writer",
                 desc="Named SmackDown co-head writer in February."),
            dict(year="2026", title="Leaves creative",
                 desc="Exits in March. TNA reportedly lines him up for its creative team in June; "
                      "the Observer says on July 31 that talks have stalled. No deal reported as of "
                      "November 9."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men across the ring, and one who used to stand beside him.",
        cards=[
            dict(name="Jeff Jarrett",
                 desc="Boss, then the man who took credit for his voice. They split in Memphis with "
                      "a loser-leaves-town match, met again over the WWA title in 2001, and made up "
                      "when Road Dogg inducted Jarrett into the Hall of Fame in 2018."),
            dict(name="Mick Foley", slug="mick-foley",
                 desc="As Cactus Jack, with Terry Funk as Chainsaw Charlie, he took the tag titles in "
                      "the WrestleMania XIV Dumpster match. The Outlaws won them back in a cage the "
                      "next night. As Mankind he lost them to the Outlaws at SummerSlam 1998."),
            dict(name="Kane", slug="kane",
                 desc="Kane and Mankind took the titles in July 1998. Kane walked out on his partner "
                      "at SummerSlam and the Outlaws won them back."),
            dict(name="Goldust", slug="goldust",
                 desc="Lost to Road Dogg in the WrestleMania XV four-corners match, then took the IC "
                      "title from him on Raw the next night, March 29, 1999."),
            dict(name="Billy Gunn",
                 desc="The partner who became the opponent. Kip James turned on B.G. in February "
                      "2008, and B.G. won their six-sides steel match at Lockdown that April."),
            dict(name="The Usos",
                 desc="The Outlaws beat them at Elimination Chamber 2014. The Usos took the WWE Tag "
                      "Team titles from them on Raw eight days later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Behind the Curtain",
        lead="The microphone never really left his hand.",
        rows=[
            dict(when="2003", title="Head of State", kind="Film",
                 desc="A cameo as B.G. James in the Chris Rock comedy."),
            dict(when="2010", title="The Other Guys", kind="Film",
                 desc="An uncredited appearance as B.G. James."),
            dict(when="2012", title="Are You Serious?", kind="Web series",
                 desc="Co-hosted with Josh Mathews during his first stretch as a WWE producer."),
            dict(when="2016–19", title="SmackDown writing team", kind="Creative",
                 desc="Joined in December 2016 and rose to lead writer, stepping down after "
                      "WrestleMania 35."),
            dict(when="2024", title="WWE Main Event", kind="Commentary",
                 desc="Color commentator from February 1, 2024, under the name Brian James."),
            dict(when="2025–26", title="SmackDown co-head writer", kind="Creative",
                 desc="Named in February 2025; left the role in March 2026."),
            dict(when="Online", title="Oh You Didn't Know", kind="YouTube",
                 desc="A channel under his catchphrase, at youtube.com/@DOGG."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("14+", "Years between tag reigns"),
            ("1998", "PWI Tag Team of the Year"),
            ("6", "DX members inducted in 2019"),
        ],
        rows=[
            dict(name="The longest gap between tag title reigns in WWE history",
                 sub="More than 14 years between the Outlaws' fifth WWF reign (ended February 2000) "
                     "and their WWE Tag Team title on January 26, 2014."),
            dict(name="Five WWF World Tag Team Championship reigns",
                 sub="All with Billy Gunn, November 1997 to February 2000."),
            dict(name="Third Hardcore Champion in the title's history",
                 sub="December 15, 1998, 15 days after Big Boss Man's ladder match win."),
            dict(name="Beat the first woman in the King of the Ring",
                 sub="Over Chyna in the 1999 quarterfinal, June 27, Greensboro."),
            dict(name="First WWA World Heavyweight Champion",
                 sub="World Wrestling All-Stars, October 23, 2001."),
            dict(name="PWI Tag Team of the Year, 1998",
                 sub="With Billy Gunn. PWI 500 No. 46 in 1999."),
            dict(name="WWE Hall of Fame, Class of 2019",
                 sub="With D-Generation X: Triple H, Shawn Michaels, Chyna, X-Pac and Billy Gunn."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Tag title "
                  "counts are given per title, not as one combined number."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/road-dogg"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Road_Dogg"),
        dict(k="Wikipedia", v="New Age Outlaws", href="https://en.wikipedia.org/wiki/New_Age_Outlaws"),
        dict(k="Bleacher Report", v="The birth of the catchphrase, 2014",
             href="https://bleacherreport.com/articles/1912756-wwe-old-school-raw-road-dogg-on-the-fast-life-and-the-birth-of-a-catchphrase"),
        dict(k="Sports Illustrated", v="Why he left WWE, April 2026",
             href="https://www.si.com/fannation/wrestling/wwe/road-dogg-reveals-why-he-left-wwe"),
        dict(k="Wrestling Inc.", v="TNA creative report, June 2026",
             href="https://www.wrestlinginc.com/2203093/tna-road-dogg-brian-james-hunter-johnson-delirious-creative-hierarchy/"),
        dict(k="Wrestling Headlines", v="TNA talks stalled, July 31, 2026",
             href="https://wrestlingheadlines.com/road-dogg-not-close-to-tna-wrestling-deal-may-not-take-over-behind-the-scenes-after-all/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/road-dogg.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is Road Dogg's father?",
            a="&ldquo;Bullet&rdquo; Bob Armstrong. Road Dogg, born Brian James, is the youngest of "
              "his four wrestling sons, with Scott, Brad and Steve. He inducted his father into the "
              "WWE Hall of Fame on April 2, 2011, and teamed with him in TNA at Against All Odds "
              "2008.",
            q_ld="Who is Road Dogg's father?",
            a_ld="Road Dogg, whose real name is Brian James, is the son of wrestler \"Bullet\" Bob "
                 "Armstrong. His brothers Scott, Brad and Steve Armstrong also wrestled. He inducted "
                 "his father into the WWE Hall of Fame on April 2, 2011."),
        dict(
            q="Did Road Dogg really sing &ldquo;With My Baby Tonight&rdquo;?",
            a="That was the story WWF was building. Jeff Jarrett released the song in 1995 and "
              "claimed he sang it, and the plan was to reveal that his Roadie did. Both men left "
              "after In Your House 2 on July 23, 1995, before the reveal. When James returned in "
              "October 1996 as &ldquo;The Real Double J,&rdquo; he played the real singer.",
            q_ld="Did Road Dogg sing Jeff Jarrett's song With My Baby Tonight?",
            a_ld="In the storyline, yes. Jeff Jarrett released With My Baby Tonight in 1995 and "
                 "claimed he sang it, and the WWF planned to reveal that his assistant, The Roadie "
                 "(Road Dogg), was the real singer. They left the WWF in July 1995 before the reveal; "
                 "Road Dogg returned in October 1996 as Jesse James, The Real Double J, the man who "
                 "really sang it."),
        dict(
            q="Where did &ldquo;Oh, you didn&rsquo;t know?&rdquo; come from?",
            a="Road Dogg told Bleacher Report in 2014 that it came from backstage ribbing with Brian "
              "Lee, who wrestled as Chainz. He tried it in the Outlaws&rsquo; entrance and said it "
              "&ldquo;fit in our music during the guitar riffs and just worked out.&rdquo;",
            q_ld="Where did Road Dogg's catchphrase Oh, you didn't know come from?",
            a_ld="Road Dogg said in a 2014 Bleacher Report interview that the catchphrase came from "
                 "a backstage running joke with Brian Lee, who wrestled as Chainz, and that it fit "
                 "the guitar riffs in the New Age Outlaws' entrance music."),
        dict(
            q="How many tag titles did the New Age Outlaws win?",
            a="Five WWF Tag Team Championship reigns from November 24, 1997 to February 27, 2000, "
              "and one WWE Tag Team Championship, won January 26, 2014 from Cody Rhodes and "
              "Goldust. The 2014 win came more than 14 years after the last one, the longest gap "
              "between reigns in WWE history.",
            q_ld="How many tag team titles did the New Age Outlaws win?",
            a_ld="Road Dogg and Billy Gunn won the WWF Tag Team Championship five times between "
                 "1997 and 2000 and the WWE Tag Team Championship once, on January 26, 2014."),
        dict(
            q="Was Road Dogg Intercontinental Champion?",
            a="Yes, once. He won the title on Raw in San Jose on March 15, 1999, succeeding Val "
              "Venis, kept it in a four-corners match at WrestleMania XV, and lost it to Goldust on "
              "March 29, 1999, after 14 days. He was also Hardcore Champion for 61 days from "
              "December 15, 1998.",
            q_ld="Was Road Dogg ever Intercontinental Champion?",
            a_ld="Yes. Road Dogg won the WWF Intercontinental Championship on March 15, 1999, "
                 "retained it at WrestleMania XV, and lost it to Goldust on March 29, 1999. He also "
                 "held the WWF Hardcore Championship from December 15, 1998 to February 14, 1999."),
        dict(
            q="Why was Road Dogg called B.G. James in TNA?",
            a="WWE owned the Road Dogg name. In TNA from 2002 to 2009 he wrestled as B.G. James, "
              "won the NWA World Tag Team Championship twice with the 3 Live Kru, and teamed with "
              "Billy Gunn, then Kip James, as the James Gang and Voodoo Kin Mafia.",
            q_ld="Why did Road Dogg wrestle as B.G. James in TNA?",
            a_ld="Road Dogg wrestled as B.G. James in TNA from 2002 to 2009 because WWE owned the "
                 "Road Dogg name. As B.G. James he won the NWA World Tag Team Championship twice "
                 "with the 3 Live Kru."),
        dict(
            q="Is Road Dogg in the WWE Hall of Fame?",
            a="Yes, as part of D-Generation X in the Class of 2019, inducted April 6, 2019 at the "
              "Barclays Center with Triple H, Shawn Michaels, Chyna, X-Pac and Billy Gunn.",
            q_ld="Is Road Dogg in the WWE Hall of Fame?",
            a_ld="Yes. Road Dogg was inducted into the WWE Hall of Fame in April 2019 as a member "
                 "of D-Generation X, with Triple H, Shawn Michaels, Chyna, X-Pac and Billy Gunn."),
        dict(
            q="Was Road Dogg a WWE writer?",
            a="Yes. He joined WWE as a producer in October 2011, became SmackDown&rsquo;s lead "
              "writer after joining its writing team in December 2016, coached at the Performance "
              "Center from 2019 to 2022, became Senior Vice President of Live Events in August "
              "2022, and was SmackDown co-head writer from February 2025 to March 2026.",
            q_ld="Was Road Dogg a writer for WWE SmackDown?",
            a_ld="Yes. Brian James, known as Road Dogg, joined the SmackDown writing team in "
                 "December 2016 and became lead writer. He was named SmackDown co-head writer in "
                 "February 2025 and left the creative role in March 2026."),
        dict(
            q="Why did Road Dogg leave WWE in 2026?",
            a="He told SI the creative process was &ldquo;moving too fast for me.&rdquo; A Fightful "
              "report cited by SI said he left on his own after a bad annual review. He exited the "
              "SmackDown co-head writer job in March 2026.",
            q_ld="Why did Road Dogg leave WWE creative in 2026?",
            a_ld="Road Dogg left his role as SmackDown co-head writer in March 2026. He told Sports "
                 "Illustrated the job was moving too fast for him; a Fightful report said he left on "
                 "his own after a poor annual review."),
        dict(
            q="Did Road Dogg join TNA in 2026?",
            a="Not as of November 9, 2026, as far as any report shows. The Wrestling Observer said "
              "in June that he would join TNA&rsquo;s creative team at Slammiversary. He was "
              "backstage in Boston without a deal, and on July 31 the Observer reported that talks "
              "had stalled.",
            q_ld="Did Road Dogg join TNA Wrestling in 2026?",
            a_ld="As of November 9, 2026, no signed deal between Road Dogg and TNA had been "
                 "reported. He attended TNA Slammiversary in June 2026 amid reports he would join "
                 "the creative team, but the Wrestling Observer reported on July 31, 2026 that "
                 "talks had stalled."),
        dict(
            q="Was Road Dogg in the military?",
            a="Yes. He enlisted in the U.S. Marine Corps in 1987 and served in Operation Desert "
              "Storm in 1991 as a platoon sergeant in charge of 33 Marines.",
            q_ld="Did Road Dogg serve in the military?",
            a_ld="Yes. Road Dogg enlisted in the United States Marine Corps in 1987 and served in "
                 "Operation Desert Storm in 1991 as a platoon sergeant."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Brian Girard James", sub="some listings spell it Gerard"),
        dict(label="Born", value="May 20, 1969", sub="Marietta, Georgia &middot; age 57"),
        dict(label="Billed from", value="Marietta, Georgia", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed by WWE.com"),
        dict(label="Weight", value="241 lb", sub="109 kg &middot; as billed"),
        dict(label="Family", value="Son of &ldquo;Bullet&rdquo; Bob Armstrong",
             sub="brothers Scott, Brad and Steve"),
        dict(label="Trained by", value="Bob Armstrong &middot; Brad Armstrong &middot; Paul Orndorff"),
        dict(label="Debut", value="December 1, 1986", sub="as Brian Armstrong, over Kevin Sullivan"),
        dict(label="Signature", value="Shake, Rattle and Roll", sub="per WWE.com"),
        dict(label="Catchphrase", value="&ldquo;Oh, you didn&rsquo;t know?&rdquo;"),
        dict(label="Hall of Fame", value="Class of 2019", sub="with D-Generation X"),
        dict(label="Also known as", value="Jesse James &middot; B.G. James &middot; The Roadie"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1969-05-20",
    bornplace="Marietta, Georgia, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=109,
    ld=dict(
        alternateName=["Brian James", "Brian Girard James", "Jesse James", "B.G. James",
                       "The Roadie", "The Real Double J", "Brian Armstrong"],
        award=["WWF World Tag Team Championship (5 reigns, with Billy Gunn, 1997-2000)",
               "WWE Tag Team Championship (1 reign, with Billy Gunn, 2014)",
               "WWF Intercontinental Championship (1 reign, 1999)",
               "WWF Hardcore Championship (1 reign, 1998-1999)",
               "NWA World Tag Team Championship (2 reigns, TNA, 3 Live Kru)",
               "WWA World Heavyweight Championship (1 reign, 2001)",
               "PWI Tag Team of the Year (1998, with Billy Gunn)",
               "WWE Hall of Fame (Class of 2019, D-Generation X)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA Wrestling", "Tag team wrestling",
                    "Wrestling writing and production"],
        description="Road Dogg (Brian James) is an American professional wrestler, writer and "
                    "producer, the son of Bob Armstrong. He began in the WWF as Jeff Jarrett's "
                    "Roadie, won the WWF Tag Team Championship five times with Billy Gunn as the "
                    "New Age Outlaws, was a member of D-Generation X, and held the Intercontinental "
                    "and Hardcore titles. In TNA he wrestled as B.G. James. He later worked for WWE "
                    "as a producer, SmackDown lead writer and live events executive, and was "
                    "inducted into the WWE Hall of Fame with D-Generation X in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/Road_Dogg",
                "https://www.wwe.com/superstars/road-dogg"],
    ),
)
