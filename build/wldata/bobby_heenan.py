# -*- coding: utf-8 -*-
"""Bobby "The Brain" Heenan - dossier data.

Compiled November 9, 2026, from data/bobby-heenan.md (every fact there carries a URL).
New page: there was no old Wrestle Lore page to harvest.

Memorial page. Bobby Heenan died September 17, 2017, at 72, at his home in Largo,
Florida. The cause is given only as reported (ESPN citing the Tampa Bay Times, and
Wikipedia): organ failure from complications of throat cancer. Status lines describe
legacy only.

He was a manager and commentator first. The record table is honest about that: it holds
his dated in-ring matches (rows whose stip starts "Wrestled") plus the landmark matches
he managed (stip starts "Managed"; the W/L is his client's result). One commentary row,
the 1992 Royal Rumble, is marked "Called". The record lead says all of this.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No Signature section. No star rating for any Heenan match was verified.
  * No walk-out theme band. No entrance theme was verified.
  * No social links. None existed in his lifetime.
  * No "Right Now" pulse. He died in 2017.
  * Undated bouts stay in prose, not the table: his 1966 first match, his November 1984
    MSG win over Salvatore Bellomo, the Weasel Suit matches with the Ultimate Warrior,
    WrestleMania 2 (Bundy vs Hogan, result not opened), and the June 1996 Great American
    Bash return. The 1982 and 1983 Hogan-Bockwinkel AWA title reversals are left out
    because the two sources disagree on the year (flagged in the .md).
"""

ROWS = [
    # ---- AWA, as manager
    dict(result="W", date="1975-11-08", promo="AWA", landmark=True,
         event="House show, St. Paul", opponent="Verne Gagne",
         stip="Managed: Nick Bockwinkel ends Gagne's seven-year reign; a 1,714-day reign follows",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1980-07-18", promo="AWA",
         event="AWA", opponent="Verne Gagne",
         stip="Managed: Bockwinkel's first reign ends after 1,714 days",
         title="AWA World Heavyweight Championship"),
    dict(result="W", date="1983-01-10", promo="AWA",
         event="AWA", opponent="Jerry Lawler",
         stip="Managed: Bockwinkel wins the rematch and the held-up title is restored",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1984-02-22", promo="AWA",
         event="AWA", opponent="Jumbo Tsuruta",
         stip="Managed: Bockwinkel's reign ends",
         title="AWA World Heavyweight Championship"),
    # ---- WWF
    dict(result="L", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="Andre the Giant",
         stip="Managed: Big John Studd is slammed at 5:53; Heenan grabs the $15,000 bag",
         title=""),
    dict(result="L", date="1987-03-29", promo="WWF", landmark=True,
         event="WrestleMania III", opponent="Hulk Hogan",
         stip="Managed: Andre the Giant loses, slam and leg drop, 12:01",
         title="WWF Championship"),
    dict(result="W", date="1988-02-05", promo="WWF", landmark=True,
         event="The Main Event", opponent="Hulk Hogan",
         stip="Managed: Andre wins the title, then hands it to Ted DiBiase; it is vacated",
         title="WWF Championship"),
    dict(result="W", date="1988-03-27", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IV", opponent="British Bulldogs & Koko B. Ware",
         stip="Wrestled: six-man tag, with the Islanders; the fall is not credited in WWE.com's results",
         title=""),
    dict(result="NC", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Hulk Hogan",
         stip="Managed: Andre, tournament round two, double disqualification",
         title="WWF Championship (vacant)"),
    dict(result="W", date="1989-04-02", promo="WWF", landmark=True,
         event="WrestleMania V", opponent="Ultimate Warrior",
         stip="Managed: Rick Rude wins, 9:36, after Heenan holds Warrior's leg; Heenan's first WWF champion",
         title="Intercontinental Championship"),
    dict(result="W", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="Strike Force",
         stip="Managed: the Brain Busters win, 9:17, after Rick Martel walks out on Tito Santana",
         title=""),
    dict(result="L", date="1989-04-02", promo="WWF",
         event="WrestleMania V", opponent="Jake Roberts",
         stip="Managed: Andre loses by DQ, 9:44, for choking guest referee Big John Studd",
         title=""),
    dict(result="L", date="1989-04-02", promo="WWF", landmark=True,
         event="WrestleMania V", opponent="Red Rooster",
         stip="Wrestled: misses a charge into the ring post and is pinned in 0:31",
         title=""),
    dict(result="W", date="1989-07-18", promo="WWF", type="tag", landmark=True,
         event="Saturday Night's Main Event XXII", opponent="Demolition",
         stip="Managed: the Brain Busters, two out of three falls; Heenan distracts, Andre throws a chair",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1989-10-02", promo="WWF", type="tag",
         event="WWF", opponent="Demolition",
         stip="Managed: the Brain Busters lose the titles; shown on TV November 4",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag", landmark=True,
         event="Survivor Series", opponent="The Ultimate Warriors",
         stip="Wrestled: replaces Tully Blanchard; pins Marty Jannetty, then is pinned last by the Warrior, 20:28",
         title=""),
    dict(result="W", date="1989-12-13", promo="WWF", type="tag", landmark=True,
         event="WWF", opponent="Demolition",
         stip="Managed: the Colossal Connection, Andre and Haku, win the titles; shown December 30",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1990-04-01", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VI", opponent="Demolition",
         stip="Managed: Haku never tags Andre; Heenan and Haku turn on Andre afterward",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1990-04-23", promo="WWF", landmark=True,
         event="Tournament final, Austin", opponent="Tito Santana",
         stip="Managed: Mr. Perfect wins the vacant title; aired May 19",
         title="Intercontinental Championship"),
    dict(result="L", date="1990-08-27", promo="WWF",
         event="SummerSlam", opponent="Kerry Von Erich",
         stip="Managed: Mr. Perfect loses the title to the Texas Tornado",
         title="Intercontinental Championship"),
    dict(result="W", date="1990-11-19", promo="WWF",
         event="WWF taping", opponent="Kerry Von Erich",
         stip="Managed: Mr. Perfect regains the title with Ted DiBiase's help; aired December 15",
         title="Intercontinental Championship"),
    dict(result="L", date="1991-03-24", promo="WWF",
         event="WrestleMania VII", opponent="Big Boss Man",
         stip="Managed: Mr. Perfect loses by DQ and keeps the title",
         title="Intercontinental Championship"),
    dict(result="W", date="1991-08-02", promo="WWF", landmark=True,
         event="House show, Long Island", opponent="Mr. Fuji",
         stip="Wrestled: his last match",
         title=""),
    dict(result="W", date="1992-01-19", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 1992 Rumble field",
         stip="Called, not managed: Heenan on color beside Gorilla Monsoon as Ric Flair wins from No. 3 in 1:00:02",
         title="WWF Championship"),
]

DATA = dict(
    slug="bobby-heenan",
    name="Bobby Heenan",
    realname="Raymond Louis Heenan",
    epithet="The Brain",
    hook="Record, Family & the Booth",
    art="bobby-heenan",

    meta_desc=("Bobby \"The Brain\" Heenan: manager of Nick Bockwinkel in the AWA and of the "
               "WWF Heenan Family (Andre the Giant, Rick Rude, Mr. Perfect, the Brain Busters), "
               "Gorilla Monsoon's partner on Prime Time Wrestling, the voice of the 1992 Royal "
               "Rumble, WCW Nitro commentator, 2004 Hall of Famer. Sourced record and career."),
    og_desc=("The Brain: the Heenan Family from Bockwinkel to Mr. Perfect, the rare matches he "
             "wrestled, Prime Time with Gorilla Monsoon, the 1992 Royal Rumble call and WCW, all "
             "sourced."),
    tw_desc="Bobby Heenan managed champions for two decades, then made the color seat the funniest place in wrestling.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1965",
    height_imp="5&#8242;10&#8243;",
    weight_lb="242",
    vitals_tagline="The Brain",
    support_note="Obituary &middot; History &middot; Read",
    sp_items=[
        dict(ic="ES", title="ESPN obituary", sub="September 18, 2017",
             tag="Read", href="https://africa.espn.com/wwe/story/_/id/20740049/bobby-brain-heenan-wwe-hall-fame-manager-commentator-dies-72"),
        dict(ic="RR", title="Royal Rumble 1992", sub="The call beside Gorilla Monsoon",
             tag="Read", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1992)"),
        dict(ic="HF", title="The Heenan Family", sub="Every client, AWA to WWF",
             tag="Read", href="https://en.wikipedia.org/wiki/The_Heenan_Family"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; the Heenan Family &middot; Prime Time with Gorilla Monsoon",
    hero_tag="Chicago, Illinois &middot; billed from Beverly Hills, California &middot; <em>WWA &middot; "
             "AWA &middot; Georgia &middot; WWF &middot; WCW &middot; 1965&ndash;2007</em>",
    now_label="1944&ndash;2017",
    now_bold="Died September 17, 2017, at 72",
    now_tail=(" &middot; WWE Hall of Fame, Class of 2004, inducted by Blackjack Lanza &middot; "
              "Wrestling Observer Hall of Fame, 1996"),
    hstats=[
        dict(value="4",     x=True,  label="PWI Manager of the Year"),
        dict(value="3",     x=True,  label="Observer Best Color Commentator"),
        dict(value="1,714", x=False, label="Day Bockwinkel Reign"),
        dict(value="2004",  x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From carrying bags in Chicago to the Hall of Fame",
    vlabel="Est. 1965 &middot; Chicago, Illinois",
    mono="BH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bobby Heenan</b> was the best talker in a business built on talking. He managed "
        "world champions in two promotions and then sat down at the broadcast table and became "
        "funnier than anyone he worked with. Fans called him the Brain because he said so. "
        "Rivals called him the Weasel because Dick the Bruiser did. He called the fans "
        "&ldquo;humanoids.&rdquo; "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1,714</span>'
        '<span class="pull-cap">days of Nick Bockwinkel&rsquo;s first AWA world title reign, with Heenan in his corner, 1975&ndash;1980</span></span>'
        "In the AWA his client Nick Bockwinkel took the world title from Verne Gagne on "
        "November 8, 1975, and held it for 1,714 days. In the WWF he managed Andre the Giant "
        "against Hulk Hogan at WrestleMania III, and Rick Rude, Mr. Perfect, the Brain Busters "
        "and the Colossal Connection to Intercontinental and tag team titles.",

        "He was born Raymond Louis Heenan in Chicago on November 1, 1944. He left school in "
        "the eighth grade and worked shows in Chicago and Indianapolis as a fan, carrying bags "
        "and selling refreshments. By 1965 he was a regular in Dick the Bruiser&rsquo;s WWA as "
        "&ldquo;Pretty Boy&rdquo; Bobby Heenan, managing the Blackjacks, Angelo Poffo and the "
        "Valiant Brothers. He arrived in the AWA in 1969 as &ldquo;The Brain&rdquo; and built "
        "the first Heenan Family around Bockwinkel, Ray Stevens, Bobby Duncum Sr. and Blackjack "
        "Lanza. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1976</span>'
        '<span class="pull-cap">the year he became the first manager to hold a promotion&rsquo;s singles and tag champions at once, per Wikipedia</span></span>'
        "On January 25, 1975, a fan fired a gun at him in Chicago&rsquo;s International "
        "Amphitheatre. He was not hit. Five other people were hurt.",

        "He wrestled when the story needed it, and the record shows it. He won a six-man tag "
        "with the Islanders at WrestleMania IV and lost to the Red Rooster in 31 seconds at "
        "WrestleMania V. At Survivor Series 1989 he took Tully Blanchard&rsquo;s place on his "
        "own team, pinned Marty Jannetty, and was the last man pinned by the Ultimate Warrior. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">0:31</span>'
        '<span class="pull-cap">his loss to the Red Rooster at WrestleMania V, April 2, 1989</span></span>'
        "His last match was a win over Mr. Fuji on Long Island on August 2, 1991. By then he "
        "was Gorilla Monsoon&rsquo;s partner on Prime Time Wrestling, and on January 19, 1992 "
        "the two called Ric Flair&rsquo;s Royal Rumble win, a broadcast Wikipedia ranks among "
        "the best color commentary performances in pay-per-view history. He left the WWF on "
        "December 6, 1993 and called WCW Saturday Night and then Monday Nitro until 2000.",

        "He announced in January 2002 that he had throat cancer. It was in remission by 2004, "
        "the year WWE inducted him into its Hall of Fame, with Blackjack Lanza giving the "
        "speech. Jaw reconstruction in December 2007 failed the first time, and he was placed "
        "in a medically induced coma and could not speak for a time afterward. Bobby Heenan "
        "died on September 17, 2017, at his home in Largo, Florida, at 72. The reported cause "
        "was organ failure from complications of throat cancer.",

        "Vince McMahon called him one of the greatest managers and announcers in WWE history. "
        "Ric Flair called him the greatest manager. He wrote two books with Steve Anderson, "
        "Bobby The Brain: Wrestling&rsquo;s Bad Boy Tells All (2002) and Chair Shots and Other "
        "Obstacles (2004). Between 2005 and 2007 he inducted Paul Orndorff, the Blackjacks and "
        "Nick Bockwinkel into the Hall of Fame, the men he had managed.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["AWA", "WWF"],
        promo_labels={"AWA": "AWA", "WWF": "WWF"},
        stats=[
            ("4",    "Matches he wrestled here"),
            ("19",   "Managed matches here"),
            ("1",    "Called match here"),
            ("1966", "First match"),
            ("1991", "Last match"),
            ("0",    "Titles as a wrestler"),
        ],
        lead=("He was a manager and commentator, so this table is two lists in one, labelled row "
              "by row. Four rows marked &ldquo;Wrestled&rdquo; are his own dated matches. "
              "Nineteen marked &ldquo;Managed&rdquo; are landmark matches of his clients, and "
              "the result shown is the client&rsquo;s. One marked &ldquo;Called&rdquo; is the "
              "1992 Royal Rumble he broadcast. It is a highlight set, not a career count, and no "
              "win&ndash;loss total is published because none was verified. Undated matches, "
              "including his 1966 debut and the Weasel Suit matches with the Ultimate Warrior, "
              "are in the prose."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "Titles as a wrestler"),
            ("4&times;", "PWI Manager of the Year"),
            ("3&times;", "Observer Best Color"),
            ("2004",     "WWE Hall of Fame"),
        ],
        lead=("He never held a championship himself. The honors below are his own. The belts "
              "below them belonged to the men he managed, listed because the titles were won "
              "under him."),
        rows=[
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; inducted by Blackjack Lanza"),
            dict(ic="WO", name="Wrestling Observer Newsletter Hall of Fame", count="1",
                 sub="Class of 1996"),
            dict(ic="PW", name="Professional Wrestling Hall of Fame and Museum", count="1",
                 sub="Class of 2006"),
            dict(ic="CC", name="Wrestling Observer Best Color Commentator", count="3",
                 sub="1992 &middot; 1993 &middot; 1994"),
            dict(ic="MY", name="PWI Manager of the Year", count="4",
                 sub="1972 &middot; 1976 &middot; 1989 &middot; 1991"),
            dict(ic="SW", name="PWI Stanley Weston Award", count="1", sub="2012"),
            dict(ic="CA", name="Cauliflower Alley Club Iron Mike Mazurki Award", count="1", sub="2004"),
            dict(ic="LA", name="Pro Wrestling Report Lifetime Achievement Award", count="1", sub="2009"),
            dict(ic="SL", name="St. Louis Wrestling Hall of Fame", count="1", sub="Class of 2010"),
            dict(ic="AW", name="Managed: AWA World Heavyweight Championship", count="&middot;",
                 sub="Nick Bockwinkel &middot; won November 8, 1975 from Verne Gagne, 1,714 days "
                     "&middot; later reigns in the 1980s &middot; sources differ on how many came "
                     "under Heenan"),
            dict(ic="AT", name="Managed: AWA World Tag Team Championship", count="5",
                 sub="Bockwinkel and Ray Stevens, four reigns &middot; Bobby Duncum Sr. and "
                     "Blackjack Lanza, one"),
            dict(ic="WC", name="Managed: WWF Championship", count="1",
                 sub="Andre the Giant, February 5, 1988, The Main Event &middot; handed to Ted "
                     "DiBiase and vacated"),
            dict(ic="IC", name="Managed: Intercontinental Championship", count="3",
                 sub="Rick Rude, WrestleMania V, April 2, 1989 &middot; Mr. Perfect, April 23, "
                     "1990 and November 19, 1990"),
            dict(ic="TT", name="Managed: WWF Tag Team Championship", count="2",
                 sub="The Brain Busters, July 18, 1989 &middot; the Colossal Connection, December "
                     "13, 1989"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He did not join stables. He ran a family, and he named it after himself.",
        cards=[
            dict(era="WWA &middot; 1965&ndash;1974",
                 name="Pretty Boy's clients",
                 members="The Blackjacks, Angelo Poffo, Chris Markoff, the Assassins, the Valiant Brothers",
                 desc="His first stable as a manager in Dick the Bruiser's Indianapolis promotion. "
                      "He is credited with making Blackjack Lanza a top villain. He left after a "
                      "pay dispute in 1974."),
            dict(era="AWA &middot; 1969&ndash;1984",
                 name="The Heenan Family (AWA)",
                 members="Nick Bockwinkel, Ray Stevens, Bobby Duncum Sr., Blackjack Lanza; later Ken Patera, Super Destroyer Mark II, Mr. Saito",
                 desc="Bockwinkel's AWA world title reigns and five AWA tag title reigns came "
                      "under him. A short Georgia run in 1979 added Killer Karl Kox, the Masked "
                      "Superstar and Ernie Ladd."),
            dict(era="WWF &middot; 1984&ndash;1991",
                 name="The Heenan Family (WWF)",
                 members="Big John Studd, King Kong Bundy, Andre the Giant, Paul Orndorff, Harley Race, Rick Rude, Haku, Mr. Perfect, the Brain Busters",
                 desc="Studd was his first WWF client. Andre turned on Hogan under him in 1987. "
                      "Rude and Mr. Perfect held the Intercontinental title and two teams held the "
                      "tag titles. He retired as an active manager in May 1991."),
            dict(era="WWF &middot; 1988&ndash;1989",
                 name="The Brain Busters",
                 members="Arn Anderson, Tully Blanchard; managed by Heenan",
                 desc="Won the WWF Tag Team Championship from Demolition on July 18, 1989 and lost "
                      "it back on October 2. Heenan fired them after their last match."),
            dict(era="WWF &middot; 1989&ndash;1990",
                 name="The Colossal Connection",
                 members="Andre the Giant, Haku; managed by Heenan",
                 desc="Tag champions from December 13, 1989 until WrestleMania VI, where Heenan "
                      "and Haku turned on Andre."),
            dict(era="WWF &middot; 1991&ndash;1993",
                 name="Ric Flair's adviser",
                 members="Ric Flair, with Mr. Perfect as executive consultant",
                 desc="Not managing, by Heenan's own retirement, but always in Flair's corner on "
                      "commentary. He called Flair &ldquo;The Real World's Heavyweight "
                      "Champion.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three nicknames, two jobs, one voice.",
        cards=[
            dict(mono="PB", era="WWA &middot; 1965&ndash;1969", name="&ldquo;Pretty Boy&rdquo; Bobby Heenan",
                 desc="The first name he worked under in Indianapolis, as a manager and an "
                      "occasional wrestler. His first match came in 1966."),
            dict(mono="BR", era="AWA &middot; WWF &middot; 1969&ndash;1991", name="The Brain",
                 desc="Announced on his AWA debut in 1969 and kept for good. The manager who "
                      "talked for champions and sometimes took the bump for them."),
            dict(mono="W", era="1970s&ndash;", name="The Weasel",
                 desc="Dick the Bruiser's insult, picked up by every rival after. It produced the "
                      "Weasel Suit matches with the Ultimate Warrior."),
            dict(mono="PT", era="WWF &middot; 1984&ndash;1993", name="The color man",
                 desc="Gorilla Monsoon's partner on Prime Time Wrestling and pay-per-views, host "
                      "of the parody segment The Bobby Heenan Show, and the voice of the 1992 Royal "
                      "Rumble."),
            dict(mono="WC", era="WCW &middot; 1994&ndash;2000", name="The WCW analyst",
                 desc="WCW Saturday Night from January 27, 1994, then Monday Nitro from September "
                      "1995, through the nWo years."),
            dict(mono="HF", era="2001&ndash;2017", name="The Hall of Famer",
                 desc="WrestleMania X-Seven guest commentator, 2004 inductee, two-time author, "
                      "and the man who inducted his old clients."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Ringside in Chicago to the Hall of Fame.",
        rows=[
            dict(year="1965", title="Pretty Boy in the WWA",
                 desc="A regular in Dick the Bruiser's Indianapolis promotion; first match in 1966 "
                      "against Calvin &ldquo;Prince&rdquo; Pullins."),
            dict(year="1969", title="The Brain in the AWA",
                 desc="Debuts as &ldquo;The Brain&rdquo; and builds the first Heenan Family around "
                      "Nick Bockwinkel and Ray Stevens."),
            dict(year="1975", title="Shot at, then champion",
                 desc="A fan fires a gun at him in Chicago on January 25. On November 8 Bockwinkel "
                      "beats Verne Gagne for the AWA world title."),
            dict(year="1976", title="Singles and tag champions at once",
                 desc="The first manager to hold both of a promotion's top titles at the same time, "
                      "per Wikipedia."),
            dict(year="1979", title="Georgia, then back",
                 desc="Manages in Georgia Championship Wrestling early in the year and returns to "
                      "the AWA late in it."),
            dict(year="1984", title="To the WWF",
                 desc="A neck injury on a Japan tour limits his ring work. He signs with the WWF in "
                      "November, manages Big John Studd, pins Salvatore Bellomo at Madison Square "
                      "Garden, and joins Gorilla Monsoon on Prime Time Wrestling."),
            dict(year="1985", title="WrestleMania I",
                 desc="Studd loses the body slam challenge to Andre the Giant on March 31; Heenan "
                      "runs off with the money bag."),
            dict(year="1987", title="Andre against Hogan",
                 desc="Andre turns on Hogan under Heenan and loses to him at WrestleMania III on "
                      "March 29."),
            dict(year="1988", title="Andre takes the title",
                 desc="Andre beats Hogan on The Main Event on February 5. Heenan wins a six-man tag "
                      "at WrestleMania IV."),
            dict(year="1989", title="The best year of the Family",
                 desc="Rick Rude wins the Intercontinental title at WrestleMania V on April 2. The "
                      "Brain Busters win the tag titles on July 18 and the Colossal Connection on "
                      "December 13. Heenan wrestles at Survivor Series on November 23."),
            dict(year="1990", title="Mr. Perfect",
                 desc="Heenan turns on Andre at WrestleMania VI. Mr. Perfect wins the "
                      "Intercontinental title on April 23 and again on November 19."),
            dict(year="1991", title="Last match, last client",
                 desc="Retires as an active manager in May and wrestles his last match, against Mr. "
                      "Fuji, on August 2."),
            dict(year="1992", title="The Royal Rumble call",
                 desc="Calls Ric Flair's win with Monsoon on January 19. Mr. Perfect turns on him on "
                      "Prime Time Wrestling on November 16."),
            dict(year="1993", title="Farewell to the WWF",
                 desc="Introduces Lex Luger at the Royal Rumble on January 24. Says goodbye on Raw "
                      "on December 6."),
            dict(year="1994", title="WCW",
                 desc="Debuts on WCW Saturday Night on January 27; joins Monday Nitro in September "
                      "1995."),
            dict(year="2000", title="Off Nitro",
                 desc="Replaced by Mark Madden in late January; released in November."),
            dict(year="2001", title="WrestleMania X-Seven",
                 desc="Back with WWE on April 1 to call the Gimmick Battle Royal with Mean Gene "
                      "Okerlund."),
            dict(year="2002", title="Throat cancer",
                 desc="Announces the diagnosis in January. His autobiography comes out September "
                      "1."),
            dict(year="2004", title="Hall of Fame",
                 desc="Inducted by Blackjack Lanza. The cancer is in remission."),
            dict(year="2007", title="Last WWE appearance",
                 desc="Appears on Raw on June 11. Jaw reconstruction in December leads to a "
                      "medically induced coma."),
            dict(year="2017", title="Death",
                 desc="Dies September 17 at home in Largo, Florida, at 72, of organ failure from "
                      "complications of throat cancer, as reported."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made him run, and the one who made him laugh.",
        cards=[
            dict(name="Ultimate Warrior", slug="ultimate-warrior",
                 desc="Heenan held his leg so Rick Rude could take his Intercontinental title at "
                      "WrestleMania V, and Warrior gorilla-pressed him for it. The Weasel Suit "
                      "matches followed, and at Survivor Series 1989 Warrior pinned Heenan last."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The champion his biggest clients chased: King Kong Bundy at WrestleMania 2, "
                      "Andre the Giant at WrestleMania III, and Andre again on The Main Event, the "
                      "one night Heenan's side won."),
            dict(name="Gorilla Monsoon",
                 desc="His broadcast partner from 1984. Heenan ranted and Monsoon told him to stop. "
                      "Their 1992 Royal Rumble call is the one people quote."),
            dict(name="Andre the Giant", slug="andre-the-giant",
                 desc="His client from 1987 to 1990. Heenan and Haku turned on him after the "
                      "WrestleMania VI tag title loss, and Andre went after them."),
            dict(name="Mr. Perfect", slug="mr-perfect",
                 desc="Two Intercontinental reigns under Heenan. On Prime Time Wrestling on November "
                      "16, 1992 Perfect poured water on him. Heenan answered by bringing in Lex Luger "
                      "at the 1993 Royal Rumble."),
            dict(name="Verne Gagne",
                 desc="The AWA owner and champion. Heenan's client Nick Bockwinkel ended his "
                      "seven-year reign in 1975, and Gagne won the title back in 1980."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Broadcast &amp; Books",
        lead="The second career made him a household name.",
        rows=[
            dict(when="1984&ndash;93", title="Prime Time Wrestling", kind="TV",
                 desc="Replaced Jesse Ventura beside Gorilla Monsoon, also on All American "
                      "Wrestling. Hosted the parody segment The Bobby Heenan Show."),
            dict(when="1992", title="Royal Rumble", kind="PPV",
                 desc="Color commentary on Ric Flair's win, January 19, 1992, Albany."),
            dict(when="1994&ndash;2000", title="WCW Saturday Night &middot; Monday Nitro", kind="TV",
                 desc="Color commentator from January 27, 1994; on Nitro from September 1995 with "
                      "Steve McMichael and Eric Bischoff."),
            dict(when="2002", title="Bobby The Brain: Wrestling's Bad Boy Tells All", kind="Book",
                 desc="Triumph Books, September 1, 2002, with Steve Anderson; foreword by Hulk Hogan."),
            dict(when="2004", title="Chair Shots and Other Obstacles", kind="Book",
                 desc="Sports Publishing, February 1, 2004, with Steve Anderson; introduction by Ric "
                      "Flair."),
            dict(when="2001&ndash;07", title="Guest spots", kind="TV",
                 desc="WrestleMania X-Seven, Ring of Honor, TNA (last on September 7, 2006) and a "
                      "final WWE appearance on Raw, June 11, 2007."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1,714", "Day Bockwinkel reign"),
            ("3",     "Straight Observer color awards"),
            ("4",     "PWI Manager of the Year"),
        ],
        rows=[
            dict(name="First manager with singles and tag champions at once",
                 sub="AWA, 1976, Bockwinkel as world champion with Lanza and Duncum as tag "
                     "champions, per Wikipedia (single source)."),
            dict(name="Ended Verne Gagne's seven-year reign",
                 sub="Through Nick Bockwinkel, November 8, 1975, St. Paul; the reign lasted 1,714 days."),
            dict(name="Three Intercontinental title wins under him",
                 sub="Rick Rude at WrestleMania V, Mr. Perfect twice in 1990."),
            dict(name="Two tag team champions in one year",
                 sub="The Brain Busters on July 18, 1989 and the Colossal Connection on December 13, 1989."),
            dict(name="Wrestling Observer Best Color Commentator, 1992&ndash;1994",
                 sub="Three years running."),
            dict(name="PWI Manager of the Year four times",
                 sub="1972, 1976, 1989 and 1991."),
            dict(name="Four halls of fame",
                 sub="Wrestling Observer (1996), WWE (2004), Professional Wrestling Hall of Fame "
                     "(2006), St. Louis (2010)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The "
                  "number of Bockwinkel world title reigns under Heenan differs between sources "
                  "and is not printed as a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bobby_Heenan"),
        dict(k="ESPN", v="Obituary, September 18, 2017",
             href="https://africa.espn.com/wwe/story/_/id/20740049/bobby-brain-heenan-wwe-hall-fame-manager-commentator-dies-72"),
        dict(k="Wikipedia", v="The Heenan Family", href="https://en.wikipedia.org/wiki/The_Heenan_Family"),
        dict(k="Wikipedia", v="AWA World Heavyweight Championship",
             href="https://en.wikipedia.org/wiki/AWA_World_Heavyweight_Championship"),
        dict(k="Wikipedia", v="Royal Rumble 1992", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1992)"),
        dict(k="Wikipedia", v="Survivor Series 1989", href="https://en.wikipedia.org/wiki/Survivor_Series_(1989)"),
        dict(k="Wikipedia", v="WrestleMania V", href="https://en.wikipedia.org/wiki/WrestleMania_V"),
        dict(k="WWE.com", v="WrestleMania IV results", href="https://www.wwe.com/shows/wrestlemania/4/results"),
        dict(k="Wikipedia", v="The Brain Busters", href="https://en.wikipedia.org/wiki/Brain_Busters"),
        dict(k="Wikipedia", v="The Colossal Connection", href="https://en.wikipedia.org/wiki/Colossal_Connection"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bobby-heenan.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Bobby Heenan die, and what was the cause?",
            a="He died on September 17, 2017, at his home in Largo, Florida, at 72. The reported "
              "cause was organ failure from complications of throat cancer, which he had been "
              "diagnosed with in 2002.",
            q_ld="When did Bobby Heenan die and what was the cause of death?",
            a_ld="Bobby \"The Brain\" Heenan died on September 17, 2017, at his home in Largo, "
                 "Florida, aged 72. The reported cause was organ failure from complications of "
                 "throat cancer, first diagnosed in 2002."),
        dict(
            q="Who was in the Heenan Family?",
            a="In the AWA: Nick Bockwinkel, Ray Stevens, Bobby Duncum Sr. and Blackjack Lanza, "
              "later Ken Patera. In the WWF: Big John Studd, King Kong Bundy, Andre the Giant, Paul "
              "Orndorff, Harley Race, Rick Rude, Haku, Mr. Perfect, the Brain Busters and others.",
            q_ld="Who was in the Heenan Family?",
            a_ld="The Heenan Family was Bobby Heenan's group of clients. In the AWA it included Nick "
                 "Bockwinkel, Ray Stevens, Bobby Duncum Sr. and Blackjack Lanza. In the WWF it "
                 "included Big John Studd, King Kong Bundy, Andre the Giant, Paul Orndorff, Harley "
                 "Race, Rick Rude, Haku, Mr. Perfect, and the Brain Busters, Arn Anderson and Tully "
                 "Blanchard."),
        dict(
            q="Did Bobby Heenan ever wrestle?",
            a="Rarely, and mostly to serve a story. He won a six-man tag with the Islanders at "
              "WrestleMania IV, lost to the Red Rooster in 31 seconds at WrestleMania V, and was the "
              "last man eliminated at Survivor Series 1989. His last match was a win over Mr. Fuji "
              "on August 2, 1991.",
            q_ld="Did Bobby Heenan ever wrestle?",
            a_ld="Yes, occasionally. Bobby Heenan won a six-man tag match with the Islanders at "
                 "WrestleMania IV in 1988, lost to the Red Rooster in 31 seconds at WrestleMania V "
                 "in 1989, and was pinned last by the Ultimate Warrior at Survivor Series 1989. His "
                 "last match was a win over Mr. Fuji on August 2, 1991."),
        dict(
            q="Did Bobby Heenan manage Andre the Giant at WrestleMania III?",
            a="Yes. Andre turned on Hulk Hogan under Heenan in 1987, and Heenan was in his corner "
              "when Hogan slammed him and won at WrestleMania III on March 29, 1987. Andre beat "
              "Hogan for the title on The Main Event on February 5, 1988.",
            q_ld="Did Bobby Heenan manage Andre the Giant at WrestleMania III?",
            a_ld="Yes. Bobby Heenan was in Andre the Giant's corner at WrestleMania III on March 29, "
                 "1987, when Hulk Hogan beat Andre for the WWF Championship."),
        dict(
            q="Why is Bobby Heenan's 1992 Royal Rumble commentary famous?",
            a="He called the match with Gorilla Monsoon as Ric Flair, whom Heenan openly backed, "
              "entered at No. 3 and won the vacant WWF title after more than an hour. Wikipedia "
              "calls it one of the greatest color commentary performances in pay-per-view history.",
            q_ld="Why is Bobby Heenan's commentary at the 1992 Royal Rumble famous?",
            a_ld="At the 1992 Royal Rumble on January 19, 1992, Bobby Heenan called the match with "
                 "Gorilla Monsoon as Ric Flair, whom Heenan supported on air, entered at number three "
                 "and won the WWF Championship after 1:00:02. It is widely rated one of the best "
                 "color commentary performances in pay-per-view history."),
        dict(
            q="Who was Bobby Heenan's broadcast partner?",
            a="Gorilla Monsoon in the WWF, on Prime Time Wrestling from 1984 and on pay-per-views. "
              "In WCW he called Monday Nitro with Steve McMichael and Eric Bischoff from September "
              "1995.",
            q_ld="Who was Bobby Heenan's commentary partner?",
            a_ld="In the WWF, Bobby Heenan's main broadcast partner was Gorilla Monsoon, on Prime Time "
                 "Wrestling from 1984 and on pay-per-views. In WCW he called Monday Nitro from "
                 "September 1995 with Steve McMichael and Eric Bischoff."),
        dict(
            q="When did Bobby Heenan go to WCW?",
            a="He left the WWF after a farewell on Raw on December 6, 1993 and debuted on WCW "
              "Saturday Night on January 27, 1994. He was taken off Nitro in late January 2000 and "
              "released that November.",
            q_ld="When did Bobby Heenan join WCW?",
            a_ld="Bobby Heenan debuted in WCW on January 27, 1994, as color commentator on WCW "
                 "Saturday Night, after leaving the WWF on December 6, 1993. He joined Monday Nitro "
                 "in September 1995 and was released in November 2000."),
        dict(
            q="When was Bobby Heenan inducted into the WWE Hall of Fame?",
            a="In 2004. Blackjack Lanza, one of his first clients, inducted him.",
            q_ld="When was Bobby Heenan inducted into the WWE Hall of Fame?",
            a_ld="Bobby Heenan was inducted into the WWE Hall of Fame as part of the Class of 2004. "
                 "Blackjack Lanza inducted him."),
        dict(
            q="Why was Bobby Heenan called the Weasel?",
            a="Dick the Bruiser gave him the name, and rivals used it for the rest of his career. "
              "It led to the Weasel Suit matches with the Ultimate Warrior.",
            q_ld="Why was Bobby Heenan called the Weasel?",
            a_ld="Dick the Bruiser nicknamed Bobby Heenan \"Weasel,\" and his rivals used the name "
                 "for the rest of his career, including in his Weasel Suit matches with the "
                 "Ultimate Warrior."),
        dict(
            q="Did Bobby Heenan manage Nick Bockwinkel?",
            a="Yes. Bockwinkel was the center of the AWA Heenan Family. He beat Verne Gagne for the "
              "AWA World Heavyweight Championship on November 8, 1975 and held it 1,714 days. With "
              "Ray Stevens he also won the AWA tag titles four times under Heenan.",
            q_ld="Did Bobby Heenan manage Nick Bockwinkel?",
            a_ld="Yes. Bobby Heenan managed Nick Bockwinkel in the AWA. Bockwinkel won the AWA World "
                 "Heavyweight Championship from Verne Gagne on November 8, 1975 and held it for "
                 "1,714 days, and won the AWA World Tag Team Championship four times with Ray "
                 "Stevens under Heenan."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Raymond Louis Heenan"),
        dict(label="Born", value="November 1, 1944", sub="Chicago, Illinois"),
        dict(label="Died", value="September 17, 2017",
             sub="Largo, Florida &middot; age 72 &middot; organ failure from complications of throat cancer, as reported"),
        dict(label="Billed from", value="Beverly Hills, California", sub="per Wikipedia"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="242 lb", sub="110 kg &middot; as billed"),
        dict(label="Debut", value="1965", sub="WWA regular; first match 1966 vs Calvin Pullins"),
        dict(label="WWF debut", value="November 1984", sub="pinned Salvatore Bellomo at Madison Square Garden"),
        dict(label="Last match", value="August 2, 1991", sub="W over Mr. Fuji, Long Island house show"),
        dict(label="Hall of Fame", value="WWE, 2004", sub="inducted by Blackjack Lanza"),
        dict(label="Also known as", value="Pretty Boy &middot; The Brain &middot; The Weasel"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1944-11-01",
    bornplace="Chicago, Illinois, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=110,
    ld=dict(
        alternateName=["Bobby \"The Brain\" Heenan", "Raymond Louis Heenan", "The Brain",
                       "The Weasel", "Pretty Boy Bobby Heenan"],
        deathDate="2017-09-17",
        deathPlace="Largo, Florida",
        award=["WWE Hall of Fame (Class of 2004)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Professional Wrestling Hall of Fame and Museum (2006)",
               "Wrestling Observer Best Color Commentator (1992, 1993, 1994)",
               "Pro Wrestling Illustrated Manager of the Year (1972, 1976, 1989, 1991)",
               "PWI Stanley Weston Award (2012)",
               "Cauliflower Alley Club Iron Mike Mazurki Award (2004)",
               "St. Louis Wrestling Hall of Fame (2010)"],
        knowsAbout=["Professional wrestling", "Wrestling management", "Wrestling commentary",
                    "WWE", "American Wrestling Association", "World Championship Wrestling"],
        description="Bobby \"The Brain\" Heenan (1944-2017) was an American professional wrestling "
                    "manager and commentator. He managed Nick Bockwinkel to the AWA World "
                    "Heavyweight Championship and led the WWF's Heenan Family, including Andre "
                    "the Giant, Rick Rude, Mr. Perfect and the Brain Busters. He partnered Gorilla "
                    "Monsoon on Prime Time Wrestling, called the 1992 Royal Rumble, and worked as a "
                    "WCW commentator from 1994 to 2000. He was inducted into the WWE Hall of Fame in "
                    "2004 and died on September 17, 2017.",
        sameAs=["https://en.wikipedia.org/wiki/Bobby_Heenan"],
    ),
)
