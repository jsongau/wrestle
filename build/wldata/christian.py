# -*- coding: utf-8 -*-
"""Christian / Christian Cage (William Jason Reso) - dossier data.

Built from data/christian.md, web-verified November 9, 2026 (Wikipedia's Christian
Cage article and the title-history lists for the Intercontinental, World Tag Team,
ECW, World Heavyweight 2002-2013, TNA World, TNT and Trios championships; event
pages for Judgment Day 1998, Unforgiven 2001, Vengeance 2002, Against All Odds 2006,
Slammiversary 2006/2007, Backlash/Extreme Rules/Night of Champions 2009, Capitol
Punishment 2011, Over the Limit 2012, Royal Rumble 2021, All Out 2022, Revolution
2021/2023, Double or Nothing 2024, All In 2024, Dynasty 2026; WWE.com profile and
Raw results for March 24, 2014; Wrestling Inc, Fightful and Bleacher Report for
2026). The Cage and Cope 2026 rows reuse data/champions.md Supporting changes and
build/wldata/edge.py.

The old page (about 941 words) was harvested and checked line by line. Most of its
specific claims were wrong: a 74-46 record, four tag reigns with Edge (seven), an
"NWA/TNA" title in 2005 (NWA title, 2006 and 2007), TNT reigns in 2021 (2023-24),
a TNT win over Samoa Joe and a 2005 NWA win over CM Punk (neither happened), and
a SummerSlam 2021 loss to Edge (never happened). All dropped. See the .md.

Deliberate omissions:
  * No career win-loss total. None verified, none invented.
  * No Observer star ratings. The old page's stars were unsourced.
  * No walk-out theme band. His themes differ by era and promotion and no
    track, artist and streaming link set was verified in this pass.
  * No social links. Handles not verified in this pass.
  * The 2011 World Heavyweight reigns are written as "World Heavyweight title" or
    "Champion" in linkable prose on purpose: the site's /titles/world-heavyweight-
    championship/ page is the 2023 relaunch, a separate lineage, and the auto-linker
    would otherwise point a 2011 reign at it. Title row names (h3) are not linked.
  * "ECW Championship" is the WWE ECW brand title (2006-2010), never written as
    "ECW World Heavyweight Championship", which would auto-link the original
    ECW title page.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="1998-10-18", promo="WWE", landmark=True,
         event="Judgment Day: In Your House", opponent="Taka Michinoku",
         stip="Singles. His first WWF match, and a title win", title="WWF Light Heavyweight Championship"),
    dict(result="W", date="2000-04-02", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 2000", opponent="The Hardy Boyz & The Dudley Boyz",
         stip="Triangle ladder match, with Edge. First tag title", title="WWF Tag Team Championship"),
    dict(result="W", date="2000-08-27", promo="WWE", type="tag",
         event="SummerSlam", opponent="The Hardy Boyz & The Dudley Boyz",
         stip="The first TLC match, with Edge. Retained", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-04-01", promo="WWE", landmark=True, type="tag",
         event="WrestleMania X-Seven", opponent="The Hardy Boyz & The Dudley Boyz",
         stip="TLC II, with Edge. Seventh and last reign as a team", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-09-23", promo="WWE", landmark=True,
         event="Unforgiven", opponent="Edge",
         stip="Singles, three weeks after turning on him. First Intercontinental title", title="Intercontinental Championship"),
    dict(result="L", date="2001-10-21", promo="WWE",
         event="No Mercy", opponent="Edge",
         stip="Ladder match", title="Intercontinental Championship"),
    dict(result="W", date="2001-11-01", promo="WWE",
         event="SmackDown", opponent="Bradshaw",
         stip="Singles", title="WWF European Championship"),
    dict(result="L", date="2002-01-31", promo="WWE",
         event="SmackDown", opponent="Diamond Dallas Page",
         stip="Singles", title="WWF European Championship"),
    dict(result="W", date="2002-03-17", promo="WWE",
         event="WrestleMania X8", opponent="Mighty Molly",
         stip="Hardcore title change. Maven took it from him later that night", title="WWF Hardcore Championship"),
    dict(result="W", date="2002-07-21", promo="WWE", type="tag",
         event="Vengeance", opponent="Edge & Hollywood Hulk Hogan",
         stip="Tag, with Lance Storm as the Un-Americans", title="WWE Tag Team Championship (2002 name)"),
    dict(result="W", date="2002-10-14", promo="WWE", type="tag",
         event="Raw, Montreal", opponent="Kane & The Hurricane",
         stip="Tag, with Chris Jericho", title="World Tag Team Championship"),
    dict(result="L", date="2002-12-15", promo="WWE", type="tag",
         event="Armageddon", opponent="Booker T & Goldust and two other teams",
         stip="Fatal four-way, with Chris Jericho", title="World Tag Team Championship"),
    dict(result="W", date="2003-05-18", promo="WWE",
         event="Judgment Day", opponent="Battle royal field",
         stip="Battle royal for the reactivated title", title="Intercontinental Championship"),
    dict(result="L", date="2003-09-29", promo="WWE",
         event="Raw", opponent="Rob Van Dam",
         stip="Ladder match. Ends his third reign", title="Intercontinental Championship"),
    dict(result="W", date="2006-02-12", promo="TNA", landmark=True,
         event="Against All Odds", opponent="Jeff Jarrett",
         stip="Singles. Won with the Unprettier. First world title", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2006-06-18", promo="TNA",
         event="Slammiversary", opponent="Jeff Jarrett, Abyss, Ron Killings & Sting",
         stip="King of the Mountain. Jarrett hung the belt", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2007-01-14", promo="TNA", landmark=True,
         event="Final Resolution", opponent="Abyss & Sting",
         stip="Three-way elimination. Pinned Sting for his second reign", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2007-06-17", promo="TNA",
         event="Slammiversary", opponent="Kurt Angle, Samoa Joe, AJ Styles & Chris Harris",
         stip="King of the Mountain for the vacant title. Angle won", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2008-11-09", promo="TNA",
         event="Turning Point", opponent="Booker T",
         stip="Singles. His final TNA match of that run", title="TNA Legends Championship"),
    dict(result="W", date="2009-02-10", promo="WWE",
         event="ECW, return episode", opponent="Jack Swagger",
         stip="Singles, the night he came back to WWE", title=""),
    dict(result="W", date="2009-04-26", promo="WWE", landmark=True,
         event="Backlash", opponent="Jack Swagger",
         stip="Singles. Won with the Killswitch", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2009-06-07", promo="WWE",
         event="Extreme Rules", opponent="Tommy Dreamer & Jack Swagger",
         stip="Triple threat Hardcore match. Dreamer pinned Swagger", title="ECW Championship (WWE brand)"),
    dict(result="W", date="2009-07-26", promo="WWE",
         event="Night of Champions", opponent="Tommy Dreamer",
         stip="Singles. Starts a 205-day reign", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2010-02-16", promo="WWE",
         event="ECW, final episode", opponent="Ezekiel Jackson",
         stip="Extreme Rules match. The title was retired that night", title="ECW Championship (WWE brand)"),
    dict(result="W", date="2011-05-01", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Alberto Del Rio",
         stip="Ladder match for the title Edge vacated on retiring", title="World Heavyweight title"),
    dict(result="L", date="2011-05-06", promo="WWE",
         event="SmackDown (taped May 3)", opponent="Randy Orton",
         stip="Singles. Lost the belt five days after winning it", title="World Heavyweight title"),
    dict(result="L", date="2011-06-19", promo="WWE",
         event="Capitol Punishment", opponent="Randy Orton",
         stip="Singles. Pinned with his foot under the rope", title="World Heavyweight title"),
    dict(result="W", date="2011-07-17", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Randy Orton",
         stip="Title could change on a DQ. Orton's low blow cost him the belt", title="World Heavyweight title"),
    dict(result="L", date="2011-08-14", promo="WWE",
         event="SummerSlam", opponent="Randy Orton",
         stip="No Holds Barred", title="World Heavyweight title"),
    dict(result="W", date="2012-05-20", promo="WWE",
         event="Over the Limit", opponent="Cody Rhodes",
         stip="Singles, hours after winning the opening battle royal. Fourth IC reign", title="Intercontinental Championship"),
    dict(result="L", date="2012-07-23", promo="WWE",
         event="Raw 1000", opponent="The Miz",
         stip="Singles", title="Intercontinental Championship"),
    dict(result="W", date="2014-03-24", promo="WWE", landmark=True,
         event="Raw", opponent="Sheamus, Dolph Ziggler & Alberto Del Rio",
         stip="Fatal four-way for a title shot. Concussed; WWE lists it as his last match", title=""),
    dict(result="L", date="2021-01-31", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="The 2021 Royal Rumble field",
         stip="Entered No. 24, lasted 18:12, eliminated by Seth Rollins. First match in seven years", title=""),
    dict(result="W", date="2021-08-13", promo="AEW", landmark=True,
         event="Rampage premiere, Pittsburgh", opponent="Kenny Omega",
         stip="Singles", title="Impact World Championship"),
    dict(result="L", date="2021-10-23", promo="TNA",
         event="Bound for Glory", opponent="Josh Alexander",
         stip="Singles. Alexander cashed in Option C", title="Impact World Championship"),
    dict(result="W", date="2022-09-04", promo="AEW",
         event="All Out", opponent="Jack Perry (Jungle Boy)",
         stip="Singles, over in 20 seconds after Luchasaurus turned on Perry", title=""),
    dict(result="L", date="2023-03-05", promo="AEW",
         event="Revolution", opponent="Jack Perry (Jungle Boy)",
         stip="Final Burial casket match. Ends the feud", title=""),
    dict(result="L", date="2023-08-27", promo="AEW", type="tag",
         event="All In, Wembley", opponent="Sting & Darby Allin",
         stip="Coffin match, with Swerve Strickland", title=""),
    dict(result="W", date="2023-09-23", promo="AEW", landmark=True,
         event="Collision, Grand Rapids", opponent="Luchasaurus & Darby Allin",
         stip="Three-way. Pinned Luchasaurus, his own ally", title="AEW TNT Championship"),
    dict(result="W", date="2023-10-01", promo="AEW",
         event="WrestleDream", opponent="Darby Allin",
         stip="Two out of three falls. Adam Copeland debuted after the bell", title="AEW TNT Championship"),
    dict(result="L", date="2023-12-30", promo="AEW",
         event="Worlds End", opponent="Adam Copeland",
         stip="No disqualification. Ends a 98-day reign", title="AEW TNT Championship"),
    dict(result="W", date="2023-12-30", promo="AEW", landmark=True,
         event="Worlds End", opponent="Adam Copeland",
         stip="Immediate rematch using Killswitch's title shot. Regains the belt the same night", title="AEW TNT Championship"),
    dict(result="L", date="2024-03-20", promo="AEW",
         event="Dynamite, Toronto", opponent="Adam Copeland",
         stip="I Quit match", title="AEW TNT Championship"),
    dict(result="L", date="2024-05-26", promo="AEW",
         event="Double or Nothing", opponent="Swerve Strickland",
         stip="Singles. A spear countered into the House Call", title="AEW World Championship"),
    dict(result="W", date="2024-07-20", promo="AEW", type="tag",
         event="Collision, Arlington", opponent="Bang Bang Gang",
         stip="Trios, as the Patriarchy with Killswitch and Nick Wayne. Vacant titles", title="AEW World Trios Championship"),
    dict(result="L", date="2024-08-25", promo="AEW", type="tag",
         event="All In, Wembley", opponent="Pac, Claudio Castagnoli & Wheeler Yuta, plus two other trios",
         stip="Four-way London Ladder match", title="AEW World Trios Championship"),
    dict(result="W", date="2024-08-25", promo="AEW", landmark=True,
         event="All In, Wembley", opponent="The Casino Gauntlet field",
         stip="12-man Casino Gauntlet. Pinned Kyle O'Reilly for a world title shot", title=""),
    dict(result="L", date="2025-03-09", promo="AEW",
         event="Revolution", opponent="Jon Moxley & Adam Copeland",
         stip="Three-way after his cash-in. Moxley choked him out", title="AEW World Championship"),
    dict(result="W", date="2025-08-24", promo="AEW", type="tag",
         event="Forbidden Door, London", opponent="Killswitch & Kip Sabian",
         stip="Tag, with Copeland. First match of the reunion", title=""),
    dict(result="W", date="2025-09-20", promo="AEW", type="tag",
         event="All Out, Toronto", opponent="FTR",
         stip="Tag, with Copeland", title=""),
    dict(result="L", date="2026-04-12", promo="AEW", type="tag",
         event="Dynasty, Vancouver", opponent="FTR",
         stip="Tag title challenge, with Copeland", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-05-24", promo="AEW", landmark=True, type="tag",
         event="Double or Nothing, Queens", opponent="FTR",
         stip="I Quit match, with Copeland. Beth Phoenix ran in", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-06-28", promo="AEW", type="tag",
         event="Forbidden Door", opponent="The Dogs (David Finlay & Clark Connors)",
         stip="Tag, with Copeland. Retained", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-08-30", promo="AEW", type="tag",
         event="All In: London, Wembley", opponent="The Young Bucks",
         stip="Tag, with Copeland. Retained", title="AEW World Tag Team Championship"),
    dict(result="L", date="2026-09-26", promo="AEW", landmark=True, type="tag",
         event="All Out", opponent="The Young Bucks & FTR",
         stip="Three-way ladder match. Broke ribs early and kept going; the Bucks pulled down the belts", title="AEW World Tag Team Championship"),
]

DATA = dict(
    slug="christian",
    name="Christian",
    realname="William Jason Reso",
    epithet="Captain Charisma",
    hook="Record & Titles",
    art="christian",

    meta_desc=("Christian Cage, born Jason Reso: seven world titles across WWE, TNA and AEW, "
               "27 championships in all, seven tag titles with Edge, and the 2026 AEW tag "
               "title reign as Cage and Cope. Full record, titles and career."),
    og_desc=("Captain Charisma: the Brood, Edge and Christian, the NWA title in TNA, two World "
             "Heavyweight reigns in 2011, a 2014 concussion retirement, and an AEW second act "
             "with two TNT titles and the Patriarchy."),
    tw_desc="Seven world titles, 27 championships, and a comeback nobody saw coming in 2021.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1995",
    height_imp="6&#8242;1&#8243;",
    weight_lb="212",
    world_titles="7",
    vitals_tagline="Out. Work. Everyone.",
    support_note="Merch &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official AEW merch store",
             tag="Shop", href="https://www.shopaew.com/"),
        dict(ic="TV", title="All Elite Wrestling", sub="Dynamite and Collision, his home since 2021",
             tag="Watch", href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE.com Profile", sub="His WWE career page",
             tag="Visit", href="https://www.wwe.com/superstars/christian"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Jason &ldquo;Jay&rdquo; Reso &middot; Christian Cage &middot; The Instant Classic",
    hero_tag="Kitchener, Ontario &middot; <em>WWF/WWE &middot; TNA &middot; AEW &middot; 1995&ndash;present</em>",
    now_label="NOW",
    now_bold="Out injured",
    now_tail=(" &middot; broken ribs and a collapsed lung from the All Out ladder match on "
              "September 26, 2026; no return date announced as of November 9, 2026"),
    hstats=[
        dict(value="7",  x=True,  label="World Titles"),
        dict(value="27", x=False, label="Championships"),
        dict(value="9",  x=True,  label="WWF/WWE Tag Reigns"),
        dict(value="4",  x=True,  label="Intercontinental Reigns"),
    ],
    ghost_link="From a Toronto gym in 1994 to tag gold with Edge in 2026",
    vlabel="Est. 1995 &middot; Kitchener, ON",
    mono="CC",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Christian</b> is Jason Reso, and in TNA and AEW he is <b>Christian Cage</b>. He met "
        "Adam Copeland as a teenager in Orangeville, Ontario. They trained together in Toronto and "
        "spent three decades as partners, enemies and partners again. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">27</span>'
        '<span class="pull-cap">championships across WWE, TNA and AEW, seven of them world titles</span></span>'
        "His title count reaches 27 across three companies. Seven are world titles: two NWA World "
        "Heavyweight Championships in TNA, two ECW Championships, two World Heavyweight reigns in "
        "2011 and the Impact World Championship in 2021. He is WWE&rsquo;s 23rd Triple Crown "
        "Champion and its 11th Grand Slam Champion. He is not in the WWE Hall of Fame. He gave "
        "the speech when <a href=\"/wrestlers/edge/\">Edge</a> went in, in 2012.",

        "The WWF debuted him at Breakdown on September 27, 1998, as Edge&rsquo;s storyline "
        "brother. He won the Light Heavyweight Championship in his first match, three weeks "
        "later. With Gangrel the pair formed the Brood. Then came "
        "<a href=\"/tag-teams/edge-and-christian/\">Edge and Christian</a>: seven tag titles in 13 "
        "months, the five-second pose, and the "
        "<a href=\"/rivalries/tlc-tag-wars/\">ladder and TLC wars</a> with the Hardy Boyz and the "
        "Dudley Boyz. He turned on Edge in Toronto on September 3, 2001, and beat him for the "
        "Intercontinental Championship three weeks later. European, Hardcore and more tag titles "
        "followed, plus three more IC reigns.",

        "An earlier version of this page got most of its specifics wrong, so here is the "
        "record set straight. He won seven tag titles with Edge, not four. His TNA gold was the "
        "NWA World Heavyweight Championship, in 2006 and 2007, not a TNA title in 2005. His TNT "
        "reigns came in 2023 and 2024. The 2021 title was the Impact World Championship, taken "
        "from Kenny Omega. There was no TNT win over Samoa Joe, no 2005 title win over CM Punk "
        "and no SummerSlam 2021 match with Edge. The 74&ndash;46 record and the star ratings had "
        "no source and are gone.",

        "He left WWE in November 2005 and debuted in "
        "<a href=\"/promotions/tna/\">TNA</a> that month. TNA then had the rights to the world "
        "title of the <a href=\"/promotions/nwa/\">National Wrestling Alliance</a>. He beat Jeff "
        "Jarrett for the NWA World Heavyweight Championship at Against All Odds on February 12, "
        "2006, and won it again at Final Resolution on January 14, 2007. Back in WWE from 2009, he "
        "won the ECW Championship twice. That was the title of WWE&rsquo;s own "
        "<a href=\"/promotions/ecw/\">ECW</a> brand, not the original Philadelphia promotion, and "
        "his second reign of 205 days "
        "is the longest of the WWE era. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2011</span>'
        '<span class="pull-cap">the year he became World Heavyweight Champion, twice, both reigns ending against Randy Orton</span></span>'
        "In 2011 he won the vacant world heavyweight title in a ladder match with Alberto Del Rio "
        "at Extreme Rules, lost it to Randy Orton within a week, and took it back from Orton at "
        "Money in the Bank. A concussion in a Raw four-way on March 24, 2014 ended that career.",

        "He came back at No. 24 in the 2021 Royal Rumble, the night Edge won it. Five weeks "
        "later he signed with AEW at Revolution. Since then he has won the Impact World "
        "Championship, two TNT Championships, the Trios titles with the Patriarchy and a Casino "
        "Gauntlet. He fought Copeland across 2023 and 2024, then reunited with him in 2025. As "
        "Cage and Cope they beat FTR for the AEW World Tag Team Championship on May 24, 2026. "
        "He broke ribs and suffered a collapsed lung in the ladder match that cost them the belts "
        "at All Out on September 26, 2026. As of November 9, 2026 he has no return date.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWE", "TNA", "AEW"],
        promo_labels={"WWE": "WWF/WWE", "TNA": "TNA/Impact", "AEW": "AEW"},
        stats=[
            ("7&times;", "World champion"),
            ("27", "Championships"),
            ("9&times;", "WWF/WWE tag reigns"),
            ("4&times;", "Intercontinental"),
            ("2&times;", "TNT Champion"),
            ("1&times;", "AEW Tag Champion"),
        ],
        lead=("Fifty-five documented bouts, from his first WWF match in 1998 to the All Out ladder "
              "match in 2026. Every title change he was part of is here where the opponent could be "
              "verified, plus the PLE and TV nights that turned his career. This is a selected "
              "ledger, not a career count. No career win&ndash;loss total exists for him and none is "
              "invented. The two Worlds End rows are one night: he lost the TNT title to Copeland "
              "and won it back minutes later. Filter by match type, tap any column header to sort, "
              "and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No Observer star ratings are printed. "
                    "None were verified against archives in this pass."),
    signature=[
        dict(rating="NR", event="WrestleMania X-Seven", opponent="The Hardy Boyz & The Dudley Boyz",
             stip="TLC II, with Edge. The peak of the ladder era",
             url="/matches/tlc-2-wrestlemania-x-seven-2001/"),
        dict(rating="NR", event="WrestleMania 2000", opponent="The Hardy Boyz & The Dudley Boyz",
             stip="Triangle ladder match. The first tag title"),
        dict(rating="NR", event="Against All Odds 2006", opponent="Jeff Jarrett",
             stip="The first world title, in TNA"),
        dict(rating="NR", event="Extreme Rules 2011", opponent="Alberto Del Rio",
             stip="Ladder match for the world heavyweight title"),
        dict(rating="NR", event="Worlds End 2023", opponent="Adam Copeland",
             stip="Lost the TNT title and won it back the same night"),
        dict(rating="NR", event="Double or Nothing 2026", opponent="FTR",
             stip="I Quit match. Tag champions with Copeland again, 26 years on"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("7&times;", "World titles"),
            ("27", "Championships in all"),
            ("10&times;", "Tag titles"),
            ("205", "Days, longest WWE-era ECW reign"),
        ],
        lead=("Twenty-seven championships across WWE, TNA and AEW. The seven world titles count the "
              "NWA title he held in TNA and the ECW Championship of WWE&rsquo;s ECW brand, the way "
              "the standard references count them."),
        rows=[
            dict(ic="W", name="World Heavyweight Championship (2002&ndash;2013)", count="2",
                 sub="Won the vacant title in a ladder match with Alberto Del Rio at Extreme Rules, "
                     "May 1, 2011; lost to Randy Orton on the SmackDown aired May 6. Won it back from "
                     "Orton by DQ at Money in the Bank, July 17, 2011; lost at SummerSlam, August 14. "
                     "A separate lineage from the title WWE relaunched in 2023"),
            dict(ic="N", name="NWA World Heavyweight Championship", count="2",
                 sub="Won in TNA. Def. Jeff Jarrett at Against All Odds, February 12, 2006; lost in "
                     "the Slammiversary King of the Mountain match, June 18, 2006. Won a three-way "
                     "with Abyss and Sting at Final Resolution, January 14, 2007; stripped by the NWA "
                     "on May 13, 2007"),
            dict(ic="E", name="ECW Championship (WWE&rsquo;s ECW brand)", count="2",
                 sub="Not the original ECW. Def. Jack Swagger at Backlash, April 26, 2009; lost to "
                     "Tommy Dreamer at Extreme Rules, June 7. Def. Dreamer at Night of Champions, July "
                     "26, 2009, and held it 205 days until Ezekiel Jackson won it on the final ECW "
                     "broadcast, February 16, 2010"),
            dict(ic="IW", name="Impact World Championship", count="1",
                 sub="Def. Kenny Omega on the first AEW Rampage, August 13, 2021, in Pittsburgh; lost "
                     "to Josh Alexander at Bound for Glory, October 23, 2021. 71 days. The lineage is "
                     "now called the TNA World Championship"),
            dict(ic="T", name="AEW TNT Championship", count="2",
                 sub="Won a three-way on Collision, September 23, 2023 (98 days). Lost it to Adam "
                     "Copeland at Worlds End, December 30, 2023, and won it back that night with "
                     "Killswitch&rsquo;s title shot (81 days). Lost to Copeland in an I Quit match on "
                     "Dynamite in Toronto, March 20, 2024"),
            dict(ic="AT", name="AEW World Tag Team Championship", count="1",
                 sub="With Adam Copeland as Cage and Cope. Def. FTR in an I Quit match at Double or "
                     "Nothing, May 24, 2026; lost to the Young Bucks in a three-way ladder match at "
                     "All Out, September 26, 2026. 125 days"),
            dict(ic="3", name="AEW World Trios Championship", count="1",
                 sub="With Killswitch and Nick Wayne as the Patriarchy. Won the vacant titles on "
                     "Collision, July 20, 2024; lost in the London Ladder match at All In, August 25, "
                     "2024"),
            dict(ic="G", name="WWF/World Tag Team Championship", count="9",
                 sub="Seven with Edge, April 2, 2000 to April 19, 2001. One with Lance Storm (won at "
                     "Vengeance, July 21, 2002, when the belts were briefly billed as the WWE Tag Team "
                     "Championship). One with Chris Jericho (October 14 to December 15, 2002)"),
            dict(ic="I", name="Intercontinental Championship", count="4",
                 sub="Def. Edge at Unforgiven, September 23, 2001; won a battle royal at Judgment "
                     "Day, May 18, 2003, and regained it August 10, 2003; def. Cody Rhodes at Over "
                     "the Limit, May 20, 2012. 192 days in all"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="Def. Bradshaw on SmackDown, November 1, 2001; lost to Diamond Dallas Page, "
                     "January 31, 2002"),
            dict(ic="H", name="WWF Hardcore Championship", count="1",
                 sub="Won from Mighty Molly at WrestleMania X8, March 17, 2002, and lost it to Maven "
                     "the same night"),
            dict(ic="LH", name="WWF Light Heavyweight Championship", count="1",
                 sub="Def. Taka Michinoku in his first WWF match, Judgment Day, October 18, 1998"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Six groups across three companies. The two that defined him both had Adam Copeland in them.",
        cards=[
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Brood",
                 members="Gangrel, Edge, Christian",
                 desc="The vampire trio he joined on arrival, billed as Edge's brother. The group "
                      "later folded into the Ministry of Darkness. The brother story was officially "
                      "dropped in 2010; they are childhood friends."),
            dict(era="WWF/WWE &middot; 1999&ndash;2001, reunions to 2005",
                 name="Edge and Christian",
                 members="Edge, Christian",
                 desc="Seven WWF Tag Team Championship reigns in 13 months, PWI Match of the Year in "
                      "2000 and 2001, the five-second pose and the Con-chair-to. Split on the September "
                      "3, 2001 Raw in Toronto, when Christian hit Edge with a one-man Con-chair-to."),
            dict(era="WWE &middot; 2002",
                 name="The Un-Americans",
                 members="Lance Storm, Christian and allies",
                 desc="The anti-American Canadian heel group. Storm and Christian won the tag titles "
                      "from Edge and Hollywood Hulk Hogan at Vengeance on July 21, 2002, with Chris "
                      "Jericho interfering."),
            dict(era="TNA &middot; 2007",
                 name="Christian's Coalition",
                 members="Christian Cage, Tyson Tomko, Scott Steiner",
                 desc="His TNA heel stable during his second NWA World Heavyweight Championship "
                      "reign, after he turned on Sting at Hard Justice in August 2006."),
            dict(era="AEW &middot; 2023&ndash;2025",
                 name="The Patriarchy",
                 members="Christian Cage, Killswitch, Nick Wayne, Mother Wayne",
                 desc="He renamed Luchasaurus as Killswitch and recruited Nick Wayne and his mother, "
                      "Shayna, as Mother Wayne. AEW World Trios Champions in 2024. It ended at All In "
                      "on July 12, 2025, when Nick Wayne turned on him."),
            dict(era="AEW &middot; 2025&ndash;present",
                 name="Cage and Cope",
                 members="Christian Cage, Adam Copeland, with Beth Phoenix in their corner",
                 desc="The reunion after Copeland's feud with FTR. First match together in 14 years at "
                      "Forbidden Door on August 24, 2025. AEW World Tag Team Champions from Double or "
                      "Nothing on May 24, 2026 to All Out on September 26, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("Two billing names, Christian in WWE and Christian Cage in TNA and AEW, and a long "
              "list of nicknames: Captain Charisma, The People's Champion, The Instant Classic, "
              "The Patriarch."),
        cards=[
            dict(mono="BR", era="WWF &middot; 1998&ndash;1999", name="The Brood's Christian",
                 desc="Debuted as Edge's storyline brother at Breakdown on September 27, 1998, and "
                      "won the Light Heavyweight title in his first match three weeks later."),
            dict(mono="EC", era="WWF &middot; 1999&ndash;2001", name="The comedy heel",
                 desc="One half of a team that held the belts up for five seconds 'for the benefit of "
                      "those with flash photography,' and then won the ladder matches anyway."),
            dict(mono="CC", era="WWE &middot; 2003&ndash;2005", name="Captain Charisma",
                 desc="The singles heel who called himself The People's Champion and his fans the "
                      "Peeps. He tried to trademark Captain Charisma in 2005."),
            dict(mono="IC", era="TNA &middot; 2005&ndash;2008", name="Christian Cage, The Instant Classic",
                 desc="A babyface world title challenger on arrival, a two-time NWA World Heavyweight "
                      "Champion, and from early 2007 The Instant Classic."),
            dict(mono="PE", era="WWE &middot; 2009&ndash;2014", name="The underdog champion",
                 desc="Returned as a babyface on ECW, won the brand's title twice, and finally got "
                      "his world heavyweight title in 2011."),
            dict(mono="PA", era="AEW &middot; 2021&ndash;present", name="Christian Cage, The Patriarch",
                 desc="Signed at Revolution 2021 with the line 'Out. Work. Everyone.' Turned heel on "
                      "Jungle Boy in 2022 and became AEW's most hated veteran as leader of the "
                      "Patriarchy, then Copeland's partner again."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Toronto gym in 1994 to an AEW ladder match in 2026.",
        rows=[
            dict(year="1995", title="Debut",
                 desc="Enrolled with Ron Hutchison in September 1994; first match in June 1995, a draw "
                      "with Zakk Wyld. Teamed with Copeland as High Impact and the Suicide Blondes."),
            dict(year="1998", title="WWF debut and first title",
                 desc="Revealed as Edge's brother at Breakdown on September 27; beat Taka Michinoku "
                      "for the Light Heavyweight Championship at Judgment Day on October 18."),
            dict(year="2000", title="Tag champions",
                 desc="First tag title in the WrestleMania 2000 triangle ladder match on April 2; won "
                      "the first TLC match at SummerSlam on August 27."),
            dict(year="2001", title="TLC II and the split",
                 desc="Won TLC II at WrestleMania X-Seven on April 1; turned on Edge on September 3; "
                      "won the Intercontinental title from him on September 23 and the European title "
                      "on November 1."),
            dict(year="2002", title="Hardcore and tag gold",
                 desc="Hardcore title at WrestleMania X8; tag titles with Lance Storm in July and with "
                      "Chris Jericho in October."),
            dict(year="2003", title="Captain Charisma",
                 desc="Won the reactivated Intercontinental title in a battle royal on May 18 and "
                      "regained it on August 10; lost it to Rob Van Dam in a ladder match on September 29."),
            dict(year="2005", title="To TNA",
                 desc="Left WWE in November and debuted in TNA at Genesis on November 13 as Christian Cage."),
            dict(year="2006", title="NWA World Heavyweight Champion",
                 desc="Beat Jeff Jarrett at Against All Odds on February 12; lost the belt in the "
                      "King of the Mountain match at Slammiversary on June 18."),
            dict(year="2007", title="Champion again",
                 desc="Won a three-way at Final Resolution on January 14; stripped by the NWA on May "
                      "13; lost the King of the Mountain match for TNA's new title to Kurt Angle on June 17."),
            dict(year="2009", title="Back to WWE, ECW Champion",
                 desc="Returned on ECW on February 10; beat Jack Swagger for the ECW Championship at "
                      "Backlash on April 26 and Tommy Dreamer at Night of Champions on July 26."),
            dict(year="2011", title="World Heavyweight Champion",
                 desc="Won the vacant title in a ladder match at Extreme Rules on May 1 and again from "
                      "Randy Orton at Money in the Bank on July 17. Orton took it back at SummerSlam."),
            dict(year="2012", title="Fourth IC reign",
                 desc="Won the Over the Limit battle royal and the Intercontinental title from Cody "
                      "Rhodes on May 20; lost to The Miz at Raw 1000 on July 23."),
            dict(year="2014", title="Concussion",
                 desc="Won a fatal four-way on Raw on March 24 and was pulled from the next night's "
                      "title match. WWE lists it as his last match and later called him retired."),
            dict(year="2021", title="Rumble return, AEW debut",
                 desc="Entered the Royal Rumble at No. 24 on January 31; signed with AEW at Revolution "
                      "on March 7; beat Kenny Omega for the Impact World title on August 13."),
            dict(year="2022", title="The turn",
                 desc="Attacked Jungle Boy at Road Rager on June 15; beat him in 20 seconds at All Out "
                      "on September 4 with Luchasaurus on his side."),
            dict(year="2023", title="TNT Champion",
                 desc="Won the TNT title on Collision on September 23. Copeland debuted after his "
                      "WrestleDream defense on October 1. Lost and regained the title at Worlds End on "
                      "December 30."),
            dict(year="2024", title="The Patriarch",
                 desc="Lost the TNT title to Copeland in an I Quit match on March 20; challenged Swerve "
                      "Strickland for the world title on May 26; won the Trios titles on July 20 and "
                      "the Casino Gauntlet on August 25."),
            dict(year="2025", title="Cash-in, then the reunion",
                 desc="Cashed in at Revolution on March 9 and lost; the Patriarchy ended on July 12; "
                      "reunited with Copeland on August 24 and beat FTR at All Out on September 20."),
            dict(year="2026", title="Tag champions, then hurt",
                 desc="Lost to FTR at Dynasty on April 12; beat them in the I Quit match on May 24; "
                      "lost the belts in the All Out ladder match on September 26 with broken ribs and "
                      "a collapsed lung."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he went to war with.",
        cards=[
            dict(name="Edge", slug="edge",
                 desc="Best friend, storyline brother, seven-time tag partner, 2001 betrayal victim "
                      "and Intercontinental rival. In AEW they traded the TNT title three times in 2023 "
                      "and 2024, including twice in one night at Worlds End, before reuniting as Cage "
                      "and Cope in 2025."),
            dict(name="Randy Orton", slug="randy-orton",
                 desc="The 2011 World Heavyweight title feud. Orton beat him within a week of his first "
                      "win, beat him again at Capitol Punishment with his foot under the rope, lost the "
                      "belt to him on a DQ at Money in the Bank, and ended it at SummerSlam."),
            dict(name="The Hardy Boyz & The Dudley Boyz",
                 desc="The three-team ladder and TLC series of 2000 and 2001: the WrestleMania 2000 "
                      "triangle ladder match, the first TLC at SummerSlam, and TLC II at WrestleMania "
                      "X-Seven. Edge and Christian won all three."),
            dict(name="Jeff Jarrett",
                 desc="His first TNA target. Christian took the NWA World Heavyweight Championship from "
                      "Jarrett at Against All Odds in 2006, and Jarrett got it back four months later "
                      "in the Slammiversary King of the Mountain match."),
            dict(name="Jack Perry (Jungle Boy)",
                 desc="His AEW protege until Road Rager in June 2022. Christian beat him in 20 seconds "
                      "at All Out 2022; Perry closed the feud by shutting him in a casket at "
                      "Revolution 2023."),
            dict(name="FTR",
                 desc="Beat them with Copeland at All Out 2025, lost to them at Dynasty 2026, then took "
                      "their tag titles in the Double or Nothing I Quit match. Both teams lost the All "
                      "Out 2026 ladder match to the Young Bucks."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Acting",
        lead="Screen credits, shows and games, kept to the verified list.",
        rows=[
            dict(when="2007", title="Shoot 'Em Up", kind="Film",
                 desc="One of several film credits, alongside Dark Rising (2007) and SuperGrid (2018)."),
            dict(when="2007", title="House", kind="TV",
                 desc="Guest role on the medical drama."),
            dict(when="2014&ndash;2015", title="Haven", kind="TV",
                 desc="Recurring work on the Syfy series."),
            dict(when="2016&ndash;2017", title="The Edge and Christian Show That Totally Reeks of Awesomeness",
                 kind="WWE Network",
                 desc="The sketch comedy show with Copeland, from February 21, 2016 until its "
                      "cancellation in July 2017. The pair also hosted E&C's Pod of Awesomeness."),
            dict(when="2019", title="Knight Fight", kind="TV",
                 desc="Host of eight episodes of the armored combat series. A WWE Backstage contributor "
                      "from October 2019."),
            dict(when="2020", title="Cagefighter: Worlds Collide", kind="Film",
                 desc="Actor and executive producer."),
            dict(when="1999&ndash;2023", title="Video games", kind="Games",
                 desc="From WWF Attitude (1999) to AEW Fight Forever (2023). TNA Impact! (2008) was his "
                      "first non-WWE game."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, and the fine print that usually gets dropped.",
        stats=[
            ("27", "Championships"),
            ("205", "Days, longest WWE-era ECW reign"),
            ("26", "Years between tag titles with Edge"),
        ],
        rows=[
            dict(name="A title in his first WWF match",
                 sub="Beat Taka Michinoku for the Light Heavyweight Championship at Judgment Day on "
                     "October 18, 1998, three weeks after his TV debut."),
            dict(name="WWE Triple Crown and Grand Slam",
                 sub="The 23rd Triple Crown Champion and the 11th Grand Slam Champion in WWE."),
            dict(name="Longest-reigning ECW Champion of the WWE era",
                 sub="205 days, July 26, 2009 to February 16, 2010. The brand ended and the title was "
                     "retired the night he lost it."),
            dict(name="Seven world titles in three companies",
                 sub="NWA (2), ECW (2), World Heavyweight (2) and Impact World (1). The count includes "
                     "the ECW brand title and the NWA title held in TNA."),
            dict(name="Tag champions with the same partner, 26 years apart",
                 sub="First title with Edge at WrestleMania 2000 on April 2, 2000; AEW World Tag Team "
                     "Champions with Copeland from May 24 to September 26, 2026."),
            dict(name="Back after seven years away",
                 sub="Concussed on March 24, 2014; returned at No. 24 in the Royal Rumble on January 31, "
                     "2021 and lasted 18 minutes and 12 seconds."),
            dict(name="Casino Gauntlet winner",
                 sub="Won the 12-man match at All In on August 25, 2024. Two cash-in attempts were "
                     "blocked before he used it at Revolution on March 9, 2025, and lost."),
            dict(name="PWI Match of the Year, twice",
                 sub="2000 and 2001, both with Edge, for the ladder and TLC matches."),
        ],
        footnote=("Deliberately absent: any career win-loss total (none verified), Observer ratings "
                  "(not checked against archives) and social handles (not verified in this pass)."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Christian_Cage"),
        dict(k="WWE.com", v="Official WWE profile", href="https://www.wwe.com/superstars/christian"),
        dict(k="Wikipedia", v="Intercontinental Championship reign history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Wikipedia", v="World Heavyweight Championship (2002&ndash;2013) reign history",
             href="https://en.wikipedia.org/wiki/List_of_World_Heavyweight_Champions_(WWE,_2002%E2%80%932013)"),
        dict(k="Wikipedia", v="ECW Championship reign history",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="AEW TNT Championship reign history",
             href="https://en.wikipedia.org/wiki/List_of_AEW_TNT_Champions"),
        dict(k="WWE.com", v="Raw, March 24, 2014: the last WWE match",
             href="https://www.wwe.com/shows/raw/2014-03-24/wwe-raw-results"),
        dict(k="Wrestling Inc", v="Double or Nothing 2026: Cage and Cope win the tag titles",
             href="https://www.wrestlinginc.com/2180296/aew-double-or-nothing-2026-cope-cage-adam-copeland-christian-ftr-dax-harwood-cash-wheeler-new-champs-i-quit/"),
        dict(k="Wrestling Inc", v="All Out 2026: the Young Bucks win the ladder match",
             href="https://wrestlinginc.com/2269980/aew-all-out-2026-young-bucks-ladder-match-four-time-tag-team-champions/"),
        dict(k="Wrestling Inc", v="Tony Khan on Christian Cage's injury, October 2026",
             href="https://www.wrestlinginc.com/2295935/aew-tony-khan-adam-copeland-christian-cage-retirement-injury/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Christian in the WWE Hall of Fame?",
            a="No. As of November 9, 2026 he has not been inducted. The 2026 class was AJ Styles, "
              "Stephanie McMahon, Demolition, Dennis Rodman, Sycho Sid and Bad News Brown. He has "
              "stood on the Hall of Fame stage as a presenter: he inducted Edge in 2012, and with "
              "Edge he inducted the Dudley Boyz in 2018.",
            q_ld="Is Christian in the WWE Hall of Fame?",
            a_ld="No. As of November 9, 2026, Christian (Jason Reso) has not been inducted into the "
                 "WWE Hall of Fame. He inducted Edge in 2012 and, with Edge, inducted the Dudley Boyz "
                 "in 2018."),
        dict(
            q="Why did Christian retire in 2014, and how did he come back?",
            a="He suffered a concussion in a fatal four-way on the March 24, 2014 Raw, a match he won "
              "for an Intercontinental title shot. He was pulled from the title match the next night. "
              "WWE lists that four-way as his last match and treated him as retired; in 2017 he said "
              "he had to retire around 40 because of concussions. He returned at No. 24 in the Royal "
              "Rumble on January 31, 2021, then signed with AEW at Revolution on March 7, 2021.",
            q_ld="Why did Christian retire in 2014 and how did he return?",
            a_ld="Christian suffered a concussion in a fatal four-way on WWE Raw on March 24, 2014 and "
                 "did not wrestle again in WWE, which treated him as retired. He returned as the No. 24 "
                 "entrant in the 2021 Royal Rumble on January 31, 2021 and signed with AEW at Revolution "
                 "on March 7, 2021."),
        dict(
            q="How many world titles has Christian won?",
            a="Seven, by the usual count: two NWA World Heavyweight Championships in TNA (2006, 2007), "
              "two ECW Championships on WWE's ECW brand (2009), two World Heavyweight reigns in WWE "
              "(2011) and the Impact World Championship (2021). Count only WWE's main-roster world "
              "titles and the number is two.",
            q_ld="How many world championships has Christian Cage won?",
            a_ld="Seven by the common count: two NWA World Heavyweight Championships in TNA, two ECW "
                 "Championships on WWE's ECW brand, two WWE World Heavyweight Championships in 2011, "
                 "and the Impact World Championship in 2021. He won 27 championships in all across "
                 "WWE, TNA and AEW."),
        dict(
            q="Was his ECW Championship the original ECW title?",
            a="Not the original company. He won the ECW Championship in 2009 on WWE's ECW brand, "
              "which ran from 2006 to 2010, eight years after Extreme Championship Wrestling closed. "
              "WWE keeps both eras in one numbered title history, but his reigns came on a WWE show. "
              "His second reign, 205 days, is the longest of the WWE era.",
            q_ld="Was Christian's ECW Championship the original ECW title?",
            a_ld="He won the ECW Championship in 2009 on WWE's ECW brand (2006 to 2010), not in the "
                 "original Extreme Championship Wrestling promotion, which closed in 2001. WWE lists "
                 "both eras in one title history. His 205-day second reign is the longest of the WWE "
                 "era."),
        dict(
            q="Did Christian hold the TNA World Heavyweight Championship?",
            a="Not under that name. His TNA world titles were the NWA World Heavyweight Championship, "
              "won in 2006 and 2007, while TNA had the rights to it. When TNA created its own title "
              "in 2007 he lost the King of the Mountain match for it to Kurt Angle. In 2021 he won "
              "the Impact World Championship from Kenny Omega, and that lineage is now called the "
              "TNA World Championship.",
            q_ld="Did Christian Cage hold the TNA World Heavyweight Championship?",
            a_ld="Not under that name. In TNA he held the NWA World Heavyweight Championship twice, in "
                 "2006 and 2007, and lost the 2007 King of the Mountain match for TNA's new world title "
                 "to Kurt Angle. In 2021 he won the Impact World Championship, the same lineage now "
                 "called the TNA World Championship."),
        dict(
            q="Are Edge and Christian brothers?",
            a="No. They are childhood friends from Orangeville, Ontario. The WWF billed Christian as "
              "Edge's brother from his 1998 debut, and that story was officially dropped in 2010.",
            q_ld="Are Edge and Christian real brothers?",
            a_ld="No. Adam Copeland and Jason Reso are childhood friends from Orangeville, Ontario. The "
                 "WWF billed them as brothers from 1998, and the story was officially dropped in 2010."),
        dict(
            q="What was the Patriarchy?",
            a="Christian Cage's AEW heel faction, formed in late 2023: Killswitch (Luchasaurus, renamed "
              "by Cage), Nick Wayne and Wayne's mother Shayna as Mother Wayne. They won the AEW World "
              "Trios Championship on July 20, 2024 and lost it at All In that August. The group ended "
              "at All In on July 12, 2025, when Nick Wayne turned on Cage.",
            q_ld="What was the Patriarchy in AEW?",
            a_ld="The Patriarchy was Christian Cage's AEW faction with Killswitch, Nick Wayne and Mother "
                 "Wayne, formed in late 2023. It held the AEW World Trios Championship from July 20 to "
                 "August 25, 2024 and ended on July 12, 2025, when Nick Wayne turned on Cage."),
        dict(
            q="What is Christian Cage's status right now?",
            a="As of November 9, 2026 he is out injured. He broke ribs and suffered a collapsed lung "
              "about five minutes into the All Out ladder match on September 26, 2026, kept wrestling, "
              "and lost the AEW World Tag Team Championship he held with Copeland. He missed "
              "WrestleDream and no return date has been given. Copeland has said 2027 will be his own "
              "final year in the ring.",
            q_ld="What is Christian Cage's status in AEW right now?",
            a_ld="As of November 9, 2026, Christian Cage is out injured with broken ribs and a collapsed "
                 "lung suffered in the AEW World Tag Team Championship ladder match at All Out on "
                 "September 26, 2026, where he and Adam Copeland lost the titles to the Young Bucks. No "
                 "return date has been announced."),
        dict(
            q="How did Christian win a title in his very first WWF match?",
            a="After his TV debut at Breakdown on September 27, 1998, his first match came at Judgment "
              "Day on October 18, 1998, against Light Heavyweight Champion Taka Michinoku. He reversed "
              "the Michinoku Driver into a cradle for the pin and the title. Gillberg took it from him "
              "about a month later.",
            q_ld="How did Christian win a title in his first WWF match?",
            a_ld="In his first WWF match, at Judgment Day on October 18, 1998, Christian pinned Taka "
                 "Michinoku with a cradle to win the WWF Light Heavyweight Championship. He lost it to "
                 "Gillberg about a month later."),
        dict(
            q="What is Christian's finishing move?",
            a="The Killswitch, an inverted double underhook facebuster he earlier called the Impaler "
              "and the Unprettier. He has also used a spear as a nod to Edge and a frog splash in "
              "memory of Eddie Guerrero.",
            q_ld="What is Christian Cage's finishing move?",
            a_ld="The Killswitch, an inverted double underhook facebuster, previously called the Impaler "
                 "and the Unprettier. He has also used a spear and a frog splash as tributes to Edge "
                 "and Eddie Guerrero."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="William Jason Reso"),
        dict(label="Born", value="November 30, 1973",
             sub="Kitchener, Ontario, Canada &middot; age 52"),
        dict(label="Billed from", value="Toronto, Ontario"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm (billed)"),
        dict(label="Weight", value="212 lb",
             sub="WWE.com billing; Wikipedia lists 218 lb (99 kg)"),
        dict(label="Debut", value="1995", sub="June 1995, a draw with Zakk Wyld; WWF debut September 27, 1998"),
        dict(label="Trained by", value="Ron Hutchison &amp; Dory Funk Jr.",
             sub="Hutchison from 1994 in Toronto; Funk's Funking Conservatory in 1998"),
        dict(label="Ring names", value="Christian &middot; Christian Cage",
             sub="Christian in WWF/WWE; Christian Cage in TNA and AEW"),
        dict(label="Signature", value="Killswitch &middot; spear &middot; frog splash",
             sub="the Killswitch was earlier the Impaler and the Unprettier"),
        dict(label="Brand", value="AEW", sub="Out injured since All Out, September 26, 2026"),
        dict(label="Hall of Fame", value="Not inducted (WWE)",
             sub="Canadian Pro-Wrestling Hall of Fame 2021, with Edge"),
        dict(label="Also known as", value="Captain Charisma &middot; The Instant Classic &middot; The Patriarch"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-11-30",
    bornplace="Kitchener, Ontario, Canada",
    nationality="Canada",
    height_cm=185,
    weight_kg=96,
    ld=dict(
        alternateName=["Christian Cage", "William Jason Reso", "Jason Reso", "Jay Reso",
                       "Captain Charisma", "The Instant Classic", "The Patriarch"],
        award=["World Heavyweight Championship (2 reigns, 2011)",
               "NWA World Heavyweight Championship (2 reigns, in TNA)",
               "ECW Championship (2 reigns, WWE ECW brand)",
               "Impact World Championship (1 reign, 2021)",
               "AEW TNT Championship (2 reigns)",
               "AEW World Tag Team Championship (1 reign, 2026, with Adam Copeland)",
               "AEW World Trios Championship (1 reign, 2024)",
               "WWF/World Tag Team Championship (9 reigns)",
               "WWE Intercontinental Championship (4 reigns)",
               "WWF European Championship (1 reign)",
               "WWF Hardcore Championship (1 reign)",
               "WWF Light Heavyweight Championship (1 reign)",
               "WWE Triple Crown and Grand Slam Champion"],
        knowsAbout=["Professional wrestling", "WWE", "TNA", "AEW", "Tag team wrestling",
                    "Ladder matches"],
        description="Christian, born William Jason Reso in Kitchener, Ontario, is a Canadian "
                    "professional wrestler billed as Christian in WWE and Christian Cage in TNA and "
                    "AEW. He won 27 championships across the three companies, including seven world "
                    "titles: two NWA World Heavyweight Championships in TNA, two ECW Championships on "
                    "WWE's ECW brand, two World Heavyweight Championships in 2011 and the Impact World "
                    "Championship in 2021. With Edge he won seven WWF Tag Team Championships, and with "
                    "Adam Copeland he held the AEW World Tag Team Championship from May to September "
                    "2026.",
        sameAs=["https://en.wikipedia.org/wiki/Christian_Cage",
                "https://www.wwe.com/superstars/christian"],
    ),
)
