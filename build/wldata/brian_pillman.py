# -*- coding: utf-8 -*-
"""Brian Pillman - dossier data.

Built from data/brian-pillman.md (web-verified November 9, 2026). Sources: Wikipedia (Brian
Pillman; The Hollywood Blonds; the WCW World Tag Team, WCW United States Tag Team and WCW Light
Heavyweight title histories; event pages for Halloween Havoc 1989/1991/1995, WrestleWar 1991,
SuperBrawl II, Starrcade 1992, Slamboree 1993, Clash of the Champions XXIII and XXXII, Beach Blast
1993, SuperBrawl VI, Canadian Stampede, SummerSlam 1997, Ground Zero and Badd Blood; Ed Block
Courage Award; Lexis King), WWE.com, Pro Football Archives, PWTorch, KB Wrestling Reviews,
SEScoops, prowrestling.net, the Daily Beast, POST Wrestling and Slam Wrestling.

Memorial page. Brian Pillman died October 5, 1997. The status line describes legacy only. The
death is stated plainly: date, place, and the autopsy finding (a heart attack caused by
undetected atherosclerotic heart disease). Toxicology detail beyond "no drugs at a level that
would have caused his death" is deliberately left out.

Harvest audit: the old page carried a fabricated 398-287 record and method breakdown, dated the
gun segment and his WWF debut to 1997 (both 1996), put the gun segment in Cincinnati (Walton,
Kentucky), blamed the ankle injury on ECW (it was the April 1996 car accident), named
"hypertrophic cardiomyopathy" (no source used says that), and listed four wrong or unverifiable
match rows (a Dos Hombres match at Beach Blast, an ECW draw with Austin, a loss to the Hart
Foundation, a Goldust win on Raw). All are corrected or dropped.

Brief premise not confirmed: the brief asked for "the 2018 documentary." No 2018 film was found.
The page covers the 2006 WWE documentary, the 2017 book and the 2021 Dark Side of the Ring
episode instead.

Deliberate omissions:
  * No career win-loss total. None is verifiable.
  * No walk-out theme band. No entrance-theme title with a streaming link was verified.
  * No social links. None existed in his lifetime.
  * No "Right Now" pulse. He died in 1997.
  * The WWF in-ring return is dated to May 1997 only; no specific first match was verified.
"""

ROWS = [
    dict(result="W", date="1987-04-05", promo="IND", landmark=True, type="tag",
         event="Stampede Wrestling, Calgary", opponent="Ron Starr & the Cuban Assassin",
         stip="Tournament final, with Bruce Hart as Bad Company. First title",
         title="Stampede International Tag Team Championship"),
    dict(result="L", date="1989-10-28", promo="WCW", landmark=True,
         event="Halloween Havoc, Philadelphia", opponent="Lex Luger",
         stip="Singles, 16:49. First pay-per-view title shot", title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1989-11-15", promo="WCW",
         event="Clash of the Champions IX", opponent="Lex Luger",
         stip="Singles. Second challenge", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1990-02-12", promo="WCW", landmark=True, type="tag",
         event="World Wide Wrestling taping, Rainsville, Alabama", opponent="The Fabulous Freebirds",
         stip="Tournament final with Tom Zenk for the revived title. Aired February 24",
         title="NWA United States Tag Team Championship"),
    dict(result="L", date="1990-05-19", promo="WCW", type="tag",
         event="Capital Combat, Washington, D.C.", opponent="The Midnight Express",
         stip="With Tom Zenk. The reign ends at 96 days", title="NWA United States Tag Team Championship"),
    dict(result="W", date="1990-07-07", promo="WCW",
         event="The Great American Bash", opponent="Buddy Landel",
         stip="Singles", title=""),
    dict(result="L", date="1991-02-24", promo="WCW", landmark=True, type="tag",
         event="WrestleWar, Phoenix", opponent="Ric Flair, Barry Windham, Sid Vicious & Larry Zbyszko",
         stip="WarGames, with Sting and the Steiner Brothers. El Gigante surrenders for the injured Pillman",
         title=""),
    dict(result="L", date="1991-03-21", promo="WCW", type="tag",
         event="WCW/New Japan Supershow, Tokyo Dome", opponent="Kuniaki Kobayashi, Shiro Koshinaka & Takayuki Iizuka",
         stip="Six-man, with Tom Zenk and Tim Horner", title=""),
    dict(result="L", date="1991-06-12", promo="WCW", type="tag",
         event="Clash of the Champions XV, Knoxville", opponent="Barry Windham & Arn Anderson",
         stip="Loser leaves WCW, with El Gigante. He returns masked as the Yellow Dog", title=""),
    dict(result="W", date="1991-10-27", promo="WCW", landmark=True,
         event="Halloween Havoc, Chattanooga", opponent="Richard Morton",
         stip="Tournament final, 12:45. The first champion", title="WCW Light Heavyweight Championship"),
    dict(result="L", date="1991-12-25", promo="WCW",
         event="WCW house show", opponent="Jushin Thunder Liger",
         stip="Singles. The reign ends at 59 days", title="WCW Light Heavyweight Championship"),
    dict(result="W", date="1992-02-29", promo="WCW", landmark=True,
         event="SuperBrawl II, Milwaukee", opponent="Jushin Thunder Liger",
         stip="Singles, 17:00. Cradle pin for a second reign", title="WCW Light Heavyweight Championship"),
    dict(result="L", date="1992-06-20", promo="WCW",
         event="Beach Blast", opponent="Scotty Flamingo",
         stip="Singles. The reign ends at 112 days", title="WCW Light Heavyweight Championship"),
    dict(result="L", date="1992-10-25", promo="WCW",
         event="Halloween Havoc", opponent="Ricky Steamboat",
         stip="Singles, weeks after the heel turn", title=""),
    dict(result="L", date="1992-12-28", promo="WCW", type="tag",
         event="Starrcade, Atlanta", opponent="Ricky Steamboat & Shane Douglas",
         stip="With Barry Windham. Title challenge", title="WCW World Tag Team Championship"),
    dict(result="W", date="1993-02-21", promo="WCW", type="tag",
         event="SuperBrawl III", opponent="Erik Watts & Marcus Bagwell",
         stip="With Steve Austin. The Hollywood Blonds' pay-per-view debut", title=""),
    dict(result="W", date="1993-03-02", promo="WCW", landmark=True, type="tag",
         event="WorldWide taping, Macon, Georgia", opponent="Ricky Steamboat & Shane Douglas",
         stip="With Steve Austin. Aired March 27 on Power Hour. A 169-day reign follows",
         title="NWA and WCW World Tag Team Championships"),
    dict(result="W", date="1993-05-23", promo="WCW", type="tag",
         event="Slamboree, Atlanta", opponent="Dos Hombres",
         stip="Steel cage. The masked team was Steamboat and Tom Zenk", title="NWA and WCW World Tag Team Championships"),
    dict(result="L", date="1993-06-16", promo="WCW", landmark=True, type="tag",
         event="Clash of the Champions XXIII, Norfolk", opponent="Ric Flair & Arn Anderson",
         stip="Lost by DQ after Barry Windham interfered, so the titles stayed", title="NWA and WCW World Tag Team Championships"),
    dict(result="W", date="1993-07-18", promo="WCW", type="tag",
         event="Beach Blast, Biloxi", opponent="Arn Anderson & Paul Roma",
         stip="With Steve Austin, 26:14. Title retained", title="NWA and WCW World Tag Team Championships"),
    dict(result="L", date="1993-11-10", promo="WCW", landmark=True,
         event="Clash of the Champions XXV", opponent="Steve Austin",
         stip="Singles. Col. Robert Parker interferes. The Blonds are finished", title=""),
    dict(result="W", date="1994-01-27", promo="WCW",
         event="Clash of the Champions XXVI", opponent="Col. Robert Parker",
         stip="Loser wears a chicken suit", title=""),
    dict(result="W", date="1994-02-20", promo="WCW", type="tag",
         event="SuperBrawl IV", opponent="Steve Austin, Paul Orndorff & Rick Rude",
         stip="Thundercage, with Dustin Rhodes and Sting", title=""),
    dict(result="D", date="1994-04-17", promo="WCW",
         event="Spring Stampede", opponent="Lord Steven Regal",
         stip="Fifteen-minute time-limit draw", title="WCW World Television Championship"),
    dict(result="W", date="1995-09-04", promo="WCW", landmark=True,
         event="Monday Nitro, first episode", opponent="Jushin Thunder Liger",
         stip="Singles on the first Nitro", title=""),
    dict(result="W", date="1996-01-23", promo="WCW", landmark=True,
         event="Clash of the Champions XXXII, Las Vegas", opponent="Eddie Guerrero",
         stip="Grabs Bobby Heenan by the collar at ringside. Heenan swears on air", title=""),
    dict(result="L", date="1996-02-11", promo="WCW", landmark=True,
         event="SuperBrawl VI, St. Petersburg", opponent="Kevin Sullivan",
         stip="\"I Respect You\" strap match, 0:59. \"I respect you, booker man\"", title=""),
    dict(result="W", date="1997-07-06", promo="WWF", landmark=True, type="tag",
         event="Canadian Stampede, Calgary", opponent="Austin, Goldust, Ken Shamrock & the Legion of Doom",
         stip="Ten-man tag for the Hart Foundation", title=""),
    dict(result="L", date="1997-08-03", promo="WWF",
         event="SummerSlam, East Rutherford", opponent="Goldust",
         stip="Singles, 7:17. The loser wears a dress", title=""),
    dict(result="W", date="1997-09-07", promo="WWF", landmark=True,
         event="Ground Zero, Louisville", opponent="Goldust",
         stip="\"Indecent Proposal\" match, 11:06. Marlena becomes his assistant for 30 days", title=""),
    dict(result="W", date="1997-09-23", promo="WWF", landmark=True,
         event="Shotgun Saturday Night taping", opponent="The Patriot",
         stip="Won by DQ. Aired October 4, his final televised match", title=""),
]

DATA = dict(
    slug="brian-pillman",
    name="Brian Pillman",
    realname="Brian William Pillman",
    epithet="The Loose Cannon",
    hook="Record & Legacy",
    art="brian-pillman",

    meta_desc=("Brian Pillman, 1962-1997: Bengals linebacker, Flyin' Brian, two-time WCW Light "
               "Heavyweight Champion, half of the Hollywood Blonds with Steve Austin, and the Loose "
               "Cannon who blurred work and shoot. Record, titles and career."),
    og_desc=("From the Cincinnati Bengals to the Hart Foundation: the first WCW Light Heavyweight "
             "Champion, the Hollywood Blonds, the Loose Cannon and the 1996 gun segment. He died "
             "October 5, 1997, at 35."),
    tw_desc="Brian Pillman, 1962-1997: Flyin' Brian, the Hollywood Blonds, the Loose Cannon.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1986",
    height_imp="6&#8242;0&#8243;",
    weight_lb="227",
    vitals_tagline="The Loose Cannon",
    support_note="Watch &middot; Read &middot; Play",
    sp_items=[
        dict(ic="DSR", title="Dark Side of the Ring", sub="Season 3 premiere, Vice TV, May 6, 2021",
             tag="Watch", href="https://prowrestling.net/site/2021/05/06/dark-side-of-the-ring-season-three-premieres-tonight/"),
        dict(ic="LC", title="Brian Pillman: Loose Cannon", sub="The 2006 WWE documentary",
             tag="Read", href="https://www.postwrestling.com/2021/03/30/rewind-a-wai-83-brian-pillman-loose-cannon-2006/"),
        dict(ic="2K", title="WWE 2K26", sub="Playable via Ringside Pass Season 3",
             tag="Play", href="https://slamwrestling.net/news/wwe-2k26-adds-late-wwe-and-wcw-star-to-roster/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/brian-pillman"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Flyin&rsquo; Brian &middot; the Hollywood Blonds &middot; the Loose Cannon",
    hero_tag="Cincinnati, Ohio &middot; <em>Stampede &middot; WCW &middot; ECW &middot; WWF &middot; 1986&ndash;1997</em>",
    now_label="1962&ndash;1997",
    now_bold="Died October 5, 1997, at 35",
    now_tail=(" &middot; of a heart attack caused by undetected heart disease, the day of Badd Blood "
              "&middot; his son wrestles in WWE as Lexis King"),
    hstats=[
        dict(value="2",    x=True,  label="Light Heavyweight reigns"),
        dict(value="1",    x=True,  label="World Tag reign, with Austin"),
        dict(value="2",    x=True,  label="Stampede tag reigns"),
        dict(value="1",    x=True,  label="US Tag reign, with Zenk"),
    ],
    ghost_link="From the Bengals to the Hart Foundation",
    vlabel="Est. 1986 &middot; Calgary, Alberta",
    mono="BP",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Brian Pillman</b> was born Brian William Pillman in Cincinnati on May 22, 1962. He "
        "played linebacker at Miami University in Ohio, where he was the Mid-American Conference "
        "Defensive Player of the Year in 1983, and went undrafted. His hometown Cincinnati Bengals "
        "signed him anyway. He played six games for them in 1984 and won the team&rsquo;s Ed Block "
        "Courage Award. After a preseason with the Buffalo Bills in 1985, he played three games "
        "for the Calgary Stampeders of the CFL in 1986. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1984</span>'
        '<span class="pull-cap">his season as a Cincinnati Bengals linebacker, six games and the '
        'team&rsquo;s Ed Block Courage Award</span></span>'
        "Calgary is where wrestling found him. Stu Hart and his sons trained him, he debuted for "
        "Stampede Wrestling in November 1986, and with Bruce Hart as Bad Company he won the "
        "Stampede International Tag Team Championship twice.",

        "WCW billed him as Flyin&rsquo; Brian from 1989. He challenged Lex Luger for the United "
        "States title at Halloween Havoc that October, won the US tag titles with Tom Zenk in "
        "February 1990, and was the man the Horsemen beat in the WarGames match at WrestleWar on "
        "February 24, 1991, a match the Wrestling Observer named a five-star bout. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">WCW Light Heavyweight Champion, crowned at Halloween Havoc on '
        'October 27, 1991</span></span>'
        "On October 27, 1991 he beat Richard Morton for the new WCW Light Heavyweight "
        "Championship. He lost it to Jushin Thunder Liger on Christmas Day and took it back at "
        "SuperBrawl II on February 29, 1992, in a match reviewers still call ahead of its time.",

        "In late 1992 he turned heel and found a partner in Steve Austin. As the Hollywood Blonds "
        "they beat Ricky Steamboat and Shane Douglas for the NWA and WCW World Tag Team "
        "Championships at a March 2, 1993 taping that aired March 27. They mocked Ric Flair with "
        "a talk-show parody called &ldquo;A Flair for the Old&rdquo; and were the Observer&rsquo;s "
        "Tag Team of the Year. An ankle injury kept Pillman out of the August 18 title loss, where "
        "Lord Steven Regal took his place, and Austin turned on him that fall. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">169</span>'
        '<span class="pull-cap">days the Hollywood Blonds held the NWA and WCW World Tag Team '
        'Championships in 1993</span></span>'
        "In 1995 he joined Flair, Arn Anderson and Chris Benoit in a new Four Horsemen and started "
        "playing the Loose Cannon, a character built to make fans and wrestlers alike unsure what "
        "was real. At SuperBrawl VI on February 11, 1996, he walked out of a strap match with "
        "Kevin Sullivan after 59 seconds saying &ldquo;I respect you, booker man.&rdquo; WCW "
        "fired him the next day. SEScoops reports he had talked Eric Bischoff into a real release "
        "to sell the story. He showed up at ECW&rsquo;s CyberSlam six days later and was hauled "
        "out by security.",

        "One correction. The old version of this page put the gun segment in 1997 at his "
        "Cincinnati home. It aired on Raw on November 4, 1996, from his house in Walton, Kentucky, "
        "five months after he signed with the WWF. Stone Cold Steve Austin broke in, Pillman "
        "pulled a pistol, and the feed cut out. The WWF and Pillman later apologized. The old page "
        "also blamed his ruined ankle on ECW. It came from a car accident on April 15, 1996, when "
        "he fell asleep driving his Hummer in Kentucky. He was in a coma for a week, and doctors "
        "fused the ankle, which ended the high-flying style for good. And the old page gave his "
        "cause of death as a condition no source used here names. The autopsy finding is below.",

        "He rebuilt himself as a ground-based heel and joined the Hart Foundation with Bret Hart, "
        "Owen Hart, the British Bulldog and Jim Neidhart in 1997. They beat Austin&rsquo;s team in "
        "the Canadian Stampede main event in Calgary on July 6, 1997. His last feud was with "
        "Goldust over Marlena, and his last televised match aired October 4, 1997. On October 5, "
        "1997, the day he was booked to face Dude Love at Badd Blood, Brian Pillman was found dead "
        "in his motel room in Bloomington, Minnesota. He was 35. The autopsy attributed his death "
        "to a heart attack caused by previously undetected atherosclerotic heart disease, the "
        "condition that had killed his father. WWE&rsquo;s documentary Brian Pillman: Loose Cannon "
        "followed in 2006 and Dark Side of the Ring told his story in 2021. His son Brian Pillman "
        "Jr. wrestles in WWE&rsquo;s NXT as Lexis King.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["IND", "WCW", "WWF"],
        promo_labels={"IND": "Stampede", "WCW": "WCW", "WWF": "WWF"},
        stats=[
            ("2&times;", "Light Heavyweight Champion"),
            ("1&times;", "NWA/WCW World Tag Champion"),
            ("1&times;", "US Tag Team Champion"),
            ("2&times;", "Stampede Tag Champion"),
            ("5.0",      "WarGames 1991, Observer"),
            ("1997",     "Last match"),
        ],
        lead=("Thirty-one documented bouts, from the first Stampede tag title in April 1987 to the "
              "final televised match in October 1997. Every title change he was part of is here, "
              "with the pay-per-view matches that defined him. This is a selected ledger, not a "
              "career count. No verified win&ndash;loss total exists, and none is published. Three "
              "rows are dated to the taping, with the air date noted. Filter by match type, tap "
              "any column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. WarGames 1991 carries the Wrestling "
                    "Observer's five-star honor. Where the rating shows a dash, no grade was "
                    "verified, so none is claimed."),
    signature=[
        dict(rating="&mdash;", event="SuperBrawl II, Milwaukee", opponent="Jushin Thunder Liger",
             stip="Light Heavyweight title, 17:00. Called ahead of its time"),
        dict(rating="5.0", event="WrestleWar 1991, Phoenix", opponent="The Four Horsemen",
             stip="WarGames. Pillman takes the beating that ends it",
             url="/factions/four-horsemen/"),
        dict(rating="&mdash;", event="Clash of the Champions XXIII, Norfolk", opponent="Ric Flair & Arn Anderson",
             stip="The Hollywood Blonds defend the tag titles", url="/wrestlers/ric-flair/"),
        dict(rating="&mdash;", event="Canadian Stampede 1997, Calgary", opponent="Austin's team",
             stip="The Hart Foundation ten-man main event", url="/tag-teams/the-hart-foundation/"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WCW Light Heavyweight"),
            ("1&times;", "NWA/WCW World Tag Team"),
            ("1&times;", "NWA US Tag Team"),
            ("2&times;", "Stampede International Tag"),
        ],
        lead=("Six reigns in three promotions, all but two of them with a partner. Dates come from "
              "the published title histories. Where a change was taped and aired later, both dates "
              "are given."),
        rows=[
            dict(ic="L", name="WCW Light Heavyweight Championship", count="2",
                 sub="The first champion: def. Richard Morton in the tournament final at Halloween "
                     "Havoc, October 27, 1991, Chattanooga; 59 days; lost to Jushin Thunder Liger "
                     "December 25, 1991 &middot; Regained from Liger at SuperBrawl II, February 29, "
                     "1992; 112 days; lost to Scotty Flamingo at Beach Blast, June 20, 1992. The "
                     "title was retired that September"),
            dict(ic="T", name="NWA and WCW World Tag Team Championships", count="1",
                 sub="With Steve Austin as the Hollywood Blonds. Def. Ricky Steamboat and Shane "
                     "Douglas at a March 2, 1993 taping in Macon, Georgia, aired March 27; 169 days. "
                     "Lost August 18, 1993 at Clash of the Champions XXIV to Arn Anderson and Paul "
                     "Roma, with Lord Steven Regal in for the injured Pillman"),
            dict(ic="U", name="NWA United States Tag Team Championship", count="1",
                 sub="With Tom Zenk. Def. the Fabulous Freebirds in the tournament final for the "
                     "revived title, taped February 12, 1990, aired February 24; 96 days; lost to "
                     "the Midnight Express at Capital Combat, May 19, 1990"),
            dict(ic="S", name="Stampede International Tag Team Championship", count="2",
                 sub="With Bruce Hart as Bad Company. Won April 5, 1987 over Ron Starr and the "
                     "Cuban Assassin; held up in October 1987; regained in November; lost to Jerry "
                     "Morrow and the Cuban Assassin in July 1988"),
            dict(ic="H", name="Halls of fame and awards", count="&mdash;",
                 sub="Stampede Wrestling Hall of Fame (1995) &middot; Wrestling Observer Rookie of "
                     "the Year 1987, Tag Team of the Year 1993, Most Underrated 1994, Feud of the "
                     "Year 1997 &middot; PWI No. 84 of the top 500 of the PWI Years (2003)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Pillman did his best work beside someone. His 1997 family stable has its own page: '
              '<a class="opp-link" href="/tag-teams/the-hart-foundation/">The Hart Foundation</a>. '
              'So does his 1993 partner&rsquo;s WCW persona: '
              '<a class="opp-link" href="/wrestlers/stunning-steve-austin/">&ldquo;Stunning&rdquo; Steve Austin</a>. '
              'And the 1995 stable: <a class="opp-link" href="/factions/four-horsemen/">the Four Horsemen</a>.'),
        cards=[
            dict(era="Stampede &middot; 1987&ndash;1988",
                 name="Bad Company",
                 members="Brian Pillman, Bruce Hart",
                 desc=("Stu Hart's son and his new pupil. They won the Stampede International "
                       "Tag Team titles in an April 5, 1987 tournament final, got them back after a "
                       "disputed hold-up that fall, and lost them in July 1988.")),
            dict(era="NWA/WCW &middot; 1990",
                 name="Pillman and the Z-Man",
                 members="Brian Pillman, Tom Zenk",
                 desc=("Two young babyfaces who won the revived US tag titles from the Fabulous "
                       "Freebirds in February 1990 and lost them to the Midnight Express at Capital "
                       "Combat 96 days later.")),
            dict(era="WCW &middot; 1992&ndash;1993",
                 name="The Hollywood Blonds",
                 members="Brian Pillman, Steve Austin",
                 desc=("Formed in late 1992. They took the NWA and WCW tag titles from Ricky "
                       "Steamboat and Shane Douglas in March 1993, beat Dos Hombres in a cage, "
                       "spoofed Ric Flair's talk show, and were the Observer's Tag Team of the Year. "
                       "The team ended October 30, 1993 when Austin turned on him.")),
            dict(era="WCW &middot; 1995&ndash;1996",
                 name="The Four Horsemen",
                 members="Ric Flair, Arn Anderson, Brian Pillman, Chris Benoit",
                 desc=("Reformed after Flair turned on Sting at Halloween Havoc on October 29, "
                       "1995. Pillman's Loose Cannon act ran inside the stable until WCW fired him "
                       "in February 1996.")),
            dict(era="WWF &middot; 1997",
                 name="The Hart Foundation",
                 members="Bret Hart, Owen Hart, British Bulldog, Jim Neidhart, Brian Pillman",
                 desc=("The anti-American stable of 1997, built around the Hart family. Pillman "
                       "was the one member not related by blood or marriage. They won the Canadian "
                       "Stampede ten-man in Calgary on July 6, 1997, and their feud with Austin was "
                       "the Observer's Feud of the Year.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five characters in eleven years, each one a response to the last.",
        cards=[
            dict(mono="FB", era="NWA/WCW &middot; 1989&ndash;1992", name="Flyin&rsquo; Brian",
                 desc=("The undersized former linebacker who flew. Light Heavyweight Champion "
                       "twice, the man pinned in WarGames 1991, and Liger's opponent at SuperBrawl "
                       "II.")),
            dict(mono="YD", era="WCW &middot; 1991", name="The Yellow Dog",
                 desc=("After losing a loser-leaves-WCW match on June 12, 1991, he came back under "
                       "a mask, billed from the kennel club. He beat Johnny B. Badd by DQ at the "
                       "Great American Bash and was reinstated as Pillman in August.")),
            dict(mono="HB", era="WCW &middot; 1992&ndash;1993", name="The Hollywood Blond",
                 desc=("The heel turn, by slapping Brad Armstrong, then the team with Steve Austin. "
                       "The Wikipedia list of his ring names includes California Brian, billed "
                       "from Hollywood.")),
            dict(mono="LC", era="WCW, ECW &middot; 1995&ndash;1996", name="The Loose Cannon",
                 desc=("A worked shoot sold so hard that his release from WCW was real. He grabbed "
                       "Bobby Heenan on live TV, walked out on Kevin Sullivan, and insulted Eric "
                       "Bischoff from an ECW ring.")),
            dict(mono="WF", era="WWF &middot; 1996&ndash;1997", name="The Hart Foundation heel",
                 desc=("With a fused ankle he could no longer fly, so he talked. The gun segment, "
                       "the Hart Foundation, the dress after SummerSlam, and the Marlena storyline "
                       "that was running when he died.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From Riverfront Stadium to the Saddledome, by way of the Hart family basement.",
        rows=[
            dict(year="1984", title="The Bengals",
                 desc="Undrafted out of Miami (Ohio), he plays six games at linebacker for his "
                      "hometown team and wins its Ed Block Courage Award."),
            dict(year="1986", title="Calgary, twice over",
                 desc="Three games and two sacks for the CFL's Calgary Stampeders, then training "
                      "under Stu Hart and a Stampede Wrestling debut in November."),
            dict(year="1987", title="Bad Company",
                 desc="Stampede International Tag Team Champion with Bruce Hart on April 5. "
                      "Observer Rookie of the Year."),
            dict(year="1989", title="Flyin' Brian",
                 desc="Leaves Stampede in March, works New Japan in April, and arrives in WCW. "
                      "Challenges Lex Luger for the US title at Halloween Havoc."),
            dict(year="1990", title="US tag champion",
                 desc="Wins the revived US tag titles with Tom Zenk; loses them to the Midnight "
                      "Express at Capital Combat on May 19."),
            dict(year="1991", title="WarGames and the first Light Heavyweight title",
                 desc="Takes the beating that ends the February WarGames, leaves as the Yellow "
                      "Dog and returns, then becomes the first WCW Light Heavyweight Champion on "
                      "October 27."),
            dict(year="1992", title="Liger, then the turn",
                 desc="Regains the title from Liger at SuperBrawl II, loses it at Beach Blast, and "
                      "turns heel in September."),
            dict(year="1993", title="The Hollywood Blonds",
                 desc="NWA and WCW tag champions with Steve Austin from March to August. Austin "
                      "turns on him on October 30."),
            dict(year="1995", title="Horseman and Loose Cannon",
                 desc="Beats Liger on the first Nitro on September 4 and joins the reformed Four "
                      "Horsemen on October 29."),
            dict(year="1996", title="Fired, crashed, signed",
                 desc="Walks out at SuperBrawl VI on February 11 and is released. ECW CyberSlam on "
                      "February 17. The car accident on April 15. Signs with the WWF on June 10. "
                      "The gun segment airs November 4."),
            dict(year="1997", title="The last year",
                 desc="Joins the Hart Foundation, wins Canadian Stampede on July 6, feuds with "
                      "Goldust, and dies October 5 in Bloomington, Minnesota, at 35."),
            dict(year="2006", title="Loose Cannon",
                 desc="WWE releases the documentary Brian Pillman: Loose Cannon."),
            dict(year="2021", title="Dark Side of the Ring",
                 desc="Vice TV opens its third season with a two-hour episode on Pillman on "
                      "May 6."),
            dict(year="2024", title="The son's first title",
                 desc="Brian Pillman Jr., wrestling as Lexis King, wins the NXT Heritage Cup on "
                      "the December 24 NXT."),
            dict(year="2026", title="Back in the game",
                 desc="Lexis King announces his father as a playable character in WWE 2K26's "
                      "Ringside Pass Season 3."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners became opponents more often than not.",
        cards=[
            dict(name="Stone Cold Steve Austin", slug="stone-cold-steve-austin",
                 desc=("Tag partner as the Hollywood Blonds in 1993, opponent at Clash XXV after "
                       "Austin turned on him, WWF ally and then target in 1996. Austin wrecked his "
                       "ankle with a chair in October and broke into his house on November 4. In "
                       "1997 the Hart Foundation's war with Austin was the Observer's Feud of the "
                       "Year.")),
            dict(name="Jushin Thunder Liger",
                 desc=("The Light Heavyweight title went from Pillman to Liger on Christmas Day "
                       "1991 and back at SuperBrawl II. Pillman beat him again on the first Monday "
                       "Nitro in 1995.")),
            dict(name="Ricky Steamboat", slug="ricky-steamboat",
                 desc=("Beat Pillman at Halloween Havoc 1992 and, with Shane Douglas, held off "
                       "Pillman and Barry Windham at Starrcade. Then Pillman and Austin took his "
                       "tag titles in March 1993 and beat his masked Dos Hombres team in a cage.")),
            dict(name="Ric Flair",
                 desc=("The Blonds' &ldquo;A Flair for the Old&rdquo; parody drew Flair back into "
                       "the ring at Clash XXIII in 1993. Two years later Pillman was helping him "
                       "rebuild the Four Horsemen.")),
            dict(name="Goldust",
                 desc=("The last feud. Pillman lost at SummerSlam 1997 and wore a dress for a "
                       "month, won Marlena's services for 30 days at Ground Zero, and was being "
                       "chased by Goldust in his final televised match.")),
            dict(name="Kevin Sullivan",
                 desc=("The booker on the other end of the strap at SuperBrawl VI. Fifty-nine "
                       "seconds, one line, and the Loose Cannon was out of WCW.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Documentaries, a book, video games, and a son in the business.",
        rows=[
            dict(when="2006", title="Brian Pillman: Loose Cannon", kind="Film",
                 desc="WWE's documentary, released on DVD September 26, 2006. It covers the "
                      "Bengals, the Hart training, the Blonds, the Loose Cannon, the car accident "
                      "and his death."),
            dict(when="2017", title="Crazy Like a Fox", kind="Book",
                 desc="The Definitive Chronicle of Brian Pillman 20 Years Later, published "
                      "November 5, 2017."),
            dict(when="2021", title="Dark Side of the Ring", kind="TV",
                 desc="The Vice TV season 3 premiere on May 6, 2021, a two-hour episode on "
                      "Pillman's life and death."),
            dict(when="1994&ndash;2026", title="Video games", kind="Game",
                 desc="WCW SuperBrawl Wrestling, Legends of Wrestling, Legends of Wrestling II, "
                      "Showdown: Legends of Wrestling, WWE '13, WWE 2K16, WWE 2K17, and WWE 2K26 "
                      "via Ringside Pass Season 3."),
            dict(when="2018&ndash;", title="Brian Pillman Jr. / Lexis King", kind="Family",
                 desc="His son, born September 9, 1993, wrestled in MLW and AEW, joined WWE's NXT "
                      "in 2023 as Lexis King, and won the NXT Heritage Cup in December 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and honors, each with a source.",
        stats=[
            ("1st", "WCW Light Heavyweight Champion"),
            ("5.0", "WarGames 1991, Observer"),
            ("1993", "Observer Tag Team of the Year"),
        ],
        rows=[
            dict(name="The first WCW Light Heavyweight Champion",
                 sub="Beat Richard Morton in the tournament final at Halloween Havoc, October 27, "
                     "1991. Two reigns before the title was retired in September 1992."),
            dict(name="A Wrestling Observer five-star match",
                 sub="WarGames at WrestleWar, February 24, 1991. Pillman's side lost."),
            dict(name="NFL to CFL to wrestling",
                 sub="Six games for the 1984 Bengals, the team's Ed Block Courage Award, three "
                     "games for the 1986 Calgary Stampeders, and a Stampede Wrestling debut the "
                     "same year."),
            dict(name="Observer Tag Team of the Year, 1993",
                 sub="With Steve Austin as the Hollywood Blonds."),
            dict(name="Observer Feud of the Year, 1997",
                 sub="Against Stone Cold Steve Austin, during the Hart Foundation's run."),
            dict(name="Observer Rookie of the Year, 1987, and Most Underrated, 1994",
                 sub="Bookends of his rise in Stampede and WCW."),
            dict(name="Stampede Wrestling Hall of Fame, 1995",
                 sub="The promotion where Stu Hart trained him."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The old "
                  "page's 398-287 record was a placeholder and has been removed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/brian-pillman"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Brian_Pillman"),
        dict(k="Wikipedia", v="The Hollywood Blonds", href="https://en.wikipedia.org/wiki/The_Hollywood_Blonds"),
        dict(k="Pro Football Archives", v="Bengals, Bills and Stampeders record",
             href="https://www.profootballarchives.com/players/p/pill00600.html"),
        dict(k="PWTorch", v="The 1997 report on his death",
             href="https://www.pwtorch.com/artman2/publish/Torch_Flashbacks_19/article_992.shtml"),
        dict(k="POST Wrestling", v="On the 2006 Loose Cannon documentary",
             href="https://www.postwrestling.com/2021/03/30/rewind-a-wai-83-brian-pillman-loose-cannon-2006/"),
        dict(k="WWE.com", v="Lexis King wins the Heritage Cup, December 24, 2024",
             href="https://www.wwe.com/shows/wwenxt/2024-12-24/article/results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/brian-pillman.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Brian Pillman die?",
            a="He was found dead in his motel room in Bloomington, Minnesota, on <b>October 5, "
              "1997</b>, the day he was booked to face Dude Love at the WWF&rsquo;s Badd Blood "
              "pay-per-view. He was 35. The autopsy attributed his death to a heart attack caused "
              "by previously undetected atherosclerotic heart disease, the same condition that "
              "had killed his father. The Torch reported that no drugs were found at a level that "
              "would have caused his death.",
            q_ld="How did Brian Pillman die?",
            a_ld="Brian Pillman was found dead in his motel room in Bloomington, Minnesota, on "
                 "October 5, 1997, the day of the WWF Badd Blood pay-per-view. He was 35. The "
                 "autopsy attributed his death to a heart attack caused by previously undetected "
                 "atherosclerotic heart disease, which had also killed his father."),
        dict(
            q="What was the Loose Cannon?",
            a="The character Pillman played in WCW from 1995, then in ECW and the WWF. It was a "
              "worked shoot: scripted behavior presented as real, so that fans and even other "
              "wrestlers could not tell what was planned. He grabbed Bobby Heenan on live TV in "
              "January 1996, walked out of a strap match at SuperBrawl VI saying &ldquo;I respect "
              "you, booker man,&rdquo; and insulted Eric Bischoff from the ring at ECW CyberSlam.",
            q_ld="What was Brian Pillman's Loose Cannon character?",
            a_ld="The Loose Cannon was Brian Pillman's worked-shoot character in WCW, ECW and the "
                 "WWF from 1995 to 1997. He behaved unpredictably in ways presented as real, "
                 "including a walk-out at WCW SuperBrawl VI in February 1996 and an in-ring tirade "
                 "against Eric Bischoff at ECW CyberSlam."),
        dict(
            q="Was Brian Pillman's WCW firing real?",
            a="The firing was part of the story, but the release was real. Eric Bischoff fired "
              "him the day after SuperBrawl VI in February 1996, and SEScoops reports that "
              "Pillman had talked Bischoff into a legitimate release to sell the angle. That "
              "left him a free agent, and he signed with the WWF on June 10, 1996.",
            q_ld="Was Brian Pillman's WCW firing real?",
            a_ld="Eric Bischoff fired Brian Pillman the day after SuperBrawl VI in February 1996 as "
                 "part of a worked-shoot storyline, but Pillman had convinced Bischoff to give him "
                 "a legitimate release. He signed with the WWF on June 10, 1996."),
        dict(
            q="What happened in the &ldquo;Pillman&rsquo;s got a gun&rdquo; segment?",
            a="On the <b>November 4, 1996</b> Raw, Kevin Kelly was interviewing Pillman live at his "
              "home in Walton, Kentucky, when Steve Austin attacked his friends outside and broke "
              "in. Pillman pulled a pistol, and the satellite feed cut out. The WWF and Pillman "
              "later apologized for it. It happened in 1996, not 1997 as some recaps say.",
            q_ld="What happened in the Pillman's got a gun segment?",
            a_ld="On WWF Raw on November 4, 1996, Steve Austin broke into Brian Pillman's home in "
                 "Walton, Kentucky, during a live interview. Pillman pulled a pistol and the feed "
                 "cut out. The WWF and Pillman later apologized for the segment."),
        dict(
            q="Who were the Hollywood Blonds?",
            a="Brian Pillman and Steve Austin in WCW, 1992 to 1993. They won the NWA and WCW World "
              "Tag Team Championships from Ricky Steamboat and Shane Douglas at a March 2, 1993 "
              "taping that aired March 27, held them 169 days, and were the Wrestling "
              "Observer&rsquo;s Tag Team of the Year. Austin turned on Pillman on October 30, "
              "1993.",
            q_ld="Who were the Hollywood Blonds?",
            a_ld="The Hollywood Blonds were Brian Pillman and Steve Austin in WCW. They won the NWA "
                 "and WCW World Tag Team Championships from Ricky Steamboat and Shane Douglas in "
                 "March 1993, held them for 169 days, and were named the Wrestling Observer's Tag "
                 "Team of the Year for 1993."),
        dict(
            q="What championships did Brian Pillman win?",
            a="Six reigns: the <b>WCW Light Heavyweight Championship</b> twice (he was the first "
              "champion, in 1991), the NWA and WCW World Tag Team Championships once with Steve "
              "Austin, the NWA United States Tag Team Championship once with Tom Zenk, and the "
              "Stampede International Tag Team Championship twice with Bruce Hart. He is also in "
              "the Stampede Wrestling Hall of Fame (1995).",
            q_ld="What championships did Brian Pillman win?",
            a_ld="Brian Pillman won the WCW Light Heavyweight Championship twice, the NWA and WCW "
                 "World Tag Team Championships once with Steve Austin, the NWA United States Tag "
                 "Team Championship once with Tom Zenk, and the Stampede International Tag Team "
                 "Championship twice with Bruce Hart."),
        dict(
            q="Did Brian Pillman play in the NFL?",
            a="Yes. After an All-American career at Miami University in Ohio, he went undrafted "
              "and signed with the <b>Cincinnati Bengals</b>, playing six games at linebacker in "
              "1984 and winning the team&rsquo;s Ed Block Courage Award. He spent the 1985 "
              "preseason with the Buffalo Bills and played three games for the CFL&rsquo;s Calgary "
              "Stampeders in 1986.",
            q_ld="Did Brian Pillman play in the NFL?",
            a_ld="Yes. Brian Pillman played six games at linebacker for the Cincinnati Bengals in "
                 "1984 and won the team's Ed Block Courage Award. He was in the Buffalo Bills' 1985 "
                 "preseason and played three games for the CFL's Calgary Stampeders in 1986."),
        dict(
            q="How did the 1996 car accident change his career?",
            a="On April 15, 1996, he fell asleep driving his Hummer in Kentucky. It flipped, and "
              "he was thrown about 40 feet. He spent a week in a coma with facial fractures and a "
              "shattered ankle that doctors fused. Flyin&rsquo; Brian could no longer fly, so the "
              "WWF version of Pillman worked on the ground and on the microphone.",
            q_ld="How did the 1996 car accident affect Brian Pillman?",
            a_ld="On April 15, 1996, Brian Pillman crashed his Hummer in Kentucky after falling "
                 "asleep at the wheel. He spent a week in a coma and his shattered ankle was fused, "
                 "which ended his high-flying style."),
        dict(
            q="Is there a Brian Pillman documentary?",
            a="Two. WWE released <b>Brian Pillman: Loose Cannon</b> on DVD in 2006, and Vice "
              "TV&rsquo;s <b>Dark Side of the Ring</b> opened its third season with a two-hour "
              "episode on him on May 6, 2021. The book Crazy Like a Fox came out in 2017.",
            q_ld="Is there a Brian Pillman documentary?",
            a_ld="Yes. WWE released Brian Pillman: Loose Cannon in 2006, and Vice TV's Dark Side "
                 "of the Ring premiered a two-hour episode on him on May 6, 2021."),
        dict(
            q="Is Brian Pillman&rsquo;s son a wrestler?",
            a="Yes. Brian Pillman Jr., born September 9, 1993, wrestled in MLW and AEW before "
              "joining WWE&rsquo;s NXT in 2023 as <b>Lexis King</b>. He won the NXT Heritage Cup "
              "on the December 24, 2024 NXT. In 2026 he announced his father as a playable "
              "character in WWE 2K26.",
            q_ld="Is Brian Pillman's son a wrestler?",
            a_ld="Yes. Brian Pillman Jr. wrestles in WWE's NXT as Lexis King. He previously worked "
                 "in MLW and AEW, and won the NXT Heritage Cup on December 24, 2024."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Brian William Pillman"),
        dict(label="Born", value="May 22, 1962", sub="Cincinnati, Ohio"),
        dict(label="Died", value="October 5, 1997", sub="Bloomington, Minnesota &middot; age 35"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="billed; 5&#8242;10&#8243; in football listings &#9873;"),
        dict(label="Weight", value="227 lb", sub="103 kg &middot; billed"),
        dict(label="Debut", value="November 1986", sub="Stampede Wrestling"),
        dict(label="Trained by", value="Stu Hart", sub="and his sons, Calgary"),
        dict(label="Football", value="Bengals 1984", sub="Bills 1985 preseason &middot; Stampeders 1986"),
        dict(label="Last TV match", value="October 4, 1997", sub="W by DQ vs The Patriot, taped September 23"),
        dict(label="Signature", value="Air Pillman &middot; Tornado DDT"),
        dict(label="Family", value="Son Brian Pillman Jr.", sub="WWE NXT as Lexis King"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1962-05-22",
    bornplace="Cincinnati, Ohio, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=103,
    ld=dict(
        alternateName=["Brian William Pillman", "Flyin' Brian", "Yellow Dog", "California Brian",
                       "The Loose Cannon"],
        award=["WCW Light Heavyweight Championship (2 reigns, 1991-1992)",
               "NWA and WCW World Tag Team Championships (1 reign, with Steve Austin, 1993)",
               "NWA United States Tag Team Championship (1 reign, with Tom Zenk, 1990)",
               "Stampede International Tag Team Championship (2 reigns, with Bruce Hart)",
               "Stampede Wrestling Hall of Fame (1995)",
               "Wrestling Observer Tag Team of the Year (1993)"],
        knowsAbout=["Professional wrestling", "WCW", "WWF", "ECW", "Stampede Wrestling",
                    "American football"],
        description="Brian Pillman (May 22, 1962 - October 5, 1997) was an American professional "
                    "wrestler and football player from Cincinnati. He played linebacker for the "
                    "1984 Cincinnati Bengals, trained under Stu Hart, and in WCW became the first "
                    "WCW Light Heavyweight Champion and won the NWA and WCW World Tag Team "
                    "Championships with Steve Austin as the Hollywood Blonds. His Loose Cannon "
                    "character blurred work and shoot in WCW, ECW and the WWF, where he joined the "
                    "Hart Foundation in 1997. He died of heart disease on October 5, 1997, at 35.",
        sameAs=["https://en.wikipedia.org/wiki/Brian_Pillman",
                "https://www.wwe.com/superstars/brian-pillman"],
    ),
)
