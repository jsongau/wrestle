# -*- coding: utf-8 -*-
"""The Heenan Family (AWA, Georgia and WWF, 1974-1991).

Sourcing notes (full sourced file: data/the-heenan-family.md):

  * FOUNDING. Wikipedia's Heenan Family article says the Family began "in the
    1970s": Heenan joined the AWA full time in 1974, managed Nick Bockwinkel
    and Ray Stevens as a team from 1974, and Bobby Duncum Sr. joined "within
    the next year". The Bockwinkel article dates Heenan's management of him
    from August 1974. founded_iso is 1974-08-01 at month precision, and the
    page says so. Heenan's AWA debut (1969) and his WWA years are background.
  * END. Heenan announced his retirement as a manager at a Superstars taping
    on May 28, 1991 and sold Mr. Perfect's contract to Coach. A note in the
    same article says June 1991. dissolved_iso uses May 28, 1991.
  * TITLE COUNTS. The Heenan Family article credits Bockwinkel with four AWA
    world reigns under Heenan and Bockwinkel and Stevens with four tag reigns.
    Bockwinkel's fourth world reign began in 1986, after Heenan left the AWA in
    September 1984, and the AWA tag list shows only one Bockwinkel and Stevens
    reign starting after August 1974. The page prints what the dates support
    and gives the article's counts in the note.
  * RIC FLAIR. The article lists Flair's two 1992 WWF title reigns. They came
    after Heenan had stopped managing; the page treats Flair as an associate
    and explains the reigns in the titles note instead of listing them.
  * Members link only where /wrestlers/<slug>/ exists on disk (build-time stat).
"""

DATA = dict(
    slug="the-heenan-family",
    name="The Heenan Family",
    alternate_names=["Heenan Family", "Bobby Heenan's Family"],
    promotion_full="American Wrestling Association; World Wrestling Federation",
    brand="AWA &middot; WWF &middot; 1974&ndash;1991",
    h1_a="The Heenan",
    h1_b="Family",
    founded_iso="1974-08-01",
    dissolved_iso="1991-05-28",
    founding_location="American Wrestling Association, Minneapolis",

    title="The Heenan Family: members, timeline, titles, 1974-1991 | Wrestle Lore",
    meta_desc=("The Heenan Family, Bobby Heenan's stable in the AWA, Georgia and the WWF. Every "
               "member from Nick Bockwinkel to Mr. Perfect, the AWA and WWF titles, André at "
               "WrestleMania III, and the 1991 retirement that ended it."),
    og_title="The Heenan Family (AWA and WWF, 1974-1991)",
    og_desc=("Bockwinkel, Studd, Bundy, André, Rude, the Brain Busters, Mr. Perfect. Seventeen "
             "years of champions and Hogan challengers, all managed by the man who called "
             "fans humanoids."),
    tw_desc=("Bobby Heenan never liked the word stable. He called them his family, and for "
             "seventeen years they held gold in the AWA and the WWF."),
    ld_page_name="The Heenan Family: members, timeline and championships",
    ld_description=("Professional wrestling stable managed by Bobby \"The Brain\" Heenan in the "
                    "American Wrestling Association from 1974, Georgia Championship Wrestling in "
                    "1979 and the World Wrestling Federation from 1984 until Heenan retired as a "
                    "manager on May 28, 1991. Members included Nick Bockwinkel, Ray Stevens, Big "
                    "John Studd, King Kong Bundy, Andre the Giant, Rick Rude, Arn Anderson, Tully "
                    "Blanchard, Haku and Mr. Perfect."),
    ld_knows=["Professional wrestling", "American Wrestling Association", "WWF",
              "Bobby Heenan", "Professional wrestling managers"],

    chips=[
        dict(html="<b>AWA</b> &middot; <b>GCW</b> &middot; <b>WWF</b>", gold=False),
        dict(html="<b>1974</b> &ndash; <b>May&nbsp;28, 1991</b>", gold=True),
        dict(html="<b>33</b> members", gold=False),
        dict(html="<b>12</b> title reigns", gold=False),
    ],
    lede=("Bobby Heenan hated the word stable. He said a stable was where you keep "
          "fly-infested horses, so he called his wrestlers his family. It held AWA and WWF gold "
          "for seventeen years and sent a giant at Hulk Hogan in front of 93,173 people."),

    tape=[
        dict(label="Manager", value='<a href="/wrestlers/bobby-heenan/">Bobby &ldquo;The Brain&rdquo; Heenan</a>',
             sub="AWA debut as The Brain in 1969. Full time in the AWA from 1974."),
        dict(label="Promotions", value="AWA, NWA Georgia (GCW), WWF"),
        dict(label="Active", value="1974 &ndash; May 28, 1991",
             sub="From Heenan's full-time AWA run with Bockwinkel and Stevens to his retirement "
                 "as a manager at a Superstars taping."),
        dict(label="First champion", value='<a href="/wrestlers/nick-bockwinkel/">Nick Bockwinkel</a>',
             sub="AWA World Heavyweight Champion from November 8, 1975, for 1,714 days."),
        dict(label="First WWF member", value='<a href="/wrestlers/big-john-studd/">Big John Studd</a>',
             sub="Debuted with Heenan in September 1984."),
        dict(label="Members", value="33",
             sub="Counting Heenan, the AWA and Georgia clients, the WWF roster and Ric Flair "
                 "as an associate."),
        dict(label="Title reigns", value="12",
             sub="Dated reigns: AWA world, tag and Southern; WWF, Intercontinental and tag. "
                 "Wikipedia credits seven more in the AWA and Georgia without dates."),
        dict(label="Last client", value='<a href="/wrestlers/mr-perfect/">Mr. Perfect</a>',
             sub="Heenan sold his contract to Coach on May 28, 1991."),
    ],

    overview_lead="Three promotions, seventeen years, one manager who never called it a stable.",
    stats=[("17", "years"), ("33", "members"), ("12", "title reigns"),
           ("3", "promotions"), ("1,714", "days AWA champ")],
    overview=[
        "The Heenan Family was the stable of manager <b>Bobby &ldquo;The Brain&rdquo; "
        "Heenan</b>, active in the AWA from <b>1974</b>, in Georgia in 1979 and in the WWF from "
        "1984 until Heenan retired as a manager on <b>May 28, 1991</b>. Heenan disliked the word "
        "stable. He said it was a place for fly-infested horses, and called his wrestlers his "
        "family instead. The name stuck through three promotions and more than thirty "
        "members.",

        "It started in the AWA with <b>Nick Bockwinkel</b> and <b>Ray Stevens</b>, who were "
        "AWA tag team champions under Heenan in 1974 and 1975. <b>Bobby Duncum Sr.</b> and the "
        "Blackjacks followed. On <b>November 8, 1975</b> Bockwinkel beat Verne Gagne in St. Paul "
        "and ended Gagne's seven-year reign as AWA World Heavyweight Champion. He held it for "
        "1,714 days, and twice more in the early 1980s with Heenan at ringside. Ken Patera, Mr. "
        "Saito and Super Destroyer Mark II, later Sgt. Slaughter, joined the second AWA "
        "version.",

        "Heenan went to the WWF in late 1984. He had signed to manage Jesse Ventura, who retired, "
        "so he took <b>Big John Studd</b> instead. Studd lost the $15,000 body slam challenge to "
        "<b>André the Giant</b> at the first WrestleMania. King Kong Bundy, Paul Orndorff, "
        "Harley Race and Hercules came next. In January 1987 André himself turned heel and "
        "joined Heenan, and at WrestleMania III he challenged Hulk Hogan for the WWF "
        "Championship.",

        "The late-1980s family won the most. <b>Rick Rude</b> took the Intercontinental title at "
        "WrestleMania V. The <b>Brain Busters</b> and the <b>Colossal Connection</b> each beat "
        "Demolition for the tag titles. <b>Mr. Perfect</b> won the Intercontinental title twice "
        "in 1990. After André left at WrestleMania VI, Heenan kept going for one more year. "
        "He announced his retirement as a manager on May 28, 1991, sold Perfect's contract to "
        "Coach, and moved to the broadcast booth full time.",
    ],

    members_lead=("Thirty-three names in three promotions. Only Bockwinkel, André and Haku "
                  "stayed long enough to hold gold more than once under Heenan."),
    members_note=("Members follow Wikipedia's Heenan Family article. Lex Luger, introduced by "
                  "Heenan in January 1993 as an adviser, and the clients from Heenan's WWA years "
                  "before 1974 are not counted. Ric Flair is counted as an associate, as the "
                  "article lists him."),
    members=[
        dict(name="Bobby Heenan", slug="bobby-heenan", ld_role="Manager and leader",
             dates="1974 &ndash; May 28, 1991", start_iso="1974-08-01", end_iso="1991-05-28",
             role="Manager &middot; the head of the family",
             note=("Raymond Louis Heenan of Chicago. Managed in the AWA, Georgia and the WWF, "
                   "wrestled when a storyline needed him, and retired as a manager in 1991 to "
                   "commentate. He died on September 17, 2017 at 72.")),
        dict(name="Nick Bockwinkel", slug="nick-bockwinkel", ld_role="Member (AWA)",
             dates="1974 &ndash; Sep 1984", start_iso="1974-08-01", end_iso="1984-09-01",
             role="AWA &middot; three world title reigns under Heenan",
             note=("The first great Heenan client. Ended Verne Gagne's seven-year AWA title "
                   "reign in 1975 and held the belt three times while Heenan managed him. "
                   "Heenan inducted him into the WWE Hall of Fame in 2007.")),
        dict(name="Ray Stevens", ld_role="Member (AWA)",
             dates="From 1974", start_iso="1974-08-01",
             role="AWA &middot; tag partner of Bockwinkel",
             note=("Managed as a team with Bockwinkel from 1974. The pair won the AWA tag titles "
                   "in Winnipeg on October 24, 1974 and held them 296 days.")),
        dict(name="Bobby Duncum Sr.", ld_role="Member (AWA)",
             dates="From about 1975",
             role="AWA &middot; tag champion with Lanza",
             note=("Joined within a year of Heenan's full-time AWA start, forming the first "
                   "version of the family. Won the AWA tag titles once with Blackjack Lanza.")),
        dict(name="Blackjack Lanza", ld_role="Member (AWA, GCW)",
             dates="1970s &ndash; 1979",
             role="AWA and Georgia &middot; tag champion",
             note=("One half of the Blackjacks and the only first-version member who stayed "
                   "with Heenan in Georgia. He inducted Heenan into the WWE Hall of Fame in "
                   "2004.")),
        dict(name="Blackjack Mulligan", ld_role="Member (AWA)",
             dates="1970s",
             role="AWA &middot; the Blackjacks",
             note="The other Blackjack, managed with Lanza later in the AWA years."),
        dict(name="Super Destroyer Mark II", slug="sgt-slaughter", ld_role="Member (AWA)",
             dates="About 1979 &ndash; 1980",
             role="AWA &middot; later Sgt. Slaughter",
             note=("Joined shortly after Heenan came back from Georgia. He was managed by Lord "
                   "Alfred Hayes first, then Heenan, and became Sgt. Slaughter in the WWF.")),
        dict(name="Ken Patera", ld_role="Member (AWA, WWF)",
             dates="1982 &ndash; 1985",
             role="AWA International Champion &middot; WWF",
             note=("Joined the AWA family in 1982 and won the AWA International Heavyweight title "
                   "twice. Followed Heenan to the WWF, where he and Studd cut André's "
                   "hair.")),
        dict(name="Mr. Saito", ld_role="Member (AWA)",
             dates="Early 1980s",
             role="AWA &middot; late second version",
             note="Joined late in Heenan's AWA tenure, before the 1984 move to the WWF."),
        dict(name="Masked Superstar", ld_role="Member (GCW)",
             dates="1979", role="Georgia &middot; four-time Georgia champion",
             note=("Bill Eadie. Wikipedia credits him with four NWA Georgia Heavyweight title "
                   "reigns under Heenan. Later Ax of Demolition.")),
        dict(name="Killer Karl Kox", ld_role="Member (GCW)",
             dates="1979", role="Georgia &middot; Georgia champion",
             note="Herb Gerwig. One NWA Georgia Heavyweight title reign under Heenan."),
        dict(name="Professor Toru Tanaka", ld_role="Member (GCW)",
             dates="1979", role="Georgia &middot; Georgia tag champion",
             note=("Charles Kalani Jr. Won the NWA Georgia Tag Team title twice, once with Mr. "
                   "Fuji and once with Assassin #2.")),
        dict(name="Ernie Ladd", ld_role="Member (GCW)",
             dates="1979", role="Georgia",
             note="Former pro football lineman. Part of the Georgia family in 1979."),
        dict(name="Big John Studd", slug="big-john-studd", ld_role="Member (WWF)",
             dates="Sep 1984 &ndash; 1986", start_iso="1984-09-01",
             role="WWF &middot; the first WWF member",
             note=("Took the spot meant for Jesse Ventura. Lost the $15,000 body slam challenge to "
                   "André at WrestleMania I, then teamed with Bundy. Died March 20, 1995 at "
                   "47.")),
        dict(name="Buddy Rose", ld_role="Member (WWF)",
             dates="Dec 1984 &ndash; Jan 1985", start_iso="1984-12-01", end_iso="1985-01-31",
             role="WWF &middot; two months",
             note="Managed by Heenan for about two months over the winter of 1984 and 1985."),
        dict(name="Adrian Adonis", ld_role="Member (WWF)",
             dates="May &ndash; Sep 1985", start_iso="1985-05-01", end_iso="1985-09-30",
             role="WWF &middot; traded to Jimmy Hart",
             note="Joined in May 1985 and was traded to Jimmy Hart that September."),
        dict(name="The Missing Link", ld_role="Member (WWF)",
             dates="May &ndash; Sep 1985", start_iso="1985-05-01", end_iso="1985-09-30",
             role="WWF &middot; traded to Jimmy Hart",
             note="Went to Jimmy Hart in the same September 1985 trade as Adonis."),
        dict(name="King Kong Bundy", ld_role="Member (WWF)",
             dates="From Sep 1985", start_iso="1985-09-01",
             role="WWF &middot; WrestleMania 2 main event",
             note=("Acquired in the Adonis trade. Challenged Hulk Hogan in the main event of "
                   "WrestleMania 2 and lost to him again at Saturday Night's Main Event in "
                   "December 1987.")),
        dict(name="Paul Orndorff", slug="paul-orndorff", ld_role="Member (WWF)",
             dates="1986 &ndash; Aug 1987", end_iso="1987-08-31",
             role="WWF &middot; Hogan's 1986 rival",
             note=("Went back to Heenan when he turned on Hogan in 1986. Lost a cage match to "
                   "Hogan on SNME IX and left for Oliver Humperdink in August 1987. Died July 12, "
                   "2021 at 71.")),
        dict(name="Harley Race", slug="harley-race", ld_role="Member (WWF)",
             dates="1986 &ndash; 1989",
             role="WWF &middot; King of the Ring 1986",
             note=("Won the 1986 King of the Ring and wore the crown and robe Heenan gave him. "
                   "Injured in March 1988; Heenan passed the crown to Haku. Died August 1, 2019 "
                   "at 76.")),
        dict(name="Hercules", ld_role="Member (WWF)",
             dates="Oct 1986 &ndash; Sep 13, 1988", start_iso="1986-10-01", end_iso="1988-09-13",
             role="WWF &middot; sold to DiBiase",
             note=("Acquired in October 1986 and lost to Hogan on SNME VIII. Heenan sold him to "
                   "Ted DiBiase on September 13, 1988.")),
        dict(name="André the Giant", slug="andre-the-giant",
             ld_role="Member (WWF)",
             dates="Jan 1987 &ndash; Apr 1, 1990", start_iso="1987-01-01", end_iso="1990-04-01",
             role="WWF &middot; WWF Champion, tag champion",
             note=("Turned heel in January 1987 and challenged Hogan at WrestleMania III. Won the "
                   "WWF title from Hogan on February 5, 1988 and the tag titles with Haku. Heenan "
                   "and Haku turned on him at WrestleMania VI. Died in January 1993 at 46.")),
        dict(name="Haku", slug="haku", ld_role="Member (WWF)",
             dates="1987 &ndash; 1991", start_iso="1987-01-01",
             role="WWF &middot; Islander, King, tag champion",
             note=("Joined with Tama as the Islanders, became King Haku in 1988, and won the tag "
                   "titles with André as the Colossal Connection. Stayed with Heenan after "
                   "turning on André.")),
        dict(name="Tama", ld_role="Member (WWF)",
             dates="1987 &ndash; May 1988", start_iso="1987-01-01", end_iso="1988-05-31",
             role="WWF &middot; the Islanders",
             note=("Haku's partner. The Islanders teamed with Heenan to beat the British Bulldogs "
                   "and Koko B. Ware at WrestleMania IV. Tama's last WWF match was April 24, "
                   "1988.")),
        dict(name="Sivi Afi", ld_role="Member (WWF)",
             dates="One episode, 1988", start_iso="1988-04-21", end_iso="1988-05-07",
             role="WWF &middot; one television episode",
             note="&ldquo;High Chief&rdquo; Sivi Afi joined the Islanders for one episode, taped April 21, 1988 and aired May 7."),
        dict(name="Rick Rude", slug="rick-rude", ld_role="Member (WWF)",
             dates="Jul 15, 1987 &ndash; 1990", start_iso="1987-07-15", end_iso="1990-10-28",
             role="WWF &middot; Intercontinental Champion",
             note=("Debuted with Heenan on July 15, 1987. Beat the Ultimate Warrior for the "
                   "Intercontinental title at WrestleMania V and lost it back at SummerSlam. Died "
                   "April 20, 1999 at 40.")),
        dict(name="Arn Anderson", slug="arn-anderson", ld_role="Member (WWF)",
             dates="Oct 5, 1988 &ndash; 1989", start_iso="1988-10-05",
             role="WWF &middot; Brain Buster, tag champion",
             note=("Joined with Tully Blanchard in Fort Wayne, Indiana. The Brain Busters beat "
                   "Demolition for the WWF tag titles in July 1989. He was on Heenan's Survivor "
                   "Series team that November.")),
        dict(name="Tully Blanchard", slug="tully-blanchard", ld_role="Member (WWF)",
             dates="Oct 5, 1988 &ndash; Nov 1, 1989", start_iso="1988-10-05", end_iso="1989-11-01",
             role="WWF &middot; Brain Buster, tag champion",
             note=("The other Brain Buster. Released on November 1, 1989; Heenan took his place in "
                   "the Survivor Series match.")),
        dict(name="The Red Rooster", ld_role="Member (WWF)",
             dates="Fall 1988 &ndash; Jan 7, 1989", end_iso="1989-01-07",
             role="WWF &middot; slapped out of the family",
             note=("Terry Taylor. Heenan slapped him on SNME XIX on January 7, 1989, turning him "
                   "into a fan favorite. He pinned Heenan in 31 seconds at WrestleMania V.")),
        dict(name="The Brooklyn Brawler", ld_role="Member (WWF)",
             dates="1989", role="WWF &middot; the Rooster's replacement",
             note="Steve Lombardi. Lost to the Red Rooster on SNME XX, March 11, 1989."),
        dict(name="The Barbarian", ld_role="Member (WWF)",
             dates="From Feb 13, 1989", start_iso="1989-02-13",
             role="WWF &middot; later Haku's partner",
             note="Acquired on February 13, 1989. Teamed with Haku at WrestleMania VII and lost to the Rockers."),
        dict(name="Mr. Perfect", slug="mr-perfect", ld_role="Member (WWF)",
             dates="Apr 1990 &ndash; May 28, 1991", start_iso="1990-04-01", end_iso="1991-05-28",
             role="WWF &middot; two-time Intercontinental Champion",
             note=("Curt Hennig. Joined the month André left and won the Intercontinental "
                   "title twice in 1990. The last big client; Heenan sold his contract to Coach. "
                   "Died February 10, 2003 at 44.")),
        dict(name="Ric Flair", slug="ric-flair", ld_role="Associate (WWF)",
             dates="1991 &ndash; 1993",
             role="WWF &middot; associate, after Heenan retired",
             note=("Arrived after Heenan had stopped managing. Heenan was his on-screen adviser, "
                   "called him &ldquo;The Real World's Heavyweight Champion&rdquo; and celebrated "
                   "his 1992 Royal Rumble win from the commentary desk.")),
    ],

    timeline_lead="From a Minneapolis tag team to the WrestleMania main event and back to the booth.",
    timeline=[
        dict(when="1969", title="The Brain arrives",
             desc="Heenan debuts in the AWA as &ldquo;The Brain&rdquo; after his WWA years in Indianapolis."),
        dict(when="1974", title="The family starts",
             desc="Heenan works the AWA full time, managing Nick Bockwinkel and Ray Stevens. The "
                  "Bockwinkel article dates the partnership from August."),
        dict(when="Oct 24, 1974", title="AWA tag champions",
             desc="Bockwinkel and Stevens win the AWA World Tag Team titles in Winnipeg and hold "
                  "them until August 16, 1975."),
        dict(when="Jan 25, 1975", title="Shots fired in Chicago",
             desc="A fan fires a gun at Heenan at the International Amphitheatre. He is not hit. "
                  "Five people are injured."),
        dict(when="Nov 8, 1975", title="Gagne dethroned",
             desc="Bockwinkel beats Verne Gagne in St. Paul for the AWA World Heavyweight title, "
                  "ending a seven-year reign."),
        dict(when="1979", title="Georgia and back",
             desc="Heenan works Georgia Championship Wrestling with Lanza, the Masked Superstar, "
                  "Killer Karl Kox and Ernie Ladd, then returns to the AWA late in the year."),
        dict(when="Jul 18, 1980", title="1,714 days end",
             desc="Gagne takes the title back from Bockwinkel."),
        dict(when="1981 &ndash; 1984", title="Two more AWA reigns",
             desc="Bockwinkel is awarded the title on May 19, 1981, loses it to Otto Wanz, wins "
                  "it back on October 9, 1982, and drops it to Jumbo Tsuruta in Tokyo on February "
                  "22, 1984."),
        dict(when="Sep 1984", title="To the WWF",
             desc="Heenan leaves the AWA. Big John Studd debuts as the first WWF member of the "
                  "family."),
        dict(when="Mar 31, 1985", title="WrestleMania I",
             desc="André slams Studd at 5:53 in Madison Square Garden to win the $15,000 "
                  "challenge. Heenan grabs the money bag and runs."),
        dict(when="Sep 1985", title="The trade",
             desc="Heenan sends Adrian Adonis and the Missing Link to Jimmy Hart and gets King "
                  "Kong Bundy."),
        dict(when="Jul 14, 1986", title="King Harley",
             desc="Harley Race wins the King of the Ring tournament and is crowned by Heenan."),
        dict(when="Jan 1987", title="André turns",
             desc="André the Giant joins Heenan and challenges Hulk Hogan."),
        dict(when="Mar 29, 1987", title="WrestleMania III",
             desc="Hogan beats André in 12:01 at the Pontiac Silverdome, announced crowd "
                  "93,173."),
        dict(when="Jul 15, 1987", title="Rick Rude arrives",
             desc="Rude debuts with Heenan on Superstars of Wrestling. Orndorff leaves for Oliver "
                  "Humperdink in August."),
        dict(when="Feb 5, 1988", title="André wins the title",
             desc="André beats Hogan for the WWF Championship on The Main Event, part of "
                  "Ted DiBiase's plan to buy the belt."),
        dict(when="Mar 27, 1988", title="Heenan wins at WrestleMania",
             desc="The Islanders and Heenan beat the British Bulldogs and Koko B. Ware at "
                  "WrestleMania IV."),
        dict(when="Jun 21, 1988", title="King Haku",
             desc="With Race injured, Haku takes the crown."),
        dict(when="Oct 5, 1988", title="The Brain Busters join",
             desc="Arn Anderson and Tully Blanchard join in Fort Wayne, Indiana."),
        dict(when="Apr 2, 1989", title="WrestleMania V",
             desc="Rude beats the Ultimate Warrior for the Intercontinental title after Heenan "
                  "holds Warrior's leg. The Brain Busters win. The Red Rooster pins Heenan in 31 "
                  "seconds."),
        dict(when="Jul 18, 1989", title="Brain Busters win the tag titles",
             desc="Two falls to one over Demolition at a Saturday Night's Main Event taping. "
                  "Demolition win them back on October 2."),
        dict(when="Nov 23, 1989", title="Heenan in the ring",
             desc="Heenan replaces the fired Blanchard at Survivor Series. The Warrior pins him "
                  "last at 20:28."),
        dict(when="Dec 13, 1989", title="The Colossal Connection",
             desc="André and Haku beat Demolition for the tag titles. It airs December 30."),
        dict(when="Apr 1, 1990", title="André walks",
             desc="Demolition regain the titles at WrestleMania VI. Heenan and Haku turn on "
                  "André, who leaves the family."),
        dict(when="Apr 23, 1990", title="Perfect champion",
             desc="Mr. Perfect beats Tito Santana in Austin, Texas for the vacant Intercontinental "
                  "title. He loses it at SummerSlam and wins it back on November 19."),
        dict(when="May 28, 1991", title="Heenan retires as a manager",
             desc="At a Superstars taping Heenan announces his retirement and sells Perfect's "
                  "contract to Coach. The family ends."),
        dict(when="Jan 19, 1992", title="The Rumble call",
             desc="On commentary, Heenan roots Ric Flair home from the No. 3 spot to win the Royal "
                  "Rumble and the WWF title."),
        dict(when="Jan 24, 1993", title="One more client",
             desc="Heenan introduces Lex Luger as an adviser at the Royal Rumble, a year and a "
                  "half after retiring as a manager."),
    ],

    titles_lead="Twelve reigns, from St. Paul in 1975 to Mr. Perfect in 1991.",
    titles_note=("Wikipedia's Heenan Family article credits Bockwinkel with four AWA world reigns "
                 "and Bockwinkel and Stevens with four tag reigns under Heenan. His fourth world "
                 "reign began in 1986, after Heenan left the AWA, and only one recognized tag "
                 "reign starts after August 1974, so those are the ones listed. The same article "
                 "lists Ric Flair's two 1992 WWF title reigns; they came after Heenan had retired "
                 "as a manager and are not counted here. Mr. Perfect's second reign ran past "
                 "May 28, 1991. Wikipedia also credits Ken Patera with two AWA International reigns, the Masked Superstar "
                 "with four NWA Georgia Heavyweight reigns, Killer Karl Kox with one, and Toru Tanaka "
                 "with two Georgia tag reigns. No dates were found, so they are not rows here. Day "
                 "counts are computed from the dates shown."),
    titles=[
        dict(ic="&#9733;", name="AWA World Heavyweight Championship",
             sub="<b>Nick Bockwinkel</b> &middot; beat Verne Gagne November 8, 1975 in St. Paul. Lost "
                 "to Gagne July 18, 1980.",
             count="1,714", unit="days"),
        dict(ic="&#9733;", name="AWA World Heavyweight Championship",
             sub="<b>Nick Bockwinkel</b> &middot; awarded May 19, 1981 after Gagne's retirement "
                 "match. Lost to Otto Wanz August 29, 1982.",
             count="467", unit="days"),
        dict(ic="&#9733;", name="AWA World Heavyweight Championship",
             sub="<b>Nick Bockwinkel</b> &middot; beat Wanz October 9, 1982 in Chicago. Lost to Jumbo "
                 "Tsuruta February 22, 1984 in Tokyo.",
             count="501", unit="days"),
        dict(ic="&#9819;", name="AWA World Tag Team Championship",
             sub="<b>Bockwinkel and Ray Stevens</b> &middot; won October 24, 1974 in Winnipeg. Lost "
                 "August 16, 1975 to The Crusher and Dick the Bruiser.",
             count="296", unit="days"),
        dict(ic="&#9819;", name="AWA World Tag Team Championship",
             sub="<b>Bobby Duncum Sr. and Blackjack Lanza</b> &middot; one reign. Dates not in the "
                 "opened sources.",
             count="1", unit="reign"),
        dict(ic="&#9733;", name="AWA Southern Heavyweight Championship",
             sub="<b>Nick Bockwinkel</b> &middot; won from Jerry Lawler in October 1982, lost back to "
                 "him in a hair vs. title match.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="WWF Championship",
             sub="<b>André the Giant</b> &middot; beat Hulk Hogan on The Main Event, February "
                 "5, 1988, and handed the belt to Ted DiBiase the same night.",
             count="1", unit="night"),
        dict(ic="&#9733;", name="WWF Intercontinental Championship",
             sub="<b>Rick Rude</b> &middot; beat the Ultimate Warrior at WrestleMania V, April 2, "
                 "1989. Lost to Warrior at SummerSlam, August 28, 1989.",
             count="148", unit="days"),
        dict(ic="&#9819;", name="WWF Tag Team Championship",
             sub="<b>The Brain Busters</b> &middot; beat Demolition July 18, 1989. Lost to them "
                 "October 2, 1989.",
             count="76", unit="days"),
        dict(ic="&#9819;", name="WWF Tag Team Championship",
             sub="<b>The Colossal Connection</b> &middot; beat Demolition December 13, 1989. Lost to "
                 "them at WrestleMania VI, April 1, 1990.",
             count="109", unit="days"),
        dict(ic="&#9733;", name="WWF Intercontinental Championship",
             sub="<b>Mr. Perfect</b> &middot; won the vacant title April 23, 1990 over Tito Santana. "
                 "Lost to the Texas Tornado at SummerSlam, August 27, 1990.",
             count="126", unit="days"),
        dict(ic="&#9733;", name="WWF Intercontinental Championship",
             sub="<b>Mr. Perfect</b> &middot; beat the Texas Tornado November 19, 1990. Lost to Bret "
                 "Hart at SummerSlam, August 26, 1991.",
             count="280", unit="days"),
    ],

    moments_lead="Eight nights, from St. Paul in 1975 to the 1992 Royal Rumble booth.",
    moments=[
        dict(year="1975", kind="AWA", title="Bockwinkel ends Gagne's reign",
             desc="<b>November 8, 1975</b> &middot; St. Paul. Seven years of Verne Gagne as champion "
                  "end, and Heenan's client holds the belt for the next 1,714 days."),
        dict(year="1985", kind="WrestleMania I", title="The $15,000 body slam",
             desc="<b>March 31, 1985</b> &middot; André lifts Big John Studd at 5:53 in "
                  "Madison Square Garden and throws the money to the crowd. Heenan grabs the bag "
                  "and runs."),
        dict(year="1987", kind="WrestleMania III", title="André vs. Hogan",
             desc="<b>March 29, 1987</b> &middot; Heenan in the corner of the giant he had just "
                  "recruited, in front of an announced 93,173. Hogan wins in 12:01."),
        dict(year="1988", kind="The Main Event", title="André takes the title",
             desc="<b>February 5, 1988</b> &middot; André beats Hogan for the WWF "
                  "Championship on prime-time TV, the only WWF title reign of his career."),
        dict(year="1989", kind="WrestleMania V", title="Heenan holds the leg",
             desc="<b>April 2, 1989</b> &middot; Heenan grabs the Ultimate Warrior's leg and Rick "
                  "Rude wins the Intercontinental title, the family's first WWF singles gold."),
        dict(year="1989", kind="Survivor Series", title="The manager steps in",
             desc="<b>November 23, 1989</b> &middot; With Blanchard gone, Heenan wrestles. He pins "
                  "Marty Jannetty, then the Warrior pins him last."),
        dict(year="1990", kind="WrestleMania VI", title="The family turns on André",
             desc="<b>April 1, 1990</b> &middot; Toronto. Demolition take the tag titles back, and "
                  "Heenan and Haku turn on André, and he leaves the family."),
        dict(year="1992", kind="Royal Rumble", title="The call from the booth",
             desc="<b>January 19, 1992</b> &middot; Heenan, now a commentator, calls an hour of Ric "
                  "Flair going from No. 3 to the WWF title. Wikipedia calls it one of "
                  "the greatest color commentary performances in pay-per-view history."),
    ],

    legacy_lead="At least nine of his clients are in the WWE Hall of Fame. Heenan went in in 2004.",
    legacy=[
        "The Heenan Family set the template for the heel stable built around a manager. Heenan "
        "used his clients as interchangeable threats. When one lost, he bought, traded or "
        "crowned another. He traded Adonis and the Missing Link for Bundy and sold Hercules to "
        "Ted DiBiase, all on television. The talking was his, and the wrestlers stood behind "
        "him.",

        "Its members did well. Heenan went into the WWE Hall of Fame in 2004, with Big John Studd "
        "in the same class. Paul Orndorff followed in 2005, Nick Bockwinkel and Mr. Perfect in "
        "2007, Arn Anderson and Tully Blanchard with the Four Horsemen in 2012, and Rick Rude in "
        "2017. André was the first WWF Hall of Famer in 1993, and his WrestleMania III "
        "match with Hogan went in as the 2026 Immortal Moment.",

        "Several members have died. André died in January 1993 at 46, Studd in 1995, Rude in "
        "1999, Hennig in 2003, Bockwinkel in 2015, Heenan on September 17, 2017 at 72, Race in "
        "2019 and Orndorff in 2021. As of November 30, 2026 the family has not been inducted as "
        "a group. Haku is the WWF member still on WWE TV, managing his sons, the MFT, on "
        "SmackDown.",
    ],
    after=[
        dict(name="Bobby Heenan", era="1991 &ndash; 2000",
             desc="Full-time commentator on Prime Time Wrestling, then WCW Saturday Night and "
                  "Nitro from 1994. WWE Hall of Fame 2004."),
        dict(name="Ric Flair", era="January 19, 1992",
             desc="Won the Royal Rumble and the WWF title with Heenan cheering on commentary."),
        dict(name="Mr. Perfect", era="November 16, 1992",
             desc="Poured water on Heenan on Prime Time Wrestling and sided with Randy Savage. "
                  "Heenan answered with Lex Luger in January 1993."),
        dict(name="Haku", era="2026",
             desc="Managing his sons Tama Tonga and Talla Tonga on SmackDown. At ringside when "
                  "they won the WWE Tag Team titles on August 14, 2026."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in the Heenan Family?",
             a="In the AWA: <b>Nick Bockwinkel</b>, <b>Ray Stevens</b>, Bobby Duncum Sr., the "
               "Blackjacks, Ken Patera, Mr. Saito and Super Destroyer Mark II. In Georgia: the "
               "Masked Superstar, Killer Karl Kox, Toru Tanaka and Ernie Ladd. In the WWF: <b>Big "
               "John Studd</b>, King Kong Bundy, Paul Orndorff, Harley Race, Hercules, <b>André "
               "the Giant</b>, Haku and Tama, <b>Rick Rude</b>, the Brain Busters, the Red Rooster, "
               "the Barbarian and <b>Mr. Perfect</b>, with Ric Flair as an associate.",
             q_ld="Who was in the Heenan Family?",
             a_ld="AWA members included Nick Bockwinkel, Ray Stevens, Bobby Duncum Sr., the "
                  "Blackjacks, Ken Patera and Super Destroyer Mark II. WWF members included Big "
                  "John Studd, King Kong Bundy, Paul Orndorff, Harley Race, Hercules, Andre the "
                  "Giant, Haku, Rick Rude, Arn Anderson, Tully Blanchard and Mr. Perfect."),
        dict(q="Why was it called the Heenan Family and not a stable?",
             a="Heenan disliked the word. He said a stable is &ldquo;a place where you keep a bunch "
               "of fly-infested horses,&rdquo; so he called his wrestlers his family.",
             q_ld="Why was it called the Heenan Family?",
             a_ld="Bobby Heenan disliked the word stable, saying it was a place for fly-infested "
                  "horses, so he called his wrestlers his family."),
        dict(q="When did the Heenan Family start and end?",
             a="It began in the AWA in <b>1974</b>, when Heenan went full time managing Nick "
               "Bockwinkel and Ray Stevens. It ended on <b>May 28, 1991</b>, when Heenan announced "
               "his retirement as a manager at a WWF Superstars taping.",
             q_ld="When did the Heenan Family start and end?",
             a_ld="The Heenan Family began in the AWA in 1974 and ended on May 28, 1991, when "
                  "Bobby Heenan retired as a manager in the WWF."),
        dict(q="Was André the Giant in the Heenan Family?",
             a="Yes, from <b>January 1987</b> to <b>April 1, 1990</b>. He challenged Hulk Hogan at "
               "WrestleMania III, won the WWF title on February 5, 1988, and won the tag titles "
               "with Haku. Heenan and Haku turned on him at WrestleMania VI.",
             q_ld="Was Andre the Giant in the Heenan Family?",
             a_ld="Yes. Andre the Giant joined Bobby Heenan in January 1987 and left after "
                  "WrestleMania VI on April 1, 1990, when Heenan and Haku turned on him."),
        dict(q="What championships did the Heenan Family win?",
             a="Three AWA world title reigns for Bockwinkel, AWA tag titles, the AWA International "
               "and Southern titles, Georgia singles and tag gold, André's WWF "
               "Championship, three Intercontinental reigns (Rude once, Perfect twice) and two "
               "WWF tag reigns (the Brain Busters and the Colossal Connection).",
             q_ld="What championships did the Heenan Family win?",
             a_ld="Members won the AWA World Heavyweight Championship, AWA tag titles, the WWF "
                  "Championship (Andre the Giant), the WWF Intercontinental Championship (Rick "
                  "Rude once, Mr. Perfect twice) and the WWF Tag Team Championship (the Brain "
                  "Busters and the Colossal Connection)."),
        dict(q="Was Ric Flair in the Heenan Family?",
             a="As an associate. Flair arrived in the WWF in 1991, after Heenan had retired as a "
               "manager. Heenan acted as his adviser and celebrated his 1992 Royal Rumble win "
               "from the commentary desk. Wikipedia's article lists him because the WWE "
               "Encyclopedia does.",
             q_ld="Was Ric Flair in the Heenan Family?",
             a_ld="Ric Flair was an associate. He arrived in the WWF in 1991 after Bobby Heenan "
                  "retired as a manager, and Heenan acted as his on-screen adviser."),
        dict(q="Did Bobby Heenan ever wrestle for his family?",
             a="Yes. He teamed with the Islanders to beat the British Bulldogs and Koko B. Ware at "
               "WrestleMania IV, lost to the Red Rooster in 31 seconds at WrestleMania V, and "
               "replaced Tully Blanchard at Survivor Series 1989, where the Ultimate Warrior pinned "
               "him last.",
             q_ld="Did Bobby Heenan wrestle?",
             a_ld="Yes. Heenan teamed with the Islanders at WrestleMania IV, lost to the Red "
                  "Rooster at WrestleMania V, and wrestled for the Heenan Family at Survivor Series "
                  "1989."),
        dict(q="Why did the Heenan Family end?",
             a="Heenan retired as a manager on <b>May 28, 1991</b> to work as a commentator. On TV he "
               "said he wanted to be a broadcast journalist. Wikipedia reports the real reasons as "
               "a neck injury from 1983 and a lighter schedule. He sold Mr. Perfect's contract to "
               "Coach.",
             q_ld="Why did the Heenan Family end?",
             a_ld="Bobby Heenan retired as a manager on May 28, 1991 to work full time as a "
                  "commentator, citing a neck injury and a lighter schedule."),
        dict(q="Who was the last member of the Heenan Family?",
             a="<b>Mr. Perfect</b> was the last major client. Heenan sold his contract to Coach on "
               "May 28, 1991. Lex Luger, introduced by Heenan in January 1993, was billed as an "
               "adviser, not a family member.",
             q_ld="Who was the last member of the Heenan Family?",
             a_ld="Mr. Perfect was the last major client. Heenan sold his contract on May 28, 1991."),
        dict(q="Is the Heenan Family in the WWE Hall of Fame?",
             a="Not as a group, as of November 30, 2026. Heenan went in in 2004, and Studd, "
               "Orndorff, Bockwinkel, Mr. Perfect, Rude, Race, Anderson and Blanchard are in "
               "individually. André was the first inductee, in 1993.",
             q_ld="Is the Heenan Family in the WWE Hall of Fame?",
             a_ld="The Heenan Family has not been inducted as a group as of November 2026. Bobby "
                  "Heenan was inducted in 2004 and several members are individual inductees."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Wikipedia's Heenan Family article is the backbone. Where its title counts or end "
                  "date disagree with the title lists or member articles, the page follows the "
                  "dated records and the gap is noted in the data file."),
    sources=[
        dict(k="Wikipedia", v="The Heenan Family",
             href="https://en.wikipedia.org/wiki/The_Heenan_Family"),
        dict(k="Wikipedia", v="Bobby Heenan",
             href="https://en.wikipedia.org/wiki/Bobby_Heenan"),
        dict(k="ESPN", v="Bobby Heenan dies at 72",
             href="https://africa.espn.com/wwe/story/_/id/20740049/bobby-brain-heenan-wwe-hall-fame-manager-commentator-dies-72"),
        dict(k="Wikipedia", v="Nick Bockwinkel",
             href="https://en.wikipedia.org/wiki/Nick_Bockwinkel"),
        dict(k="Wikipedia", v="AWA World Heavyweight Championship",
             href="https://en.wikipedia.org/wiki/AWA_World_Heavyweight_Championship"),
        dict(k="Wikipedia", v="AWA World Tag Team Championship",
             href="https://en.wikipedia.org/wiki/AWA_World_Tag_Team_Championship"),
        dict(k="Wikipedia", v="WrestleMania I",
             href="https://en.wikipedia.org/wiki/WrestleMania_I"),
        dict(k="Wikipedia", v="WrestleMania III",
             href="https://en.wikipedia.org/wiki/WrestleMania_III"),
        dict(k="Wikipedia", v="WrestleMania V",
             href="https://en.wikipedia.org/wiki/WrestleMania_V"),
        dict(k="Wikipedia", v="WrestleMania VI",
             href="https://en.wikipedia.org/wiki/WrestleMania_VI"),
        dict(k="Wikipedia", v="Survivor Series (1989)",
             href="https://en.wikipedia.org/wiki/Survivor_Series_(1989)"),
        dict(k="Wikipedia", v="Brain Busters",
             href="https://en.wikipedia.org/wiki/Brain_Busters"),
        dict(k="Wikipedia", v="Colossal Connection",
             href="https://en.wikipedia.org/wiki/Colossal_Connection"),
        dict(k="Wikipedia", v="List of WWE Intercontinental Champions",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Wikipedia", v="Royal Rumble (1992)",
             href="https://en.wikipedia.org/wiki/Royal_Rumble_(1992)"),
        dict(k="WWE.com", v="Hall of Fame 2026 recap",
             href="https://www.wwe.com/wwe-hall-of-fame-2026-04-17/recap"),
    ],

    explore=[
        dict(href="/wrestlers/bobby-heenan/", name="Bobby Heenan"),
        dict(href="/wrestlers/nick-bockwinkel/", name="Nick Bockwinkel"),
        dict(href="/wrestlers/andre-the-giant/", name="André the Giant"),
        dict(href="/wrestlers/rick-rude/", name="Rick Rude"),
        dict(href="/wrestlers/mr-perfect/", name="Mr. Perfect"),
        dict(href="/wrestlers/haku/", name="Haku"),
        dict(href="/factions/four-horsemen/", name="The Four Horsemen"),
        dict(href="/tag-teams/demolition/", name="Demolition"),
        dict(href="/titles/intercontinental-championship/", name="Intercontinental Championship"),
        dict(href="/factions/", name="All factions"),
    ],

    hub_era="AWA &middot; WWF &middot; 1974&ndash;1991",
    hub_members="Bobby Heenan, Nick Bockwinkel, Big John Studd, André the Giant, Rick Rude, Mr. Perfect",
    hub_desc=("Bobby Heenan never called it a stable. His family held AWA and WWF gold for "
              "seventeen years and sent André the Giant after Hulk Hogan at WrestleMania III."),
)
