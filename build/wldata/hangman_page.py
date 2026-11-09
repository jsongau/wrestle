# -*- coding: utf-8 -*-
""""Hangman" Adam Page - dossier data.

Compiled November 9, 2026, FROM data/hangman-page.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 he is a reigning AEW World
Trios Champion with Brody King and Bandido (won October 17, 2026 at
WrestleDream), and a Texas Death defense against Swerve Strickland and The New
Level was made official on the November 4, 2026 Dynamite for Full Gear
(Wrestling Inc). Nothing after November 4 was searched: the shared search
budget ran out.

Sections and deliberate omissions:
  * No Signature section: no star ratings were verified first-hand this pass.
    The only ratings in the repo are second-hand (jon_moxley.py).
  * No walk-out theme band: track title and composer were not confirmed in an
    opened source (headlines only, and they conflict).
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Media slot carries awards and recognition (h2 override), because no film,
    TV or video-game credit was verified this pass.
  * Not record rows, because the opponents or the day were not verified: the
    2017 ROH six-man title win, the 2018 Jay White IWGP US title match, the
    2023 six-man title win, the 2024 Owen Hart Cup final, and the trios title
    wins of January 17, 2026 and August 5, 2026. They appear in the titles and
    career sections instead.
  * Trios count "3" includes the October 17, 2026 WrestleDream win, which rests
    on two headlines plus the Swerve, Kofi and Woods fact files. Wikipedia's
    titles list had not caught up. Flagged in the .md.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- ROH (Bullet Club era)
    dict(result="L", date="2018-03-09", promo="ROH", type="tag",
         event="ROH 16th Anniversary Show", opponent="SoCal Uncensored",
         stip="Six-man, with The Young Bucks. First ROH six-man reign ends",
         title="ROH World Six-Man Tag Team Championship"),
    # ---- AEW
    dict(result="W", date="2019-05-25", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="The Casino Battle Royale field",
         stip="Casino Battle Royale at AEW's first show. Earned a world title shot", title=""),
    dict(result="L", date="2019-08-31", promo="AEW", landmark=True,
         event="All Out", opponent="Chris Jericho",
         stip="Singles. The first AEW World Championship match",
         title="AEW World Championship"),
    dict(result="W", date="2020-01-22", promo="AEW", type="tag", landmark=True,
         event="Dynamite, Jericho cruise", opponent="SCU",
         stip="Tag, with Kenny Omega. Taped at sea, aired January 22",
         title="AEW World Tag Team Championship"),
    dict(result="W", date="2020-02-29", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="The Young Bucks",
         stip="Tag, with Kenny Omega. PWI and Observer Match of the Year 2020",
         title="AEW World Tag Team Championship"),
    dict(result="L", date="2020-09-05", promo="AEW", type="tag",
         event="All Out", opponent="FTR",
         stip="Tag, with Kenny Omega. The reign ends at 228 days",
         title="AEW World Tag Team Championship"),
    dict(result="L", date="2020-11-07", promo="AEW",
         event="Full Gear", opponent="Kenny Omega",
         stip="No. 1 contender tournament final", title=""),
    dict(result="W", date="2021-11-13", promo="AEW", landmark=True,
         event="Full Gear", opponent="Kenny Omega",
         stip="Singles. First world title, ends Omega's 346-day reign",
         title="AEW World Championship"),
    dict(result="D", date="2021-12-15", promo="AEW", landmark=True,
         event="Dynamite: Winter Is Coming", opponent="Bryan Danielson",
         stip="Singles. 60-minute time-limit draw", title="AEW World Championship"),
    dict(result="W", date="2022-01-05", promo="AEW",
         event="Dynamite", opponent="Bryan Danielson",
         stip="Singles. The rematch", title="AEW World Championship"),
    dict(result="W", date="2022-02-09", promo="AEW",
         event="Dynamite", opponent="Lance Archer",
         stip="Texas Death match", title="AEW World Championship"),
    dict(result="W", date="2022-03-06", promo="AEW",
         event="Revolution", opponent="Adam Cole",
         stip="Singles", title="AEW World Championship"),
    dict(result="W", date="2022-04-15", promo="AEW",
         event="Rampage", opponent="Adam Cole",
         stip="Texas Death match", title="AEW World Championship"),
    dict(result="L", date="2022-05-29", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="CM Punk",
         stip="Singles. The reign ends at 197 days", title="AEW World Championship"),
    dict(result="W", date="2023-03-05", promo="AEW", landmark=True,
         event="Revolution", opponent="Jon Moxley",
         stip="Texas Death match. Page choked Moxley out", title=""),
    dict(result="L", date="2023-10-01", promo="AEW",
         event="WrestleDream", opponent="Swerve Strickland",
         stip="Singles", title=""),
    dict(result="L", date="2023-11-01", promo="AEW", type="tag",
         event="Dynamite", opponent="Mogul Embassy",
         stip="Six-man, with The Young Bucks. Second ROH six-man reign ends",
         title="ROH World Six-Man Tag Team Championship"),
    dict(result="L", date="2023-11-18", promo="AEW", landmark=True,
         event="Full Gear", opponent="Swerve Strickland",
         stip="Texas Death match. Page drank Strickland's blood and still lost", title=""),
    dict(result="W", date="2024-09-07", promo="AEW", landmark=True,
         event="All Out", opponent="Swerve Strickland",
         stip="Lights Out Steel Cage", title=""),
    dict(result="W", date="2024-09-28", promo="AEW",
         event="Collision: Grand Slam", opponent="Jeff Jarrett",
         stip="Lumberjack strap match, won with the Dead Eye", title=""),
    dict(result="W", date="2025-01-18", promo="AEW",
         event="Collision: Maximum Carnage", opponent="Christopher Daniels",
         stip="Texas Death match. Daniels's last match. Taped January 16, aired January 18",
         title=""),
    dict(result="W", date="2025-05-25", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Will Ospreay",
         stip="Owen Hart Cup final. Earned an All In title shot", title="Owen Hart Cup"),
    dict(result="W", date="2025-07-12", promo="AEW", landmark=True,
         event="All In: Texas", opponent="Jon Moxley",
         stip="Texas Deathmatch. Second world title", title="AEW World Championship"),
    dict(result="W", date="2025-07-30", promo="AEW",
         event="Dynamite", opponent="Jon Moxley",
         stip="Rematch, no one allowed at ringside", title="AEW World Championship"),
    dict(result="W", date="2025-08-24", promo="AEW",
         event="Forbidden Door", opponent="MJF",
         stip="Singles", title="AEW World Championship"),
    dict(result="W", date="2025-09-20", promo="AEW",
         event="All Out, Toronto", opponent="Kyle Fletcher",
         stip="Singles", title="AEW World Championship"),
    dict(result="W", date="2025-10-18", promo="AEW",
         event="WrestleDream", opponent="Samoa Joe",
         stip="Singles", title="AEW World Championship"),
    dict(result="L", date="2025-11-22", promo="AEW", landmark=True,
         event="Full Gear", opponent="Samoa Joe",
         stip="Steel cage. Hook interfered. The reign ends at 133 days",
         title="AEW World Championship"),
    dict(result="L", date="2025-12-27", promo="AEW",
         event="Worlds End", opponent="MJF, Samoa Joe & Swerve Strickland",
         stip="Four-way. MJF pinned Joe", title="AEW World Championship"),
    dict(result="W", date="2026-01-07", promo="AEW", type="tag",
         event="Dynamite", opponent="The Opps",
         stip="Lights Out tag, with Swerve Strickland. Page submitted Hook with a chain",
         title=""),
    dict(result="L", date="2026-03-04", promo="AEW", type="tag",
         event="AEW television", opponent="The Don Callis Family",
         stip="Trios, with JetSpeed. First trios reign ends", title="AEW World Trios Championship"),
    dict(result="L", date="2026-03-15", promo="AEW", landmark=True,
         event="Revolution", opponent="MJF",
         stip="Texas Death match. Page can never challenge for the world title again",
         title="AEW World Championship"),
    dict(result="L", date="2026-08-30", promo="AEW", type="tag",
         event="All In: London", opponent="The Trios Roulette Royale field",
         stip="Seven-team match, with Brody King & Bandido. Strickland and The New Level won",
         title="AEW World Trios Championship"),
    dict(result="L", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="Swerve Strickland, Kofi Kingston & Austin Creed",
         stip="Trios, with Brody King & Bandido", title="AEW World Trios Championship"),
    dict(result="W", date="2026-10-17", promo="AEW", type="tag", landmark=True,
         event="WrestleDream", opponent="Swerve Strickland, Kofi Kingston & Austin Creed",
         stip="Two out of three falls, with Brody King & Bandido. Third trios reign; most recent documented match",
         title="AEW World Trios Championship"),
]

DATA = dict(
    slug="hangman-page",
    name="Hangman Adam Page",
    realname="Stephen Blake Woltz",
    epithet="Two-Time AEW World Champion",
    hook="Record, Titles & the Swerve Feud",
    art="hangman-page",

    meta_desc=("Hangman Adam Page: Bullet Club, an original AEW signing, two-time AEW World "
               "Champion (Full Gear 2021, All In Texas 2025), AEW Triple Crown winner and "
               "Swerve Strickland's rival since 2023. Sourced record and titles."),
    og_desc=("Hangman Adam Page: Bullet Club to AEW founder, world champion in 2021 and 2025, "
             "and a Texas Death trios defense against Swerve Strickland at Full Gear 2026."),
    tw_desc="Hangman Adam Page: 2 AEW World titles, AEW Triple Crown, the Swerve feud. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2008",
    height_imp="6&#8242;1&#8243;",
    weight_lb="229",
    world_titles="2",
    vitals_tagline="Hangman",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Adam_Page"),
        dict(ic="WI", title="Full Gear 2026 build", sub="Wrestling Inc, November 4, 2026", tag="Read",
             href="https://www.wrestlinginc.com/2307450/hangman-page-gives-in-texas-death-official-aew-full-gear/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Bullet Club &middot; Original AEW signing &middot; Two-time AEW World Champion &middot; AEW Triple Crown",
    hero_tag="Aaron&#8217;s Creek, Virginia &middot; <em>ROH and NJPW 2011&ndash;2019, "
             "AEW 2019&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW World Trios Champion",
    now_tail=(" &middot; with Brody King and Bandido since October 17, 2026; a Texas Death "
              "defense against Swerve Strickland and The New Level is set for Full Gear"),
    hstats=[
        dict(value="2",   x=True,  label="AEW World Titles"),
        dict(value="197", x=False, label="Day First World Reign"),
        dict(value="228", x=False, label="Day Tag Reign with Omega"),
        dict(value="3",   x=True,  label="AEW Trios Reigns"),
    ],
    ghost_link="From a Virginia classroom to the AEW main event",
    vlabel="Est. 2008 &middot; Aaron&#8217;s Creek, Virginia",
    mono="HP",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Hangman Adam Page</b> is Stephen Blake Woltz, born July 27, 1991 in Aaron's Creek, "
        "Virginia. Jimmy Valiant trained him, and he debuted on May 24, 2008. For five years he "
        "also taught high school journalism and graphic design, after finishing a communications "
        "degree at Virginia Tech in two years. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2008</span>'
        '<span class="pull-cap">debut, May 24, on the Virginia independents. Trained by Jimmy Valiant</span></span>'
        "He started working Ring of Honor in 2011, was a regular by 2013, and joined The Decade "
        "in 2014.",

        "The name came in 2016. On the War of the Worlds tour he aligned with Bullet Club and "
        "attacked Chris Sabin with a hangman's noose. He quit teaching that May to wrestle full "
        "time in ROH and New Japan. With The Young Bucks he won the ROH World Six-Man Tag Team "
        "Championship in August 2017, and in 2018 he became a member of The Elite. ROH named him "
        "its 2017 Breakout Star of the Year.",

        "When The Elite launched AEW in January 2019, Page was one of the first signings. He won "
        "the Casino Battle Royale at the first Double or Nothing and lost the first AEW World "
        "Championship match to Chris Jericho at All Out. With Kenny Omega he held the AEW World "
        "Tag Team Championship for 228 days in 2020, including the Revolution win over The Young "
        "Bucks that PWI and the Observer named Match of the Year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">197</span>'
        '<span class="pull-cap">days as AEW World Champion, Full Gear 2021 to Double or Nothing 2022</span></span>'
        "The team broke up, and the payoff came at Full Gear on November 13, 2021, when he beat "
        "Omega for the AEW World Championship. He held it 197 days, through a 60-minute draw with "
        "Bryan Danielson, until CM Punk beat him at Double or Nothing 2022.",

        "One result needs care. Page and Jon Moxley have had two Texas Death matches, "
        "and Page won both. At Revolution on March 5, 2023 he choked Moxley out. At All In: Texas "
        "on July 12, 2025 he beat him again and took the AEW World Championship.",

        "The Swerve Strickland feud has run since 2023. Strickland beat him at "
        "WrestleDream 2023 and then in a Texas Death match at Full Gear 2023, a match remembered "
        "for Page drinking Strickland's blood. In September 2024 Page burned down Strickland's "
        "childhood home in a contract-signing angle and beat him inside a Lights Out Steel Cage at "
        "All Out. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">133</span>'
        '<span class="pull-cap">days in the second AEW World title reign, July 12 to November 22, 2025</span></span>'
        "In 2025 he won the Owen Hart Cup over Will Ospreay, then the world title from Moxley. "
        "That second reign lasted 133 days, with wins over MJF, Kyle Fletcher and Samoa Joe, "
        "before Joe took the belt in a steel cage at Full Gear.",

        "2026 has been about trios gold. With JetSpeed he won the AEW World Trios Championship in "
        "January, which made him the second AEW Triple Crown Champion. He lost a Texas Death match "
        "to MJF at Revolution on March 15, with a stipulation that he can never challenge for the "
        "world title again, and took time off until July. With Brody King and Bandido he won the "
        "trios titles in Mexico City on August 5, lost them to Strickland and The New Level at All "
        "In London, and won them back at WrestleDream on October 17. As of November 9, 2026 a "
        "Texas Death defense against Strickland, Kofi Kingston and Austin Creed is set for Full "
        "Gear.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["ROH", "AEW"],
        promo_labels={"ROH": "ROH", "AEW": "AEW"},
        stats=[
            ("2&times;", "AEW World titles"),
            ("1&times;", "AEW tag title"),
            ("3&times;", "AEW trios titles"),
            ("2&times;", "ROH six-man titles"),
            ("2025",     "Owen Hart Cup"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from a 2018 ROH six-man title loss "
              "to the WrestleDream trios win on October 17, 2026. It is a documented subset, not a "
              "career count, and no career win&ndash;loss total is printed because none was "
              "verified. Matches whose day or opponents could not be confirmed are left out of the "
              "table and covered in the titles and career sections. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- titles
    titles=dict(
        stats=[
            ("2",   "AEW World titles"),
            ("197", "Longest world reign (days)"),
            ("228", "AEW tag reign (days)"),
            ("2nd", "AEW Triple Crown winner"),
        ],
        lead=("Every major AEW men's team title plus the world title, two ROH six-man reigns and "
              "a run of regional belts before that."),
        rows=[
            dict(ic="W", name="AEW World Championship", count="2",
                 sub="November 13, 2021, beat Kenny Omega at Full Gear &middot; <b>197 days</b>, "
                     "lost to CM Punk at Double or Nothing on May 29, 2022 &middot; July 12, 2025, "
                     "beat Jon Moxley in a Texas Deathmatch at All In: Texas &middot; 133 days, lost "
                     "to Samoa Joe in a steel cage at Full Gear on November 22, 2025"),
            dict(ic="TT", name="AEW World Tag Team Championship", count="1",
                 sub="With Kenny Omega &middot; January 22, 2020, beat SCU on the Jericho cruise "
                     "Dynamite &middot; <b>228 days</b>, lost to FTR at All Out on September 5, 2020"),
            dict(ic="3", name="AEW World Trios Championship", count="3",
                 sub="With JetSpeed, aired January 17, 2026, lost to the Don Callis Family March 4 "
                     "&middot; with Brody King and Bandido, August 5, 2026 at Grand Slam Mexico, lost "
                     "at All In London on August 30 &middot; with King and Bandido again, October "
                     "17, 2026 at WrestleDream, current. Wikipedia still listed two reigns when "
                     "checked"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="2",
                 sub="With The Young Bucks &middot; August 2017, lost to SoCal Uncensored on March "
                     "9, 2018 &middot; September 22, 2023 on Rampage, lost to Mogul Embassy on "
                     "November 1, 2023"),
            dict(ic="&#9733;", name="AEW Triple Crown", count="1",
                 sub="The second man to hold the world, tag and trios titles, completed with the "
                     "January 2026 trios win"),
            dict(ic="O", name="Owen Hart Cup", count="1",
                 sub="2025, beat Will Ospreay in the final at Double or Nothing on May 25. Runner-up "
                     "to Bryan Danielson in 2024"),
            dict(ic="C", name="Casino Battle Royale and Casino Ladder Match", count="2",
                 sub="Battle royal at Double or Nothing on May 25, 2019 &middot; Casino Ladder Match "
                     "in 2021. Also the 2023 Over Budget Charity Battle Royale"),
            dict(ic="R", name="Regional titles", count="7",
                 sub="CWF Mid-Atlantic Heavyweight (1) and Tag Team (1, with Jason Blade, January "
                     "2011) &middot; PWX Tag Team (2, with Corey Hollis) &middot; WrestleForce Tag "
                     "Team (1, with Hollis) &middot; PWI International Trios (2) &middot; Pure Pro "
                     "Wrestling Heavyweight (1) &middot; nine reigns in all"),
        ],
    ),

    # ---------------------------------------------------------------- factions
    slot5=dict(
        id="factions",
        lead="Bullet Club made the name. The Elite made the company. Brodido made 2026.",
        cards=[
            dict(era="ROH &middot; 2014",
                 name="The Decade",
                 members="Adam Page and the ROH group he joined in 2014",
                 desc="His first ROH stable, the year after he became a regular on the roster."),
            dict(era="ROH and NJPW &middot; 2016&ndash;2018",
                 name="Bullet Club",
                 members="Kenny Omega, The Young Bucks, Cody Rhodes, Marty Scurll, Hangman Page and others",
                 desc="He aligned with the group on the 2016 War of the Worlds tour and got his "
                      "nickname from the noose attack on Chris Sabin. Two ROH six-man titles with "
                      "the Bucks came out of it."),
            dict(era="ROH and AEW &middot; 2018&ndash;2020, 2023&ndash;2024, one night in 2026",
                 name="The Elite",
                 members="Kenny Omega, Matt and Nick Jackson, Hangman Page",
                 desc="Named a member in 2018 and signed with AEW alongside them in 2019. The Bucks "
                      "removed him in 2020, he rejoined in 2023, left after Blood and Guts 2024, "
                      "and stood with them again for one night on September 30, 2026."),
            dict(era="AEW &middot; 2020",
                 name="With Kenny Omega",
                 members="Kenny Omega, Hangman Page",
                 desc="AEW World Tag Team Champions for 228 days. The breakup set up the Full Gear "
                      "2021 world title match."),
            dict(era="AEW &middot; 2026",
                 name="With Brodido",
                 members="Brody King, Bandido, Hangman Page",
                 desc="Trios champions twice in 2026, first in Mexico City on August 5 and again at "
                      "WrestleDream on October 17. Earlier that year he held the trios titles with "
                      "JetSpeed, Mike Bailey and Kevin Knight."),
        ],
    ),

    # ---------------------------------------------------------------- personas
    personas=dict(
        lead="One name the whole way, with a nickname added in 2016.",
        cards=[
            dict(mono="AP", era="2008&ndash;2016", name="Adam Page",
                 desc="Virginia independents, CWF Mid-Atlantic titles, ROH from 2011 and The "
                      "Decade in 2014, while teaching high school during the week."),
            dict(mono="HG", era="ROH and NJPW &middot; 2016&ndash;2019", name="Hangman",
                 desc="The Bullet Club heel who brought a noose to the ring on the 2016 War of the "
                      "Worlds tour. ROH Breakout Star of 2017 and Observer Most Improved of 2018."),
            dict(mono="AEW", era="AEW &middot; 2019&ndash;present", name="Hangman Adam Page",
                 desc="An original signing who became the company's homegrown champion in 2021, "
                      "won it again in 2025, and completed the Triple Crown in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- career
    career=dict(
        lead="Classroom, independents, ROH and New Japan, then AEW from day one.",
        rows=[
            dict(year="2008", title="Debut",
                 desc="Wrestles his first match on May 24 after training with Jimmy Valiant."),
            dict(year="2011&ndash;12", title="CWF Mid-Atlantic champion",
                 desc="Wins the CWF Mid-Atlantic tag title with Jason Blade in January 2011 and the "
                      "heavyweight title a year later. First ROH dates in 2011."),
            dict(year="2013&ndash;14", title="ROH regular",
                 desc="On the roster full time by 2013 and in The Decade by 2014."),
            dict(year="2016", title="Bullet Club and the noose",
                 desc="Joins Bullet Club on the War of the Worlds tour, leaves teaching in May, and "
                      "works NJPW's Dominion 6.19 and World Tag League."),
            dict(year="2017", title="ROH six-man champion",
                 desc="Wins the ROH World Six-Man Tag Team Championship with The Young Bucks in "
                      "August and is named ROH Breakout Star of the Year."),
            dict(year="2018", title="The Elite",
                 desc="Loses the six-man titles to SoCal Uncensored on March 9, challenges Jay White "
                      "for the IWGP US title, wrestles the G1 Climax, and joins The Elite."),
            dict(year="2019", title="AEW founding roster",
                 desc="Signs with AEW in January, wins the Casino Battle Royale on May 25, and loses "
                      "the first AEW World title match to Chris Jericho on August 31."),
            dict(year="2020", title="Tag champion with Omega",
                 desc="Wins the tag titles January 22, beats The Young Bucks at Revolution, loses "
                      "the belts to FTR September 5 and the No. 1 contender final to Omega November 7."),
            dict(year="2021", title="AEW World Champion",
                 desc="Wins the Casino Ladder Match, beats Kenny Omega at Full Gear on November 13, "
                      "and goes 60 minutes with Bryan Danielson on December 15."),
            dict(year="2022", title="The reign ends",
                 desc="Retains against Danielson, Lance Archer and Adam Cole twice, then loses to CM "
                      "Punk at Double or Nothing on May 29."),
            dict(year="2023", title="Moxley, then Swerve",
                 desc="Beats Jon Moxley in a Texas Death match March 5, holds the ROH six-man titles "
                      "again, and loses twice to Swerve Strickland, the second time in a Texas Death "
                      "match on November 18."),
            dict(year="2024", title="The house fire and the cage",
                 desc="Reaches the Owen Hart Cup final, burns Strickland's childhood home in a "
                      "September 4 angle, beats him in a Lights Out Steel Cage on September 7, and "
                      "beats Jeff Jarrett in a strap match on September 28."),
            dict(year="2025", title="Second world title",
                 desc="Beats Christopher Daniels in Daniels's last match, wins the Owen Hart Cup May "
                      "25, takes the world title from Moxley July 12, and loses it to Samoa Joe "
                      "November 22."),
            dict(year="2026", title="Triple Crown and trios gold",
                 desc="Trios champion with JetSpeed in January, loses to MJF at Revolution and is "
                      "barred from future world title shots, returns July 11, and wins the trios "
                      "titles twice with Brody King and Bandido."),
        ],
    ),

    # ---------------------------------------------------------------- rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Swerve Strickland",
                 desc="Three years and counting. Strickland won at WrestleDream and Full Gear in "
                      "2023, Page won the 2024 All Out cage match, they teamed in a January 2026 "
                      "Lights Out win, and they have traded the trios titles since August 2026. A "
                      "second Texas Death match is set for Full Gear 2026."),
            dict(name="Kenny Omega",
                 desc="Tag partners in 2020, opponents in that year's No. 1 contender final, and "
                      "then the Full Gear 2021 title match that ended Omega's 346-day reign. The "
                      "Observer's 2021 Feud of the Year."),
            dict(name="Jon Moxley",
                 desc="Two Texas Death matches, two Page wins: Revolution 2023 and All In: Texas "
                      "2025, where he took the world title. The 2025 feud won Observer and SI rivalry "
                      "honors."),
            dict(name="MJF",
                 desc="Page beat him at Forbidden Door 2025. MJF won the Worlds End four-way that "
                      "December and the Revolution 2026 Texas Death match that barred Page from future "
                      "world title shots."),
            dict(name="Samoa Joe",
                 desc="Page retained against him at WrestleDream 2025. Joe took the title in a steel "
                      "cage at Full Gear five weeks later."),
            dict(name="Bryan Danielson",
                 desc="A 60-minute draw on December 15, 2021, a rematch win on January 5, 2022, and "
                      "the 2024 Owen Hart Cup final, which Danielson won."),
            dict(name="CM Punk",
                 desc="Ended the first world title reign at Double or Nothing on May 29, 2022."),
        ],
    ),

    # ---------------------------------------------------------------- media (awards)
    media=dict(
        h2="Awards &amp; Recognition",
        lead=("No film, TV or game credit was verified for this pass, so this slot lists the "
              "honors his work has drawn."),
        rows=[
            dict(when="2017", title="ROH Breakout Star of the Year", kind="Award",
                 desc="The year of the first ROH six-man title."),
            dict(when="2018", title="Wrestling Observer Most Improved", kind="Award",
                 desc="His last full year in ROH and New Japan."),
            dict(when="2020", title="Match of the Year", kind="Award",
                 desc="With Kenny Omega against The Young Bucks at Revolution, from both PWI and "
                      "the Wrestling Observer."),
            dict(when="2021", title="Observer Feud of the Year", kind="Award",
                 desc="Against Kenny Omega. The Buckshot Lariat also won Best Wrestling Maneuver."),
            dict(when="2024", title="Bruiser Brody Memorial Award", kind="Award",
                 desc="From the Wrestling Observer, the year of the Strickland cage match."),
            dict(when="2025", title="SI Male Wrestler of the Year", kind="Award",
                 desc="Sports Illustrated also gave him Storyline and Rivalry of the Year. The "
                      "Observer named him Best on Interviews and the Moxley feud Feud of the Year."),
            dict(when="2022, 2025", title="No. 4 in the PWI 500", kind="Ranking",
                 desc="His best placing on Pro Wrestling Illustrated's annual list, reached twice."),
        ],
    ),

    # ---------------------------------------------------------------- feats
    slot10=dict(
        id="feats",
        lead="The numbers and firsts that hold up.",
        stats=[
            ("60:00", "Draw with Danielson"),
            ("2nd",   "Triple Crown winner"),
            ("2&ndash;0", "Texas Death vs Moxley"),
            ("2019",  "Original signing"),
        ],
        rows=[
            dict(name="Original AEW signing",
                 sub="Announced in January 2019 with The Young Bucks and Brandi Rhodes, then won the "
                     "Casino Battle Royale at the first Double or Nothing."),
            dict(name="Homegrown world champion",
                 sub="Lost the first AEW World title match in 2019, won the belt in 2021 and again "
                     "in 2025."),
            dict(name="60-minute draw",
                 sub="With Bryan Danielson at Winter Is Coming, December 15, 2021, reported as the "
                     "longest match in Dynamite history to that point."),
            dict(name="AEW Triple Crown",
                 sub="The second man to hold the world, tag team and trios titles."),
            dict(name="Owen Hart Cup",
                 sub="Runner-up in 2024, winner in 2025 over Will Ospreay."),
        ],
        footnote=("Deliberately absent: a career win-loss total (none verified) and match star "
                  "ratings (none verified first-hand this pass)."),
    ),

    # ---------------------------------------------------------------- reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Adam_Page"),
        dict(k="Wrestling Inc", v="Texas Death made official for Full Gear 2026",
             href="https://www.wrestlinginc.com/2307450/hangman-page-gives-in-texas-death-official-aew-full-gear/"),
        dict(k="Fightful", v="WrestleDream 2026: trios titles won",
             href="https://www.fightful.com/?p=334455"),
        dict(k="Bleacher Report", v="Full Gear 2021: Page def. Omega",
             href="https://bleacherreport.com/articles/10016453-hangman-adam-page-defeats-kenny-omega-wins-aew-world-title-at-full-gear-2021"),
        dict(k="Fightful", v="All In: Texas 2025: Page def. Moxley",
             href="https://www.fightful.com/?p=236336"),
        dict(k="Sports Illustrated", v="2025 Owen Hart Cup win",
             href="https://www.si.com/fannation/wrestling/aew/hangman-adam-page-wins-2025-men-s-owen-hart-cup-tournament-at-aew-double-or-nothing"),
        dict(k="Fightful", v="Revolution 2026: MJF def. Page",
             href="https://www.fightful.com/wrestling/mjf-defeats-hangman-adam-page-in-texas-deathmatch-at-aew-revolution-2026/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/hangman-page.md"),
    ],

    # ---------------------------------------------------------------- faq
    faq=[
        dict(
            q="Is Hangman Adam Page still wrestling in 2026?",
            a="Yes. As of November 9, 2026 he is an AEW World Trios Champion with Brody King and "
              "Bandido, after beating Swerve Strickland and The New Level at WrestleDream on "
              "October 17. On the November 4 Dynamite he agreed to defend the titles against them "
              "in a <b>Texas Death match at Full Gear</b>.",
            q_ld="Is Hangman Adam Page still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, Hangman Adam Page is an AEW World Trios Champion with "
                 "Brody King and Bandido. They won the titles from Swerve Strickland and The New "
                 "Level at WrestleDream on October 17, 2026, and a Texas Death match defense against "
                 "them was made official for AEW Full Gear 2026 on the November 4 Dynamite."),
        dict(
            q="How many times has Hangman Page been AEW World Champion?",
            a="Twice. He beat Kenny Omega at Full Gear on November 13, 2021 and held the title "
              "<b>197 days</b> until CM Punk beat him on May 29, 2022. He beat Jon Moxley in a Texas "
              "Deathmatch at All In: Texas on July 12, 2025 and held it 133 days until Samoa Joe won "
              "it in a steel cage at Full Gear on November 22, 2025.",
            q_ld="How many times has Hangman Page been AEW World Champion?",
            a_ld="Hangman Adam Page has been AEW World Champion twice: from November 13, 2021, when "
                 "he beat Kenny Omega at Full Gear, to May 29, 2022, when CM Punk beat him (197 "
                 "days), and from July 12, 2025, when he beat Jon Moxley at All In: Texas, to "
                 "November 22, 2025, when Samoa Joe beat him at Full Gear (133 days)."),
        dict(
            q="Who did Hangman Page beat for his first AEW World Championship?",
            a="Kenny Omega, his former tag partner, at Full Gear on November 13, 2021. The win ended "
              "Omega's 346-day reign and paid off a story that started when their team split in "
              "2020.",
            q_ld="Who did Hangman Page beat for his first AEW World Championship?",
            a_ld="Hangman Adam Page won his first AEW World Championship by beating Kenny Omega at "
                 "AEW Full Gear on November 13, 2021, ending Omega's 346-day reign."),
        dict(
            q="What is the Hangman Page and Swerve Strickland feud?",
            a="A rivalry that has run since 2023. Strickland beat Page at WrestleDream and "
              "in a Texas Death match at Full Gear in 2023. Page burned down Strickland's childhood "
              "home in a September 2024 angle and beat him in a Lights Out Steel Cage at All Out. "
              "Since August 2026 they have traded the AEW World Trios Championship, and a second "
              "Texas Death match is set for Full Gear 2026.",
            q_ld="What is the Hangman Page and Swerve Strickland feud?",
            a_ld="Hangman Adam Page and Swerve Strickland have feuded in AEW since 2023. Strickland "
                 "won at WrestleDream 2023 and in a Texas Death match at Full Gear 2023. Page beat "
                 "him in a Lights Out Steel Cage at All Out 2024. In 2026 they traded the AEW World "
                 "Trios Championship, and a Texas Death trios match was set for Full Gear 2026."),
        dict(
            q="What is Hangman Page's match at Full Gear 2026?",
            a="A Texas Death match for the AEW World Trios Championship. Page, Brody King and "
              "Bandido defend against Swerve Strickland, Kofi Kingston and Austin Creed. Page "
              "resisted the stipulation for weeks after Strickland abducted Bandido on October 28, "
              "then agreed on November 4.",
            q_ld="What is Hangman Page's match at AEW Full Gear 2026?",
            a_ld="At AEW Full Gear 2026, Hangman Adam Page, Brody King and Bandido defend the AEW "
                 "World Trios Championship against Swerve Strickland, Kofi Kingston and Austin Creed "
                 "in a Texas Death match, made official on the November 4, 2026 Dynamite."),
        dict(
            q="Can Hangman Page challenge for the AEW World Championship again?",
            a="No, under the terms of his last shot. He lost a Texas Death match to MJF at "
              "Revolution on March 15, 2026 with the stipulation that he could never challenge for "
              "the world title again. He took time off and returned on July 11, 2026.",
            q_ld="Can Hangman Page challenge for the AEW World Championship again?",
            a_ld="Hangman Adam Page lost a Texas Death match to MJF for the AEW World Championship at "
                 "Revolution on March 15, 2026 under a stipulation that he can never challenge for "
                 "the world title again."),
        dict(
            q="What is Hangman Page's real name?",
            a="Stephen Blake Woltz. He was born July 27, 1991 in Aaron's Creek, Virginia, and has "
              "wrestled as Adam Page since his 2008 debut.",
            q_ld="What is Hangman Adam Page's real name?",
            a_ld="Hangman Adam Page's real name is Stephen Blake Woltz. He was born on July 27, 1991 "
                 "in Aaron's Creek, Virginia."),
        dict(
            q="Why is Adam Page called Hangman?",
            a="On ROH and New Japan's 2016 War of the Worlds tour, after aligning with Bullet Club, "
              "he attacked Chris Sabin with a hangman's noose. The nickname stuck.",
            q_ld="Why is Adam Page called Hangman?",
            a_ld="Adam Page earned the Hangman nickname in 2016, when he attacked Chris Sabin with a "
                 "hangman's noose on the Ring of Honor and New Japan War of the Worlds tour after "
                 "aligning with Bullet Club."),
        dict(
            q="Was Hangman Page an original AEW wrestler?",
            a="Yes. He was announced in January 2019 as one of AEW's first signings, alongside The "
              "Young Bucks. He won the Casino Battle Royale at the first Double or Nothing on May "
              "25, 2019 and wrestled Chris Jericho in the first AEW World title match at All Out.",
            q_ld="Was Hangman Page an original AEW wrestler?",
            a_ld="Yes. Hangman Adam Page was announced in January 2019 as one of All Elite "
                 "Wrestling's first signings, won the Casino Battle Royale at the first Double or "
                 "Nothing on May 25, 2019, and lost the first AEW World Championship match to Chris "
                 "Jericho at All Out on August 31, 2019."),
        dict(
            q="Is Hangman Page an AEW Triple Crown Champion?",
            a="Yes, the second. He has held the AEW World Championship, the AEW World Tag Team "
              "Championship with Kenny Omega, and the AEW World Trios Championship, first won with "
              "JetSpeed in January 2026.",
            q_ld="Is Hangman Page an AEW Triple Crown Champion?",
            a_ld="Yes. Hangman Adam Page became the second AEW Triple Crown Champion in January 2026 "
                 "when he won the AEW World Trios Championship with JetSpeed, having already held "
                 "the AEW World Championship and the AEW World Tag Team Championship."),
        dict(
            q="Did Hangman Page beat Jon Moxley at Revolution 2023?",
            a="Yes. Page choked Moxley out in a Texas Death match at Revolution on March 5, 2023. "
              "He beat him again in a Texas Deathmatch at All In: Texas in 2025 to win the world "
              "title.",
            q_ld="Did Hangman Page beat Jon Moxley at AEW Revolution 2023?",
            a_ld="Yes. Hangman Adam Page beat Jon Moxley in a Texas Death match at AEW Revolution on "
                 "March 5, 2023, and beat him again in a Texas Deathmatch at All In: Texas on July "
                 "12, 2025 to win the AEW World Championship."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Stephen Blake Woltz"),
        dict(label="Born", value="July 27, 1991", sub="Aaron&#8217;s Creek, Halifax County, Virginia &middot; age 35"),
        dict(label="Billed from", value="Aaron&#8217;s Creek, Virginia"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; Wikipedia billing"),
        dict(label="Weight", value="229 lb", sub="104 kg &middot; Wikipedia billing"),
        dict(label="Education", value="Virginia Tech", sub="BA, communications"),
        dict(label="Trained by", value="Jimmy Valiant"),
        dict(label="Debut", value="May 24, 2008", sub="Virginia independents"),
        dict(label="Last match", value="October 17, 2026",
             sub="W, trios title, AEW WrestleDream"),
        dict(label="Moves", value="Buckshot Lariat &middot; Dead Eye"),
        dict(label="World titles", value="2", sub="AEW, 2021 and 2025"),
        dict(label="Also known as", value="Adam Page &middot; Hangman"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1991-07-27",
    bornplace="Aaron's Creek, Virginia, USA",
    nationality="United States",
    alumni="Virginia Tech",
    height_cm=185,
    weight_kg=104,
    ld=dict(
        alternateName=["Adam Page", "Hangman Adam Page", "Hangman Page", "Stephen Blake Woltz",
                       "Stephen Woltz"],
        award=["AEW World Championship (2 reigns, 2021-2022 and 2025)",
               "AEW World Tag Team Championship (1 reign, with Kenny Omega, 2020)",
               "AEW World Trios Championship (3 reigns, 2026)",
               "ROH World Six-Man Tag Team Championship (2 reigns, with The Young Bucks)",
               "AEW Triple Crown Champion (second)",
               "Owen Hart Cup (2025)",
               "Sports Illustrated Male Wrestler of the Year (2025)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "Ring of Honor",
                    "New Japan Pro-Wrestling"],
        description="Hangman Adam Page is an American professional wrestler. A former Ring of Honor "
                    "and Bullet Club member and one of AEW's original signings, he is a two-time "
                    "AEW World Champion (2021 and 2025), a former AEW World Tag Team Champion with "
                    "Kenny Omega and the second AEW Triple Crown Champion. As of November 2026 he is "
                    "an AEW World Trios Champion with Brody King and Bandido.",
        sameAs=["https://en.wikipedia.org/wiki/Adam_Page"],
    ),
)
