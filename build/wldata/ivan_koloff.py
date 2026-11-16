# -*- coding: utf-8 -*-
"""Ivan Koloff - dossier data.

Compiled November 16, 2026, FROM data/ivan-koloff.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Legend page. Ivan Koloff died February 18, 2017, at 74, at home in
Winterville, North Carolina, of liver cancer (Wikipedia, AP via CBS, Slam).
Status describes legacy only: WWE Hall of Fame Legacy Class of 2025.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Koloff match was confirmed.
  * No walk-out band: no entrance theme was verified.
  * No social links (he died in 2017).
  * Tag reigns follow the Mid-Atlantic lineage on wrestling-titles.com and
    match build/wldata/nikita_koloff.py. The first Russians reign ended in
    Shelby on July 8 (wrestling-titles.com) or July 9, 1985 (Wikipedia). The
    row uses July 9 to agree with the Morton, Gibson and Smash pages.
  * The May 1987 Ivan Koloff and Manny Fernandez reign is shown as disputed
    and is not counted. No exact day exists, so it is a titles line, and the
    row is the May 26, 1987 Spokane phantom change that ended it.
  * Pedro Morales date (February 8, 1971) is computed from Wikipedia's "21
    days" plus an F4W headline. Flagged in the .md.
  * Singles title reigns (Mid-Atlantic, TV) are counts only: no dates found.
  * Birthplace is disputed (Montreal vs an Ottawa Valley farm in Ontario),
    so the page says Canadian-born and names both.
"""

ROWS = [
    # ---- WWWF
    dict(result="W", date="1971-01-18", promo="WWWF", landmark=True,
         event="Madison Square Garden, New York", opponent="Bruno Sammartino",
         stip="Top-rope knee drop; ends a reign of nearly eight years",
         title="WWWF World Heavyweight Championship"),
    dict(result="L", date="1971-02-08", promo="WWWF", landmark=True,
         event="Madison Square Garden, New York", opponent="Pedro Morales",
         stip="21 days after the Sammartino win; crowd of 21,812",
         title="WWWF World Heavyweight Championship"),
    dict(result="L", date="1975-12-15", promo="WWWF",
         event="Madison Square Garden, New York", opponent="Bruno Sammartino",
         stip="The first steel cage match at the Garden", title=""),
    # ---- Mid-Atlantic / Jim Crockett Promotions
    dict(result="W", date="1981-02-22", promo="JCP", type="tag",
         event="Greensboro, North Carolina", opponent="Paul Jones & The Masked Superstar",
         stip="With Ray Stevens; first reign", title="NWA World Tag Team Championship"),
    dict(result="L", date="1981-03-22", promo="JCP", type="tag",
         event="Greensboro, North Carolina", opponent="Paul Jones & The Masked Superstar",
         stip="With Ray Stevens", title="NWA World Tag Team Championship"),
    dict(result="W", date="1984-05-02", promo="JCP", type="tag",
         event="TV taping, Spartanburg, South Carolina", opponent="Jack Brisco & Jerry Brisco",
         stip="With Don Kernodle; announced as new champions", title="NWA World Tag Team Championship"),
    dict(result="W", date="1984-05-08", promo="JCP", type="tag",
         event="Raleigh, North Carolina", opponent="The Youngbloods",
         stip="With Don Kernodle; title retained", title="NWA World Tag Team Championship"),
    dict(result="W", date="1985-03-18", promo="JCP", type="tag", landmark=True,
         event="Fayetteville, North Carolina", opponent="Dusty Rhodes & Manny Fernandez",
         stip="With Nikita Koloff; the Russians' first reign", title="NWA World Tag Team Championship"),
    dict(result="D", date="1985-07-06", promo="JCP", type="tag",
         event="Great American Bash 1985, Charlotte Memorial Stadium",
         opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="With Krusher Khruschev; NWA vs AWA champions, double DQ",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1985-07-09", promo="JCP", type="tag",
         event="Shelby, North Carolina", opponent="The Rock 'n' Roll Express",
         stip="With Krusher Khruschev under the Freebird Rule; one source says July 8",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1985-10-13", promo="JCP", type="tag",
         event="Charlotte, North Carolina", opponent="The Rock 'n' Roll Express",
         stip="With Nikita Koloff; second Russians reign", title="NWA World Tag Team Championship"),
    dict(result="L", date="1985-11-28", promo="JCP", type="tag", landmark=True,
         event="Starrcade '85, Greensboro", opponent="The Rock 'n' Roll Express",
         stip="Steel cage, with Nikita; Morton rolls up Ivan", title="NWA World Tag Team Championship"),
    dict(result="L", date="1986-07-03", promo="JCP", type="tag",
         event="Great American Bash tour, Washington, D.C.",
         opponent="Road Warrior Hawk, Road Warrior Animal & Magnum T.A.",
         stip="Steel cage six-man, with Nikita and Krusher Khruschev", title=""),
    dict(result="L", date="1986-07-04", promo="JCP", type="tag",
         event="Great American Bash tour, Memphis", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Double chain match, with Krusher Khruschev", title=""),
    dict(result="L", date="1986-07-05", promo="JCP", type="tag", landmark=True,
         event="Great American Bash tour, Charlotte", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Double Russian chain match, with Nikita", title=""),
    dict(result="L", date="1986-07-10", promo="JCP", type="tag",
         event="Great American Bash tour, Charleston, West Virginia",
         opponent="Road Warrior Hawk, Road Warrior Animal & Dusty Rhodes",
         stip="Steel cage six-man, with Nikita and Krusher Khruschev", title=""),
    dict(result="L", date="1986-07-18", promo="JCP", type="tag",
         event="Great American Bash tour, Richmond", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="With Nikita", title=""),
    dict(result="L", date="1986-07-21", promo="JCP", type="tag",
         event="Great American Bash tour, Fayetteville", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Steel cage, with Nikita", title=""),
    dict(result="L", date="1986-07-23", promo="JCP", type="tag",
         event="Great American Bash tour, Johnson City", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Double Russian chain match, with Nikita", title=""),
    dict(result="W", date="1986-09-26", promo="JCP", type="tag", landmark=True,
         event="Jim Crockett Promotions", opponent="Kansas Jayhawks",
         stip="With Krusher Khruschev; tournament final, the first champions",
         title="NWA United States Tag Team Championship"),
    dict(result="L", date="1986-12-09", promo="JCP", type="tag",
         event="Jim Crockett Promotions", opponent="Ron Garvin & Barry Windham",
         stip="With Krusher Khruschev", title="NWA United States Tag Team Championship"),
    dict(result="L", date="1987-05-26", promo="JCP", type="tag",
         event="Spokane, Washington", opponent="The Rock 'n' Roll Express",
         stip="With Manny Fernandez; phantom title change that ends the disputed claim",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1987-07-31", promo="JCP",
         event="Great American Bash tour, Miami", opponent="Mike Rotunda",
         stip="Title match", title="NWA Florida Heavyweight Championship"),
    dict(result="L", date="1988-07-10", promo="JCP", type="tag",
         event="The Great American Bash 1988, Baltimore Arena",
         opponent="Road Warrior Hawk, Road Warrior Animal, Steve Williams, Jimmy Garvin & Ron Garvin",
         stip="Tower of Doom, with Kevin Sullivan, Mike Rotunda, Al Perez and the Russian Assassin",
         title=""),
    # ---- 1990s
    dict(result="W", date="1993-07-06", promo="ECW",
         event="Eastern Championship Wrestling", opponent="The Sandman",
         stip="Number one contender match", title="ECW Heavyweight Championship"),
    dict(result="L", date="1994-07-22", promo="IND",
         event="National Championship Wrestling", opponent="Ron Garvin",
         stip="Retires afterward", title=""),
    # ---- Comeback
    dict(result="W", date="2005-08-27", promo="IND", landmark=True,
         event="WrestleReunion", opponent="Dominic DeNucci",
         stip="Russian chain match", title=""),
    dict(result="L", date="2013-07-19", promo="IND",
         event="Mega Pro", opponent="Shane Douglas",
         stip="Extreme Rules match", title=""),
    dict(result="L", date="2013-11-16", promo="IND", landmark=True,
         event="Rome, Georgia", opponent="Bob Armstrong",
         stip="Last match", title=""),
]

DATA = dict(
    slug="ivan-koloff",
    name="Ivan Koloff",
    realname="Oreal Perras",
    epithet="The Russian Bear",
    hook="The Night the Garden Went Silent",
    art="ivan-koloff",

    meta_desc=("Ivan Koloff: the Canadian billed from Moscow who ended Bruno Sammartino's first "
               "WWWF reign on January 18, 1971, then held the NWA World Tag Team title with Ray "
               "Stevens, Don Kernodle and Nikita Koloff. Russian chain matches, ministry, Hall of "
               "Fame. Full sourced record."),
    og_desc=("A dairy-farm kid from Canada, billed as the Russian Bear. He pinned Bruno at the "
             "Garden, then built the Russians with Nikita and Krusher Khruschev. Sourced."),
    tw_desc="Ivan Koloff: the Russian Bear who ended Bruno Sammartino's first reign at Madison Square Garden.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1963",
    height_imp="5&#8242;9&#8243;",
    weight_lb="298",
    vitals_tagline="The Russian Bear",
    support_note="Read &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/ivan-koloff"),
        dict(ic="HOF", title="Hall of Fame 2025", sub="Legacy Class", tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/article/kamala-dory-funk-sr-ivan-koloff-legacy"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Ivan_Koloff"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWWF Champion 1971 &middot; 4&times; NWA World Tag Team Champion &middot; First NWA US Tag Champion &middot; WWE Hall of Fame 2025",
    hero_tag="Canadian-born &middot; billed from Moscow &middot; <em>WWWF &middot; Jim Crockett "
             "Promotions &middot; 1963&ndash;2013</em>",
    now_label="1942&ndash;2017",
    now_bold="Died February 18, 2017, at 74",
    now_tail=(" &middot; WWE Hall of Fame Legacy Class of 2025 &middot; Wrestling Observer Hall "
              "of Fame 2015"),
    hstats=[
        dict(value="21",   x=False, label="Days as WWWF Champion"),
        dict(value="4",    x=True,  label="NWA World Tag Reigns"),
        dict(value="1986", x=False, label="First US Tag Champs"),
        dict(value="2025", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From Red McNulty to the man who beat Bruno",
    vlabel="Est. 1963 &middot; Canada",
    mono="IK",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Ivan Koloff</b> was born Oreal Perras in Canada on August 25, 1942. He trained at "
        "Jack Wentworth's school in Hamilton, Ontario, and debuted in 1963 as Red McNulty, an "
        "Irish heel in an eyepatch. In Montreal in 1967 he shaved his head and became Ivan "
        "Koloff, billed from Moscow. He took the name from the Bulgarian wrestler Dan Kolov.",

        "Lou Albano brought him into the WWWF. On January 18, 1971, at Madison Square Garden, "
        "he pinned Bruno Sammartino with a knee drop from the top rope. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1.18.71</span>'
        '<span class="pull-cap">Sammartino&rsquo;s first reign ends at the Garden</span></span>'
        "The reign had lasted nearly eight years. Albano said dead silence came down. Koloff "
        "lost the belt to Pedro Morales 21 days later, so two fan favorites never had to face "
        "each other. Sammartino beat him in the Garden's first steel cage match in 1975.",

        "In the Mid-Atlantic territory he held the NWA World Tag Team title four official times. "
        "He won it with Ray Stevens in 1981 and with Don Kernodle in 1984. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">Official NWA World Tag reigns, two with Nikita Koloff</span></span>'
        "In 1985 he formed the Russians with his storyline nephew Nikita Koloff and Krusher "
        "Khruschev. They won the belts on March 18 and October 13, 1985, and lost them both "
        "times to the Rock 'n' Roll Express. In 1986 he and Khruschev became the first NWA United "
        "States Tag Team Champions. He was known for the Russian chain match.",

        "He left Jim Crockett Promotions in January 1989, worked ECW's first card in 1992 and "
        "retired in 1994. He came back in 2004 and beat Dominic DeNucci in a Russian chain match "
        "at WrestleReunion in 2005. His last match was November 16, 2013. After years of drug and "
        "alcohol abuse he became a born-again Christian and an ordained minister. He died of "
        "liver cancer on February 18, 2017, at his home in Winterville, North Carolina. WWE "
        "inducted him into its Hall of Fame as a Legacy inductee in 2025.",

        "Some details need care. Wikipedia and the AP say he was born in Montreal. Slam "
        "Wrestling and the Mid-Atlantic Hall of Heroes say he grew up on an Ontario dairy farm. "
        "WWE.com bills him at 6 feet 1, Wikipedia at 5 feet 9. Sources put the first Russians "
        "title loss on July 8 or July 9, 1985. A May 1987 reign with Manny Fernandez is listed "
        "as unofficial, and this page does not count it.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWWF", "JCP", "ECW", "IND"],
        promo_labels={"WWWF": "WWWF", "JCP": "Mid-Atlantic / Crockett", "ECW": "ECW",
                      "IND": "Independents"},
        stats=[
            ("1&times;", "WWWF title"),
            ("4&times;", "NWA World Tag titles"),
            ("2&times;", "NWA US Tag titles"),
            ("1975",     "First MSG cage"),
            ("2005",     "WrestleReunion"),
            ("2013",     "Last match"),
        ],
        lead=("Twenty-nine documented bouts and title changes from 1971 to 2013, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",  "WWWF World reign"),
            ("4",  "NWA World Tag reigns"),
            ("2",  "NWA US Tag reigns"),
            ("7",  "Georgia Tag reigns"),
        ],
        lead="One world title for 21 days. Tag gold for a decade.",
        rows=[
            dict(ic="W", name="WWWF World Heavyweight Championship", count="1",
                 sub="January 18, 1971, Madison Square Garden, over Bruno Sammartino &middot; lost to "
                     "Pedro Morales 21 days later"),
            dict(ic="T", name="NWA World Tag Team Championship", count="4",
                 sub="Mid-Atlantic lineage &middot; with Ray Stevens, February 22, 1981, Greensboro, "
                     "to March 22, 1981 &middot; with Don Kernodle, announced May 2, 1984 &middot; "
                     "with Nikita Koloff, March 18, 1985, Fayetteville, with Krusher Khruschev also "
                     "defending; lost in Shelby July 8 or 9, 1985 &middot; with Nikita, October 13, "
                     "1985, Charlotte, to the Starrcade '85 cage, November 28, 1985 &middot; a May "
                     "1987 claim with Manny Fernandez is listed as unofficial"),
            dict(ic="US", name="NWA United States Tag Team Championship", count="2",
                 sub="With Krusher Khruschev, the first champions, September 26 to December 9, 1986 "
                     "&middot; with Dick Murdoch"),
            dict(ic="6", name="NWA World Six-Man Tag Team Championship", count="2",
                 sub="With Nikita Koloff and Krusher Khruschev &middot; with the Barbarian and the "
                     "Warlord &middot; Nikita's own article lists more reigns"),
            dict(ic="MA", name="NWA Mid-Atlantic Heavyweight Championship", count="3",
                 sub="Dates not verified"),
            dict(ic="TV", name="NWA Television Championship", count="3",
                 sub="Plus two NWA Mid-Atlantic Television reigns; dates not verified"),
            dict(ic="GA", name="NWA Georgia Tag Team Championship", count="7",
                 sub="With Ole Anderson and Alexis Smirnoff"),
            dict(ic="IW", name="IWA World Tag Team Championship", count="1",
                 sub="With Mad Dog Vachon, International Wrestling Enterprise, Japan, 1973"),
            dict(ic="LG", name="NWA Charlotte Legends Championship", count="1",
                 sub="His last title, over the Barbarian in a Russian chain match"),
            dict(ic="HOF", name="Halls of Fame", count="4",
                 sub="WWE Legacy Class 2025 &middot; Wrestling Observer 2015 &middot; Pro Wrestling "
                     "Hall of Fame 2011 &middot; Mid-Atlantic Hall of Heroes 2008"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('The Russians had no tag team page of their own. The partners do: '
              '<a class="opp-link" href="/wrestlers/nikita-koloff/">Nikita Koloff</a> and '
              '<a class="opp-link" href="/wrestlers/smash/">Krusher Khruschev</a>, later Smash of '
              'Demolition. The team that beat them twice: '
              '<a class="opp-link" href="/tag-teams/the-rock-n-roll-express/">the Rock &rsquo;n&rsquo; '
              'Roll Express</a>.'),
        cards=[
            dict(era="Mid-Atlantic &middot; 1981",
                 name="With Ray Stevens",
                 members="Ivan Koloff, Ray Stevens",
                 desc="NWA World Tag Team Champions from February 22 to March 22, 1981."),
            dict(era="Mid-Atlantic &middot; 1984",
                 name="With Don Kernodle",
                 members="Ivan Koloff, Don Kernodle",
                 desc="Announced as NWA World Tag Team Champions May 2, 1984. Also held the "
                      "Mid-Atlantic Tag title. Kernodle later inducted him into the Hall of Heroes."),
            dict(era="JCP &middot; 1984&ndash;1986",
                 name="The Russians",
                 members="Ivan Koloff, Nikita Koloff, Krusher Khruschev",
                 desc="Two NWA World Tag Team reigns in 1985 under a rule that let any two defend. "
                      "Ivan and Khruschev were the first NWA US Tag Team Champions in 1986. Lost "
                      "chain and cage matches to the Road Warriors on the 1986 Bash tour."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A French-Canadian farm kid who spent fifty years as somebody else.",
        cards=[
            dict(mono="RM", era="1963&ndash;1967", name="Red McNulty",
                 desc="An Irish heel with an eyepatch, around Toronto for about three years."),
            dict(mono="RB", era="1967&ndash;1994", name="The Russian Bear",
                 desc="Billed from Moscow, later Ukraine. Bear hug and Russian Sickle."),
            dict(mono="UN", era="1980s", name="The storyline uncle",
                 desc="Storyline uncle to Nikita Koloff and, in the 1990s, Vladimir Koloff."),
            dict(mono="RV", era="1995&ndash;2017", name="The minister",
                 desc="Ordained minister who gave his testimony in churches. Ran a ministry with his wife, Renae."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Hamilton, Montreal, the Garden, the Carolinas, the pulpit.",
        rows=[
            dict(year="1963", title="Debut",
                 desc="Debuts February 15 as Red McNulty after training with Jack Wentworth."),
            dict(year="1967", title="Ivan Koloff",
                 desc="Becomes a Russian in Montreal; wins the IWA International title from Johnny "
                      "Rougeau the next year."),
            dict(year="1971", title="WWWF Champion",
                 desc="Pins Bruno Sammartino January 18; loses to Pedro Morales 21 days later."),
            dict(year="1973", title="Japan",
                 desc="IWA World Tag Team Champion with Mad Dog Vachon."),
            dict(year="1975", title="The cage",
                 desc="Loses to Sammartino December 15 in the first cage match at the Garden."),
            dict(year="1981", title="Tag champion",
                 desc="NWA World Tag Team Champion with Ray Stevens."),
            dict(year="1984", title="With Kernodle",
                 desc="Announced as tag champions with Don Kernodle May 2."),
            dict(year="1985", title="The Russians",
                 desc="Tag champions with Nikita March 18 and October 13; lose the Starrcade cage."),
            dict(year="1986", title="US Tag",
                 desc="Chain and cage losses to the Road Warriors; first US Tag champions with "
                      "Khruschev September 26."),
            dict(year="1989", title="Leaves Crockett",
                 desc="Quits in January as the company moves to Atlanta."),
            dict(year="1993", title="ECW",
                 desc="Beats the Sandman for a title shot July 6."),
            dict(year="1994", title="Retires",
                 desc="Loses to Ron Garvin July 22."),
            dict(year="1995", title="Faith",
                 desc="Becomes a born-again Christian (1994 per Slam Wrestling)."),
            dict(year="2005", title="Chain match",
                 desc="Beats Dominic DeNucci at WrestleReunion August 27."),
            dict(year="2013", title="Last match",
                 desc="Loses to Bob Armstrong November 16 in Rome, Georgia."),
            dict(year="2017", title="Death",
                 desc="Dies February 18 at home in Winterville, North Carolina, at 74."),
            dict(year="2025", title="WWE Hall of Fame",
                 desc="Named to the Legacy Class April 8."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The champion he beat, and the teams that beat the Russians.",
        cards=[
            dict(name="Bruno Sammartino",
                 desc="Koloff ended his first reign on January 18, 1971. Sammartino beat him in the "
                      "1975 Garden cage and guessed they wrestled 50 to 75 times."),
            dict(name="The Rock 'n' Roll Express",
                 desc="Ricky Morton and Robert Gibson took the tag belts from Ivan and Khruschev in July 1985, lost them back "
                      "October 13, then won the Starrcade '85 cage when Ricky Morton rolled up Ivan."),
            dict(name="Road Warrior Hawk",
                 desc="The Road Warriors drew with Ivan and Khruschev at the 1985 Bash, then beat the "
                      "Russians in chain and cage matches across the 1986 tour."),
            dict(name="Dusty Rhodes",
                 desc="Lost the tag belts to Ivan and Nikita on March 18, 1985. Took Nikita as his "
                      "partner in 1986."),
            dict(name="Magnum T.A.",
                 desc="Teamed with the Road Warriors to beat the Russians in a 1986 cage. Ivan "
                      "distracted the referee in game seven of Nikita's series with him."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books &amp; Testimony",
        lead="He wrote two books about wrestling, addiction and faith.",
        rows=[
            dict(when="2007", title="Is That Wrestling Fake? The Bear Facts", kind="Book",
                 desc="Autobiography, with Scott Teal."),
            dict(when="2014", title="Life in the Trenches", kind="Book",
                 desc="His conversion and his struggles with alcohol and drugs."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1971", "Beat Sammartino"),
            ("1986", "First US Tag champs"),
            ("4",    "Halls of Fame"),
        ],
        rows=[
            dict(name="Ended Sammartino's first reign",
                 sub="January 18, 1971, at Madison Square Garden. F4W calls it Bruno's only pinfall "
                     "loss in the building."),
            dict(name="Third WWWF Champion",
                 sub="Slam Wrestling calls him the company's third champion."),
            dict(name="Four tag partners as world champion",
                 sub="Ray Stevens, Don Kernodle, Nikita Koloff and Krusher Khruschev."),
            dict(name="First NWA US Tag Team Champions",
                 sub="With Krusher Khruschev, September 26, 1986."),
            dict(name="Fifty years from debut to last match",
                 sub="February 15, 1963 to November 16, 2013."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Tag reigns follow "
                  "the Mid-Atlantic lineage on wrestling-titles.com."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Ivan Koloff profile", href="https://www.wwe.com/superstars/ivan-koloff"),
        dict(k="WWE.com", v="Hall of Fame Legacy Class of 2025",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/article/kamala-dory-funk-sr-ivan-koloff-legacy"),
        dict(k="Wikipedia", v="Ivan Koloff", href="https://en.wikipedia.org/wiki/Ivan_Koloff"),
        dict(k="Slam Wrestling", v="Legend profile and obituary",
             href="https://slamwrestling.net/legend/ivan-koloff/"),
        dict(k="F4W", v="Obituary", href="https://www.f4wonline.com/other-wrestling/ivan-koloff-passes-away-74-years-old-230356"),
        dict(k="Wrestling Titles", v="NWA World Tag Team title history",
             href="https://mail.wrestling-titles.com/us/midatlantic/nwa/ma-nwa-t.html"),
        dict(k="Mid-Atlantic Gateway", v="Hall of Heroes, 2008",
             href="https://www.midatlanticwrestling.net/hoh/inductees/2008_koloff/2008_koloff.htm"),
        dict(k="WWE.com", v="Great American Bash results",
             href="https://www.wwe.com/shows/thebash/wcwera/results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ivan-koloff.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was Ivan Koloff really Russian?",
            a="No. He was born Oreal Perras in Canada on August 25, 1942, and was French-Canadian. "
              "Promoters billed him from Moscow.",
            q_ld="What was Ivan Koloff's real name?",
            a_ld="Ivan Koloff was born Oreal Perras on August 25, 1942 in Canada. He was billed as a "
                 "Russian from Moscow."),
        dict(
            q="When did Ivan Koloff beat Bruno Sammartino?",
            a="January 18, 1971, at Madison Square Garden. He pinned Sammartino with a knee drop "
              "from the top rope and ended a reign of nearly eight years.",
            q_ld="When did Ivan Koloff win the WWWF Championship?",
            a_ld="Ivan Koloff won the WWWF World Heavyweight Championship from Bruno Sammartino on "
                 "January 18, 1971 at Madison Square Garden."),
        dict(
            q="How long was Ivan Koloff WWWF Champion?",
            a="21 days. Pedro Morales beat him at Madison Square Garden in February 1971.",
            q_ld="Who did Ivan Koloff lose the WWWF title to?",
            a_ld="Ivan Koloff lost the WWWF World Heavyweight Championship to Pedro Morales 21 days "
                 "after winning it, in February 1971."),
        dict(
            q="How many times did Ivan Koloff win the NWA World Tag Team title?",
            a="Four official times in the Mid-Atlantic lineage: with Ray Stevens in 1981, Don "
              "Kernodle in 1984 and Nikita Koloff twice in 1985. Krusher Khruschev also defended "
              "under the Freebird Rule. A May 1987 claim with Manny Fernandez is listed as "
              "unofficial.",
            q_ld="How many times was Ivan Koloff NWA World Tag Team Champion?",
            a_ld="Ivan Koloff held the Mid-Atlantic NWA World Tag Team Championship four official "
                 "times, with Ray Stevens, Don Kernodle and twice with Nikita Koloff. A 1987 claim "
                 "with Manny Fernandez is unofficial."),
        dict(
            q="Were Ivan and Nikita Koloff related?",
            a="Only in storyline. Nikita was billed as his nephew. Nikita, born Nelson Scott "
              "Simpson, is from Minneapolis.",
            q_ld="Was Nikita Koloff Ivan Koloff's nephew?",
            a_ld="No. Nikita Koloff was billed as Ivan Koloff's nephew, but the relationship was a "
                 "storyline."),
        dict(
            q="What is a Russian chain match?",
            a="WWE.com says he was known for it. He lost "
              "double Russian chain matches to the Road Warriors in 1986 and beat Dominic DeNucci "
              "in one in 2005.",
            q_ld="What was Ivan Koloff's signature match?",
            a_ld="Ivan Koloff was known for the Russian chain match, which he wrestled in Jim "
                 "Crockett Promotions and on the independent circuit."),
        dict(
            q="Who were the Russians?",
            a="Ivan Koloff, Nikita Koloff and Krusher Khruschev in Jim Crockett Promotions from 1984 "
              "to 1986. They held the NWA World Tag Team title twice in 1985.",
            q_ld="Who was in the Russians tag team?",
            a_ld="The Russians were Ivan Koloff, Nikita Koloff and Krusher Khruschev, who held the "
                 "NWA World Tag Team Championship in 1985."),
        dict(
            q="Was Ivan Koloff a minister?",
            a="Yes. He became a born-again Christian in the mid-1990s and an ordained minister. He "
              "gave his testimony in churches and ran a ministry in North Carolina with his wife, "
              "Renae.",
            q_ld="Did Ivan Koloff become a minister?",
            a_ld="Yes. Ivan Koloff became a born-again Christian and an ordained minister after his "
                 "full-time wrestling career."),
        dict(
            q="When did Ivan Koloff die?",
            a="February 18, 2017, at 74, at his home in Winterville, North Carolina. The cause was "
              "liver cancer.",
            q_ld="How did Ivan Koloff die?",
            a_ld="Ivan Koloff died of liver cancer on February 18, 2017, at age 74, in Winterville, "
                 "North Carolina."),
        dict(
            q="Is Ivan Koloff in the WWE Hall of Fame?",
            a="Yes. WWE named him to the Legacy Class of 2025 on April 8, 2025.",
            q_ld="When was Ivan Koloff inducted into the WWE Hall of Fame?",
            a_ld="Ivan Koloff was named a WWE Hall of Fame Legacy inductee for the Class of 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Oreal Donald Perras"),
        dict(label="Born", value="August 25, 1942",
             sub="Canada &middot; Montreal or the Ottawa Valley, by source"),
        dict(label="Died", value="February 18, 2017",
             sub="Winterville, North Carolina &middot; age 74"),
        dict(label="Billed from", value="Moscow", sub="later Ukraine"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="Wikipedia &middot; WWE.com says 6&#8242;1&#8243;"),
        dict(label="Weight", value="298 lb", sub="135 kg &middot; as billed"),
        dict(label="Trained by", value="Jack Wentworth"),
        dict(label="Debut", value="February 15, 1963", sub="as Red McNulty"),
        dict(label="Last match", value="November 16, 2013", sub="vs Bob Armstrong"),
        dict(label="Signature", value="Bear hug &middot; Russian Sickle"),
        dict(label="Teams", value="The Russians"),
        dict(label="Hall of Fame", value="WWE 2025", sub="Legacy Class"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1942-08-25",
    bornplace="Canada",
    nationality="Canada",
    height_cm=175,
    weight_kg=135,
    ld=dict(
        alternateName=["Oreal Perras", "The Russian Bear", "Red McNulty"],
        award=["WWWF World Heavyweight Championship (1 reign)",
               "NWA World Tag Team Championship, Mid-Atlantic (4 official reigns)",
               "NWA United States Tag Team Championship (2 reigns)",
               "NWA World Six-Man Tag Team Championship (2 reigns)",
               "NWA Georgia Tag Team Championship (7 reigns)",
               "WWE Hall of Fame (2025, Legacy)",
               "Wrestling Observer Newsletter Hall of Fame (2015)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWWF",
                    "Jim Crockett Promotions", "Christian ministry"],
        description="Ivan Koloff, born Oreal Perras, was a Canadian professional wrestler billed as "
                    "the Russian Bear. On January 18, 1971 at Madison Square Garden he ended Bruno "
                    "Sammartino's first WWWF World Heavyweight Championship reign. He held the NWA "
                    "World Tag Team Championship with Ray Stevens, Don Kernodle and Nikita Koloff, "
                    "and later became an ordained minister. He died on February 18, 2017, and was "
                    "named to the WWE Hall of Fame Legacy Class of 2025.",
        deathDate="2017-02-18",
        sameAs=["https://en.wikipedia.org/wiki/Ivan_Koloff",
                "https://www.wwe.com/superstars/ivan-koloff"],
    ),
)
