# -*- coding: utf-8 -*-
"""Superstar Billy Graham - dossier data.

Compiled November 16, 2026, from data/superstar-billy-graham.md (every fact there
carries a URL). New page, nothing harvested. He died in Phoenix on May 17, 2023,
at 79. The "now" fields describe legacy only.

Deliberate omissions:
  * No career win-loss total. The table is a highlight set of eight dated bouts
    with a sourced result.
  * Left out of the table because no source gave a result: the January 16, 1970
    debut against Dan Kroffat, the October 25, 1975 WWWF debut tag with Spiros
    Arion (opponents unnamed), the October 27, 1987 One Man Gang angle in
    Syracuse, and the last match, November 7, 1987, against Butch Reed in
    St. Louis. They appear in prose and the rail.
  * No Signature section. No star rating for any Graham match was verified.
  * No walk-out band. Wikipedia alone names "Bad to the Bone" (from 1985) and no
    listening link was verified. It is mentioned in the personas.
  * Cause of death is not printed. Wikipedia and Sports Illustrated describe it,
    but no official family or WWE statement was opened.
  * The 1992 Donahue episode (allegations he later admitted were false) is in
    the .md only, left off the page as sensitive detail.
  * Hawaii, Southern and IWA titles appear only in Wikipedia's reference notes,
    with no body text, so they are not in the titles grid.
  * Video games: not verified.
  * Slot 5 is "before": revival strongman, bodybuilding, boxing and football
    came before the Calgary debut. He had no faction.
"""

ROWS = [
    dict(result="W", date="1975-08-08", promo="NWA",
         event="Dallas", opponent="Mad Dog Vachon",
         stip="Title change", title="NWA Texas Brass Knuckles Championship"),
    dict(result="W", date="1976-11-22", promo="NWA",
         event="West Palm Beach Auditorium", opponent="Dusty Rhodes",
         stip="Title change", title="NWA Florida Heavyweight Championship"),
    dict(result="W", date="1977-04-30", promo="WWF", landmark=True,
         event="Baltimore", opponent="Bruno Sammartino",
         stip="Title change, feet on the ropes; PWI Match of the Year",
         title="WWWF Heavyweight Championship"),
    dict(result="D", date="1978-01-25", promo="WWF", landmark=True,
         event="Orange Bowl, Miami", opponent="Harley Race",
         stip="One-hour draw, champion vs champion unification match",
         title="WWWF Heavyweight Championship"),
    dict(result="L", date="1978-02-20", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Bob Backlund",
         stip="Title change, pinned with his foot on the rope; PWI Match of the Year",
         title="WWWF Heavyweight Championship"),
    dict(result="W", date="1979-10-08", promo="CWA",
         event="CWA", opponent="Pat McGuinness",
         stip="Title change", title="CWA World Heavyweight Championship"),
    dict(result="L", date="1979-11-08", promo="CWA",
         event="Lexington, Kentucky", opponent="Jerry Lawler",
         stip="Title change", title="CWA World Heavyweight Championship"),
    dict(result="W", date="1987-11-04", promo="WWF",
         event="Halifax, Nova Scotia", opponent="Butch Reed",
         stip="Steel cage, three days before his last match", title=""),
]

DATA = dict(
    slug="superstar-billy-graham",
    name="Superstar Billy Graham",
    realname="Eldridge Wayne Coleman Jr.",
    epithet="The Man of the Hour",
    hook="Record, Title &amp; the Most Imitated Man in Wrestling",
    art="superstar-billy-graham",

    meta_desc=("Superstar Billy Graham: teenage bodybuilder, CFL lineman, Stu Hart trainee, and the "
               "man who took the WWWF title from Bruno Sammartino in 1977. 296 days as champion, "
               "Hall of Fame 2004. Sourced record and career."),
    og_desc=("Tie-dye, 22-inch arms and revival-tent promos: the 1977 title win over Bruno "
             "Sammartino, the loss to Bob Backlund, the 2002 liver transplant and the 2004 Hall "
             "of Fame, all sourced."),
    tw_desc="Superstar Billy Graham took the title from Bruno Sammartino and gave wrestling a new template.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1970",
    height_imp="6&#8242;4&#8243;",
    weight_lb="275",
    world_titles="1",
    vitals_tagline="The Man of the Hour",
    support_note="Profile &middot; Tribute &middot; Book",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/superstarbillygraham"),
        dict(ic="RIP", title="WWE Remembers", sub="WWE.com tribute", tag="Read",
             href="https://www.wwe.com/article/wwe-remembers-superstar-billy-graham"),
        dict(ic="BK", title="Tangled Ropes", sub="Book excerpt", tag="Read",
             href="https://www.wwe.com/superstars/halloffame/inductees/superstarbillygraham/book"),
        dict(ic="SI", title="Hogan &amp; Flair remember", sub="Sports Illustrated", tag="Read",
             href="https://www.si.com/wrestling/2023/05/23/hulk-hogan-ric-flair-reflect-on-the-life-of-wrestling-legend-superstar-billy-graham"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; WWWF Heavyweight Champion 1977&ndash;1978 &middot; inducted by Triple H",
    hero_tag="Phoenix, Arizona &middot; Paradise Valley, Arizona &middot; <em>Stampede &middot; AWA "
             "&middot; NWA &middot; WWWF &middot; WWF &middot; 1970&ndash;1987 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died May 17, 2023, in Phoenix, age 79",
    now_tail=(" &middot; WWE Hall of Fame 2004; Professional Wrestling Hall of Fame 2009; "
              "Wrestling Observer Hall of Fame 1996"),
    hstats=[
        dict(value="296",  x=False, label="Days as WWWF Champion"),
        dict(value="1",    x=True,  label="WWWF World Title"),
        dict(value="22 in", x=False, label="Arms, Pro Mr. America 1975"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From revival tents in Phoenix to the main event at the Garden",
    vlabel="Est. 1970 &middot; Paradise Valley, Arizona",
    mono="SBG",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Superstar Billy Graham</b> beat Bruno Sammartino for the WWWF Heavyweight Championship "
        "in Baltimore on April 30, 1977. He won with his feet on the ropes, with The Grand Wizard "
        "in his corner. It was the last time Sammartino lost that title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">296</span>'
        '<span class="pull-cap">days as champion, April 30, 1977 to February 20, 1978</span></span>'
        "Graham held the belt for 296 days. WWE.com calls it the longest reign by any villain in "
        "its history. Bob Backlund took it at Madison Square Garden on February 20, 1978, pinning "
        "him while Graham's foot was on the rope.",

        "He was born Eldridge Wayne Coleman Jr. in Phoenix on June 7, 1943. As a teenager he "
        "preached at religious revivals and added feats of strength to the sermons. He won the "
        "West Coast division of Mr. Teenage America in 1961. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5</span>'
        '<span class="pull-cap">CFL games for the Montreal Alouettes in 1968, after a tryout with the Calgary Stampeders</span></span>'
        "Football came next, from the Waterbury Orbits to the Oakland Raiders roster to five CFL "
        "games in Montreal. A teammate, Bob Lueck, sent him to Stu Hart in Calgary. He debuted "
        "for Hart's Stampede Wrestling on January 16, 1970, and took his ring name that August in "
        "tribute to the evangelist Billy Graham.",

        "He worked Los Angeles, San Francisco with Pat Patterson, and the AWA, where he feuded with "
        "Wahoo McDaniel and Verne Gagne. PWI named him its most hated wrestler of 1973. He won "
        "titles in Dallas and Florida, beating Dusty Rhodes for the Florida belt in 1976, before "
        "the WWWF made him champion. "
        '<span class="pull pull--q" aria-hidden="true"><span class="pull-quote">&ldquo;The most '
        'imitated man to ever step in the ring.&rdquo; Triple H, May 2023</span></span>'
        "WWE.com says his interviews, tie-dye and physique inspired Hulk Hogan, Jesse Ventura and "
        "Scott Steiner. Triple H, who inducted him into the Hall of Fame in 2004, called him the "
        "most imitated man in wrestling. Hogan later made his habit of calling everyone "
        "&ldquo;brother&rdquo; famous.",

        "He was open about steroids. In his 2006 book Tangled Ropes he wrote of a &ldquo;gluttonous "
        "consumption of anabolic steroids&rdquo; and said they had worn away his joints. In the "
        "early 1990s he sued the WWF and a doctor, saying he had been forced to take them, and the "
        "suit failed because he had used them for about a decade before he arrived. He later spoke "
        "out against steroid use in sports. He had hepatitis C and cirrhosis, and received a liver "
        "transplant in 2002.",

        "His last run ended with hip and ankle trouble. He beat Butch Reed in a cage in Halifax on "
        "November 4, 1987, wrestled Reed for the last time in St. Louis three days later, and "
        "commentated for the WWF until 1989. His relationship with WWE broke down in 2009 and was "
        "repaired with a legends contract in 2015. He died in Phoenix on May 17, 2023, at 79.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "CWA"],
        promo_labels={"NWA": "NWA territories", "WWF": "WWWF / WWF", "CWA": "CWA"},
        stats=[
            ("1&times;", "WWWF World title"),
            ("296",      "Days as champion"),
            ("60:00",    "Draw with Harley Race"),
            ("2",        "PWI Matches of the Year"),
            ("4",        "Singles titles"),
            ("1987",     "Last match"),
        ],
        lead=("Eight documented bouts from 1975 to 1987, a highlight subset and not a career count. "
              "No career win&ndash;loss total is published because none was verified. His debut "
              "and his last match, against Butch Reed on November 7, 1987, are left out because no "
              "source gave the result. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWWF Heavyweight"),
            ("296",      "Days"),
            ("3",        "Halls of fame"),
            ("2004",     "WWE Hall of Fame"),
        ],
        lead=("One world title in New York and three regional singles titles. The day count matches "
              "the dates. WWE.com rounds the reign to &ldquo;nearly 10 months.&rdquo;"),
        rows=[
            dict(ic="W", name="WWWF Heavyweight Championship", count="1",
                 sub="<b>296 days</b>: April 30, 1977, beat Bruno Sammartino in Baltimore, to February "
                     "20, 1978, lost to Bob Backlund at Madison Square Garden"),
            dict(ic="S", name="NWA Florida Heavyweight Championship", count="1",
                 sub="Won from Dusty Rhodes, West Palm Beach, November 22, 1976"),
            dict(ic="S", name="NWA Texas Brass Knuckles Championship", count="1",
                 sub="Won from Mad Dog Vachon in Dallas, August 8, 1975"),
            dict(ic="S", name="CWA World Heavyweight Championship", count="1",
                 sub="October 8, 1979, from Pat McGuinness, to November 8, 1979, lost to Jerry "
                     "Lawler in Lexington, Kentucky"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; inducted by Triple H on March 14, 2004, the night before "
                     "WrestleMania XX"),
            dict(ic="HOF", name="Other halls of fame", count="2",
                 sub="Wrestling Observer (1996) &middot; Professional Wrestling Hall of Fame (2009)"),
            dict(ic="PWI", name="PWI Match of the Year", count="2",
                 sub="1977 vs Bruno Sammartino &middot; 1978 vs Bob Backlund"),
            dict(ic="PWI", name="PWI Most Hated Wrestler of the Year", count="1", sub="1973"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Sermons, barbells and shoulder pads came before the tie-dye.",
        cards=[
            dict(era="Late 1950s",
                 name="The revival strongman",
                 members="Phoenix, Arizona",
                 desc="A devout Christian as a teenager, he worked religious revivals and added feats "
                      "of strength to the sermons. The word &ldquo;brother&rdquo; came from there."),
            dict(era="1961&ndash;1968",
                 name="The bodybuilder",
                 members="Mr. Teenage America &middot; Gold&rsquo;s Gym, Santa Monica",
                 desc="Won the West Coast division of Mr. Teenage America in 1961. In 1968 he trained "
                      "in Santa Monica alongside Arnold Schwarzenegger, Franco Columbu and Dave Draper."),
            dict(era="1966&ndash;1969",
                 name="The football player",
                 members="Waterbury Orbits &middot; Oakland Raiders &middot; Montreal Alouettes &middot; Las Vegas Cowboys",
                 desc="Tried out with the CFL&rsquo;s Calgary Stampeders in 1968 and played five games "
                      "for the Montreal Alouettes. He also lost his only pro boxing debut by "
                      "first-round knockout."),
            dict(era="1969&ndash;1970",
                 name="Stu Hart&rsquo;s Calgary",
                 members="Stampede Wrestling &middot; sent by Bob Lueck",
                 desc="Trained by Stu Hart and debuted against Dan Kroffat on January 16, 1970."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three looks, one voice.",
        cards=[
            dict(mono="BG", era="1970&ndash;1975", name="Billy Graham",
                 desc="Named for the evangelist in August 1970. Billed as a brother of Dr. Jerry "
                      "Graham in Los Angeles, then a hated heel in the AWA."),
            dict(mono="SS", era="WWWF &middot; 1975&ndash;1978", name="Superstar",
                 desc="Tie-dye, feather boas, 22-inch arms and Muhammad Ali-style interviews. "
                      "&ldquo;The man of the hour, the man with the power, too sweet to be sour.&rdquo;"),
            dict(mono="KG", era="1980&ndash;1983", name="The bald karate look",
                 desc="Shaved head, beard and karate pants, leaner. He chased Bob Backlund in the WWF "
                      "from August 1982 to April 1983 without regaining the title."),
            dict(mono="B2B", era="1985&ndash;1987", name="The comeback",
                 desc="Bulked back up and back in tie-dye, with &ldquo;Bad to the Bone&rdquo; as his "
                      "music per Wikipedia. A fan favorite in the WWF from June 1986."),
            dict(mono="MIC", era="1987&ndash;1989", name="Manager and commentator",
                 desc="Retired from the ring at 44 and moved to managing and the broadcast table."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Phoenix to Calgary to Madison Square Garden, and home to Phoenix.",
        rows=[
            dict(year="1943", title="Born in Phoenix", desc="June 7, as Eldridge Wayne Coleman Jr."),
            dict(year="1961", title="Mr. Teenage America (West Coast)", desc="His first bodybuilding win."),
            dict(year="1968", title="CFL", desc="Calgary Stampeders tryout, then five games with the Montreal Alouettes."),
            dict(year="1970", title="Debut", desc="Stampede Wrestling, January 16, against Dan Kroffat. Takes the name Billy Graham in August."),
            dict(year="1971", title="San Francisco", desc="Teams with Pat Patterson for Roy Shire."),
            dict(year="1973", title="AWA", desc="Feuds with Wahoo McDaniel; PWI Most Hated Wrestler of the Year."),
            dict(year="1975", title="Texas, then the WWWF", desc="Wins the Brass Knuckles title on August 8 and debuts in Boston Garden on October 25."),
            dict(year="1976", title="Florida champion", desc="Beats Dusty Rhodes on November 22."),
            dict(year="1977", title="WWWF Champion", desc="Beats Bruno Sammartino in Baltimore on April 30."),
            dict(year="1978", title="Race, then Backlund", desc="One-hour draw with Harley Race on January 25. Loses the title to Bob Backlund on February 20."),
            dict(year="1979", title="CWA World Champion", desc="Wins it October 8 and loses it to Jerry Lawler on November 8."),
            dict(year="1980", title="Strongman", desc="Seventh at World&rsquo;s Strongest Man at 325 lb."),
            dict(year="1982", title="Bald return", desc="Back in the WWF in karate pants through April 1983."),
            dict(year="1986", title="Hip replacement", desc="Returns in June as a fan favorite; told in August he needs a new hip."),
            dict(year="1987", title="Last match", desc="Cage win over Butch Reed in Halifax on November 4; last bout with Reed in St. Louis on November 7."),
            dict(year="2002", title="Liver transplant", desc="After hepatitis C and cirrhosis."),
            dict(year="2004", title="Hall of Fame", desc="Inducted by Triple H on March 14."),
            dict(year="2006", title="Tangled Ropes", desc="Autobiography with Keith Greenberg, published by WWE on January 10."),
            dict(year="2009", title="The ring on eBay", desc="Sells his Hall of Fame ring to pay medical bills and leaves a WWE consulting role."),
            dict(year="2015", title="Legends contract", desc="Signed in November; renewed in 2021."),
            dict(year="2023", title="Dies at 79", desc="May 17, in Phoenix."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The champion he dethroned, the one who dethroned him, and a friend.",
        cards=[
            dict(name="Bruno Sammartino",
                 desc="Graham ended his 1,237-day second reign in Baltimore on April 30, 1977. PWI "
                      "named it Match of the Year."),
            dict(name="Bob Backlund",
                 desc="Pinned Graham at the Garden on February 20, 1978, with Graham&rsquo;s foot on "
                      "the rope. Graham chased him again in 1982 and 1983 and never won it back."),
            dict(name="Dusty Rhodes",
                 desc="Lost the Florida title to Graham in 1976, then fought him in the WWWF, including "
                      "a Texas Bullrope match. Off camera he was Graham&rsquo;s friend and godfather to "
                      "his son Joey."),
            dict(name="Harley Race",
                 desc="NWA champion against WWWF champion at the Orange Bowl on January 25, 1978. It "
                      "went the full hour to a draw."),
            dict(name="Wahoo McDaniel",
                 desc="His main AWA rival in 1973 and 1974."),
            dict(name="Jerry Lawler",
                 desc="Took the CWA World title from him in Lexington, Kentucky, on November 8, 1979."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="A book, two films and a lot of imitators.",
        rows=[
            dict(when="1968", title="Muscle Fitness photo shoot", kind="Magazine",
                 desc="Shot with Arnold Schwarzenegger."),
            dict(when="2006", title="Tangled Ropes", kind="Book",
                 desc="Autobiography with Keith Greenberg, WWE Books. Wrestling Observer Best Pro "
                      "Wrestling Book of 2006."),
            dict(when="WWE", title="20 Years Too Soon", kind="Film",
                 desc="WWE documentary on his career."),
            dict(when="2013", title="Full Disclosure", kind="Film",
                 desc="Follow-up feature from Seriocity Productions."),
            dict(when="2023", title="Tributes", kind="Legacy",
                 desc="Hulk Hogan: &ldquo;He was decades ahead of his time.&rdquo; Ric Flair: "
                      "&ldquo;He and Dusty were the two biggest influences on me.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("296",  "Day reign"),
            ("22 in", "Biceps, 1975"),
            ("60:00", "Race draw"),
        ],
        rows=[
            dict(name="Ended Bruno Sammartino's last reign",
                 sub="Baltimore, April 30, 1977. Sammartino never lost the title again."),
            dict(name="Longest villain reign, per WWE",
                 sub="WWE.com calls his nearly 10 months the longest reign by a ring villain in its history."),
            dict(name="Champion vs champion",
                 sub="One-hour draw with NWA champion Harley Race at the Orange Bowl, January 25, 1978."),
            dict(name="Back-to-back PWI Matches of the Year",
                 sub="1977 against Sammartino and 1978 against Backlund."),
            dict(name="Best Developed Arms, Pro Mr. America 1975",
                 sub="World Bodybuilding Guild, with 22-inch biceps."),
            dict(name="Seventh at World's Strongest Man, 1980",
                 sub="Competing at 325 lb."),
            dict(name="Played in the CFL",
                 sub="Five games for the Montreal Alouettes in 1968."),
            dict(name="Three halls of fame",
                 sub="Wrestling Observer 1996, WWE 2004, Professional Wrestling Hall of Fame 2009."),
        ],
        footnote=("Wikipedia credits him with 19 sold-out Madison Square Garden main events and a "
                  "605 lb bench press in 1968. Neither was confirmed by a second source, so neither "
                  "is printed as fact above."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/superstarbillygraham"),
        dict(k="WWE.com", v="WWE remembers Superstar Billy Graham",
             href="https://www.wwe.com/article/wwe-remembers-superstar-billy-graham"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/%22Superstar%22_Billy_Graham"),
        dict(k="The Ringer", v="Obituary, May 22, 2023",
             href="https://www.theringer.com/wwe/2023/5/22/23732142/superstar-billy-graham-obituary-pro-wrestling-wwe-hall-of-fame"),
        dict(k="Sports Illustrated", v="Hogan and Flair remember Graham",
             href="https://www.si.com/wrestling/2023/05/23/hulk-hogan-ric-flair-reflect-on-the-life-of-wrestling-legend-superstar-billy-graham"),
        dict(k="CBS News", v="Death report, May 18, 2023",
             href="https://www.cbsnews.com/news/superstar-billy-graham-wwe-hall-of-famer-dead-79"),
        dict(k="ProWrestling.net", v="Death report, May 17, 2023",
             href="https://prowrestling.net/site/2023/05/17/superstar-billy-graham-dead-at-age-79/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/superstar-billy-graham.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Superstar Billy Graham win the WWWF title?",
            a="April 30, 1977, in Baltimore. He beat Bruno Sammartino with his feet on the ropes, "
              "with The Grand Wizard in his corner.",
            q_ld="When did Superstar Billy Graham win the WWE Championship?",
            a_ld="Superstar Billy Graham beat Bruno Sammartino for the WWWF Heavyweight Championship "
                 "in Baltimore on April 30, 1977."),
        dict(
            q="How long was Superstar Billy Graham champion?",
            a="296 days, from April 30, 1977 to February 20, 1978. WWE.com calls it nearly 10 months "
              "and the longest reign by a villain in its history.",
            q_ld="How long did Superstar Billy Graham hold the WWWF Championship?",
            a_ld="Superstar Billy Graham held the WWWF Heavyweight Championship for 296 days, from "
                 "April 30, 1977 to February 20, 1978."),
        dict(
            q="Who beat Superstar Billy Graham for the title?",
            a="Bob Backlund, at Madison Square Garden on February 20, 1978. Graham's foot was on the "
              "rope during the pin.",
            q_ld="Who beat Superstar Billy Graham for the WWWF Championship?",
            a_ld="Bob Backlund pinned Superstar Billy Graham at Madison Square Garden on February 20, "
                 "1978 to win the WWWF Heavyweight Championship."),
        dict(
            q="Did Superstar Billy Graham play pro football?",
            a="Yes. He played for the Waterbury Orbits in 1966, was on the Oakland Raiders roster in "
              "1967 without playing, tried out with the Calgary Stampeders in 1968, and played five "
              "CFL games for the Montreal Alouettes. He finished with the Las Vegas Cowboys in 1969.",
            q_ld="Did Superstar Billy Graham play in the CFL?",
            a_ld="Yes. Superstar Billy Graham played five games for the Montreal Alouettes of the "
                 "Canadian Football League in 1968 after trying out with the Calgary Stampeders."),
        dict(
            q="Who trained Superstar Billy Graham?",
            a="Stu Hart, in Calgary. He debuted for Stampede Wrestling against Dan Kroffat on January "
              "16, 1970.",
            q_ld="Who trained Superstar Billy Graham to wrestle?",
            a_ld="Stu Hart trained Superstar Billy Graham in Calgary. Graham debuted for Stampede "
                 "Wrestling on January 16, 1970."),
        dict(
            q="Who did Superstar Billy Graham influence?",
            a="WWE names Hulk Hogan, Jesse Ventura, Ric Flair and Scott Steiner. Triple H, who "
              "inducted him into the Hall of Fame, called him the most imitated man to ever step in "
              "the ring. Hogan's use of &ldquo;brother&rdquo; came from Graham.",
            q_ld="Which wrestlers were influenced by Superstar Billy Graham?",
            a_ld="WWE says Superstar Billy Graham's interviews, fashion and physique inspired Hulk "
                 "Hogan, Jesse Ventura and Scott Steiner. Ric Flair and Triple H have also named him "
                 "as an influence."),
        dict(
            q="Did Superstar Billy Graham use steroids?",
            a="Yes, by his own account. In Tangled Ropes he wrote of his &ldquo;gluttonous consumption "
              "of anabolic steroids.&rdquo; An early-1990s lawsuit claiming the WWF forced him to take "
              "them failed, because he had used them for about a decade before joining. He later "
              "spoke against steroid use.",
            q_ld="Did Superstar Billy Graham admit to steroid use?",
            a_ld="Yes. Superstar Billy Graham wrote about his heavy anabolic steroid use in his 2006 "
                 "autobiography Tangled Ropes and later spoke out against steroids in sports."),
        dict(
            q="Why did Superstar Billy Graham need a liver transplant?",
            a="He had hepatitis C and cirrhosis, and received a new liver in 2002. The Ringer links "
              "the hepatitis to years of bleeding in the ring.",
            q_ld="When did Superstar Billy Graham have a liver transplant?",
            a_ld="Superstar Billy Graham received a liver transplant in 2002 after hepatitis C and "
                 "cirrhosis."),
        dict(
            q="Who inducted Superstar Billy Graham into the Hall of Fame?",
            a="Triple H, on March 14, 2004, the night before WrestleMania XX.",
            q_ld="Who inducted Superstar Billy Graham into the WWE Hall of Fame?",
            a_ld="Triple H inducted Superstar Billy Graham into the WWE Hall of Fame on March 14, 2004."),
        dict(
            q="When did Superstar Billy Graham die?",
            a="May 17, 2023, in Phoenix, at 79. WWE announced it the next day.",
            q_ld="When did Superstar Billy Graham die?",
            a_ld="Superstar Billy Graham died on May 17, 2023, in Phoenix, Arizona, at the age of 79."),
        dict(
            q="Where did the name Billy Graham come from?",
            a="He took it in August 1970 as a tribute to the evangelist Billy Graham. He had preached "
              "at revivals as a teenager.",
            q_ld="Why was the wrestler called Billy Graham?",
            a_ld="Eldridge Wayne Coleman took the ring name Billy Graham in 1970 as a tribute to the "
                 "evangelist of the same name."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Eldridge Wayne Coleman Jr."),
        dict(label="Born", value="June 7, 1943", sub="Phoenix, Arizona"),
        dict(label="Died", value="May 17, 2023", sub="Phoenix, Arizona &middot; age 79"),
        dict(label="Billed from", value="Paradise Valley, Arizona", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="193 cm &middot; as billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; as billed"),
        dict(label="Trained by", value="Stu Hart"),
        dict(label="Debut", value="January 16, 1970", sub="Stampede Wrestling, vs Dan Kroffat"),
        dict(label="Last match", value="November 7, 1987",
             sub="St. Louis, vs Butch Reed &middot; result not verified"),
        dict(label="Signature", value="Bear hug", sub="per WWE.com"),
        dict(label="Manager", value="The Grand Wizard", sub="WWWF title run"),
        dict(label="Hall of Fame", value="Class of 2004", sub="inducted by Triple H"),
        dict(label="Also known as", value="Billy Graham &middot; Wayne Coleman"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1943-06-07",
    bornplace="Phoenix, Arizona, United States",
    nationality="United States",
    height_cm=193,
    weight_kg=125,
    ld=dict(
        alternateName=["Billy Graham", "Wayne Coleman", "Eldridge Wayne Coleman Jr.",
                       "The Man of the Hour"],
        award=["WWWF Heavyweight Championship (1 reign, 296 days, 1977-1978)",
               "NWA Florida Heavyweight Championship (1976)",
               "NWA Texas Brass Knuckles Championship (1975)",
               "CWA World Heavyweight Championship (1979)",
               "WWE Hall of Fame (Class of 2004)",
               "Professional Wrestling Hall of Fame (2009)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "PWI Match of the Year (1977, 1978)"],
        knowsAbout=["Professional wrestling", "WWE", "Bodybuilding", "Canadian football"],
        description="Superstar Billy Graham (Eldridge Wayne Coleman Jr.) was an American professional "
                    "wrestler and bodybuilder from Phoenix. A former CFL player trained by Stu Hart, he "
                    "beat Bruno Sammartino for the WWWF Heavyweight Championship on April 30, 1977 and "
                    "held it for 296 days until Bob Backlund beat him on February 20, 1978. His look and "
                    "interviews influenced Hulk Hogan, Jesse Ventura and Triple H, who inducted him into "
                    "the WWE Hall of Fame in 2004. He died on May 17, 2023.",
        deathDate="2023-05-17",
        sameAs=["https://en.wikipedia.org/wiki/%22Superstar%22_Billy_Graham",
                "https://www.wwe.com/superstars/superstarbillygraham"],
    ),
)
