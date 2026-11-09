# -*- coding: utf-8 -*-
"""The Honky Tonk Man - dossier data.

Compiled November 9, 2026, from data/honky-tonk-man.md (every fact there carries a
URL or names the in-repo data file it was cross-checked against). New page; there
was no old Wrestle Lore page to harvest. He is a legend, retired from the ring in
2019, and as last reported (April 12, 2025) under a WWE Legends contract. No 2026
news item was found in searches run on November 9, 2026.

Deliberate omissions:
  * No career win-loss total. None was published by a source opened.
  * No Signature section. No star rating for any of his matches was verified.
  * No walk-out band. "Cool, Cocky, Bad" is verified as his theme, and WWE.com
    confirms he sang it, but the writing credits and an official streaming link
    were not confirmed in an opened source.
  * No social links. No official X or Instagram account was verified.
  * WrestleMania IV (vs Brutus Beefcake) and Halloween Havoc 1994 (vs Johnny B.
    Badd) are in the prose, not the table: the WM IV official result and the
    Havoc day were not confirmed.
  * No TNA run was found, so none is mentioned.
"""

ROWS = [
    # ---- Territories
    dict(result="W", date="1986-06-20", promo="IND", landmark=True,
         event="Stampede Wrestling, Calgary", opponent="Bad News Allen",
         stip="Title change; vacated when he left for the WWF",
         title="Stampede North American Heavyweight"),
    # ---- WWF, first run
    dict(result="W", date="1986-09-28", promo="WWF",
         event="Wrestling Challenge", opponent="Terry Gibbs",
         stip="Televised WWF debut", title=""),
    dict(result="W", date="1986-10-08", promo="WWF",
         event="House show, Warren, Ohio", opponent="Randy Savage",
         stip="Disqualification; his WWF house show debut", title=""),
    dict(result="W", date="1987-03-29", promo="WWF", landmark=True,
         event="WrestleMania III", opponent="Jake Roberts",
         stip="Pinfall, 7:04, feet on the ropes after Jimmy Hart pulled Roberts' legs", title=""),
    dict(result="W", date="1987-06-02", promo="WWF", landmark=True,
         event="Superstars taping, Buffalo", opponent="Ricky Steamboat",
         stip="Reversed an inside cradle and held the ropes; aired June 13",
         title="Intercontinental Championship"),
    dict(result="L", date="1988-02-05", promo="WWF",
         event="The Main Event I", opponent="Randy Savage",
         stip="Countout; title retained", title="Intercontinental Championship"),
    dict(result="L", date="1988-08-29", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Ultimate Warrior",
         stip="Pinned in 31 seconds after his open challenge; ends the 454-day reign",
         title="Intercontinental Championship"),
    dict(result="L", date="1988-12-07", promo="WWF",
         event="Saturday Night's Main Event XIX", opponent="Ultimate Warrior",
         stip="Rematch; Warrior retains", title="Intercontinental Championship"),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="The Hart Foundation",
         stip="With Greg Valentine, Jimmy Hart in their corner", title=""),
    dict(result="L", date="1989-08-28", promo="WWF",
         event="SummerSlam", opponent="Dusty Rhodes",
         stip="Pinned after the Bionic Elbow", title=""),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag", landmark=True,
         event="Survivor Series", opponent="Dusty Rhodes' Dream Team",
         stip="Million Dollar Team with Ted DiBiase, Greg Valentine and the debuting Undertaker",
         title=""),
    dict(result="L", date="1990-12-01", promo="WWF", type="tag",
         event="WWF", opponent="The Hart Foundation",
         stip="Rhythm and Blues title challenge", title="WWF Tag Team Championship"),
    # ---- Independents
    dict(result="D", date="1991-02-19", promo="IND",
         event="United Wrestling Alliance", opponent="Greg Valentine",
         stip="Double disqualification, weeks after both left the WWF", title=""),
    dict(result="L", date="1991-05-18", promo="IND",
         event="TWA Spring Spectacular 2", opponent="Jerry Lawler",
         stip="Disqualification, against his cousin", title=""),
    dict(result="L", date="1992-06-28", promo="IND",
         event="Independent", opponent="Don Muraco",
         stip="Singles", title=""),
    dict(result="L", date="1993-11-11", promo="IND",
         event="USWA", opponent="Jeff Jarrett",
         stip="Disqualification", title=""),
    # ---- WCW
    dict(result="W", date="1994-08-05", promo="WCW",
         event="WCW Worldwide", opponent="Terry Taylor",
         stip="WCW debut", title=""),
    dict(result="L", date="1994-10-28", promo="WCW",
         event="House show, Tampa", opponent="Johnny B. Badd",
         stip="His first WCW loss", title=""),
    # ---- WWF / WWE, later appearances
    dict(result="L", date="1998-01-18", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1998 Rumble field",
         stip="Eliminated by Vader", title=""),
    dict(result="W", date="1998-06-26", promo="IND", type="tag",
         event="NWC, Sacramento", opponent="Jake Roberts & Koko B. Ware",
         stip="Rhythm and Blues reunite with Greg Valentine", title=""),
    dict(result="L", date="2001-01-21", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2001 Rumble field",
         stip="Entered No. 12, sang, took Kane's guitar shot and went out after 1:16", title=""),
    dict(result="W", date="2008-10-26", promo="WWE",
         event="Cyber Sunday", opponent="Santino Marella",
         stip="Disqualification; picked by the fan vote", title=""),
    dict(result="W", date="2019-07-28", promo="IND", type="tag", landmark=True,
         event="HOW FortuneBaynia II, Tower, Minnesota", opponent="David Arquette, RJ City & The System",
         stip="With Greg Valentine and Colt Cabana; the last match Wikipedia records", title=""),
]

DATA = dict(
    slug="honky-tonk-man",
    name="The Honky Tonk Man",
    realname="Roy Wayne Farris",
    epithet="The 454-Day Champion",
    hook="Record, Titles & the 454 Days",
    art="honky-tonk-man",

    meta_desc=("The Honky Tonk Man: Memphis tag champion, Stampede North American champion, "
               "the Elvis-styled heel who beat Ricky Steamboat for the Intercontinental title "
               "in June 1987 and held it 454 days, Rhythm and Blues with Greg Valentine, 2019 "
               "Hall of Famer. Full sourced record and career."),
    og_desc=("The Honky Tonk Man: WrestleMania III, the 454-day Intercontinental reign, the "
             "31-second loss to the Ultimate Warrior, Rhythm and Blues, the pink Cadillac and "
             "the 2001 Rumble guitar shot, all sourced."),
    tw_desc="The Honky Tonk Man: a heel nobody wanted to cheer held the Intercontinental title for 454 days, a record that stood 35 years.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;1&#8243;",
    weight_lb="243",
    vitals_tagline="Cool, cocky, bad",
    support_note="Merch &middot; Profile &middot; Watch",
    sp_items=[
        dict(ic="HT", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/honky-tonk-man"),
        dict(ic="HOF", title="Hall of Fame 2019", sub="WWE.com announcement", tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/honky-tonk-man-wwe-hall-of-fame-2019-inductee"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2019 &middot; 454-day Intercontinental champion &middot; the heel who sang his own song",
    hero_tag="Bolivar, Tennessee &middot; billed from Memphis &middot; <em>Memphis &middot; Stampede "
             "&middot; WWF &middot; WCW &middot; 1977&ndash;2019 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer, WWE Legend",
    now_tail=(" &middot; out of the ring since 2019; signed his third straight WWE Legends contract "
              "in April 2025, as last reported"),
    hstats=[
        dict(value="454",  x=False, label="Day IC Reign"),
        dict(value="35",   x=False, label="Years the Record Stood"),
        dict(value="31",   x=False, label="Second Title Loss"),
        dict(value="2019", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Memphis schoolteacher to the longest Intercontinental reign of the 20th century",
    vlabel="Est. 1977 &middot; Bolivar, Tennessee",
    mono="HT",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>The Honky Tonk Man</b> held the WWF Intercontinental Championship for 454 days "
        "while almost everyone in the building wanted him to lose it. He beat Ricky Steamboat "
        "for the belt at a Superstars taping in Buffalo on June 2, 1987, reversing an inside "
        "cradle and grabbing the ropes. He kept it through countouts, disqualifications and "
        "Jimmy Hart's megaphone until the first SummerSlam on August 29, 1988. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">454</span>'
        '<span class="pull-cap">days as Intercontinental champion, June 1987 to August 1988, the longest reign until Gunther passed it in 2023</span></span>'
        "That night he refused to hear who his replacement challenger was and told Howard "
        "Finkel to send out anyone. The Ultimate Warrior pinned him in 31 seconds. The record "
        "stood for 35 years, until Gunther tied it on September 7, 2023 and passed it at 455 "
        "days.",

        "He was born Roy Wayne Farris in Bolivar, Tennessee, on January 25, 1953. He earned an "
        "education degree at the University of Memphis and taught high school and coached "
        "football before college weightlifting friends pulled him into wrestling. Herb Welch "
        "trained him, and he debuted in 1977 in Malden, Missouri, beside Koko B. Ware. He is a "
        "cousin of Jerry Lawler. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">AWA Southern Tag Team Championship reigns in Memphis, three with Larry Latham as the Blond Bombers</span></span>'
        "In Memphis he worked as &ldquo;Dynamite&rdquo; Wayne Farris and won the Southern tag "
        "titles with Larry Latham. In Calgary, Stampede Wrestling turned him into Honky Tonk "
        "Wayne, and on June 20, 1986 he beat Bad News Allen for the Stampede North American "
        "title.",

        "The WWF signed him in July 1986 and presented him as an Elvis-styled rocker with "
        "sideburns, a guitar and an entrance song he sang himself. Hulk Hogan endorsed him. "
        "Fans booed anyway, so he turned heel in November 1986 with Jimmy Hart as his manager. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7:04</span>'
        '<span class="pull-cap">his WrestleMania III win over Jake Roberts, feet on the ropes, March 29, 1987</span></span>'
        "He hit Jake Roberts with a guitar on The Snake Pit and beat him at WrestleMania III "
        "with his feet on the ropes. Nine weeks later he was champion. After the Warrior took "
        "the belt he teamed with Greg Valentine as Rhythm and Blues, arriving at WrestleMania "
        "VI in a pink Cadillac driven by a then-unknown Diamond Dallas Page. He left the WWF "
        "in January 1991.",

        "He spent the 1990s moving between promotions. WCW used him in 1994 and let him go "
        "at Starrcade. He came back to the WWF as a commentator in December 1996 and managed "
        "Billy Gunn as Rockabilly in 1997, until Gunn broke a guitar over him and formed the "
        "New Age Outlaws. On January 21, 2001 he entered the Royal Rumble at No. 12, started "
        "singing &ldquo;Cool, Cocky, Bad,&rdquo; and lasted 1:16 before Kane hit him with a "
        "guitar and threw him out. He turned down a Hall of Fame offer in 2010. He accepted "
        "in 2019, and Jimmy Hart inducted him on April 6 in Brooklyn.",

        "He retired from the ring in 2019. In August 2022 he posted that he was preparing for "
        "one more match, but none was announced. On April 12, 2025 Fightful reported that he "
        "had signed his third straight WWE Legends contract. No 2026 news about him was found "
        "as of November 9, 2026. He has lived in Gilbert, Arizona, since June 1993.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WCW", "WWE"],
        promo_labels={"IND": "Territories &amp; indies", "WWF": "WWF", "WCW": "WCW", "WWE": "WWE"},
        stats=[
            ("454",      "Day IC reign"),
            ("1&times;", "Intercontinental title"),
            ("0:31",     "SummerSlam 1988 loss"),
            ("1987",     "WrestleMania III win"),
            ("No. 12",   "2001 Rumble entry"),
            ("2019",     "Retired"),
        ],
        lead=("Twenty-three documented bouts and title changes from 1986 to 2019, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. WrestleMania IV against Brutus Beefcake is in the prose, not the "
              "table, because its official result was not confirmed. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "Intercontinental"),
            ("454",      "Days in that one reign"),
            ("2019",     "Hall of Fame"),
        ],
        lead=("He never held a world title. He held the second belt longer than anyone in the "
              "20th century, and a long list of territory and independent belts around it."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="Won from Ricky Steamboat at a Superstars taping in Buffalo, June 2, 1987 "
                     "(aired June 13) &middot; <b>454 days</b> &middot; lost to the Ultimate "
                     "Warrior at SummerSlam, August 29, 1988 &middot; the longest reign until "
                     "Gunther passed it in September 2023"),
            dict(ic="NA", name="Stampede North American Heavyweight Championship", count="1",
                 sub="Beat Bad News Allen June 20, 1986 &middot; vacated when he left for the WWF"),
            dict(ic="ST", name="Stampede International Tag Team Championship", count="3",
                 sub="Twice with Ron Starr (1985 and 1986) &middot; once with The Cuban Assassin"),
            dict(ic="AS", name="AWA Southern Tag Team Championship", count="4",
                 sub="Memphis &middot; three with Larry Latham as the Blond Bombers &middot; one "
                     "with Tojo Yamamoto"),
            dict(ic="MA", name="NWA Mid-America Tag Team Championship", count="3",
                 sub="With Larry Latham"),
            dict(ic="TN", name="MSWA Tennessee Heavyweight Championship", count="1",
                 sub="Mid-South Wrestling Association"),
            dict(ic="NS", name="NSWA Tag Team Championship", count="1",
                 sub="With Greg Valentine, a Rhythm and Blues reunion"),
            dict(ic="IN", name="Independent heavyweight titles", count="8",
                 sub="BTW, HWF, ICW, IWA, RME, UWA, and two different UCW titles, one reign each"),
            dict(ic="CAC", name="Cauliflower Alley Club Men's Wrestling Award", count="1",
                 sub="2011"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2019 &middot; announced February 26 &middot; inducted by Jimmy Hart "
                     "April 6, 2019, Barclays Center, Brooklyn &middot; he had turned down an "
                     "offer in 2010"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He did his best work with a partner or a manager beside him.",
        cards=[
            dict(era="Memphis &middot; late 1970s&ndash;early 1980s",
                 name="The Blond Bombers",
                 members="Wayne Farris, Larry Latham; managed by Sgt. Danny Davis",
                 desc="Put together by Jerry Brisco in Florida. Three AWA Southern and three NWA "
                      "Mid-America tag title reigns, and a feud with Jerry Lawler and Bill Dundee "
                      "remembered for the Tupelo Concession Stand Brawl."),
            dict(era="WWF &middot; 1986&ndash;1991",
                 name="Jimmy Hart's stable",
                 members="Managed by Jimmy Hart, beside The Hart Foundation",
                 desc="Hart became his manager at the November 1986 heel turn. He pulled Jake "
                      "Roberts' legs at WrestleMania III and knocked out the referee with his "
                      "megaphone at WrestleMania IV. He inducted Honky into the Hall of Fame in "
                      "2019."),
            dict(era="WWF &middot; 1988&ndash;1990",
                 name="Rhythm and Blues",
                 members="The Honky Tonk Man, Greg Valentine; managed by Jimmy Hart",
                 desc="First billed as Double Trouble. They lost to The Hart Foundation at "
                      "WrestleMania V, rode in a pink Cadillac at WrestleMania VI, and challenged "
                      "for the tag titles through 1990. They reunited in 1998 and in 2019."),
            dict(era="WWF &middot; 1997",
                 name="Rockabilly",
                 members="Manager of Billy Gunn",
                 desc="He dressed Gunn as his rock and roll protégé from April 1997. In October "
                      "Gunn broke a guitar over him and became half of the New Age Outlaws with "
                      "Road Dogg."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One voice and one guitar, renamed as he moved north and then east.",
        cards=[
            dict(mono="WF", era="Memphis &middot; 1977&ndash;1982", name="&ldquo;Dynamite&rdquo; Wayne Farris",
                 desc="A jobber in Memphis and on the Gulf Coast at first, then one half of the "
                      "Blond Bombers with Larry Latham."),
            dict(mono="HW", era="Stampede &middot; 1982&ndash;1986", name="Honky Tonk Wayne",
                 desc="The rock and roll character was born in Calgary. He won the Stampede North "
                      "American title and three International tag title reigns."),
            dict(mono="HT", era="WWF &middot; 1986&ndash;1991", name="The Honky Tonk Man",
                 desc="Sideburns, a guitar and a song he sang himself. A babyface for four months, "
                      "then the heel who held the Intercontinental title for 454 days."),
            dict(mono="RB", era="WWF &middot; 1988&ndash;1990", name="Rhythm and Blues",
                 desc="The tag act with Greg Valentine, who dyed his hair black and picked up a "
                      "guitar of his own."),
            dict(mono="RK", era="WWF &middot; 1996&ndash;1998", name="The commentator and manager",
                 desc="Back on Raw from December 1996, then the manager who created Rockabilly."),
            dict(mono="LG", era="2001&ndash;present", name="The legend",
                 desc="Royal Rumble and Cyber Sunday cameos, independent dates until 2019, the "
                      "Hall of Fame, and WWE Legends contracts."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Schoolteacher to Intercontinental champion to Hall of Famer.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="Trained by Herb Welch, he debuts in Malden, Missouri, beside Koko B. Ware."),
            dict(year="1978", title="Memphis",
                 desc="Joins Memphis Wrestling as &ldquo;Dynamite&rdquo; Wayne Farris and forms the "
                      "Blond Bombers with Larry Latham."),
            dict(year="1982", title="Stampede",
                 desc="Debuts in Calgary, where the Honky Tonk Wayne character is created."),
            dict(year="1986", title="North American champion, then the WWF",
                 desc="Beats Bad News Allen for the Stampede title on June 20, joins the WWF in July, "
                      "debuts on TV on September 28 and turns heel with Jimmy Hart in November."),
            dict(year="1987", title="WrestleMania III and the title",
                 desc="Beats Jake Roberts at WrestleMania III on March 29 and Ricky Steamboat for the "
                      "Intercontinental title on June 2."),
            dict(year="1988", title="454 days end in 31 seconds",
                 desc="Survives Randy Savage at The Main Event and Brutus Beefcake at WrestleMania IV, "
                      "then loses to the Ultimate Warrior at SummerSlam on August 29."),
            dict(year="1989", title="Rhythm and Blues",
                 desc="Loses to The Hart Foundation with Greg Valentine at WrestleMania V on April 2 "
                      "and to Dusty Rhodes at SummerSlam."),
            dict(year="1990", title="The pink Cadillac",
                 desc="WrestleMania VI entrance with Diamond Dallas Page at the wheel; on the Million "
                      "Dollar Team the night The Undertaker debuts at Survivor Series."),
            dict(year="1991", title="Out of the WWF",
                 desc="Leaves in January and works the UWF, TWA and USWA."),
            dict(year="1994", title="WCW",
                 desc="Debuts on August 5 against Terry Taylor, draws with Johnny B. Badd at "
                      "Halloween Havoc, and is gone by Starrcade."),
            dict(year="1996", title="Back in the WWF",
                 desc="Returns as a color commentator at a Raw taping in Tampa on December 17."),
            dict(year="1997", title="Rockabilly",
                 desc="Manages Billy Gunn from April until Gunn turns on him in October."),
            dict(year="2001", title="Royal Rumble",
                 desc="Enters at No. 12 on January 21 and lasts 1:16 before Kane's guitar shot."),
            dict(year="2008", title="Cyber Sunday",
                 desc="Wins the fan vote and beats Santino Marella by disqualification on October 26."),
            dict(year="2019", title="Hall of Fame and retirement",
                 desc="Inducted by Jimmy Hart on April 6; wrestles beside Greg Valentine on July 28 and "
                      "retires that year."),
            dict(year="2023", title="The record falls",
                 desc="Gunther ties the 454-day mark on September 7 and passes it at 455 days."),
            dict(year="2025", title="Legends contract",
                 desc="Signs his third straight WWE Legends deal, reported April 12."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who tried to take the guitar away.",
        cards=[
            dict(name="Jake Roberts",
                 desc="The guitar shot on The Snake Pit set up WrestleMania III, where Honky won "
                      "with his feet on the ropes. Roberts says it started his painkiller use. "
                      "Honky disputes that and blames Mick Foley's book for the story."),
            dict(name="Ricky Steamboat",
                 desc="Lost the Intercontinental title to Honky on June 2, 1987, then chased it "
                      "through rematches Honky escaped by countout and disqualification."),
            dict(name="Randy Savage",
                 desc="Honky's house show debut was a disqualification win over Savage. As champion "
                      "he faced him on Saturday Night's Main Event XII and lost by countout at The "
                      "Main Event in February 1988, keeping the belt both times."),
            dict(name="Ultimate Warrior",
                 desc="Answered the open challenge at SummerSlam 1988 and won the title in 31 "
                      "seconds. Warrior beat him again in the December 1988 rematch."),
            dict(name="The Hart Foundation",
                 desc="Beat Rhythm and Blues at WrestleMania V and turned back their tag title "
                      "challenges through 1990."),
            dict(name="Billy Gunn",
                 desc="His Rockabilly protégé in 1997, until Gunn broke a guitar over him and left "
                      "to form the New Age Outlaws."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="The song outlived the reign.",
        rows=[
            dict(when="1987&ndash;", title="Cool, Cocky, Bad", kind="Music",
                 desc="His entrance theme, which he sang himself."),
            dict(when="1990", title="Hunka Hunka Honky Love", kind="Music",
                 desc="Debuted with Greg Valentine at WrestleMania VI, until the Bushwhackers broke "
                      "the guitars."),
            dict(when="1989", title="WWF Superstars", kind="Game",
                 desc="Playable in the arcade game."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="WWE All Stars (free download), WWE 2K15 (DLC), WWE 2K16 (earned in game) and WWE "
                      "2K26 (Ringside Pass tier 8)."),
            dict(when="TV", title="Lucha Underground", kind="TV",
                 desc="Season 3 cameo as a prison warden. He also appeared as a witness on Judge "
                      "Jeanine Pirro in 2010."),
            dict(when="2025", title="Midnight Massacre", kind="Film",
                 desc="Plays Cato. He also appears in the film Executive Ranks and in Insane Clown "
                      "Posse's &ldquo;How Many Times&rdquo; video."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("454", "Day IC reign"),
            ("35",  "Years as the record"),
            ("31",  "Seconds to lose it"),
        ],
        rows=[
            dict(name="The longest Intercontinental reign for 35 years",
                 sub="454 days, June 2, 1987 to August 29, 1988, until Gunther tied it on September "
                     "7, 2023 and passed it at 455 days."),
            dict(name="One of the shortest title losses in company history",
                 sub="31 seconds against the Ultimate Warrior at the first SummerSlam."),
            dict(name="Won at WrestleMania III",
                 sub="Over Jake Roberts, March 29, 1987, before a WWF-claimed 93,173 at the Pontiac "
                     "Silverdome."),
            dict(name="On the team that debuted The Undertaker",
                 sub="Ted DiBiase's Million Dollar Team, Survivor Series, November 22, 1990."),
            dict(name="Sang his own entrance music",
                 sub="&ldquo;Cool, Cocky, Bad,&rdquo; which he was still singing in the 2001 Royal Rumble."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The "
                  "Intercontinental reign is 454 days by arithmetic from June 2, 1987; WWE's own "
                  "count has been reported as 453."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/honky-tonk-man"),
        dict(k="WWE.com", v="Hall of Fame 2019 announcement",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/honky-tonk-man-wwe-hall-of-fame-2019-inductee"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/The_Honky_Tonk_Man"),
        dict(k="Wikipedia", v="Rhythm and Blues", href="https://en.wikipedia.org/wiki/Rhythm_and_Blues_(professional_wrestling)"),
        dict(k="Wikipedia", v="SummerSlam 1988", href="https://en.wikipedia.org/wiki/SummerSlam_(1988)"),
        dict(k="Wikipedia", v="Royal Rumble 2001", href="https://en.wikipedia.org/wiki/Royal_Rumble_(2001)"),
        dict(k="Fightful", v="Third WWE Legends deal, April 12, 2025",
             href="https://fightful.com/wrestling/honky-tonk-man-agrees-new-legends-deal-wwe"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/honky-tonk-man.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How long was the Honky Tonk Man's Intercontinental title reign?",
            a="454 days, from June 2, 1987 to August 29, 1988. It was the longest Intercontinental "
              "reign in history until Gunther tied it on September 7, 2023 and passed it at 455 "
              "days. WWE's own count has been reported as 453.",
            q_ld="How long was the Honky Tonk Man's Intercontinental Championship reign?",
            a_ld="The Honky Tonk Man held the WWF Intercontinental Championship for 454 days, from "
                 "June 2, 1987 to August 29, 1988. It was the longest reign in the title's history "
                 "until Gunther passed it in September 2023."),
        dict(
            q="Who did the Honky Tonk Man beat for the Intercontinental title?",
            a="Ricky Steamboat, at a Superstars taping in Buffalo, New York, on June 2, 1987. The "
              "episode aired June 13. He reversed an inside cradle and grabbed the ropes for the pin.",
            q_ld="Who did the Honky Tonk Man beat to win the Intercontinental Championship?",
            a_ld="The Honky Tonk Man beat Ricky Steamboat for the WWF Intercontinental Championship "
                 "at a Superstars taping in Buffalo, New York, on June 2, 1987. The match aired on "
                 "June 13, 1987."),
        dict(
            q="How did the Honky Tonk Man lose the title to the Ultimate Warrior?",
            a="At the first SummerSlam on August 29, 1988, his scheduled challenger Brutus Beefcake "
              "was injured. Honky took Howard Finkel's microphone and asked for anyone. The Ultimate "
              "Warrior ran out and pinned him in 31 seconds.",
            q_ld="How did the Honky Tonk Man lose the Intercontinental Championship?",
            a_ld="The Honky Tonk Man lost the Intercontinental Championship to the Ultimate Warrior "
                 "in 31 seconds at SummerSlam on August 29, 1988, at Madison Square Garden, after "
                 "issuing an open challenge when Brutus Beefcake could not compete."),
        dict(
            q="What was the Honky Tonk Man's finishing move?",
            a="The Shake, Rattle and Roll, a swinging neckbreaker.",
            q_ld="What was the Honky Tonk Man's finishing move?",
            a_ld="The Honky Tonk Man's finishing move was the Shake, Rattle and Roll, a swinging "
                 "neckbreaker."),
        dict(
            q="Who was in Rhythm and Blues?",
            a="The Honky Tonk Man and Greg Valentine, managed by Jimmy Hart. They lost to The Hart "
              "Foundation at WrestleMania V and arrived at WrestleMania VI in a pink Cadillac driven "
              "by Diamond Dallas Page.",
            q_ld="Who were the members of Rhythm and Blues in the WWF?",
            a_ld="Rhythm and Blues was the WWF tag team of the Honky Tonk Man and Greg Valentine, "
                 "managed by Jimmy Hart, active from 1988 to 1990."),
        dict(
            q="What is the Honky Tonk Man's real name?",
            a="Roy Wayne Farris. He was born January 25, 1953, in Bolivar, Tennessee, and is a "
              "cousin of Jerry Lawler.",
            q_ld="What is the Honky Tonk Man's real name?",
            a_ld="The Honky Tonk Man's real name is Roy Wayne Farris. He was born on January 25, "
                 "1953, in Bolivar, Tennessee."),
        dict(
            q="Did the Honky Tonk Man sing his own theme song?",
            a="Yes. WWE.com says he sang his own entrance music. The song is &ldquo;Cool, Cocky, "
              "Bad,&rdquo; and he was singing it in the ring when Kane hit him with a guitar in the "
              "2001 Royal Rumble.",
            q_ld="Did the Honky Tonk Man sing his own entrance music?",
            a_ld="Yes. The Honky Tonk Man sang his own entrance music, Cool, Cocky, Bad."),
        dict(
            q="What happened to the Honky Tonk Man in the 2001 Royal Rumble?",
            a="He entered at No. 12 on January 21, 2001 in New Orleans and began singing his theme. "
              "Kane hit him with a guitar and eliminated him after 1:16.",
            q_ld="What happened to the Honky Tonk Man in the 2001 Royal Rumble?",
            a_ld="The Honky Tonk Man entered the 2001 Royal Rumble at number 12 on January 21, 2001. "
                 "He was eliminated by Kane after 1 minute and 16 seconds, following a guitar shot."),
        dict(
            q="When was the Honky Tonk Man inducted into the WWE Hall of Fame?",
            a="Class of 2019. WWE announced him on February 26, 2019, and Jimmy Hart inducted him on "
              "April 6, 2019 at Barclays Center in Brooklyn. He had turned down an offer in 2010.",
            q_ld="When was the Honky Tonk Man inducted into the WWE Hall of Fame?",
            a_ld="The Honky Tonk Man was inducted into the WWE Hall of Fame on April 6, 2019, at "
                 "Barclays Center in Brooklyn, New York. Jimmy Hart inducted him."),
        dict(
            q="Is the Honky Tonk Man still wrestling in 2026?",
            a="No. He retired from the ring in 2019. He teased one more match in August 2022, but "
              "none was announced. In April 2025 he signed his third straight WWE Legends contract. "
              "No 2026 news about him was found as of November 9, 2026.",
            q_ld="Is the Honky Tonk Man still wrestling in 2026?",
            a_ld="No. As of November 9, 2026, the Honky Tonk Man is retired from wrestling, having "
                 "retired in 2019. He signed a multi-year WWE Legends contract in April 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Roy Wayne Farris"),
        dict(label="Born", value="January 25, 1953",
             sub="Bolivar, Tennessee &middot; age 73"),
        dict(label="Billed from", value="Memphis, Tennessee"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="243 lb", sub="110 kg &middot; as billed"),
        dict(label="Trained by", value="Herb Welch"),
        dict(label="Debut", value="1977", sub="Malden, Missouri, with Koko B. Ware"),
        dict(label="WWF debut", value="September 28, 1986", sub="Wrestling Challenge, televised"),
        dict(label="Retired", value="2019", sub="last recorded match July 28, 2019"),
        dict(label="Finisher", value="Shake, Rattle and Roll", sub="swinging neckbreaker"),
        dict(label="Theme", value="Cool, Cocky, Bad", sub="sung by himself"),
        dict(label="Hall of Fame", value="Class of 2019", sub="inducted by Jimmy Hart"),
        dict(label="Also known as", value="Wayne Farris &middot; Honky Tonk Wayne"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1953-01-25",
    bornplace="Bolivar, Tennessee, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=110,
    ld=dict(
        alternateName=["Roy Wayne Farris", "Wayne Farris", "Dynamite Wayne Farris",
                       "Honky Tonk Wayne", "Honky"],
        award=["WWF Intercontinental Championship (1 reign, 454 days, 1987-1988)",
               "Stampede North American Heavyweight Championship (1 reign, 1986)",
               "Stampede International Tag Team Championship (3 reigns)",
               "AWA Southern Tag Team Championship (4 reigns)",
               "NWA Mid-America Tag Team Championship (3 reigns, with Larry Latham)",
               "Cauliflower Alley Club Men's Wrestling Award (2011)",
               "WWE Hall of Fame (Class of 2019)"],
        knowsAbout=["Professional wrestling", "WWE", "Stampede Wrestling",
                    "Continental Wrestling Association", "Rock and roll performance"],
        description="The Honky Tonk Man (Roy Wayne Farris) is an American retired professional "
                    "wrestler. A Memphis tag team champion and Stampede North American champion, "
                    "he joined the WWF in 1986 as an Elvis-styled rock and roller managed by Jimmy "
                    "Hart, beat Jake Roberts at WrestleMania III, and held the Intercontinental "
                    "Championship for 454 days from June 1987 to August 1988, the longest reign "
                    "until 2023. He teamed with Greg Valentine as Rhythm and Blues and was inducted "
                    "into the WWE Hall of Fame in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/The_Honky_Tonk_Man",
                "https://www.wwe.com/superstars/honky-tonk-man"],
    ),
)
