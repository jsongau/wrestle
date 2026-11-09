# -*- coding: utf-8 -*-
"""Arn Anderson - dossier data.

Compiled November 9, 2026 from data/arn-anderson.md (every fact there carries a URL).
Sources: Wikipedia (biography, The Brain Busters, Four Horsemen, Ole Anderson, Brock
Anderson, the WCW TV and World tag title lists, Meltzer's five-star list, the WWE Hall of
Fame 2012 and 2026 pages, and the event page for every dated PPV/Clash row), the Mid-Atlantic
Gateway Starrcade '86 results, TheSmackDownHotel (Clash XXIV), ddtdigest's fan career history
(Fall Brawl 1995 finish), Wrestling Inc, Fightful, F4W, Slam Wrestling, PWMania, 411Mania and
the ARN podcast feed on Apple Podcasts.

He is a living legend, retired from the ring. Status lines describe what was verified:
co-inducted Demolition into the WWE Hall of Fame on April 17, 2026; latest ARN episode found
is #297 on September 29, 2026. Nothing later was found and nothing is implied.

Deliberate omissions:
  * No walk-out theme band. No source checked names a solo entrance theme.
  * No social links. No account was verified as his.
  * No career win-loss total. The old page's "489-312, 60%" and its finish-method
    percentages were invented and are gone. Cagematch is JS-gated.
  * No last-match row. Wikipedia's infobox gives a May 16, 2000 retirement date the article
    body does not support, and no final card was verified. The record ends at his last
    verified singles bout, November 25, 1996.
  * slot5 is "factions": the Minnesota Wrecking Crew, the Horsemen, the Brain Busters, the
    Enforcers and the Dangerous Alliance. None of his teams has a tag-team page.
  * FTR is not mentioned. He did not manage FTR in AEW (Tully Blanchard did), so
    /tag-teams/ftr/ is not linked.
  * Signature ratings are Meltzer's five-star list only. Three WarGames matches are on it;
    other cards show a dash rather than an invented number.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="1985-11-28", promo="NWA", type="tag",
         event="Starrcade '85", opponent="Wahoo McDaniel & Billy Jack Haynes",
         stip="With Ole Anderson. Arn pinned McDaniel while Ole held his foot",
         title="NWA National Tag Team Championship"),
    dict(result="W", date="1986-01-04", promo="NWA", landmark=True,
         event="Live event, Greensboro", opponent="Wahoo McDaniel",
         stip="Tournament final for the vacant title. His first singles title",
         title="NWA World Television Championship"),
    dict(result="L", date="1986-09-09", promo="NWA",
         event="Title change", opponent="Dusty Rhodes",
         stip="A 248-day reign ends", title="NWA World Television Championship"),
    dict(result="L", date="1986-11-27", promo="NWA", type="tag",
         event="Starrcade '86, Greensboro", opponent="The Rock 'n' Roll Express",
         stip="Steel cage, with Ole Anderson. Ricky Morton pinned Ole at 20:20",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1987-07-04", promo="NWA", type="tag", landmark=True,
         event="The Great American Bash, The Omni, Atlanta",
         opponent="Dusty Rhodes, the Road Warriors, Nikita Koloff & Paul Ellering",
         stip="The first WarGames match, for the Four Horsemen. Meltzer: five stars", title=""),
    dict(result="L", date="1987-07-31", promo="NWA", type="tag",
         event="The Great American Bash, Orange Bowl, Miami", opponent="Dusty Rhodes's team",
         stip="WarGames rematch. Meltzer: five stars. Sources list different lineups", title=""),
    dict(result="W", date="1987-09-29", promo="NWA", type="tag", landmark=True,
         event="Pro Wrestling taping, Misenheimer, North Carolina",
         opponent="The Rock 'n' Roll Express",
         stip="With Tully Blanchard. No disqualification, after the Midnight Express hurt Ricky Morton",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1987-11-26", promo="NWA", type="tag",
         event="Starrcade '87, UIC Pavilion, Chicago", opponent="The Road Warriors",
         stip="With Blanchard. Animal's pin was reversed to a DQ for throwing Anderson over the top rope",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1988-03-27", promo="NWA", type="tag",
         event="Clash of the Champions I, Greensboro", opponent="Lex Luger & Barry Windham",
         stip="With Blanchard. J. J. Dillon's chair backfired when Luger whipped Anderson into it",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1988-04-20", promo="NWA", type="tag",
         event="World Championship Wrestling taping, Jacksonville", opponent="Lex Luger & Barry Windham",
         stip="With Blanchard. Windham turned on Luger and joined the Horsemen",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1988-09-10", promo="NWA", type="tag",
         event="Title change", opponent="The Midnight Express",
         stip="With Blanchard. Their last contracted Crockett match before the WWF",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1989-04-02", promo="WWE", type="tag", landmark=True,
         event="WrestleMania V, Atlantic City", opponent="Strike Force (Tito Santana & Rick Martel)",
         stip="Martel walked out. Spike piledriver, Anderson pinned Santana, 9:17", title=""),
    dict(result="W", date="1989-04-25", promo="WWE", type="tag",
         event="Saturday Night's Main Event XXI, Des Moines", opponent="Demolition",
         stip="By disqualification, 9:15, so the titles stayed. Aired May 27",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1989-07-18", promo="WWE", type="tag", landmark=True,
         event="Saturday Night's Main Event XXII, Worcester", opponent="Demolition",
         stip="Two out of three falls, 12:33. Ends Demolition's 478-day reign. Aired July 29",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1989-08-28", promo="WWE", type="tag",
         event="SummerSlam, East Rutherford", opponent="The Hart Foundation",
         stip="Non-title. Anderson pinned Bret Hart without being the legal man, 16:23", title=""),
    dict(result="L", date="1989-10-02", promo="WWE", type="tag",
         event="Superstars taping", opponent="Demolition",
         stip="Blanchard pinned after the Demolition Decapitation. Shown on TV November 4",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1989-11-23", promo="WWE", type="tag",
         event="Survivor Series, Rosemont", opponent="The Ultimate Warriors",
         stip="4-on-4 elimination for the Heenan Family. The Ultimate Warrior pinned him at 18:19. His last WWF match",
         title=""),
    dict(result="W", date="1990-01-02", promo="WCW", landmark=True,
         event="Power Hour taping, Gainesville, Georgia", opponent="The Great Muta",
         stip="Second reign", title="NWA World Television Championship"),
    dict(result="W", date="1990-02-06", promo="WCW", type="tag",
         event="Clash of the Champions X, Corpus Christi",
         opponent="Buzz Sawyer, the Dragonmaster & The Great Muta",
         stip="Steel cage, with Ole Anderson and Ric Flair. DDT on the Dragonmaster. Sting was expelled from the Horsemen that night",
         title=""),
    dict(result="L", date="1990-12-04", promo="WCW",
         event="Title change", opponent="Tom Zenk",
         stip="A 336-day reign ends", title="NWA World Television Championship"),
    dict(result="D", date="1990-12-16", promo="WCW", type="tag",
         event="Starrcade, St. Louis", opponent="Doom (Ron Simmons & Butch Reed)",
         stip="Street fight with Barry Windham, a late replacement for Flair. Draw",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1991-01-07", promo="WCW",
         event="World Wide Wrestling taping, Perry, Georgia", opponent="Tom Zenk",
         stip="Aired February 2. Wikipedia's biography dates it January 14",
         title="NWA World Television Championship"),
    dict(result="L", date="1991-05-19", promo="WCW",
         event="SuperBrawl I, St. Petersburg", opponent="Bobby Eaton",
         stip="11:50", title="WCW World Television Championship"),
    dict(result="W", date="1991-09-05", promo="WCW", type="tag", landmark=True,
         event="Clash of the Champions XVI, Augusta", opponent="Rick Steiner & Bill Kazmaier",
         stip="Tournament final as the Enforcers with Larry Zbyszko. They had hurt Kazmaier's ribs with a weight plate earlier that night",
         title="WCW World Tag Team Championship"),
    dict(result="L", date="1991-11-19", promo="WCW", type="tag",
         event="Clash of the Champions XVII, Savannah", opponent="Ricky Steamboat & Dustin Rhodes",
         stip="With Zbyszko. Steamboat was the surprise partner", title="WCW World Tag Team Championship"),
    dict(result="W", date="1992-01-16", promo="WCW", type="tag",
         event="House show, Jacksonville", opponent="Ricky Steamboat & Dustin Rhodes",
         stip="With Bobby Eaton, for the Dangerous Alliance", title="WCW World Tag Team Championship"),
    dict(result="L", date="1992-05-03", promo="WCW", type="tag",
         event="Title change", opponent="The Steiner Brothers",
         stip="With Eaton. A 108-day reign ends", title="WCW World Tag Team Championship"),
    dict(result="L", date="1992-05-17", promo="WCW", type="tag", landmark=True,
         event="WrestleWar, Jacksonville", opponent="Sting's Squadron",
         stip="WarGames for the Dangerous Alliance. Eaton submitted to Sting. Meltzer: five stars",
         title=""),
    dict(result="W", date="1993-06-16", promo="WCW", type="tag",
         event="Clash of the Champions XXIII, Norfolk",
         opponent="The Hollywood Blonds (Steve Austin & Brian Pillman)",
         stip="With Ric Flair. Two straight falls, the second by DQ, so the titles stayed", title=""),
    dict(result="W", date="1993-08-18", promo="WCW", type="tag", landmark=True,
         event="Clash of the Champions XXIV, Daytona Beach", opponent="Steve Austin & Lord Steven Regal",
         stip="With Paul Roma, for the re-formed Horsemen", title="WCW World Tag Team Championship"),
    dict(result="L", date="1993-09-19", promo="WCW", type="tag",
         event="Fall Brawl, Houston", opponent="The Nasty Boys",
         stip="With Roma. Sags elbow-dropped Roma while the referee ejected Anderson",
         title="WCW World Tag Team Championship"),
    dict(result="W", date="1995-01-08", promo="WCW", landmark=True,
         event="WCW Main Event, Atlanta", opponent="Johnny B. Badd",
         stip="Fourth reign. One fan history dates it January 9", title="WCW World Television Championship"),
    dict(result="L", date="1995-06-18", promo="WCW",
         event="The Great American Bash, Dayton", opponent="The Renegade",
         stip="9:07. A 161-day reign ends", title="WCW World Television Championship"),
    dict(result="W", date="1995-09-17", promo="WCW", landmark=True,
         event="Fall Brawl, Asheville", opponent="Ric Flair",
         stip="DDT after Brian Pillman kicked Flair from the apron", title=""),
    dict(result="L", date="1995-10-29", promo="WCW", type="tag",
         event="Halloween Havoc, Detroit", opponent="Sting & Ric Flair",
         stip="With Brian Pillman. Disqualification at 17:09 after Flair turned on Sting", title=""),
    dict(result="D", date="1996-11-25", promo="WCW",
         event="Monday Nitro", opponent="Lex Luger",
         stip="Double count-out in the United States title tournament. His last verified singles bout",
         title=""),
]

DATA = dict(
    slug="arn-anderson",
    name="Arn Anderson",
    realname="Martin Anthony Lunde",
    epithet="The Enforcer",
    hook="Record & Titles",
    art="arn-anderson",

    meta_desc=("Arn Anderson, the Enforcer of the Four Horsemen: four TV title reigns, five NWA/WCW "
               "World tag reigns, the Brain Busters' WWF tag title, the 1997 retirement speech and "
               "the 2012 Hall of Fame. Full record, titles and career."),
    og_desc=("The Enforcer: the man who named the Four Horsemen, beat Demolition for the WWF tag "
             "titles, held the TV title four times and gave his spot to Curt Hennig on live Nitro."),
    tw_desc="Arn Anderson: the Four Horsemen's Enforcer, four TV titles, six major tag reigns, Hall of Fame 2012.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1981",
    height_imp="6&#8242;1&#8243;",
    weight_lb="255",
    vitals_tagline="The Enforcer",
    support_note="Listen &middot; Merch &middot; Games",
    sp_items=[
        dict(ic="ARN", title="ARN podcast", sub="Four Horsemen Network · Apple Podcasts",
             tag="Listen", href="https://podcasts.apple.com/us/podcast/four-horsemen-network-arn-straight-talk-with-the-boss/id1770405815"),
        dict(ic="AA", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in WWE 2K16 and 2K17", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Enforcer &middot; Double A &middot; the Four Horsemen&rsquo;s spinebuster",
    hero_tag="Minneapolis, Minnesota (billed) &middot; <em>JCP/NWA &middot; WWF &middot; WCW &middot; 1981&ndash;1997 &middot; then WWE and AEW from behind the curtain</em>",
    now_label="NOW",
    now_bold="Retired legend, Hall of Fame 2012",
    now_tail=(" &middot; co-inducted Demolition into the WWE Hall of Fame on April 17, 2026; "
              "still hosting the ARN podcast, with episode 297 out September 29, 2026"),
    hstats=[
        dict(value="4",    x=True,  label="TV Title Reigns"),
        dict(value="6",    x=True,  label="Major Tag Title Reigns"),
        dict(value="3",    x=False, label="Five-Star WarGames"),
        dict(value="2012", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Jim Vertaroso in Georgia to the man who named the Horsemen",
    vlabel="Est. 1981 &middot; Rome, Georgia",
    mono="AA",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Arn Anderson</b> was the Four Horsemen&rsquo;s enforcer and its voice. He gave the "
        "group its name on Crockett TV in 1985: &ldquo;Not since the Four Horsemen of the "
        "Apocalypse have so few wreaked so much havoc on so many.&rdquo; Ric Flair wore the "
        "world title. Anderson made sure he kept it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">reigns as NWA/WCW Television Champion, 1986 to 1995</span></span>'
        "He held the NWA/WCW Television Championship four times between 1986 and 1995, and the "
        "NWA/WCW World Tag Team Championship five times with four partners. With Tully "
        "Blanchard he won the WWF Tag Team Championship in 1989, ending Demolition&rsquo;s "
        "record reign. He never held a singles world title. The spinebuster was his calling "
        "card, and the promo was the rest of it.",

        "The old version of this page invented most of its numbers, so here is the corrected "
        "record. There is no verified career win&ndash;loss total; the &ldquo;489&ndash;312&rdquo; "
        "it printed does not exist anywhere. The Brain Busters did not win the WWF tag titles at "
        "SummerSlam 1988. They won them at a Saturday Night&rsquo;s Main Event taping in Worcester "
        "on July 18, 1989, and beat the Hart Foundation in a non-title match at SummerSlam 1989. "
        "He held the TV title four times, not two. He never held the NWA World tag title with "
        "Ole Anderson or Barry Windham. And the Horsemen formed in 1985, not 1984.",

        "He was born Martin Anthony Lunde on September 20, 1958, in Rome, Georgia, and debuted on "
        "December 16, 1981, in Georgia Championship Wrestling as Jim Vertaroso. As Super Olympia "
        "in Southeastern Championship Wrestling he won four regional tag titles and met Ric "
        "Flair. In March 1985 Jim Crockett Promotions hired him, Ole Anderson agreed to train "
        "him, and he became Arn Anderson of the Minnesota Wrecking Crew. He was billed as "
        "Ole&rsquo;s brother, later his nephew, because he looked like him. They were not "
        "related. That fall he joined Flair in beating down Dusty Rhodes at the Omni, and the "
        "Horsemen grew out of it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">WarGames matches with him in them that Dave Meltzer rated five stars</span></span>'
        "He was in the first WarGames match on July 4, 1987, one of three WarGames matches with "
        "him in them that Dave Meltzer rated five stars.",

        "In September 1988 he and Blanchard left Crockett for the WWF, where Bobby Heenan "
        "managed them as the Brain Busters. They beat Strike Force at WrestleMania V and took "
        "the tag titles from Demolition in a two-out-of-three-falls match, the first team to "
        "hold both the WWF and NWA World tag titles. Demolition won them back on October 2, 1989. "
        "Blanchard failed a drug test that November, and Anderson went back to WCW. Over the "
        "next eight years he won tag titles as one of the Enforcers with Larry Zbyszko, with "
        "Bobby Eaton in the Dangerous Alliance, and with Paul Roma in a 1993 Horsemen revival. "
        "His fourth TV title reign, from January 1995, ran 161 days.",

        "Neck injuries ended it. A 1994 ring-rope accident and surgery that followed left his "
        "hand too weak to button his shirt. On August 25, 1997, on live Nitro in Columbia, South "
        "Carolina, he retired and offered Curt Hennig (Mr. Perfect) &ldquo;not just any spot, but "
        "my spot&rdquo; in the Horsemen. The quarter-hour after it peaked at a 5.8 rating. He "
        "managed the 1998 Horsemen, worked as a WWE producer from 2002 to February 22, 2019, and "
        "spinebustered The Undertaker at WrestleMania X8. In AEW he coached Cody Rhodes from "
        "January 2020 until he turned on him in September 2021, and helped launch his son "
        "Brock&rsquo;s career. He left AEW when his contract ended May 31, 2024. On April 17, "
        "2026, he helped induct Demolition into the WWE Hall of Fame. He still hosts the ARN "
        "podcast. No match is booked.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWE", "WCW"],
        promo_labels={"NWA": "JCP/NWA", "WWE": "WWF", "WCW": "WCW"},
        stats=[
            ("4&times;", "TV title reigns"),
            ("5&times;", "NWA/WCW World tag reigns"),
            ("1",        "WWF tag reign"),
            ("3",        "Five-star WarGames"),
            ("1981",     "Debut"),
            ("1997",     "Retirement speech"),
        ],
        lead=("Thirty-six documented bouts from 1985 to 1996. This is a highlight set, not a "
              "career count, and no win&ndash;loss total is published because none could be "
              "verified. Every title change he was part of is here, with every dated PPV, Clash "
              "and Saturday Night&rsquo;s Main Event match found in event records. Where a taping "
              "and an air date differ, the row says so. Three title changes have no verified "
              "venue and are labeled as title changes. Filter by promotion or match type, sort any "
              "column, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. Ratings are Dave Meltzer&rsquo;s, as "
                    "listed in Wikipedia&rsquo;s record of his five-star matches. Only the three "
                    "WarGames bouts are on that list, so the other cards show a dash instead of "
                    "an invented number."),
    signature=[
        dict(rating="5.0", event="The Great American Bash 1987, Atlanta",
             opponent="Dusty Rhodes, the Road Warriors, Nikita Koloff & Paul Ellering",
             stip="The first WarGames match, July 4, 1987"),
        dict(rating="5.0", event="The Great American Bash 1987, Miami", opponent="Dusty Rhodes's team",
             stip="WarGames at the Orange Bowl, July 31, 1987"),
        dict(rating="5.0", event="WrestleWar 1992", opponent="Sting's Squadron",
             stip="WarGames for the Dangerous Alliance"),
        dict(rating="&mdash;", event="Saturday Night's Main Event XXII", opponent="Demolition",
             stip="Two out of three falls for the WWF Tag Team Championship"),
        dict(rating="&mdash;", event="SummerSlam 1989", opponent="The Hart Foundation",
             stip="The Brain Busters, 16:23"),
        dict(rating="&mdash;", event="Fall Brawl 1995", opponent="Ric Flair",
             stip="The Enforcer against the man he enforced for"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4&times;", "TV title reigns"),
            ("877",      "Days as TV champion"),
            ("6&times;", "Major tag reigns"),
            ("2012",     "WWE Hall of Fame"),
        ],
        lead=("Midcard and tag gold in three promotions over ten years, and no singles world "
              "title. The counts follow Wikipedia&rsquo;s championship lists. Where the lists and "
              "the biography disagree on a date, both are given. The 877-day TV total adds the "
              "four list figures, 248, 336, 132 and 161."),
        rows=[
            dict(ic="TV", name="NWA / WCW World Television Championship", count="4",
                 sub="January 4, 1986, tournament final over Wahoo McDaniel, lost to Dusty Rhodes "
                     "September 9 &middot; January 2, 1990 from The Great Muta, lost to Tom Zenk "
                     "December 4 &middot; January 1991 from Zenk (the list says January 7, the "
                     "biography January 14), lost to Bobby Eaton at SuperBrawl I &middot; January "
                     "8, 1995 from Johnny B. Badd, lost to The Renegade at The Great American Bash"),
            dict(ic="T", name="NWA / WCW World Tag Team Championship", count="5",
                 sub="Tully Blanchard, twice (September 1987 and April 1988) &middot; Larry "
                     "Zbyszko as the Enforcers, Clash XVI, September 1991 &middot; Bobby Eaton, "
                     "January 1992 &middot; Paul Roma, Clash XXIV, August 1993 &middot; 538 days "
                     "across the five, by the list&rsquo;s figures"),
            dict(ic="W", name="WWF Tag Team Championship", count="1",
                 sub="The Brain Busters with Tully Blanchard: won from Demolition July 18, 1989 "
                     "(aired July 29), lost back to them October 2, 1989 &middot; the first team to "
                     "hold both the WWF and NWA World tag titles"),
            dict(ic="N", name="NWA National Tag Team Championship", count="1",
                 sub="With Ole Anderson as the Minnesota Wrecking Crew, spring 1985 &middot; "
                     "retained at Starrcade &rsquo;85 &middot; vacated January 1986 after Ole was hurt"),
            dict(ic="SE", name="NWA Southeastern Tag Team Championship", count="4",
                 sub="1984, as Super Olympia &middot; three with Mr. Olympia (Jerry Stubbs), one "
                     "with Pat Rose"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2012 with the Four Horsemen, March 31, 2012, Miami, inducted by "
                     "Dusty Rhodes &middot; no individual induction &middot; in 2026 he was an "
                     "inductor, for Demolition"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Every team he joined held gold, and he named the most famous one.",
        cards=[
            dict(era="JCP &middot; 1985&ndash;1987 &middot; WCW 1989&ndash;1990",
                 name="The Minnesota Wrecking Crew",
                 members="Arn Anderson, Ole Anderson",
                 desc="Ole took him on in 1985 to replace Gene Anderson, and they won the NWA "
                      "National tag titles that spring. They lost a Starrcade '86 cage match to "
                      "the Rock 'n' Roll Express. They reunited in WCW, and Ole's last match, on "
                      "April 28, 1990, was beside Arn. Ole died February 26, 2024."),
            dict(era="JCP/NWA &amp; WCW &middot; 1985&ndash;1999",
                 name="The Four Horsemen",
                 members="Ric Flair, Arn Anderson, Ole Anderson, Tully Blanchard, J. J. Dillon, and later Lex Luger, Barry Windham, Sting, Paul Roma, Brian Pillman, Steve McMichael and others",
                 desc="He named them in 1985 and was in every major version: the original, the "
                      "1989 to 1991 WCW group, the 1993 revival, the 1995 to 1997 run, and the "
                      "1998 group he managed. He retired out of it on live Nitro in 1997. "
                      "Inducted into the WWE Hall of Fame as a unit in 2012."),
            dict(era="WWF &middot; 1988&ndash;1989",
                 name="The Brain Busters",
                 members="Arn Anderson, Tully Blanchard, with Bobby Heenan",
                 desc="The Heenan Family's tag team. They beat Strike Force at WrestleMania V, "
                      "took the WWF titles from Demolition on July 18, 1989 and lost them back on "
                      "October 2. Blanchard's failed drug test ended the team that November."),
            dict(era="WCW &middot; 1991",
                 name="The Enforcers",
                 members="Arn Anderson, Larry Zbyszko",
                 desc="Won the vacant WCW World tag titles at Clash of the Champions XVI after "
                      "hurting Bill Kazmaier's ribs earlier that night. Lost them to Ricky "
                      "Steamboat and Dustin Rhodes at Clash XVII. PWI's 1991 Tag Team of the Year."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The Dangerous Alliance",
                 members="Paul E. Dangerously, Arn Anderson, Bobby Eaton, Larry Zbyszko, Rick Rude, Steve Austin",
                 desc="Paul Heyman's WCW stable. Anderson and Eaton won the tag titles on January "
                      "16, 1992. The group lost the five-star WarGames match at WrestleWar 1992 and "
                      "broke up after Clash of the Champions XXI that November."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One working name for most of his career, worn as a tough, plain-spoken company man: "
             "the <b>Enforcer</b>.",
        cards=[
            dict(mono="SO", era="Georgia &middot; Southeastern &middot; 1981&ndash;1984",
                 name="Jim Vertaroso and Super Olympia",
                 desc="Debuted as Jim Vertaroso in Georgia in December 1981. In Southeastern he "
                      "was Super Olympia of Ron Fuller's Stud Stable, a four-time regional tag "
                      "champion."),
            dict(mono="EN", era="JCP/NWA &middot; WCW &middot; 1985&ndash;1997",
                 name="The Enforcer",
                 desc="Ole's kayfabe brother, then nephew, then Flair's cousin, and always the "
                      "Horsemen's muscle and mouthpiece. Spinebuster, DDT and the short, dry promo. "
                      "The Observer named him Best on Interviews in 1990."),
            dict(mono="BB", era="WWF &middot; 1988&ndash;1989",
                 name="Brain Buster",
                 desc="Same man, Heenan's colors. The only WWF tag title of his career and the win "
                      "that ended Demolition's 478-day reign."),
            dict(mono="CO", era="AEW &middot; 2020&ndash;2024",
                 name="The Coach",
                 desc="Personal advisor and head coach to Cody Rhodes from January 2020, then "
                      "Brock Anderson's corner. He dropped Cody as a client on September 29, 2021, "
                      "in a promo still replayed."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Georgia, 1981, to a Hall of Fame stage in Las Vegas, 2026.",
        rows=[
            dict(year="1981", title="Debut as Jim Vertaroso",
                 desc="December 16, Georgia Championship Wrestling. A Mid-South run followed in 1982 and 1983."),
            dict(year="1984", title="Super Olympia",
                 desc="Four Southeastern tag title reigns. He meets Ric Flair and they become lifelong friends."),
            dict(year="1985", title="Arn Anderson, and the Horsemen",
                 desc="Joins Crockett in March as Ole's partner in the Minnesota Wrecking Crew. In the fall he names the four horsemen on TV."),
            dict(year="1986", title="First TV title",
                 desc="Wins the vacant NWA Television title January 4 over Wahoo McDaniel. Holds it 248 days."),
            dict(year="1987", title="WarGames and the World tag titles",
                 desc="The first WarGames match on July 4. With Tully Blanchard, wins the NWA World tag titles September 29."),
            dict(year="1988", title="To the WWF",
                 desc="Loses and regains the tag titles, drops them to the Midnight Express September 10, then leaves with Blanchard."),
            dict(year="1989", title="Brain Busters, WWF tag champions",
                 desc="WrestleMania V win on April 2. WWF tag titles from Demolition on July 18. Last WWF match at Survivor Series, November 23."),
            dict(year="1990", title="Back in WCW, second TV title",
                 desc="Wins the TV title from The Great Muta January 2. Ole retires after their match on April 28."),
            dict(year="1991", title="The Enforcers",
                 desc="Third TV reign. Tag titles with Larry Zbyszko at Clash XVI. Joins the Dangerous Alliance in December."),
            dict(year="1993", title="Horsemen revival",
                 desc="Tag titles with Paul Roma August 18. A hotel altercation with Sid Vicious on an October UK tour leaves Anderson hurt, and the group folds."),
            dict(year="1995", title="Fourth TV title, and Flair",
                 desc="TV title from Johnny B. Badd in January. Beats Ric Flair at Fall Brawl, then rejoins him in the Horsemen."),
            dict(year="1997", title="My spot",
                 desc="Neck surgery ends his career. On August 25 he retires on live Nitro and gives his Horsemen spot to Curt Hennig."),
            dict(year="2002", title="WWE producer",
                 desc="Joins the WWF as a road agent. Spinebusters The Undertaker at WrestleMania X8 on March 17. WWE releases him February 22, 2019."),
            dict(year="2020", title="AEW and Cody Rhodes",
                 desc="Debuts on Dynamite January 1 as Cody's advisor. Brock Anderson debuts beside them in June 2021."),
            dict(year="2024", title="Leaves AEW",
                 desc="Lets his contract end May 31. On August 3 he walks out with Cody Rhodes at SummerSlam in Cleveland."),
            dict(year="2026", title="Inductor",
                 desc="Inducts Demolition into the WWE Hall of Fame with Haku and The Warlord on April 17 in Las Vegas."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he fought, and usually who he fought for Flair.",
        cards=[
            dict(name="Dusty Rhodes",
                 desc="The feud the Horsemen were built on. Anderson and Flair attacked Rhodes at "
                      "the Omni in 1985, Anderson's interference reversed Rhodes's Starrcade '85 "
                      "title win, and Rhodes took the TV title from him in September 1986."),
            dict(name="The Rock 'n' Roll Express",
                 desc="Beat Arn and Ole in the Starrcade '86 cage. Lost the World tag titles to Arn "
                      "and Tully Blanchard on September 29, 1987."),
            dict(name="Demolition",
                 desc="Three title matches in 1989: a DQ win in April, the two-out-of-three-falls "
                      "title win on July 18, and the October 2 loss. In 2026 he inducted them into "
                      "the Hall of Fame."),
            dict(name="Lex Luger",
                 desc="A Horseman in 1987. He and Barry Windham took the tag titles at Clash I, and "
                      "Windham's turn on him handed them back. They met again in a 1996 Nitro "
                      "tournament match that ended in a double count-out."),
            dict(name="Sting",
                 desc="Expelled from the Horsemen on the night of Clash X in 1990. Beat the "
                      "Dangerous Alliance in WarGames in 1992, and won by DQ at Halloween Havoc 1995 "
                      "when Flair turned on him."),
            dict(name="Ricky Steamboat",
                 desc="With Dustin Rhodes, he took the tag titles from the Enforcers at Clash XVII "
                      "and lost them to Anderson and Bobby Eaton two months later."),
            dict(name="Ric Flair",
                 desc="Friend, kayfabe cousin and boss. When they split in 1995, Anderson beat him "
                      "at Fall Brawl with a DDT. They were reunited within weeks."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Podcast",
        lead="The talker kept talking after the neck gave out.",
        rows=[
            dict(when="2000", title="Arn Anderson 4 Ever: A Look Behind the Curtain", kind="Book",
                 desc="His autobiography. Wikipedia dates it April 30, 2000 in one place and lists a 1998 edition in another."),
            dict(when="2019&ndash;", title="ARN", kind="Podcast",
                 desc="Launched in 2019 with Conrad Thompson, later Paul Bromwell. Now on the Four Horsemen Network feed, with episode 297 out September 29, 2026."),
            dict(when="1997", title="The Nitro retirement speech", kind="TV",
                 desc="August 25, 1997, Columbia, South Carolina. Nitro drew a 4.97 rating that night."),
            dict(when="2011&ndash;2016", title="WWE video games", kind="Game",
                 desc="Playable in WWE Legends of WrestleMania, WWE '12, WWE 2K16 and WWE 2K17, the last with Larry Zbyszko as the Enforcers."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, each with its source.",
        stats=[
            ("3",    "Five-star matches"),
            ("478",  "Days of the reign he ended"),
            ("1st",  "WWF and NWA tag champion"),
        ],
        rows=[
            dict(name="First team to hold both the WWF and NWA World tag titles",
                 sub="The Brain Busters, with Tully Blanchard, when they beat Demolition on July 18, 1989."),
            dict(name="Ended the longest WWF tag title reign",
                 sub="Demolition's first reign ran 478 days, the longest in the title's history, until the Brain Busters took it."),
            dict(name="Three Meltzer five-star matches",
                 sub="WarGames on July 4 and July 31, 1987, and at WrestleWar on May 17, 1992. He lost all three."),
            dict(name="Named the Four Horsemen",
                 sub="On Crockett TV in 1985, by comparing the group to the Four Horsemen of the Apocalypse."),
            dict(name="A retirement promo with a ratings record attached",
                 sub="The quarter-hour after his August 25, 1997 speech peaked at a 5.8 rating and 4,153,000 viewers."),
            dict(name="Honors outside WWE",
                 sub="No. 9 in the 1991 PWI 500, PWI Stanley Weston Award 1997, Cauliflower Alley Club lifetime award 2016, Frank Gotch Award 2024."),
        ],
        footnote=("No career win-loss total is published. The territory and syndicated TV records "
                  "needed to build one are incomplete, and the old figure on this page was invented."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Arn_Anderson"),
        dict(k="Wikipedia", v="The Brain Busters", href="https://en.wikipedia.org/wiki/The_Brain_Busters"),
        dict(k="Wikipedia", v="The Four Horsemen",
             href="https://en.wikipedia.org/wiki/Four_Horsemen_(professional_wrestling)"),
        dict(k="Wikipedia", v="WWE Hall of Fame 2012", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2012)"),
        dict(k="Wrestling Inc", v="April 2026: inducting Demolition",
             href="https://www.wrestlinginc.com/2151148/wwe-hall-of-fame-demolition-haku-arn-anderson-warlord/"),
        dict(k="Apple Podcasts", v="ARN, Four Horsemen Network",
             href="https://podcasts.apple.com/us/podcast/four-horsemen-network-arn-straight-talk-with-the-boss/id1770405815"),
        dict(k="Wikipedia", v="Brock Anderson", href="https://en.wikipedia.org/wiki/Brock_Anderson"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was Arn Anderson ever a world champion?",
            a="No. He held the NWA/WCW Television Championship four times, the NWA/WCW World Tag "
              "Team Championship five times and the WWF Tag Team Championship once, but never a "
              "singles world title. In the Horsemen his job was to keep Ric Flair champion.",
            q_ld="Was Arn Anderson ever a world champion?",
            a_ld="No. Arn Anderson never held a singles world championship. He was a four-time "
                 "NWA/WCW World Television Champion, a five-time NWA/WCW World Tag Team Champion "
                 "and a one-time WWF Tag Team Champion with Tully Blanchard."),
        dict(
            q="Who named the Four Horsemen?",
            a="Anderson did, in a 1985 promo: &ldquo;Not since the Four Horsemen of the Apocalypse "
              "have so few wreaked so much havoc on so many.&rdquo; The name was not planned. It "
              "came out of the group&rsquo;s attacks on Dusty Rhodes that fall.",
            q_ld="Who named the Four Horsemen?",
            a_ld="Arn Anderson named the Four Horsemen in a 1985 Jim Crockett Promotions interview, "
                 "saying that not since the Four Horsemen of the Apocalypse had so few wreaked so "
                 "much havoc on so many. The group was Ric Flair, Arn Anderson, Ole Anderson and "
                 "Tully Blanchard, managed by J. J. Dillon."),
        dict(
            q="Are Arn and Ole Anderson related?",
            a="No. Arn is Martin Lunde from Rome, Georgia. He was billed as Ole&rsquo;s brother and "
              "later his nephew because he resembled him, and at times as Ric Flair&rsquo;s cousin. "
              "Ole Anderson, born Alan Rogowski, died February 26, 2024.",
            q_ld="Are Arn Anderson and Ole Anderson related?",
            a_ld="No. Arn Anderson, born Martin Anthony Lunde, was billed as Ole Anderson's brother "
                 "and later his nephew because of his resemblance to Ole, but they were not "
                 "related. Ole Anderson, born Alan Robert Rogowski, died on February 26, 2024."),
        dict(
            q="When did the Brain Busters win the WWF tag titles?",
            a="July 18, 1989, at a Saturday Night&rsquo;s Main Event taping in Worcester that aired "
              "July 29. Anderson and Tully Blanchard beat Demolition two falls to one, ending a "
              "478-day reign. Demolition won the titles back on October 2, 1989.",
            q_ld="When did the Brain Busters win the WWF Tag Team Championship?",
            a_ld="The Brain Busters, Arn Anderson and Tully Blanchard, won the WWF Tag Team "
                 "Championship from Demolition in a two-out-of-three-falls match taped July 18, "
                 "1989 for Saturday Night's Main Event XXII and aired July 29, 1989. They lost the "
                 "titles back to Demolition on October 2, 1989."),
        dict(
            q="Why did Arn Anderson retire?",
            a="Neck injuries. A 1994 accident with the ring ropes and the surgery that followed left "
              "his hand too weak to button a shirt. He announced his retirement on live Nitro on "
              "August 25, 1997, in Columbia, South Carolina, and gave his Horsemen spot to Curt "
              "Hennig. Hennig turned on the group at Fall Brawl three weeks later.",
            q_ld="Why did Arn Anderson retire from wrestling?",
            a_ld="Arn Anderson retired because of neck and upper back injuries that followed a 1994 "
                 "ring-rope accident and later surgery. He announced his retirement on WCW Monday "
                 "Nitro on August 25, 1997, in Columbia, South Carolina, and offered his place in "
                 "the Four Horsemen to Curt Hennig."),
        dict(
            q="Is Arn Anderson in the WWE Hall of Fame?",
            a="Yes, once, as part of the Four Horsemen in the Class of 2012, inducted by Dusty "
              "Rhodes in Miami on March 31, 2012. He has no individual induction. In 2026 he was on "
              "the other side of it, inducting Demolition with Haku and The Warlord.",
            q_ld="Is Arn Anderson in the WWE Hall of Fame?",
            a_ld="Yes. Arn Anderson was inducted into the WWE Hall of Fame on March 31, 2012, as a "
                 "member of the Four Horsemen, alongside Ric Flair, Tully Blanchard, Barry Windham "
                 "and J. J. Dillon. He has not been inducted individually. On April 17, 2026, he "
                 "co-inducted Demolition."),
        dict(
            q="What did Arn Anderson do in AEW?",
            a="He signed in December 2019 as Cody Rhodes&rsquo; personal advisor and head coach and "
              "debuted on Dynamite on January 1, 2020. He dropped Cody as a client on September 29, "
              "2021, later worked as a backstage producer, and left when his contract ran out on "
              "May 31, 2024, saying he wanted the time for his son Brock.",
            q_ld="What did Arn Anderson do in AEW?",
            a_ld="Arn Anderson joined All Elite Wrestling as Cody Rhodes' personal advisor and head "
                 "coach, debuting on January 1, 2020. He split from Rhodes on September 29, 2021, "
                 "later took a backstage producer role, and left AEW when his contract expired on "
                 "May 31, 2024."),
        dict(
            q="Who is Brock Anderson?",
            a="His son, Brock Alexander Lunde, born February 28, 1997. He debuted in AEW in June "
              "2021 teaming with Cody Rhodes, wrestled in MLW from August 2024 with CW Anderson, and "
              "challenged for the MLW World title on November 20, 2025 with Arn in his corner. His "
              "2026 status could not be verified.",
            q_ld="Who is Brock Anderson?",
            a_ld="Brock Anderson, born Brock Alexander Lunde on February 28, 1997, is Arn Anderson's "
                 "son and a professional wrestler. He debuted in AEW in June 2021, joined Major "
                 "League Wrestling in August 2024, and lost an MLW World Heavyweight Championship "
                 "match to Mads Krule Krugger on November 20, 2025, with his father in his corner."),
        dict(
            q="What is Arn Anderson doing in 2026?",
            a="He is retired from the ring and from full-time company work. On April 17, 2026, he "
              "co-inducted Demolition into the WWE Hall of Fame in Las Vegas. He hosts the ARN "
              "podcast, and episode 297 came out September 29, 2026. Nothing later was found as "
              "of November 9, 2026.",
            q_ld="What is Arn Anderson doing in 2026?",
            a_ld="As of November 2026, Arn Anderson is retired from wrestling. He co-inducted "
                 "Demolition into the WWE Hall of Fame on April 17, 2026, in Las Vegas, and continues "
                 "to host his podcast ARN, whose 297th episode was released on September 29, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Martin Anthony Lunde"),
        dict(label="Born", value="September 20, 1958", sub="Rome, Georgia &middot; age 68"),
        dict(label="Billed from", value="Minneapolis, Minnesota",
             sub="as Ole Anderson&rsquo;s kayfabe kin; not related"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm (billed)"),
        dict(label="Weight", value="255 lb", sub="116 kg (billed)"),
        dict(label="Debut", value="December 16, 1981", sub="Georgia, as Jim Vertaroso"),
        dict(label="Trained by", value="Ted Allen", sub="also given as Ted Lipscomb; Ole Anderson from 1985"),
        dict(label="Retired", value="August 25, 1997", sub="announced on live Nitro, Columbia, South Carolina"),
        dict(label="Signature", value="Spinebuster", sub="plus the DDT"),
        dict(label="Family", value="Sons Brock and the late Barrett", sub="married Erin Lunde in 1985"),
        dict(label="Hall of Fame", value="WWE Class of 2012", sub="with the Four Horsemen, inducted by Dusty Rhodes"),
        dict(label="Also known as", value="The Enforcer &middot; Double A &middot; Super Olympia"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-09-20",
    bornplace="Rome, Georgia",
    nationality="United States",
    height_cm=185,
    weight_kg=116,
    ld=dict(
        alternateName=["Martin Anthony Lunde", "The Enforcer", "Double A", "Super Olympia",
                       "Jim Vertaroso", "Marty Lunde"],
        award=["NWA/WCW World Television Championship (4 reigns)",
               "NWA/WCW World Tag Team Championship (5 reigns)",
               "WWF Tag Team Championship (1 reign, 1989, with Tully Blanchard)",
               "NWA National Tag Team Championship (1 reign, with Ole Anderson)",
               "WWE Hall of Fame (Class of 2012, with the Four Horsemen)",
               "PWI Stanley Weston Award (1997)",
               "Cauliflower Alley Club Lou Thesz/Art Abrams Lifetime Achievement Award (2016)"],
        knowsAbout=["Professional wrestling", "The Four Horsemen", "Jim Crockett Promotions",
                    "WCW", "WWF", "All Elite Wrestling"],
        description="Arn Anderson, born Martin Anthony Lunde, is an American retired professional "
                    "wrestler best known as the Enforcer of the Four Horsemen, a group he named in "
                    "1985. He was a four-time NWA/WCW World Television Champion, a five-time "
                    "NWA/WCW World Tag Team Champion and, with Tully Blanchard as the Brain "
                    "Busters, a WWF Tag Team Champion in 1989. He retired on WCW Monday Nitro on "
                    "August 25, 1997, worked as a WWE producer from 2002 to 2019 and coached Cody "
                    "Rhodes in AEW. He was inducted into the WWE Hall of Fame with the Four "
                    "Horsemen in 2012.",
        sameAs=["https://en.wikipedia.org/wiki/Arn_Anderson"],
    ),
)
