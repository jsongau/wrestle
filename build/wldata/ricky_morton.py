# -*- coding: utf-8 -*-
"""Ricky Morton - dossier data.

Compiled November 9, 2026, from data/ricky-morton.md (every fact there carries a
URL). New page: no earlier Wrestle Lore profile existed to harvest.

Status: not retired in any source found. His last verified 2026 activity is a
week as a guest coach at the WWE Performance Center (announced March 22, 2026)
and a meet-and-greet billing at Pure Pro Wrestling on March 28, 2026. No 2026
match report was found, and the page says so instead of inventing one.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any Morton match was verified.
  * No walk-out band. The entrance theme was not verified.
  * No finisher in the tape. None is listed in the sources opened.
  * Rows without a sourced result stay in the timeline, not the table: the
    July 18, 1992 Barry Windham match, Starrcade 1986 (cage vs Ole and Arn
    Anderson), SuperBrawl III (no exact date sourced), and the January 22, 2022
    farewell-tour opener against FTR.
  * Title awards with no match (Raw Is War, January 12, 1998) are in Titles only.
  * /tag-teams/the-rock-n-roll-express/ is hand-linked in the factions lead, so
    the prose auto-linker does not link the team name earlier on the page.
  * Brian Pillman Jr. rows use opponent_html so the auto-linker cannot point his
    name at /wrestlers/brian-pillman/ (his father's page).
"""

ROWS = [
    # ---- Memphis
    dict(result="W", date="1980-10-27", promo="IND",
         event="Memphis", opponent="Danny Davis",
         stip="Singles, from the CWA teen-idol years", title=""),
    # ---- Jim Crockett Promotions (NWA)
    dict(result="W", date="1985-07-09", promo="NWA", type="tag", landmark=True,
         event="House show, Shelby, NC", opponent="Ivan Koloff & Krusher Khrushchev",
         stip="Tag, with Robert Gibson; first NWA World Tag Team title reign",
         title="NWA World Tag Team"),
    dict(result="W", date="1985-11-28", promo="NWA", type="tag", landmark=True,
         event="Starrcade 1985, Greensboro", opponent="Ivan Koloff & Nikita Koloff",
         stip="Steel cage; Morton pinned Ivan with a roll-up", title="NWA World Tag Team"),
    dict(result="L", date="1986-02-02", promo="NWA", type="tag",
         event="Superstars on the Superstation, Atlanta", opponent="The Midnight Express",
         stip="Title change; date disputed (Feb 1, 2 or 7, 1986)", title="NWA World Tag Team"),
    dict(result="W", date="1986-07-01", promo="NWA", type="tag",
         event="Great American Bash tour, Philadelphia", opponent="Midnight Express & Jim Cornette",
         stip="Six-person, Morton & Gibson with Baby Doll", title=""),
    dict(result="L", date="1986-07-05", promo="NWA", landmark=True,
         event="Great American Bash tour, Charlotte", opponent="Ric Flair",
         stip="Steel cage, world title challenge", title="NWA World Heavyweight"),
    dict(result="L", date="1986-07-10", promo="NWA",
         event="Great American Bash tour, Charleston, WV", opponent="Ric Flair",
         stip="Steel cage, world title challenge", title="NWA World Heavyweight"),
    dict(result="W", date="1986-08-02", promo="NWA", type="tag",
         event="Great American Bash tour, Atlanta", opponent="Ole Anderson & Arn Anderson",
         stip="Bunkhouse match, with Gibson", title=""),
    dict(result="W", date="1986-08-16", promo="NWA", type="tag", landmark=True,
         event="House show, Philadelphia", opponent="The Midnight Express",
         stip="Title change, third reign, 112 days", title="NWA World Tag Team"),
    dict(result="W", date="1986-10-27", promo="NWA", type="tag",
         event="Greenville, SC", opponent="Manny Fernandez & Rick Rude",
         stip="Tag, as champions", title=""),
    dict(result="W", date="1987-05-26", promo="NWA", type="tag",
         event="Spokane, WA", opponent="Manny Fernandez & Ivan Koloff",
         stip="Phantom title change, explained on TV with footage of an earlier non-title win",
         title="NWA World Tag Team"),
    dict(result="W", date="1987-07-04", promo="NWA", type="tag",
         event="Great American Bash, Atlanta", opponent="Bobby Eaton & Stan Lane",
         stip="Title defense against the Midnight Express", title="NWA World Tag Team"),
    dict(result="W", date="1987-07-31", promo="NWA", type="tag",
         event="Great American Bash, Miami", opponent="Bobby Eaton & Stan Lane",
         stip="Title defense against the Midnight Express", title="NWA World Tag Team"),
    dict(result="L", date="1987-09-29", promo="NWA", type="tag", landmark=True,
         event="TV taping, Misenheimer, NC", opponent="Arn Anderson & Tully Blanchard",
         stip="Title change after the Midnight Express injured Morton's arm before the bell",
         title="NWA World Tag Team"),
    dict(result="W", date="1987-11-26", promo="NWA", type="tag", landmark=True,
         event="Starrcade 1987, Chicago", opponent="The Midnight Express",
         stip="Scaffold match, non-title; sources disagree on the winner", title=""),
    # ---- WCW
    dict(result="L", date="1990-07-07", promo="WCW", type="tag",
         event="Great American Bash 1990, Baltimore", opponent="Doom",
         stip="Tag, with Gibson, vs Butch Reed & Ron Simmons", title="World Tag Team"),
    dict(result="W", date="1990-10-27", promo="WCW", type="tag",
         event="Halloween Havoc 1990, Chicago", opponent="Bobby Eaton & Stan Lane",
         stip="Tag, with Tommy Rich subbing for Gibson", title=""),
    dict(result="W", date="1991-02-17", promo="WCW", type="tag",
         event="House show, Atlanta", opponent="Buddy Landel, Dutch Mantel & Dr. X",
         stip="Six-man, with Junkyard Dog & Tommy Rich; 106-day reign",
         title="WCW World Six-Man Tag Team"),
    dict(result="L", date="1991-06-03", promo="WCW", type="tag",
         event="Main Event, Birmingham, AL", opponent="The Fabulous Freebirds",
         stip="Six-man title change", title="WCW World Six-Man Tag Team"),
    dict(result="W", date="1991-07-14", promo="WCW", landmark=True,
         event="Great American Bash 1991, Baltimore", opponent="Robert Gibson",
         stip="Singles against his own partner, a month after the York Foundation turn", title=""),
    dict(result="L", date="1991-10-27", promo="WCW", landmark=True,
         event="Halloween Havoc 1991, Chattanooga", opponent="Brian Pillman",
         stip="Tournament final for the new title, as Richard Morton with Alexandra York",
         title="WCW Light Heavyweight"),
    # ---- WWF
    dict(result="L", date="1993-11-24", promo="WWF", type="tag", landmark=True,
         event="Survivor Series 1993", opponent="The Heavenly Bodies",
         stip="SMW title change on WWF pay-per-view", title="SMW Tag Team"),
    dict(result="L", date="1998-02-17", promo="WWF", type="tag",
         event="WWF", opponent="The Headbangers",
         stip="Title change, 36 days into the WWF NWA angle", title="NWA World Tag Team"),
    # ---- Modern NWA lineage
    dict(result="W", date="1995-04-11", promo="NWA", type="tag", landmark=True,
         event="Dallas", opponent="Dick Murdoch & Randy Rhodes",
         stip="Tournament final; first reign of the modern lineage", title="NWA World Tag Team"),
    dict(result="W", date="1995-07-03", promo="NWA", type="tag",
         event="USWA, Memphis", opponent="PG-13",
         stip="Wins the held-up title back", title="NWA World Tag Team"),
    dict(result="W", date="2000-04-12", promo="NWA", type="tag",
         event="Waegwan, South Korea", opponent="Steven Dunn & Jackie Fulton",
         stip="Title change, a five-day reign", title="NWA World Tag Team"),
    # ---- TNA
    dict(result="L", date="2003-07-30", promo="TNA",
         event="NWA-TNA", opponent="Kid Kash",
         stip="Singles, during the Sports Entertainment Xtreme run", title=""),
    # ---- NWA, 2014-2020
    dict(result="W", date="2014-01-04", promo="NWA", landmark=True,
         event="NWA", opponent="Chase Owens",
         stip="Title change at 57", title="NWA World Junior Heavyweight"),
    dict(result="L", date="2014-03-07", promo="NWA",
         event="NWA", opponent="Chase Owens",
         stip="Title change", title="NWA World Junior Heavyweight"),
    dict(result="W", date="2019-10-01", promo="NWA", type="tag", landmark=True,
         event="NWA Power taping, Atlanta", opponent="The Wildcards",
         stip="Ninth reign, aired December 3, 2019; 115 days", title="NWA World Tag Team"),
    dict(result="L", date="2020-01-21", promo="NWA",
         event="NWA Powerrr", opponent="Nick Aldis",
         stip="Heavyweight title challenge", title="NWA Worlds Heavyweight"),
    # ---- With Kerry Morton
    dict(result="L", date="2022-02-26", promo="IND", type="tag",
         event="MLW SuperFight, Charlotte", opponent="Marshall & Ross Von Erich",
         stip="Tag, with son Kerry Morton, 5:27", title=""),
    dict(result="L", date="2022-07-31", promo="IND", type="tag", landmark=True,
         event="Ric Flair's Last Match, Nashville", opponent="Brock Anderson &amp; Brian Pillman Jr.",
         opponent_html=True,
         stip="Tag, with Kerry, Gibson in the corner; Gourdbuster, 7:40", title=""),
]

DATA = dict(
    slug="ricky-morton",
    name="Ricky Morton",
    realname="Richard Wendell Morton",
    epithet="The Rock 'n' Roll Express",
    hook="Record, Titles & the Tag Team",
    art="ricky-morton",

    meta_desc=("Ricky Morton of the Rock 'n' Roll Express: nine NWA World Tag Team title reigns "
               "with Robert Gibson, the Midnight Express feud, the 1986 Ric Flair cage matches, the "
               "York Foundation turn, ten SMW tag titles, WWE Hall of Fame 2017. Full sourced "
               "record and career."),
    og_desc=("Memphis teen idol, wrestling's most famous face in peril, and Robert Gibson's partner "
             "for four decades: the titles, the feuds, the York Foundation, son Kerry, all sourced."),
    tw_desc="Ricky Morton: the man whose name became slang for taking a beating and winning the crowd anyway.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="5&#8242;11&#8243;",
    weight_lb="227",
    vitals_tagline="The face in peril",
    support_note="Merch &middot; Team &middot; Watch",
    sp_items=[
        dict(ic="RR", title="The Rock 'n' Roll Express", sub="Team page · Wrestle Lore",
             tag="Read", href="/tag-teams/the-rock-n-roll-express/"),
        dict(ic="$", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame 2017", sub="WWE.com",
             tag="Read", href="https://www.wwe.com/shows/wwe-hall-fame/wwe-hall-of-fame-2017/article/jim-cornette-rock-n-roll-express-wwe-hall-of-fame"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/rock-n-roll-express"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2017 &middot; nine NWA World Tag Team reigns &middot; the original face in peril",
    hero_tag="Nashville, Tennessee &middot; billed from the Volunteer State &middot; <em>Memphis &middot; "
             "Mid-South &middot; Crockett &middot; WCW &middot; SMW &middot; NWA &middot; 1977&ndash;present</em>",
    now_label="NOW",
    now_bold="Not retired, teaching",
    now_tail=(" &middot; guest coach at the WWE Performance Center in March 2026; runs The School of "
              "Morton in Chuckey, Tennessee; no 2026 match found as of November 9, 2026"),
    hstats=[
        dict(value="9",    x=True,  label="NWA World Tag Titles"),
        dict(value="10",   x=True,  label="SMW Tag Titles"),
        dict(value="2017", x=False, label="Hall of Fame Class"),
        dict(value="1983", x=False, label="Rock 'n' Roll Express Formed"),
    ],
    ghost_link="From Memphis teen idol to the man whose name means selling",
    vlabel="Est. 1977 &middot; Nashville, Tennessee",
    mono="RM",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ricky Morton</b> gave wrestling its word for a babyface in trouble. When a wrestler "
        "takes a long beating so the crowd will roar at the comeback, people in the business say he "
        "is &ldquo;playing Ricky Morton.&rdquo; He earned that as half of the Rock &rsquo;n&rsquo; "
        "Roll Express with Robert Gibson, the team Jerry Jarrett and Jerry Lawler put together in "
        "Memphis in early 1983. Gibson made the hot tag. Morton took the punishment first. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">9&times;</span>'
        '<span class="pull-cap">NWA World Tag Team Championship reigns with Robert Gibson, 1985&ndash;2019, across two lineages</span></span>'
        "Together they won the NWA World Tag Team Championship nine times across two lineages, "
        "from a house show in Shelby, North Carolina on July 9, 1985 to an NWA Power taping in "
        "Atlanta on October 1, 2019. They also held the Smoky Mountain Wrestling tag titles ten "
        "times.",

        "He was born Richard Wendell Morton in Nashville on September 21, 1956, trained under Ken "
        "Lucas, and debuted in 1977 against Ken Wayne. In the Memphis territory he was sold as a "
        "teen idol and held the AWA Southern Tag Team title eight times with four partners. In 1984 "
        "Randy Savage piledrove him through a table. That same year the team won three Mid-South "
        "tag titles and started the feud that defined them, against Jim Cornette's Midnight "
        "Express. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1986</span>'
        '<span class="pull-cap">PWI Tag Team of the Year, the year Morton chased Ric Flair in steel cages</span></span>'
        "In Jim Crockett Promotions it ran through cage matches, a scaffold at Starrcade 1987 and "
        "a September 1987 title loss to Arn Anderson and Tully Blanchard after the Midnight Express "
        "hurt Morton's arm on the way to the ring. In 1986 Morton chased Ric Flair for the NWA "
        "World Heavyweight title through a summer of steel cages, and Pro Wrestling Illustrated "
        "named the Express its Tag Team of the Year.",

        "The 1990s were a tour. In WCW he won the six-man title twice. On June 12, 1991 he turned on "
        "Gibson, joined Alexandra York's York Foundation as &ldquo;Richard Morton,&rdquo; and beat "
        "his old partner at the Great American Bash on July 14. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Oct 27, 1991</span>'
        '<span class="pull-cap">Halloween Havoc: Brian Pillman pins Richard Morton for the first WCW Light Heavyweight title</span></span>'
        "On October 27, 1991 he lost the tournament final for the new WCW Light Heavyweight "
        "title to Brian Pillman. The team reunited in Smoky Mountain Wrestling in August 1992, "
        "lost those tag belts to the Heavenly Bodies on WWF pay-per-view at Survivor Series 1993, "
        "returned to WCW in 1996, and came back to the WWF in 1998 as NWA tag champions in "
        "Cornette's NWA angle. Morton went solo in TNA in 2003 with Vince Russo's Sports "
        "Entertainment Xtreme. At 57 he won the NWA World Junior Heavyweight title from Chase "
        "Owens on January 4, 2014. He and Gibson entered the WWE Hall of Fame on March 31, 2017, "
        "inducted by Cornette.",

        "His 2022 farewell tour did not end his career. Morton announced on Twitter that the Rock "
        "&rsquo;n&rsquo; Roll Express farewell tour would begin January 22, 2022, saying he wanted "
        "to focus on his son Kerry and on work behind the scenes. He kept wrestling. He teamed with "
        "Kerry against the Von Erichs at MLW SuperFight on February 26, 2022 and on the Ric Flair's "
        "Last Match card on July 31, 2022, and with him again in a 2025 tag tournament. He and "
        "Gibson worked AEW storylines in January and April 2025. No source found on November 9, "
        "2026 says he has retired.",

        "Kerry Morton, born April 4, 2001, is one of his seven children. He signed with the NWA and "
        "on November 12, 2022 won the NWA World Junior Heavyweight title, the belt his father held "
        "in 2014. Father and son have won independent tag titles together across Tennessee and the "
        "Southeast. Ricky also runs The School of Morton in Chuckey, Tennessee, which he opened in "
        "2014, and spent the week of March 22, 2026 as a guest coach at the WWE Performance Center. "
        "&ldquo;Fortunate to be able to teach, train, &amp; give back,&rdquo; he wrote.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "NWA", "WCW", "WWF", "TNA"],
        promo_labels={"IND": "Memphis &amp; indies", "NWA": "NWA &amp; Crockett", "WCW": "WCW",
                      "WWF": "WWF", "TNA": "TNA"},
        stats=[
            ("9&times;",  "NWA World Tag titles"),
            ("10&times;", "SMW Tag titles"),
            ("2&times;",  "WCW Six-Man titles"),
            ("1&times;",  "NWA Jr. Heavyweight"),
            ("1986",      "PWI Tag Team of Year"),
            ("2017",      "Hall of Fame"),
        ],
        lead=("Thirty-three documented bouts and title changes from 1980 to 2022, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches whose result no source states, such as Starrcade 1986 and his last "
              "WCW TV match against Barry Windham, are in the timeline instead. Filter by promotion "
              "or match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("9&times;",  "NWA World Tag Team"),
            ("10&times;", "SMW Tag Team"),
            ("8&times;",  "AWA Southern Tag"),
            ("5",         "Halls of fame"),
        ],
        lead=("Almost every belt he held, he held with a partner. The one major singles title came at "
              "57, and he gave it back two months later."),
        rows=[
            dict(ic="NWA", name="NWA World Tag Team Championship", count="9",
                 sub="With Robert Gibson &middot; four in Jim Crockett Promotions: July 9, 1985 (Shelby, "
                     "NC), November 28, 1985 (Starrcade cage), August 16, 1986 (Philadelphia), May 26, "
                     "1987 (phantom match, Spokane) &middot; five in the NWA lineage recognized from "
                     "1992: April 11, 1995 (Dallas), July 3, 1995 (Memphis), January 12, 1998 (awarded "
                     "on Raw Is War), April 12, 2000 (South Korea), October 1, 2019 (Atlanta) &middot; "
                     "Wikipedia&rsquo;s honors list counts four, the team and title lists support nine"),
            dict(ic="SMW", name="SMW Tag Team Championship", count="10",
                 sub="With Gibson in Smoky Mountain Wrestling, from the August 1992 reunion &middot; "
                     "lost to the Heavenly Bodies at Survivor Series, November 24, 1993"),
            dict(ic="JR", name="NWA World Junior Heavyweight Championship", count="1",
                 sub="Won from Chase Owens January 4, 2014, at 57 &middot; lost back to Owens March 7, 2014 "
                     "&middot; his son Kerry won the same title in 2022"),
            dict(ic="6M", name="WCW World Six-Man Tag Team Championship", count="2",
                 sub="February 17, 1991 with Junkyard Dog and Tommy Rich, 106 days, lost to the Fabulous "
                     "Freebirds &middot; October 8, 1991 as the York Foundation with Thomas Rich and "
                     "Terrance Taylor, 57 days, until the title was deactivated December 4, 1991"),
            dict(ic="MS", name="Mid-South Tag Team Championship", count="3",
                 sub="With Gibson, 1984"),
            dict(ic="AS", name="AWA Southern Tag Team Championship", count="8",
                 sub="Memphis &middot; Ken Lucas 4, Gibson 2, Sonny King 1, Eddie Gilbert 1"),
            dict(ic="MA", name="NWA Mid-Atlantic Tag Team Championship", count="4",
                 sub="Gibson 3, Brad Armstrong 1"),
            dict(ic="US", name="USWA &amp; CWA titles", count="7",
                 sub="USWA Unified World Heavyweight 1 &middot; USWA World Tag Team 2 (Gibson) &middot; "
                     "CWA Heavyweight 1 &middot; CWA Tag Team 2 (Gibson; cousin Todd Morton) &middot; "
                     "CWA World Tag Team 1 (Gibson)"),
            dict(ic="KM", name="Tag titles with Kerry Morton", count="8",
                 sub="AMW 2, ACW 2, JCP 1, Wildfire 1, 3XW 1, Pure Pro Wrestling 1 &middot; plus the "
                     "2023 NWA Champions Series tournament"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2017 with Gibson &middot; announced February 6, inducted March 31, 2017 at "
                     "the Amway Center, Orlando, by Jim Cornette"),
            dict(ic="HF", name="Other halls of fame", count="4",
                 sub="NWA (2006) &middot; SCW (2009) &middot; Wrestling Observer Newsletter (2014, with "
                     "Gibson) &middot; Professional Wrestling Hall of Fame (2021, with Gibson)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Four decades, mostly as one half of <a class="opp-link" '
              'href="/tag-teams/the-rock-n-roll-express/">The Rock &rsquo;n&rsquo; Roll Express</a>.'),
        cards=[
            dict(era="Memphis &middot; 1977&ndash;1983",
                 name="Memphis tag teams",
                 members="With Ken Lucas, Eddie Gilbert and Sonny King",
                 desc="Eight AWA Southern Tag Team reigns before Gibson, four of them with his trainer "
                      "Lucas. With Gilbert he also held NWA Tri-State tag gold twice in 1981."),
            dict(era="1983&ndash;present",
                 name="The Rock 'n' Roll Express",
                 members="Ricky Morton, Robert Gibson; managed for stretches by Jim Cornette",
                 desc="Formed in Memphis in March 1983. Nine NWA World Tag Team reigns, ten SMW reigns, "
                      "three Mid-South reigns, PWI Tag Team of the Year 1986, and the WWE Hall of Fame "
                      "in 2017."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The York Foundation",
                 members="Alexandra York, Richard Morton, Terrance Taylor, Thomas Rich",
                 desc="Morton joined on June 12, 1991 at Clash of the Champions XV and turned on "
                      "Gibson. The group won the WCW six-man title on October 8, 1991 and disbanded "
                      "in early 1992."),
            dict(era="TNA &middot; 2003",
                 name="Sports Entertainment Xtreme",
                 members="Vince Russo's group",
                 desc="A short run in NWA-TNA. Morton lost to Kid Kash on July 30, 2003."),
            dict(era="2021&ndash;present",
                 name="Ricky and Kerry Morton",
                 members="Ricky Morton, Kerry Morton",
                 desc="Father and son. They faced the Von Erichs at MLW SuperFight and Brock Anderson's "
                      "team on the Ric Flair's Last Match card in 2022, and won independent tag titles "
                      "in AMW, ACW, Wildfire, 3XW and Pure Pro Wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One heel turn in almost fifty years. It came with a new first name.",
        cards=[
            dict(mono="TI", era="Memphis &middot; 1977&ndash;1983", name="The teen idol",
                 desc="Ken Lucas's student, sold on his athleticism and his look in the CWA."),
            dict(mono="RR", era="1983&ndash;present", name="The face in peril",
                 desc="The Rock 'n' Roll Express role: Morton takes the beating, Gibson gets the hot "
                      "tag. His selling became the industry's shorthand."),
            dict(mono="PM", era="Crockett &middot; 1986&ndash;1987", name="Punky Morton",
                 desc="Arn Anderson's insult during the Horsemen feud. The fans adopted it."),
            dict(mono="RM", era="WCW &middot; 1991&ndash;1992", name="Richard Morton",
                 desc="The York Foundation heel. He turned on Gibson, beat him at the 1991 Bash, and "
                      "reached the Light Heavyweight final."),
            dict(mono="SM", era="2014&ndash;present", name="The teacher",
                 desc="Owner of The School of Morton in Chuckey, Tennessee, Kerry's tag partner, and a "
                      "2026 guest coach at the WWE Performance Center."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Memphis in 1977, the WWE Performance Center in 2026.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="Trained by Ken Lucas, he debuts against Ken Wayne and works the Memphis territory."),
            dict(year="1983", title="The Rock 'n' Roll Express",
                 desc="Jerry Jarrett and Jerry Lawler pair him with Robert Gibson; Lawler names the team "
                      "in March."),
            dict(year="1984", title="Mid-South and the Midnight Express",
                 desc="Three Mid-South tag reigns. The Midnight Express feud begins after Jim Cornette's "
                      "cake celebration. In Memphis, Randy Savage piledrives him through a table."),
            dict(year="1985", title="NWA World Tag Team champions",
                 desc="First reign July 9 in Shelby, North Carolina. They beat the Koloffs in a cage at "
                      "Starrcade on November 28."),
            dict(year="1986", title="Chasing Flair",
                 desc="Loses to Ric Flair at the Superdome Extravaganza in June and in cage matches on "
                      "the Bash tour. The team trades the tag titles with the Midnight Express and is "
                      "named PWI Tag Team of the Year."),
            dict(year="1987", title="Hurt, then the scaffold",
                 desc="Awarded a fourth reign May 26. Loses the titles to Arn Anderson and Tully "
                      "Blanchard on September 29 after a Midnight Express attack. Scaffold match at "
                      "Starrcade on November 26."),
            dict(year="1988", title="Out of Crockett",
                 desc="Leaves in January, returns June 26, and works his last JCP match September 23. "
                      "Tours All Japan in May and October."),
            dict(year="1990", title="Back in WCW",
                 desc="Loses to Doom at the Great American Bash on July 7. Beats the Midnight Express with "
                      "Tommy Rich at Halloween Havoc on October 27."),
            dict(year="1991", title="Richard Morton",
                 desc="Six-man champion from February 17. Joins the York Foundation June 12, beats Gibson "
                      "July 14, loses the Light Heavyweight final to Brian Pillman October 27."),
            dict(year="1992", title="Smoky Mountain",
                 desc="Last WCW TV match against Barry Windham on July 18. The team reunites in Smoky "
                      "Mountain Wrestling on August 8."),
            dict(year="1993", title="WCW, then the WWF",
                 desc="Beats the Heavenly Bodies at SuperBrawl III, debuts in the WWF September 27, and "
                      "loses the SMW titles to the Heavenly Bodies at Survivor Series November 24."),
            dict(year="1995", title="Modern NWA champions",
                 desc="Wins the NWA World Tag Team tournament in Dallas April 11 and the held-up title in "
                      "Memphis July 3."),
            dict(year="1996", title="WCW again",
                 desc="Returns on Nitro June 3, feuds with the Four Horsemen, stays until October."),
            dict(year="1997", title="ECW",
                 desc="Debuts in ECW on January 11 and appears sporadically."),
            dict(year="1998", title="The WWF NWA angle",
                 desc="Awarded the NWA tag titles on Raw January 12, loses them to the Headbangers "
                      "February 17, works WrestleMania XIV, leaves in May."),
            dict(year="2003", title="TNA",
                 desc="Joins Sports Entertainment Xtreme and loses to Kid Kash July 30."),
            dict(year="2014", title="Junior heavyweight champion at 57",
                 desc="Beats Chase Owens for the NWA title January 4, loses it March 7, and opens The "
                      "School of Morton."),
            dict(year="2017", title="WWE Hall of Fame",
                 desc="Inducted with Gibson by Jim Cornette on March 31 in Orlando."),
            dict(year="2019", title="Ninth reign",
                 desc="Three NJPW matches, a Crockett Cup loss to the Briscoes, the NWA World Tag Team "
                      "title on October 1, and an AEW Dynamite appearance on October 30."),
            dict(year="2020", title="Title shot at 63",
                 desc="Loses an NWA heavyweight title match to Nick Aldis on Powerrr, January 21."),
            dict(year="2022", title="Farewell tour, with Kerry",
                 desc="Announces a farewell tour from January 22. Teams with Kerry at MLW SuperFight and "
                      "on the Ric Flair's Last Match card, losing both."),
            dict(year="2025", title="Still working",
                 desc="AEW storylines with Gibson in January and April. A tag tournament with Kerry."),
            dict(year="2026", title="Coach",
                 desc="Guest coach at the WWE Performance Center the week of March 22. No 2026 match found "
                      "as of November 9."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that beat on him, and the one partner he beat.",
        cards=[
            dict(name="The Midnight Express",
                 desc="The rivalry WWE.com calls the team's greatest. It began in Mid-South in 1984, "
                      "moved to Crockett, swapped the NWA tag titles in February and August 1986, cost "
                      "Morton the titles in September 1987, and climbed a scaffold at Starrcade 1987."),
            dict(name="Ric Flair", slug="ric-flair",
                 desc="Morton's 1986 world title chase: the Superdome Extravaganza, then steel cages on the "
                      "Bash tour. Flair said in 2023 he should have picked Morton for his last match. "
                      "Morton said he would pass."),
            dict(name="The Four Horsemen",
                 desc="Ole and Arn Anderson on the 1986 Bash tour and at Starrcade 1986. Arn Anderson and "
                      "Tully Blanchard took the titles in 1987. Arn coined Punky Morton. They met again "
                      "in WCW in 1996."),
            dict(name="Ivan and Nikita Koloff",
                 desc="The Russians. The first NWA reign came from Ivan Koloff and Krusher Khrushchev in "
                      "July 1985. The second came in a Starrcade cage in November 1985."),
            dict(name="Robert Gibson",
                 desc="His partner, and the only man he turned on. Morton joined the York Foundation in "
                      "June 1991 and beat Gibson at the Great American Bash. They reunited in August 1992."),
            dict(name="The Heavenly Bodies",
                 desc="Smoky Mountain's top rivals. The feud reached WCW at SuperBrawl III and the WWF at "
                      "Survivor Series 1993, where the Bodies took the SMW titles."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="His name is in the dictionary of the business.",
        rows=[
            dict(when="Slang", title="Playing Ricky Morton", kind="Lexicon",
                 desc="Wrestling shorthand for a babyface taking a long beating before the comeback."),
            dict(when="2014&ndash;", title="The School of Morton", kind="Training",
                 desc="His school in Chuckey, Tennessee, with its own SOM Live shows."),
            dict(when="2017", title="WWE Hall of Fame ceremony", kind="TV",
                 desc="Inducted with Gibson by Jim Cornette at the Amway Center in Orlando on March 31."),
            dict(when="2019&ndash;25", title="AEW appearances", kind="TV",
                 desc="Dynamite on October 30, 2019, then storylines with Jon Moxley, the Death Riders "
                      "and FTR in 2025."),
            dict(when="2023", title="Commentary on today's matches", kind="Interview",
                 desc="Said fans did not get their money's worth from Wardlow vs. Christian Cage at "
                      "Double or Nothing."),
            dict(when="2026", title="WWE Performance Center", kind="Coaching",
                 desc="Guest coach for the week of March 22, announced on his X account."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("9",  "NWA World Tag reigns"),
            ("34", "Years between first and ninth reign"),
            ("57", "Age at his junior title"),
        ],
        rows=[
            dict(name="Nine NWA World Tag Team reigns, 1985 to 2019",
                 sub="Four in Jim Crockett Promotions and five in the modern NWA lineage, all with Robert "
                     "Gibson. The first came July 9, 1985 and the last October 1, 2019."),
            dict(name="Ten SMW Tag Team reigns",
                 sub="With Gibson in Smoky Mountain Wrestling, 1992 onward."),
            dict(name="PWI Tag Team of the Year, 1986",
                 sub="With Gibson. PWI later ranked the team No. 4 of its top 100 tag teams (2003)."),
            dict(name="No. 56 in the 1991 PWI 500",
                 sub="The year of the York Foundation singles run."),
            dict(name="NWA World Junior Heavyweight Champion at 57",
                 sub="Beat Chase Owens January 4, 2014. His son Kerry won the same title in 2022."),
            dict(name="Five halls of fame",
                 sub="NWA 2006, SCW 2009, Wrestling Observer 2014, WWE 2017, Professional Wrestling Hall of "
                     "Fame 2021."),
            dict(name="Cauliflower Alley Club Tag Team Award, 2022",
                 sub="With Gibson."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Title counts follow "
                  "Wikipedia's honors list except the NWA World Tag Team count, explained in Titles."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Rock 'n' Roll Express profile", href="https://www.wwe.com/superstars/rock-n-roll-express"),
        dict(k="WWE.com", v="Hall of Fame 2017 announcement",
             href="https://www.wwe.com/shows/wwe-hall-fame/wwe-hall-of-fame-2017/article/jim-cornette-rock-n-roll-express-wwe-hall-of-fame"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ricky_Morton"),
        dict(k="Wikipedia", v="Rock 'n' Roll Express", href="https://en.wikipedia.org/wiki/Rock_%27n%27_Roll_Express"),
        dict(k="Wikipedia", v="Kerry Morton", href="https://en.wikipedia.org/wiki/Kerry_Morton"),
        dict(k="WWE.com", v="Great American Bash results, WCW era", href="https://www.wwe.com/shows/thebash/wcwera/results"),
        dict(k="F4W", v="Farewell tour announcement, 2022",
             href="https://www.f4wonline.com/news/other-wrestling/ricky-morton-announces-rock-n-roll-express-farewell-tour"),
        dict(k="Fightful", v="WWE Performance Center guest coach, March 2026", href="https://www.fightful.com/?p=295089"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ricky-morton.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What does \"playing Ricky Morton\" mean?",
            a="It is wrestling slang for a babyface who takes a long beating so the crowd will explode "
              "when he finally makes the tag or the comeback. It comes from Morton's role as the face "
              "in peril in the Rock 'n' Roll Express.",
            q_ld="What does playing Ricky Morton mean in wrestling?",
            a_ld="Playing Ricky Morton is wrestling slang for a babyface wrestler who absorbs a long "
                 "beating to build sympathy before a comeback or hot tag. It comes from Ricky Morton's "
                 "role as the face in peril in the Rock 'n' Roll Express."),
        dict(
            q="How many times did the Rock 'n' Roll Express win the NWA World Tag Team titles?",
            a="Nine, counting both lineages: four in Jim Crockett Promotions between 1985 and 1987, and "
              "five in the NWA lineage recognized from 1992, the last on October 1, 2019. Some lists "
              "count only one lineage, which is why you will also see four.",
            q_ld="How many times did the Rock 'n' Roll Express win the NWA World Tag Team Championship?",
            a_ld="Ricky Morton and Robert Gibson won the NWA World Tag Team Championship nine times: four "
                 "reigns in Jim Crockett Promotions from 1985 to 1987 and five in the NWA lineage "
                 "recognized from 1992, from 1995 to 2019."),
        dict(
            q="Who is Ricky Morton's tag team partner?",
            a="Robert Gibson. Jerry Jarrett and Jerry Lawler paired them in Memphis in early 1983, and "
              "Lawler named them the Rock 'n' Roll Express in March 1983. They entered the WWE Hall of "
              "Fame together in 2017.",
            q_ld="Who is Ricky Morton's tag team partner?",
            a_ld="Ricky Morton's tag team partner is Robert Gibson. They formed the Rock 'n' Roll "
                 "Express in Memphis in 1983 and were inducted into the WWE Hall of Fame together in 2017."),
        dict(
            q="Why did Ricky Morton turn on Robert Gibson?",
            a="In the 1991 WCW storyline. At Clash of the Champions XV on June 12, 1991, Morton accepted "
              "Alexandra York's invitation to join the York Foundation, turned on Gibson and became "
              "Richard Morton. He beat Gibson at the Great American Bash on July 14, 1991. They "
              "reunited in Smoky Mountain Wrestling in August 1992.",
            q_ld="When did Ricky Morton turn on Robert Gibson?",
            a_ld="Ricky Morton turned on Robert Gibson on June 12, 1991 at WCW Clash of the Champions XV, "
                 "when he joined the York Foundation as Richard Morton. He beat Gibson at the Great "
                 "American Bash on July 14, 1991, and the two reunited in August 1992."),
        dict(
            q="Who did the Rock 'n' Roll Express feud with?",
            a="Above all the Midnight Express, managed by Jim Cornette, from Mid-South in 1984 through "
              "Crockett and into WCW. They also fought the Koloffs, the Four Horsemen and the Heavenly "
              "Bodies, and Morton chased Ric Flair for the world title in 1986.",
            q_ld="Who were the Rock 'n' Roll Express's biggest rivals?",
            a_ld="The Rock 'n' Roll Express's biggest rivals were the Midnight Express, managed by Jim "
                 "Cornette. They also feuded with Ivan and Nikita Koloff, the Four Horsemen and the "
                 "Heavenly Bodies."),
        dict(
            q="Is Kerry Morton Ricky Morton's son?",
            a="Yes. Kerry Morton, born April 4, 2001 in Bristol, Tennessee, is one of Ricky's seven "
              "children. He signed with the NWA, won its World Junior Heavyweight title on November 12, "
              "2022, the same title Ricky held in 2014, and has teamed with his father many times.",
            q_ld="Is Kerry Morton the son of Ricky Morton?",
            a_ld="Yes. Kerry Morton, born April 4, 2001, is the son of Ricky Morton. He wrestles for the "
                 "NWA, won the NWA World Junior Heavyweight Championship on November 12, 2022, and has "
                 "often teamed with his father."),
        dict(
            q="When was Ricky Morton inducted into the WWE Hall of Fame?",
            a="With Robert Gibson as the Rock 'n' Roll Express in the Class of 2017. WWE announced them "
              "on February 6, 2017, and Jim Cornette inducted them on March 31, 2017 at the Amway Center "
              "in Orlando.",
            q_ld="When was Ricky Morton inducted into the WWE Hall of Fame?",
            a_ld="Ricky Morton was inducted into the WWE Hall of Fame with Robert Gibson as the Rock 'n' "
                 "Roll Express on March 31, 2017 in Orlando, Florida. Jim Cornette inducted them."),
        dict(
            q="Did Ricky Morton ever win a singles title?",
            a="Yes. He beat Chase Owens for the NWA World Junior Heavyweight Championship on January 4, "
              "2014, at 57, and lost it back on March 7. He also held the USWA Unified World Heavyweight "
              "and CWA Heavyweight titles. In 1991 he reached the WCW Light Heavyweight tournament final "
              "and lost to Brian Pillman.",
            q_ld="Did Ricky Morton ever win a singles championship?",
            a_ld="Yes. Ricky Morton won the NWA World Junior Heavyweight Championship from Chase Owens on "
                 "January 4, 2014 and held it until March 7, 2014. He also held the USWA Unified World "
                 "Heavyweight and CWA Heavyweight championships."),
        dict(
            q="Did Ricky Morton retire after the 2022 farewell tour?",
            a="No. He announced a Rock 'n' Roll Express farewell tour starting January 22, 2022, but kept "
              "wrestling, including two tag matches with Kerry later in 2022 and a tag tournament with "
              "him in 2025. No retirement had been announced as of November 9, 2026.",
            q_ld="Did Ricky Morton retire?",
            a_ld="As of November 9, 2026, Ricky Morton had not announced a retirement. He began a Rock 'n' "
                 "Roll Express farewell tour in January 2022 but continued to wrestle, including with "
                 "his son Kerry Morton in 2022 and 2025."),
        dict(
            q="What is Ricky Morton doing in 2026?",
            a="Teaching. He spent the week of March 22, 2026 as a guest coach at the WWE Performance "
              "Center in Orlando, appeared at a Pure Pro Wrestling meet and greet on March 28, and runs "
              "The School of Morton in Chuckey, Tennessee. No 2026 match had been found as of November 9.",
            q_ld="What is Ricky Morton doing in 2026?",
            a_ld="In 2026 Ricky Morton has worked as a trainer. He was a guest coach at the WWE "
                 "Performance Center in March 2026 and runs The School of Morton in Chuckey, Tennessee. "
                 "No 2026 match had been reported as of November 9, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Richard Wendell Morton", sub="per Wikipedia"),
        dict(label="Born", value="September 21, 1956",
             sub="Nashville, Tennessee &middot; age 70"),
        dict(label="Billed from", value="The Volunteer State of Tennessee", sub="WWE.com and Wikipedia"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm &middot; as billed"),
        dict(label="Weight", value="227 lb", sub="103 kg &middot; as billed"),
        dict(label="Trained by", value="Ken Lucas"),
        dict(label="Debut", value="1977", sub="against Ken Wayne"),
        dict(label="Partner", value="Robert Gibson", sub="the Rock &rsquo;n&rsquo; Roll Express, since 1983"),
        dict(label="Hall of Fame", value="Class of 2017", sub="with Gibson, inducted by Jim Cornette"),
        dict(label="Family", value="Seven children", sub="including son Kerry Morton, also a wrestler"),
        dict(label="School", value="The School of Morton", sub="Chuckey, Tennessee, opened 2014"),
        dict(label="Also known as", value="Richard Morton &middot; Rick Morton &middot; Punky Morton"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1956-09-21",
    bornplace="Nashville, Tennessee, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=103,
    ld=dict(
        alternateName=["Richard Morton", "Rick Morton", "Richard Wendell Morton", "Punky Morton"],
        award=["NWA World Tag Team Championship (9 reigns, with Robert Gibson, 1985-2019)",
               "SMW Tag Team Championship (10 reigns, with Robert Gibson)",
               "NWA World Junior Heavyweight Championship (1 reign, 2014)",
               "WCW World Six-Man Tag Team Championship (2 reigns, 1991)",
               "Mid-South Tag Team Championship (3 reigns, with Robert Gibson)",
               "AWA Southern Tag Team Championship (8 reigns)",
               "PWI Tag Team of the Year (1986, with Robert Gibson)",
               "NWA Hall of Fame (2006)",
               "Wrestling Observer Newsletter Hall of Fame (2014)",
               "WWE Hall of Fame (Class of 2017)",
               "Professional Wrestling Hall of Fame (2021)",
               "Cauliflower Alley Club Tag Team Award (2022)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Jim Crockett Promotions",
                    "National Wrestling Alliance", "World Championship Wrestling",
                    "Smoky Mountain Wrestling", "Wrestling training"],
        description="Ricky Morton is an American professional wrestler, one half of the Rock 'n' Roll "
                    "Express with Robert Gibson. Formed in Memphis in 1983, the team won the NWA World "
                    "Tag Team Championship nine times between 1985 and 2019 and the SMW Tag Team "
                    "Championship ten times, and feuded for years with the Midnight Express. Morton "
                    "wrestled as Richard Morton in WCW's York Foundation in 1991, won the NWA World "
                    "Junior Heavyweight Championship in 2014, and was inducted into the WWE Hall of Fame "
                    "with Gibson in 2017. His son Kerry Morton is also a wrestler.",
        sameAs=["https://en.wikipedia.org/wiki/Ricky_Morton"],
    ),
)
