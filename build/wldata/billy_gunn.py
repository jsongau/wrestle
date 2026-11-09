# -*- coding: utf-8 -*-
"""Billy Gunn - dossier data.

Compiled November 9, 2026, from data/billy-gunn.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest.

Status: with AEW as last reported. He returned to the ring in January 2026
after a 2025 back injury, and in July 2026 said he had been producing for Maple
Leaf Pro Wrestling. No retirement or AEW exit turned up in searches on
2026-11-09.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and none was verified.
  * No Signature section. No star rating for any Gunn match was verified.
  * No walk-out band. No entrance theme source was opened (fetch budget).
  * No social links. No official account was verified.
  * "Scissor Me Timbers" is not printed: no opened source mentions it. The
    sourced catchphrase is "Scissor me, Daddy Ass."
  * Chris Benoit appears once in plain text (the Armageddon 2000 IC title
    change, a title-history fact) and is never linked or given a row.
  * Matches whose partner or opponent the sources left unclear (Backlash 1999,
    the December 1998 title loss, the 2020-2021 Gunn Club bouts) are in prose
    or the titles list, not the record table.
"""

ROWS = [
    # ---- WWF: the Smoking Gunns
    dict(result="W", date="1993-05-17", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="Tony Vadja & Glenn Ruth",
         stip="Raw debut, with Bart Gunn as the Smoking Gunns", title=""),
    dict(result="W", date="1993-08-30", promo="WWF", type="tag",
         event="SummerSlam", opponent="Bam Bam Bigelow & The Headshrinkers",
         stip="Six-man, with Bart Gunn and Tatanka", title=""),
    dict(result="L", date="1994-01-22", promo="WWF",
         event="Royal Rumble", opponent="The 1994 Rumble field",
         stip="His first Rumble; eliminated by Diesel", title=""),
    dict(result="W", date="1995-01-23", promo="WWF", type="tag", landmark=True,
         event="Raw, Palmetto, Florida", opponent="Bob Holly & 1-2-3 Kid",
         stip="First tag title, a day after Holly and the Kid won the vacant belts; 69 days",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1995-04-02", promo="WWF", type="tag",
         event="WrestleMania XI", opponent="Owen Hart & Yokozuna",
         stip="Yokozuna revealed as Owen's mystery partner", title="WWF Tag Team Championship"),
    dict(result="W", date="1995-09-25", promo="WWF", type="tag",
         event="Raw, Grand Rapids", opponent="Owen Hart & Yokozuna",
         stip="Second reign, 143 days, vacated for Billy's neck surgery", title="WWF Tag Team Championship"),
    dict(result="W", date="1996-01-01", promo="WWF", type="tag",
         event="Raw (Raw Bowl)", opponent="Razor Ramon & Savio Vega",
         stip="Title defense", title="WWF Tag Team Championship"),
    dict(result="W", date="1996-05-26", promo="WWF", type="tag",
         event="In Your House: Beware of Dog", opponent="The Godwinns",
         stip="Third reign, 119 days; Sunny joins the Gunns", title="WWF Tag Team Championship"),
    dict(result="L", date="1996-09-22", promo="WWF", type="tag", landmark=True,
         event="In Your House: Mind Games", opponent="Owen Hart & British Bulldog",
         stip="Titles lost; Billy walks out on Bart a month later", title="WWF Tag Team Championship"),
    dict(result="W", date="1997-03-23", promo="WWF",
         event="WrestleMania 13", opponent="Flash Funk",
         stip="Singles, back from injury", title=""),
    dict(result="W", date="1997-06-09", promo="WWF",
         event="Raw Is War", opponent="Bart Gunn",
         stip="Brother against brother", title=""),
    # ---- WWF: New Age Outlaws, DX, singles peak
    dict(result="W", date="1997-11-24", promo="WWF", type="tag", landmark=True,
         event="Raw Is War, Fayetteville", opponent="Legion of Doom",
         stip="First Outlaws reign, with Road Dogg; 125 days", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-02-15", promo="WWF", type="tag",
         event="No Way Out of Texas", opponent="Steve Austin, Owen Hart, Cactus Jack & Chainsaw Charlie",
         stip="Non-sanctioned eight-man, with Triple H, Road Dogg and Savio Vega, 17:37", title=""),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV", opponent="Cactus Jack & Chainsaw Charlie",
         stip="Dumpster match, 10:01", title="WWF Tag Team Championship"),
    dict(result="W", date="1998-03-30", promo="WWF", type="tag", landmark=True,
         event="Raw Is War, Albany", opponent="Cactus Jack & Chainsaw Charlie",
         stip="Steel cage, with DX's help; second reign, 105 days", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-05-31", promo="WWF", type="tag",
         event="Over the Edge", opponent="Owen Hart & The Nation",
         stip="DX vs Nation six-man; Owen pinned Triple H", title=""),
    dict(result="W", date="1998-08-30", promo="WWF", type="tag",
         event="SummerSlam", opponent="Mankind",
         stip="Falls count anywhere; Kane abandoned Mankind; third reign, 106 days",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1999-01-24", promo="WWF",
         event="Royal Rumble", opponent="Ken Shamrock",
         stip="Title challenge", title="Intercontinental Championship"),
    dict(result="W", date="1999-03-15", promo="WWF",
         event="Raw Is War, San Jose", opponent="Hardcore Holly",
         stip="First Hardcore reign, 13 days", title="WWF Hardcore Championship"),
    dict(result="L", date="1999-03-28", promo="WWF",
         event="WrestleMania XV", opponent="Hardcore Holly & Al Snow",
         stip="Triple threat, 7:06; Holly pinned Snow", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-05-23", promo="WWF",
         event="Over the Edge", opponent="Road Dogg",
         stip="Singles against his own partner", title=""),
    dict(result="W", date="1999-06-27", promo="WWF",
         event="King of the Ring", opponent="Ken Shamrock",
         stip="Tournament quarterfinal, 3:37", title="King of the Ring"),
    dict(result="W", date="1999-06-27", promo="WWF",
         event="King of the Ring", opponent="Kane",
         stip="Tournament semifinal, 5:25", title="King of the Ring"),
    dict(result="W", date="1999-06-27", promo="WWF", landmark=True,
         event="King of the Ring", opponent="X-Pac",
         stip="Tournament final, 5:33, Greensboro", title="King of the Ring"),
    dict(result="L", date="1999-08-22", promo="WWF", landmark=True,
         event="SummerSlam", opponent="The Rock",
         stip="Kiss My Ass match, as Mr. Ass", title=""),
    dict(result="W", date="1999-09-21", promo="WWF", type="tag",
         event="SmackDown!, Dallas", opponent="The Rock & Mankind",
         stip="Over the Rock 'n' Sock Connection; aired September 23; fourth reign, 21 days",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1999-11-08", promo="WWF", type="tag",
         event="Raw Is War, State College", opponent="Mankind & Al Snow",
         stip="Fifth and last Outlaws reign, 111 days", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-02-27", promo="WWF", type="tag", landmark=True,
         event="No Way Out", opponent="The Dudley Boyz",
         stip="Titles lost; torn rotator cuff ends the run", title="WWF Tag Team Championship"),
    dict(result="W", date="2000-11-21", promo="WWF", landmark=True,
         event="SmackDown!, Sunrise, Florida", opponent="Eddie Guerrero",
         stip="As The One; aired November 23; 19 days", title="Intercontinental Championship"),
    dict(result="W", date="2001-02-25", promo="WWF",
         event="No Way Out", opponent="Raven",
         stip="24/7 rule, pinned Raven during his defense against Big Show; lost back the same night",
         title="WWF Hardcore Championship"),
    # ---- Billy and Chuck
    dict(result="W", date="2002-02-19", promo="WWF", type="tag", landmark=True,
         event="SmackDown!, Rockford", opponent="Spike Dudley & Tazz",
         stip="With Chuck Palumbo; aired February 21; 89 days", title="WWF Tag Team Championship"),
    dict(result="W", date="2002-03-17", promo="WWF", type="tag",
         event="WrestleMania X8", opponent="The APA, The Dudley Boyz & The Hardy Boyz",
         stip="Four corners elimination, titles retained", title="WWF Tag Team Championship"),
    dict(result="W", date="2002-04-21", promo="WWF", type="tag",
         event="Backlash", opponent="Al Snow & Maven",
         stip="Titles retained", title="WWF Tag Team Championship"),
    dict(result="L", date="2002-05-19", promo="WWE", type="tag",
         event="Judgment Day", opponent="Rikishi & Rico",
         stip="Rico's kick hit Chuck by mistake", title="WWE Tag Team Championship"),
    dict(result="W", date="2002-06-04", promo="WWE", type="tag",
         event="SmackDown!, Oklahoma City", opponent="Rikishi & Rico",
         stip="Rico turns on Rikishi; aired June 6; 28 days", title="WWE Tag Team Championship"),
    dict(result="L", date="2002-07-02", promo="WWE", type="tag",
         event="SmackDown!", opponent="Edge & Hollywood Hulk Hogan",
         stip="Aired July 4", title="WWE Tag Team Championship"),
    dict(result="L", date="2002-09-22", promo="WWE", type="tag",
         event="Unforgiven", opponent="3-Minute Warning",
         stip="Ten days after the staged commitment ceremony", title=""),
    # ---- WWE 2003-2004
    dict(result="L", date="2003-07-27", promo="WWE",
         event="Vengeance", opponent="Jamie Noble",
         stip="Indecent Proposal match, Torrie Wilson at stake", title=""),
    dict(result="L", date="2004-05-16", promo="WWE", type="tag",
         event="Judgment Day", opponent="Charlie Haas & Rico",
         stip="Title challenge", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-06-27", promo="WWE",
         event="The Great American Bash", opponent="Kenzo Suzuki",
         stip="Singles", title=""),
    dict(result="L", date="2004-07-27", promo="WWE", type="tag",
         event="SmackDown, Cincinnati", opponent="Booker T, John Cena, Rene Dupree, Kenzo Suzuki, Rob Van Dam, Charlie Haas & Luther Reigns",
         stip="Eight-man elimination for the vacant title; Booker T won",
         title="United States Championship"),
    # ---- TNA and independents
    dict(result="L", date="2008-12-03", promo="TNA",
         event="TNA Xplosion", opponent="Kiyoshi",
         stip="His last TNA match, as Kip James", title=""),
    dict(result="W", date="2010-07-25", promo="IND", type="tag",
         event="TWA", opponent="Canadian Extreme",
         stip="With B.G. James as the New Age Outlaws", title="TWA Powerhouse Tag Team Championship"),
    # ---- WWE return
    dict(result="W", date="2013-03-04", promo="WWE", type="tag", landmark=True,
         event="Old School Raw", opponent="Primo & Epico",
         stip="The Outlaws' first WWE match back, with Road Dogg", title=""),
    dict(result="W", date="2014-01-26", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble Kickoff, Pittsburgh", opponent="Cody Rhodes & Goldust",
         stip="6:58; more than 14 years after their last reign", title="WWE Tag Team Championship"),
    dict(result="W", date="2014-02-23", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The Usos",
         stip="Titles retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-03-03", promo="WWE", type="tag",
         event="Raw, Rosemont", opponent="The Usos",
         stip="Ends a 36-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="The Shield",
         stip="Six-man, with Road Dogg and Kane, 2:56", title=""),
    # ---- NJPW
    dict(result="L", date="2017-01-04", promo="NJPW",
         event="Wrestle Kingdom 11", opponent="New Japan Rumble field",
         stip="Eliminated by Michael Elgin", title=""),
    dict(result="L", date="2017-07-02", promo="NJPW",
         event="G1 Special in USA", opponent="Hiroshi Tanahashi",
         stip="His last NJPW match", title="IWGP Intercontinental Championship"),
    # ---- AEW
    dict(result="L", date="2022-04-15", promo="AEW", type="tag",
         event="AEW", opponent="Blackpool Combat Club",
         stip="Gunn Club match; Wheeler Yuta pinned Billy", title=""),
    dict(result="W", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In, London", opponent="House of Black",
         stip="With Max Caster and Anthony Bowens; No Holds Barred House Rules",
         title="AEW World Trios Championship"),
    dict(result="L", date="2024-04-21", promo="AEW", type="tag", landmark=True,
         event="Dynasty: Zero Hour", opponent="Jay White, Austin Gunn & Colten Gunn",
         stip="Winner-takes-all unification; ends a record 238-day reign",
         title="AEW World Trios Championship"),
    dict(result="W", date="2026-01-21", promo="AEW", type="tag",
         event="Dynamite pre-show, Orlando", opponent="Eight-man tag (opponents not named in the source)",
         stip="With Austin Gunn, Brady Booker and Elijah Drago; first AEW match since May 2024", title=""),
    dict(result="L", date="2026-01-24", promo="AEW", type="tag", landmark=True,
         event="Collision (taped January 21)", opponent="Konosuke Takeshita & Kyle Fletcher",
         stip="With Austin Gunn, against ProtoShita", title=""),
]

DATA = dict(
    slug="billy-gunn",
    name="Billy Gunn",
    realname="Monty Kip Sopp",
    epithet="Mr. Ass",
    hook="Record, Tag Titles & Daddy Ass",
    art="billy-gunn",

    meta_desc=("Billy Gunn: ten WWF/WWE World Tag Team title reigns with Bart Gunn, Road Dogg and "
               "Chuck Palumbo, the 2014 WWE Tag Team title, King of the Ring 1999, D-Generation X, "
               "Kip James in TNA, Daddy Ass in AEW, 2019 Hall of Famer. Full sourced record."),
    og_desc=("Smoking Gunn, Rockabilly, New Age Outlaw, Mr. Ass, The One, Kip James and Daddy Ass: "
             "three decades of tag titles and reinvention, all sourced."),
    tw_desc="Billy Gunn: second all time in days as World Tag Team champion, and back in the ring in 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="WWF",
    debut_year="1993",
    height_imp="6&#8242;3&#8243;",
    weight_lb="260",
    vitals_tagline="Oh, you didn't know?",
    support_note="Shop &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="DX", title="D-Generation X", sub="Hall of Fame 2019 · Wrestle Lore",
             tag="Read", href="/factions/d-generation-x/"),
        dict(ic="NAO", title="New Age Outlaws", sub="The team page",
             tag="Read", href="/tag-teams/new-age-outlaws/"),
        dict(ic="AEW", title="AEW Roster", sub="allelitewrestling.com",
             tag="Visit", href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="Legends Merch", sub="WWE Shop", tag="Shop", charity=True,
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2019 &middot; King of the Ring 1999 &middot; 11 WWF/WWE tag title reigns",
    hero_tag="Orlando, Florida &middot; billed from Austin, Texas &middot; <em>WWF/WWE &middot; TNA "
             "&middot; NJPW &middot; AEW &middot; WWF debut 1993</em>",
    now_label="NOW",
    now_bold="AEW, wrestling and producing",
    now_tail=(" &middot; back in the ring in January 2026 after a 2025 back injury; said in July 2026 "
              "he had been producing for Maple Leaf Pro Wrestling; no retirement announced as last "
              "reported"),
    hstats=[
        dict(value="11",   x=True,  label="WWF/WWE Tag Title Reigns"),
        dict(value="916",  x=False, label="Days as World Tag Champion"),
        dict(value="1999", x=False, label="King of the Ring"),
        dict(value="238",  x=False, label="Day AEW Trios Reign"),
    ],
    ghost_link="From the Smoking Gunns to Daddy Ass",
    vlabel="WWF 1993 &middot; Orlando, Florida",
    mono="BG",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Billy Gunn</b> is a tag team wrestler first, and one of the best credentialed in WWE "
        "history. He held the WWF and WWE World Tag Team Championship ten times with three "
        "partners: three reigns with Bart Gunn as the Smoking Gunns, five with Road Dogg as the "
        "New Age Outlaws, and two with Chuck Palumbo. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">916</span>'
        '<span class="pull-cap">combined days as World Tag Team champion, second only to Mr. Fuji&rsquo;s 932</span></span>'
        "His 916 combined days rank second on that title's all-time list. In 2014 he and Road "
        "Dogg added the WWE Tag Team Championship, more than 14 years after their last reign, "
        "the longest gap between reigns in WWE history.",

        "He was born Monty Kip Sopp in Orlando on November 1, 1963, rode bulls professionally "
        "before he wrestled, and spent about eight years on the independents. In Orlando's IWF "
        "he and Brett Colt were the Long Riders. The WWF renamed them Billy and Bart Gunn in "
        "1993. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10&times;</span>'
        '<span class="pull-cap">WWF/WWE World Tag Team reigns, 1995&ndash;2002, with Bart Gunn, Road Dogg and Chuck Palumbo</span></span>'
        "After the Gunns split in late 1996 he became Rockabilly, The Honky Tonk Man's "
        "protege. On October 4, 1997 he joined Jesse James instead, and the pair became the New "
        "Age Outlaws. Within weeks they were champions and part of D-Generation X.",

        "Singles success came in 1999 and 2000. He won the Hardcore title in March 1999, beat "
        "Ken Shamrock, Kane and X-Pac on one night to win the 1999 King of the Ring, and lost a "
        "Kiss My Ass match to The Rock at SummerSlam as Mr. Ass. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">matches in one night to win King of the Ring, June 27, 1999, Greensboro</span></span>'
        "As The One he took the Intercontinental title from Eddie Guerrero in November 2000. "
        "Billy and Chuck followed in 2002, ending in a staged commitment ceremony on SmackDown. "
        "WWE released him on November 1, 2004. In TNA he was Kip James, partner again to Road "
        "Dogg as The James Gang and the Voodoo Kin Mafia.",

        "Two counts get mixed up. &ldquo;Eleven-time tag champion&rdquo; adds two belts: ten "
        "reigns with the World Tag Team title and one with the WWE Tag Team title in 2014. He "
        "never held the WWE Championship, though at least one 2026 news story called him a former "
        "WWE Champion. His Hall of Fame induction was as a member of D-Generation X, in the "
        "Class of 2019, not as a solo inductee.",

        "AEW hired him as a coach in January 2019. He wrestled beside his sons Austin and Colten "
        "as the Gunn Club until they turned on him on August 17, 2022, and he became the manager "
        "of The Acclaimed. Anthony Bowens named him &ldquo;Daddy Ass,&rdquo; and &ldquo;Scissor "
        "me, Daddy Ass&rdquo; became one of the loudest chants in the company. With Max Caster and "
        "Bowens he won the AEW World Trios Championship at All In on August 27, 2023 and held it "
        "a record 238 days, until his sons took it with Jay White. A back injury kept him off TV "
        "in late 2025. He came back in January 2026, and in July 2026 said he had also been "
        "producing for Maple Leaf Pro Wrestling.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WWE", "TNA", "IND", "NJPW", "AEW"],
        promo_labels={"WWF": "WWF", "WWE": "WWE", "TNA": "TNA", "IND": "Independents",
                      "NJPW": "New Japan", "AEW": "AEW"},
        stats=[
            ("10&times;", "World Tag titles"),
            ("1&times;",  "WWE Tag title"),
            ("1&times;",  "Intercontinental"),
            ("2&times;",  "Hardcore"),
            ("1999",      "King of the Ring"),
            ("238",       "Day Trios reign"),
        ],
        lead=("Fifty-five documented bouts and title changes from 1993 to 2026, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("10&times;", "World Tag Team"),
            ("1&times;",  "WWE Tag Team"),
            ("1&times;",  "Intercontinental"),
            ("2019",      "Hall of Fame"),
        ],
        lead=("No world singles title. Everything else a WWF midcard and tag star could win, plus "
              "the longest Trios reign in AEW history."),
        rows=[
            dict(ic="T", name="WWF/WWE World Tag Team Championship", count="10",
                 sub="<b>Smoking Gunns</b> with Bart Gunn: January 23, 1995 (69 days); September 25, "
                     "1995 (143 days, vacated February 15, 1996 for neck surgery); May 26, 1996 "
                     "(119 days) &middot; <b>New Age Outlaws</b> with Road Dogg: November 24, 1997 "
                     "(125); March 30, 1998 (105); August 30, 1998 (106, lost to Big Boss Man and "
                     "Ken Shamrock December 14); September 21, 1999 (21); November 8, 1999 (111) "
                     "&middot; <b>Billy and Chuck</b> with Chuck Palumbo: February 19, 2002 (89); "
                     "June 4, 2002 (28) &middot; 916 combined days, second all time"),
            dict(ic="T", name="WWE Tag Team Championship", count="1",
                 sub="With Road Dogg &middot; January 26, 2014, Royal Rumble Kickoff, from Cody "
                     "Rhodes and Goldust &middot; lost to The Usos March 3, 2014 (36 days)"),
            dict(ic="IC", name="Intercontinental Championship", count="1",
                 sub="November 21, 2000, SmackDown!, from Eddie Guerrero (WWE dates it November 23, "
                     "the air date) &middot; lost to Chris Benoit at Armageddon, December 10, 2000"),
            dict(ic="H", name="WWF Hardcore Championship", count="2",
                 sub="March 15, 1999, from Hardcore Holly, lost at WrestleMania XV &middot; February "
                     "25, 2001, No Way Out, pinned Raven under the 24/7 rule; Raven won it back that "
                     "night"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="June 27, 1999, Greensboro &middot; beat Ken Shamrock, Kane and X-Pac"),
            dict(ic="3", name="AEW World Trios Championship", count="1",
                 sub="With Max Caster and Anthony Bowens &middot; August 27, 2023, All In, over the "
                     "House of Black &middot; lost April 21, 2024 to Bullet Club Gold &middot; "
                     "<b>238 days</b>, the record"),
            dict(ic="RB", name="Raw Bowl", count="1",
                 sub="With Bart Gunn &middot; included a January 1, 1996 win over Razor Ramon and "
                     "Savio Vega"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2019, as a member of D-Generation X, April 6, 2019, Barclays Center, "
                     "Brooklyn"),
            dict(ic="PWI", name="PWI Tag Team of the Year", count="2",
                 sub="1998 with Road Dogg &middot; 2002 with Chuck Palumbo &middot; PWI 500 No. 39 "
                     "in 1999"),
            dict(ic="IND", name="Independent titles", count="10+",
                 sub="Including the IWF Tag Team title with Brett Colt, the TWA Powerhouse Tag "
                     "Team title with B.G. James (July 25, 2010), the inaugural BBWF Aruba title "
                     "(2012, over Scott Steiner) and the MCW Rage Television title (2016)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Seven teams, four decades. The Outlaws have their own page: "
              '<a href="/tag-teams/new-age-outlaws/">The New Age Outlaws</a>. So does '
              '<a href="/factions/d-generation-x/">D-Generation X</a>.'),
        cards=[
            dict(era="WWF &middot; 1993&ndash;1996",
                 name="The Smoking Gunns",
                 members="Billy Gunn, Bart Gunn; later managed by Sunny",
                 desc="Cowboy brothers who were not brothers. Three WWF tag title reigns. Billy "
                      "walked out on Bart on Superstars on October 27, 1996."),
            dict(era="WWF/WWE &middot; 1997&ndash;2000, 2012&ndash;2015",
                 name="The New Age Outlaws",
                 members="Billy Gunn, Road Dogg",
                 desc="Formed October 4, 1997. Five WWF World Tag Team reigns, then the WWE Tag "
                      "Team title in 2014."),
            dict(era="WWF &middot; 1998&ndash;2000",
                 name="D-Generation X",
                 members="Triple H, Shawn Michaels, Chyna, X-Pac, Road Dogg, Billy Gunn",
                 desc="The Outlaws joined after the March 30, 1998 cage win. Reunions at Raw 1000 "
                      "and WrestleMania 31. Hall of Fame, Class of 2019."),
            dict(era="WWF/WWE &middot; 2001&ndash;2002",
                 name="Billy and Chuck",
                 members="Billy Gunn, Chuck Palumbo; Rico as stylist",
                 desc="Two tag title reigns in 2002. The September 12 commitment ceremony was "
                      "revealed as a stunt run by Eric Bischoff."),
            dict(era="TNA &middot; 2005&ndash;2008",
                 name="The James Gang / Voodoo Kin Mafia",
                 members="Kip James, B.G. James; earlier the 4Live Kru with Konnan and Ron Killings",
                 desc="The Outlaws under new names. VKM played on Vince McMahon's initials. Kip "
                      "turned on B.G. in February 2008."),
            dict(era="AEW &middot; 2020&ndash;2022",
                 name="The Gunn Club",
                 members="Billy, Austin and Colten Gunn",
                 desc="Father and sons, unbeaten until Sting and Darby Allin on December 1, 2021. "
                      "The sons turned on him on August 17, 2022."),
            dict(era="AEW &middot; 2022&ndash;2025",
                 name="The Acclaimed",
                 members="Max Caster, Anthony Bowens; Billy Gunn as manager and partner",
                 desc="AEW World Tag Team champions from September 21, 2022, then a record "
                      "238-day Trios reign with Gunn. Disbanded January 18, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Nine names, one constant: a tag partner nearby.",
        cards=[
            dict(mono="KW", era="IWF &middot; 1980s&ndash;1993", name="Kip Winchester",
                 desc="One half of the Long Riders with Brett Colt in Orlando."),
            dict(mono="SG", era="WWF &middot; 1993&ndash;1996", name="Billy Gunn, Smoking Gunn",
                 desc="The cowboy tag team that won three titles in two years."),
            dict(mono="RB", era="WWF &middot; 1997", name="Rockabilly",
                 desc="The Honky Tonk Man's protege, until a guitar over Honky's head ended it."),
            dict(mono="BA", era="WWF &middot; 1997&ndash;1999", name="&ldquo;Badd Ass&rdquo; Billy Gunn",
                 desc="The New Age Outlaw. Five tag title reigns and a DX shirt."),
            dict(mono="MA", era="WWF &middot; 1999&ndash;2000, 2003", name="Mr. Ass",
                 desc="King of the Ring and the SummerSlam 1999 Kiss My Ass match. Barred by "
                      "stipulation on October 31, 2000, revived in 2003 with Torrie Wilson."),
            dict(mono="1", era="WWF &middot; 2000&ndash;2001", name="The One",
                 desc="Intercontinental champion after a short stop as &ldquo;Billy G.&rdquo;"),
            dict(mono="KJ", era="TNA &middot; 2005&ndash;2008", name="Kip James",
                 desc="First &ldquo;The New Age Outlaw,&rdquo; then &ldquo;The Outlaw&rdquo; after "
                      "WWE objected, then Kip James from No Surrender 2005. Briefly &ldquo;Cute "
                      "Kip&rdquo; of The Beautiful People."),
            dict(mono="KG", era="Lucha Libre USA &middot; 2011", name="Kip Gunn",
                 desc="Debuted July 30, 2011 as part of The Right."),
            dict(mono="DA", era="AEW &middot; 2022&ndash;present", name="Daddy Ass",
                 desc="Anthony Bowens' name for him, a nod to Mr. Ass. The Daddy part came from "
                      "Austin Gunn calling his father that before a Rampage entrance."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bull rider to Hall of Famer, with a title won in four different decades.",
        rows=[
            dict(year="1993", title="The Smoking Gunns arrive",
                 desc="First WWF match on April 5, the day after WrestleMania IX; Raw debut May 17 "
                      "with Bart Gunn."),
            dict(year="1995", title="First tag titles",
                 desc="Win the belts on Raw on January 23, lose them at WrestleMania XI, and win "
                      "them back from Owen Hart and Yokozuna on September 25."),
            dict(year="1996", title="Third reign, then the split",
                 desc="Neck surgery vacates the titles in February. The Gunns win them again on May "
                      "26 and lose to Owen Hart and the British Bulldog on September 22. Billy walks "
                      "out on Bart in October."),
            dict(year="1997", title="Rockabilly to Outlaw",
                 desc="Beats Flash Funk at WrestleMania 13, becomes The Honky Tonk Man's Rockabilly, "
                      "then teams with Road Dogg from October 4. First Outlaws title on November 24."),
            dict(year="1998", title="D-Generation X",
                 desc="Loses the WrestleMania XIV Dumpster match, wins the cage rematch on Raw the "
                      "next night, joins DX, and wins a third Outlaws reign at SummerSlam."),
            dict(year="1999", title="King of the Ring",
                 desc="Hardcore champion in March. Beats Road Dogg at Over the Edge, wins the King "
                      "of the Ring on June 27, loses to The Rock at SummerSlam, and wins two more "
                      "tag titles with Road Dogg."),
            dict(year="2000", title="Intercontinental champion",
                 desc="Loses the tag titles to the Dudley Boyz at No Way Out and tears a rotator "
                      "cuff. Returns as Mr. Ass, becomes The One, and beats Eddie Guerrero for the IC "
                      "title on November 21."),
            dict(year="2002", title="Billy and Chuck",
                 desc="Two tag title reigns with Chuck Palumbo, a WrestleMania X8 defense, and the "
                      "staged September 12 commitment ceremony."),
            dict(year="2004", title="Released",
                 desc="WWE releases him on November 1 after 11 years."),
            dict(year="2005", title="Kip James in TNA",
                 desc="Debuts at Against All Odds on February 13; later The James Gang and the "
                      "Voodoo Kin Mafia with B.G. James. Last TNA match December 3, 2008."),
            dict(year="2012", title="DX at Raw 1000",
                 desc="One night with DX on July 23; hired as an NXT trainer in December."),
            dict(year="2014", title="Tag champions again",
                 desc="The Outlaws beat Cody Rhodes and Goldust on January 26 and hold the WWE Tag "
                      "Team title 36 days. Lose to The Shield at WrestleMania XXX."),
            dict(year="2015", title="Tough Enough, then out",
                 desc="Coaches Tough Enough season 6. Released in November after a failed drug test "
                      "tied to a powerlifting meet in July."),
            dict(year="2017", title="New Japan",
                 desc="Wrestle Kingdom 11 Rumble in January; loses to Hiroshi Tanahashi for the "
                      "IWGP Intercontinental title on July 2."),
            dict(year="2019", title="AEW and the Hall of Fame",
                 desc="Joins AEW as a coach in January; inducted with DX on April 6."),
            dict(year="2022", title="Daddy Ass",
                 desc="His sons turn on him on August 17; he becomes The Acclaimed's manager."),
            dict(year="2023", title="Trios champion",
                 desc="Wins the AEW World Trios title with The Acclaimed at All In on August 27."),
            dict(year="2024", title="A record reign ends",
                 desc="Loses the titles to Bullet Club Gold, including his sons, on April 21 after "
                      "238 days."),
            dict(year="2025", title="The Acclaimed end; back injury",
                 desc="The team disbands on January 18. He manages Bowens from April 6, then leaves "
                      "TV with a back injury after July 26."),
            dict(year="2026", title="Back in the ring",
                 desc="Returns with Austin on January 21 and 24. Says in July he has been producing "
                      "for Maple Leaf Pro Wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Many of his feuds were with tag teams. Two were with family.",
        cards=[
            dict(name="Owen Hart",
                 desc="Took the Gunns' titles at WrestleMania XI with Yokozuna and lost them back "
                      "on September 25, 1995. Took them again with the British Bulldog at Mind Games "
                      "in 1996. Then the 1998 DX against Nation series."),
            dict(name="Mick Foley",
                 desc="As Cactus Jack he won the WrestleMania XIV Dumpster match with Chainsaw "
                      "Charlie. As Mankind he lost the titles to the Outlaws at SummerSlam 1998 and "
                      "again in November 1999."),
            dict(name="The Rock",
                 desc="Beat Mr. Ass in a Kiss My Ass match at SummerSlam 1999. The Outlaws and the "
                      "Rock 'n' Sock Connection traded the tag titles that fall."),
            dict(name="Road Dogg",
                 desc="His best partner, and his opponent at Over the Edge 1999 after Gunn left "
                      "DX's side for Triple H and Chyna. Gunn won."),
            dict(name="The Dudley Boyz",
                 desc="Ended the Outlaws' fifth reign at No Way Out 2000, the night Gunn tore a "
                      "rotator cuff. Billy and Chuck beat them in the WrestleMania X8 four-way."),
            dict(name="Bart Gunn",
                 desc="His partner for three tag titles, then his opponent. Billy walked out on him "
                      "in October 1996 and beat him on Raw on June 9, 1997."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Screen",
        lead="A few screen credits, a coaching role, and a playable character.",
        rows=[
            dict(when="2000", title="Sabrina the Teenage Witch", kind="TV",
                 desc="Played Xavier &ldquo;The Avenger&rdquo; Prescott."),
            dict(when="2010", title="The Other Guys", kind="Film",
                 desc="Uncredited, as Kip James."),
            dict(when="2012", title="Double Fury", kind="Film",
                 desc="Played Wincott."),
            dict(when="2015", title="Tough Enough, season 6", kind="TV",
                 desc="Coach, alongside Booker T and Lita."),
            dict(when="2021&ndash;", title="WWE Legends contract", kind="Licensing",
                 desc="Covers video games, action figures and merchandise."),
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="Added in a DLC pack announced March 5, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("916", "Days as World Tag champion"),
            ("238", "Day Trios reign, AEW record"),
            ("14+", "Years between tag reigns"),
        ],
        rows=[
            dict(name="Second all time in World Tag Team title days",
                 sub="916 combined days over ten reigns, behind only Mr. Fuji's 932, per Wikipedia's "
                     "title history."),
            dict(name="Tag champion with three different partners in the WWF",
                 sub="Bart Gunn (3 reigns), Road Dogg (5) and Chuck Palumbo (2)."),
            dict(name="The longest gap between tag title reigns in WWE history",
                 sub="More than 14 years between the Outlaws' 2000 loss and their January 26, 2014 win."),
            dict(name="1999 King of the Ring",
                 sub="Three matches in one night, June 27, 1999, before 20,108 in Greensboro."),
            dict(name="Longest AEW World Trios Championship reign",
                 sub="238 days with The Acclaimed, August 27, 2023 to April 21, 2024."),
            dict(name="PWI Tag Team of the Year with two partners",
                 sub="1998 with Road Dogg and 2002 with Chuck Palumbo."),
            dict(name="Hall of Famer as part of DX",
                 sub="Class of 2019, inducted April 6, 2019 at Barclays Center."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. &ldquo;Eleven "
                  "tag reigns&rdquo; combines the World Tag Team (10) and WWE Tag Team (1) titles."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Billy_Gunn"),
        dict(k="Wikipedia", v="The Smoking Gunns", href="https://en.wikipedia.org/wiki/Smoking_Gunns"),
        dict(k="Wikipedia", v="World Tag Team title history",
             href="https://en.wikipedia.org/wiki/List_of_World_Tag_Team_Champions_(WWE,_1971%E2%80%932010)"),
        dict(k="Wikipedia", v="King of the Ring 1999", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1999)"),
        dict(k="Wikipedia", v="Hardcore title history", href="https://en.wikipedia.org/wiki/List_of_WWE_Hardcore_Champions"),
        dict(k="Wikipedia", v="Intercontinental title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Wikipedia", v="The Acclaimed", href="https://en.wikipedia.org/wiki/The_Acclaimed"),
        dict(k="WrestleTalk", v="Bowens on the origin of Scissor me, Daddy Ass",
             href="https://wrestletalk.com/news/origin-story-scissor-me-daddy-ass-revealed/"),
        dict(k="TJR Wrestling", v="The January 2026 ring return",
             href="https://tjrwrestling.net/news/62-year-wwe-hall-of-famer-double-duty-aew/"),
        dict(k="WWE Corporate", v="Hall of Fame 2019: D-Generation X",
             href="https://corporate.wwe.com/about/news/2019/02-18-2019"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/billy-gunn.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times did Billy Gunn win the tag team titles in WWE?",
            a="Eleven reigns across two titles. He held the WWF/WWE World Tag Team Championship ten "
              "times: three with Bart Gunn, five with Road Dogg and two with Chuck Palumbo. He added "
              "the WWE Tag Team Championship with Road Dogg on January 26, 2014.",
            q_ld="How many times did Billy Gunn win tag team titles in WWE?",
            a_ld="Billy Gunn held the WWF/WWE World Tag Team Championship ten times, with Bart Gunn "
                 "(3), Road Dogg (5) and Chuck Palumbo (2), for 916 combined days. He also won the "
                 "WWE Tag Team Championship once with Road Dogg on January 26, 2014."),
        dict(
            q="Who were the Smoking Gunns?",
            a="Billy and Bart Gunn, a cowboy tag team that was billed as brothers but was not. They "
              "won the WWF Tag Team Championship on January 23, 1995, September 25, 1995 and May 26, "
              "1996. Billy walked out on Bart in October 1996.",
            q_ld="Who were the Smoking Gunns?",
            a_ld="The Smoking Gunns were Billy Gunn and Bart Gunn, a WWF tag team from 1993 to 1996 "
                 "billed as brothers. They won the WWF Tag Team Championship three times, in January "
                 "1995, September 1995 and May 1996."),
        dict(
            q="Who did Billy Gunn beat to win King of the Ring 1999?",
            a="Ken Shamrock in the quarterfinal, Kane in the semifinal and X-Pac in the final, all on "
              "June 27, 1999 at the Greensboro Coliseum.",
            q_ld="Who did Billy Gunn beat to win the 1999 King of the Ring?",
            a_ld="Billy Gunn beat Ken Shamrock, Kane and X-Pac on June 27, 1999 in Greensboro, North "
                 "Carolina, to win the 1999 King of the Ring tournament."),
        dict(
            q="Is Billy Gunn in the WWE Hall of Fame?",
            a="Yes, as a member of D-Generation X in the Class of 2019, inducted April 6, 2019 at "
              "Barclays Center in Brooklyn with Triple H, Shawn Michaels, Chyna, Road Dogg and X-Pac.",
            q_ld="Is Billy Gunn in the WWE Hall of Fame?",
            a_ld="Yes. Billy Gunn was inducted into the WWE Hall of Fame on April 6, 2019 as a member "
                 "of D-Generation X, along with Triple H, Shawn Michaels, Chyna, Road Dogg and X-Pac."),
        dict(
            q="Why is Billy Gunn called Daddy Ass?",
            a="Anthony Bowens of The Acclaimed coined it in AEW in 2022 as a nod to Gunn's old Mr. "
              "Ass persona. Bowens said the &ldquo;Daddy&rdquo; part came from hearing Austin Gunn "
              "keep calling his father that before a Rampage entrance with the Gunn Club.",
            q_ld="Why is Billy Gunn called Daddy Ass?",
            a_ld="Anthony Bowens of The Acclaimed gave Billy Gunn the name Daddy Ass in AEW in 2022, "
                 "combining his old WWF persona Mr. Ass with the way Gunn's son Austin called him "
                 "Daddy."),
        dict(
            q="Where did &ldquo;Scissor me, Daddy Ass&rdquo; come from?",
            a="Bowens said the scissoring started at a pandemic-era AEW Dark taping, when Max Caster "
              "scissored him from behind after his pose. AEW told them to stop at first. Caster kept "
              "doing it, and the chant grew from there once Gunn became their manager.",
            q_ld="Where did the Scissor me, Daddy Ass catchphrase come from?",
            a_ld="According to Anthony Bowens, scissoring began at a pandemic-era AEW Dark taping when "
                 "Max Caster scissored him after his pose. The phrase Scissor me, Daddy Ass followed "
                 "after Billy Gunn became The Acclaimed's manager in August 2022."),
        dict(
            q="Who is Kip James?",
            a="Billy Gunn's name in TNA from 2005 to 2008. He debuted unnamed on February 13, 2005, "
              "was called &ldquo;The Outlaw&rdquo; after WWE objected to &ldquo;The New Age "
              "Outlaw,&rdquo; and became Kip James at No Surrender 2005. He teamed with B.G. James "
              "as The James Gang and the Voodoo Kin Mafia.",
            q_ld="Who is Kip James in TNA?",
            a_ld="Kip James was the ring name Billy Gunn used in TNA from 2005 to 2008, where he "
                 "teamed with B.G. James (Road Dogg) as The James Gang and the Voodoo Kin Mafia."),
        dict(
            q="Did Billy Gunn ever win the Intercontinental Championship?",
            a="Once. As The One he beat Eddie Guerrero on SmackDown! on November 21, 2000 (aired "
              "November 23) and lost the title at Armageddon on December 10, 2000.",
            q_ld="Did Billy Gunn win the Intercontinental Championship?",
            a_ld="Yes. Billy Gunn won the WWF Intercontinental Championship from Eddie Guerrero on "
                 "SmackDown on November 21, 2000, and lost it at Armageddon on December 10, 2000."),
        dict(
            q="Are Austin and Colten Gunn Billy Gunn's sons?",
            a="Yes. They teamed with him as the Gunn Club in AEW, turned on him on August 17, 2022, "
              "took the AEW World Tag Team titles from The Acclaimed in February 2023, and with Jay "
              "White took the Trios titles from Gunn and The Acclaimed on April 21, 2024.",
            q_ld="Are Austin Gunn and Colten Gunn Billy Gunn's sons?",
            a_ld="Yes. Austin and Colten Gunn are Billy Gunn's sons. They teamed with him in AEW as "
                 "the Gunn Club before turning on him in August 2022."),
        dict(
            q="Is Billy Gunn still wrestling in 2026?",
            a="Yes, as last reported. After a 2025 back injury he returned on AEW television on "
              "January 21 and 24, 2026, teaming with Austin Gunn. In July 2026 he said he had also "
              "been producing for Maple Leaf Pro Wrestling. No retirement had been announced as of "
              "November 9, 2026.",
            q_ld="Is Billy Gunn still wrestling in 2026?",
            a_ld="As of November 9, 2026, Billy Gunn is with AEW. He returned to the ring in January "
                 "2026 after a back injury and said in July 2026 that he had been working as a "
                 "producer for Maple Leaf Pro Wrestling. No retirement had been announced."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Monty Kip Sopp", sub="per Wikipedia"),
        dict(label="Born", value="November 1, 1963", sub="Orlando, Florida &middot; age 63"),
        dict(label="Billed from", value="Austin, Texas", sub="also billed from Orlando, Florida"),
        dict(label="Height", value="6&#8242;3&#8243;",
             sub="191 cm as billed in his Wikipedia infobox; the New Age Outlaws article says 6&#8242;5&#8243;"),
        dict(label="Weight", value="260 lb", sub="118 kg &middot; as billed"),
        dict(label="Trained by", value="Jerry Gray &middot; Don and Ron Harris"),
        dict(label="WWF debut", value="April 5, 1993", sub="first match; Raw debut May 17, 1993"),
        dict(label="Finisher", value="Fameasser", sub="called the Famouser in Raw 25 coverage"),
        dict(label="Hall of Fame", value="Class of 2019", sub="with D-Generation X"),
        dict(label="Current", value="AEW", sub="ring return January 2026"),
        dict(label="Also known as", value="Mr. Ass &middot; The One &middot; Kip James &middot; Daddy Ass"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-11-01",
    bornplace="Orlando, Florida, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=118,
    ld=dict(
        alternateName=["Monty Sopp", "Monty Kip Sopp", "Mr. Ass", "Kip James", "Daddy Ass",
                       "Rockabilly", "The One Billy Gunn", "Badd Ass Billy Gunn"],
        award=["WWF/WWE World Tag Team Championship (10 reigns: 3 with Bart Gunn, 5 with Road Dogg, 2 with Chuck Palumbo)",
               "WWE Tag Team Championship (1 reign, with Road Dogg, 2014)",
               "WWF Intercontinental Championship (1 reign, 2000)",
               "WWF Hardcore Championship (2 reigns)",
               "King of the Ring (1999)",
               "AEW World Trios Championship (1 reign, with The Acclaimed, 238 days)",
               "WWE Hall of Fame (Class of 2019, as a member of D-Generation X)",
               "PWI Tag Team of the Year (1998, 2002)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWE", "TNA", "AEW",
                    "Wrestling coaching"],
        description="Billy Gunn (Monty Kip Sopp) is an American professional wrestler. He won the "
                    "WWF/WWE World Tag Team Championship ten times with Bart Gunn as the Smoking "
                    "Gunns, Road Dogg as the New Age Outlaws, and Chuck Palumbo, plus the WWE Tag "
                    "Team Championship in 2014. A member of D-Generation X, he won the 1999 King of "
                    "the Ring and the Intercontinental and Hardcore titles, wrestled in TNA as Kip "
                    "James, and in AEW became Daddy Ass, manager and trios partner of The Acclaimed. "
                    "He was inducted into the WWE Hall of Fame in 2019 with D-Generation X.",
        sameAs=["https://en.wikipedia.org/wiki/Billy_Gunn"],
    ),
)
