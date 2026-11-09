# -*- coding: utf-8 -*-
"""JBL (John "Bradshaw" Layfield) - dossier data.

Compiled November 9, 2026, from data/jbl.md (every fact there carries a URL).
New page, nothing harvested. Retired as a full-time wrestler after WrestleMania 25
(April 5, 2009); as of November 9, 2026 he is the English color commentator on the
weekly Lucha Libre AAA TV program.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated; record.total is the row count.
  * No Signature section. No star rating for any JBL match was verified.
  * No walk-out band. His entrance theme's title and composer were not confirmed.
  * No social links. No official account was verified in an opened source.
  * No WCW material. No WCW tenure appears in any source consulted (the brief
    asked for "WCW/GWF"; only GWF is real on the record).
  * Hall of Fame inductor not printed (not found in an opened source).
  * The OVW 1400 tag match scheduled for June 11, 2026 is not a row: no result
    was found. Undated bouts (No Way Out of Texas 1998, No Way Out 2002 turmoil,
    Royal Rumble 2000, the 2025 WrestleCade battle royal) live in prose only.
  * The 17 Hardcore reigns are counted, not listed; per-reign dates were not
    sourced beyond the first.
"""

ROWS = [
    # ---- GWF / territories
    dict(result="W", date="1992-11-27", promo="IND", type="tag",
         event="GWF, Texas", opponent="The Rough Riders",
         stip="Texas Mustangs, with Bobby Duncum Jr.; first GWF tag reign", title="GWF Tag Team Championship"),
    dict(result="L", date="1993-01-29", promo="IND", type="tag",
         event="GWF, Texas", opponent="The Bad Breed (Ian & Axl Rotten)",
         stip="First reign ends", title="GWF Tag Team Championship"),
    dict(result="W", date="1993-12-25", promo="IND", type="tag",
         event="GWF, Texas", opponent="Steve Dane & Chaz Taylor",
         stip="With his trainer Black Bart; second reign", title="GWF Tag Team Championship"),
    dict(result="L", date="1994-06-03", promo="IND", type="tag",
         event="GWF, Texas", opponent="The Fabulous Freebirds (Jimmy Garvin & Terry Gordy)",
         stip="Second reign ends", title="GWF Tag Team Championship"),
    dict(result="W", date="1995-01-14", promo="IND",
         event="NWA Dallas", opponent="Kevin Von Erich",
         stip="Title change", title="NWA North American Heavyweight"),
    # ---- WWF
    dict(result="W", date="1996-01-27", promo="WWF", landmark=True,
         event="WWF Superstars", opponent="Bob Holly",
         stip="Televised debut as Justin \"Hawk\" Bradshaw", title=""),
    dict(result="L", date="1996-04-01", promo="WWF",
         event="Raw", opponent="The Undertaker",
         stip="Disqualification", title=""),
    dict(result="L", date="1997-03-23", promo="WWF", type="tag",
         event="WrestleMania 13", opponent="Four-way tag field",
         stip="The New Blackjacks, with Barry Windham; won by The Headbangers", title=""),
    dict(result="W", date="1999-05-31", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="Kane & X-Pac",
         stip="The Acolytes, with Faarooq; first tag title reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-07-05", promo="WWF", type="tag",
         event="Raw Is War", opponent="The Hardy Boyz",
         stip="Title change", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-07-25", promo="WWF", type="tag",
         event="Fully Loaded", opponent="The Hardy Boyz & Michael Hayes",
         stip="Second reign, 20 days after losing the belts", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-08-09", promo="WWF", type="tag",
         event="Raw Is War", opponent="Kane & X-Pac",
         stip="Title change", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-07-09", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="The Dudley Boyz",
         stip="APA's third reign, during the Invasion", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-08-09", promo="WWF", type="tag",
         event="SmackDown", opponent="Diamond Dallas Page & Chris Kanyon",
         stip="Lost to the Alliance", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-08-27", promo="WWF",
         event="Raw", opponent="The Hurricane",
         stip="Title change (single source)", title="WWF European Championship"),
    dict(result="L", date="2001-11-01", promo="WWF",
         event="SmackDown (taped Oct. 30)", opponent="Christian",
         stip="Hit with the belt; match never aired", title="WWF European Championship"),
    dict(result="L", date="2002-03-17", promo="WWF", type="tag",
         event="WrestleMania X8", opponent="Four Corners tag field",
         stip="APA; won by Billy and Chuck", title="WWF Tag Team Championship"),
    # ---- WWE
    dict(result="W", date="2002-06-03", promo="WWE",
         event="Raw", opponent="Steven Richards",
         stip="First of 17 Hardcore reigns", title="Hardcore Championship"),
    dict(result="W", date="2003-07-27", promo="WWE", type="multi",
         event="Vengeance", opponent="APA Invitational field",
         stip="Bar room brawl", title=""),
    dict(result="L", date="2003-10-19", promo="WWE", type="tag",
         event="No Mercy", opponent="The Basham Brothers",
         stip="APA", title=""),
    dict(result="L", date="2004-03-14", promo="WWE", type="tag",
         event="WrestleMania XX", opponent="Fatal four-way tag field",
         stip="The APA's last WrestleMania", title=""),
    dict(result="W", date="2004-05-16", promo="WWE",
         event="Judgment Day", opponent="Eddie Guerrero",
         stip="Disqualification; Guerrero retains", title="WWE Championship"),
    dict(result="W", date="2004-06-27", promo="WWE", landmark=True,
         event="The Great American Bash", opponent="Eddie Guerrero",
         stip="Texas Bull Rope match; starts a 280-day reign", title="WWE Championship"),
    dict(result="W", date="2004-07-15", promo="WWE",
         event="SmackDown", opponent="Eddie Guerrero",
         stip="Steel cage rematch", title="WWE Championship"),
    dict(result="W", date="2004-08-15", promo="WWE",
         event="SummerSlam", opponent="The Undertaker",
         stip="Disqualification; chokeslammed through his limousine after", title="WWE Championship"),
    dict(result="W", date="2004-10-03", promo="WWE",
         event="No Mercy", opponent="The Undertaker",
         stip="Last Ride match, with Heidenreich's help", title="WWE Championship"),
    dict(result="W", date="2004-11-14", promo="WWE",
         event="Survivor Series", opponent="Booker T",
         stip="Belt shot after a referee bump", title="WWE Championship"),
    dict(result="W", date="2004-12-12", promo="WWE", type="multi",
         event="Armageddon", opponent="Booker T, Eddie Guerrero & The Undertaker",
         stip="Fatal four-way; Clothesline From Hell on Booker T", title="WWE Championship"),
    dict(result="W", date="2005-01-30", promo="WWE", type="multi",
         event="Royal Rumble", opponent="Big Show & Kurt Angle",
         stip="Triple threat; pinned Angle", title="WWE Championship"),
    dict(result="W", date="2005-02-20", promo="WWE",
         event="No Way Out", opponent="Big Show",
         stip="Barbed wire steel cage, won by escape", title="WWE Championship"),
    dict(result="L", date="2005-04-03", promo="WWE", landmark=True,
         event="WrestleMania 21", opponent="John Cena",
         stip="Title change; ends the 280-day reign", title="WWE Championship"),
    dict(result="L", date="2005-05-22", promo="WWE",
         event="Judgment Day", opponent="John Cena",
         stip="\"I Quit\" match", title="WWE Championship"),
    dict(result="W", date="2006-04-02", promo="WWE", landmark=True,
         event="WrestleMania 22", opponent="Chris Benoit",
         stip="Title change", title="United States Championship"),
    dict(result="L", date="2006-05-26", promo="WWE",
         event="SmackDown", opponent="Bobby Lashley",
         stip="Title change", title="United States Championship"),
    dict(result="W", date="2009-03-09", promo="WWE", landmark=True,
         event="Raw", opponent="CM Punk",
         stip="Makes him the 10th Grand Slam and 20th Triple Crown champion",
         title="Intercontinental Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", landmark=True,
         event="WrestleMania 25", opponent="Rey Mysterio",
         stip="21 seconds; he quits and retires the next day", title="Intercontinental Championship"),
    dict(result="L", date="2014-01-26", promo="WWE", type="multi",
         event="Royal Rumble", opponent="The 2014 Rumble field",
         stip="Surprise entrant No. 24, eliminated by Roman Reigns", title=""),
]

DATA = dict(
    slug="jbl",
    name="JBL",
    realname="John Charles Layfield",
    epithet="Wrestling God",
    hook="Record, Titles & the Limousine",
    art="jbl",

    meta_desc=("JBL, John \"Bradshaw\" Layfield: Abilene Christian lineman, Acolytes and APA "
               "with Faarooq, three WWF tag titles, 17 Hardcore reigns, a 280-day WWE "
               "Championship reign from 2004 to 2005, Grand Slam champion, commentator and "
               "2020 Hall of Famer. Full sourced record."),
    og_desc=("Bradshaw to JBL: the APA, the Texas Bull Rope win over Eddie Guerrero, 280 days "
             "as WWE Champion, WrestleMania 21 against Cena, and the headset years, all sourced."),
    tw_desc="JBL: a beer-money brawler who became a stock-market heel and held the WWE title for 280 days.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1992",
    height_imp="6&#8242;6&#8243;",
    weight_lb="290",
    vitals_tagline="Clothesline From Hell",
    support_note="Merch &middot; Profile &middot; Read",
    sp_items=[
        dict(ic="$", title="JBL Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/jbl"),
        dict(ic="ESPN", title="The Bermuda years", sub="ESPN feature, 2017", tag="Read", charity=True,
             href="https://www.espn.com/wwe/story/_/id/18774418/wwe-john-bradshaw-layfield-late-career-renaissance-work-risk-bermudian-youths-through"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2020 &middot; 280 days as WWE Champion &middot; three tag titles with Faarooq",
    hero_tag="Sweetwater, Texas &middot; billed from New York City as JBL &middot; <em>GWF &middot; "
             "CWA &middot; WWF/WWE &middot; 1992&ndash;2009 full-time</em>",
    now_label="NOW",
    now_bold="AAA English color commentator",
    now_tail=(" &middot; calls the weekly Lucha Libre AAA show with Corey Graves and Rey Mysterio, "
              "on the broadcast since January 2026; retired from full-time wrestling after "
              "WrestleMania 25"),
    hstats=[
        dict(value="280",  x=False, label="Day WWE Title Reign"),
        dict(value="3",    x=True,  label="WWF Tag Titles"),
        dict(value="17",   x=True,  label="Hardcore Titles"),
        dict(value="2020", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a San Antonio Riders right tackle to the man in the limousine",
    vlabel="Est. 1992 &middot; Sweetwater, Texas",
    mono="JBL",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>JBL</b> spent his first WWF years as a brawler who drank beer and hired out his fists, then "
        "cut his hair, put on a suit and held the WWE Championship for 280 days. As Bradshaw he "
        "formed the Acolytes with Faarooq in late 1998, served as The Undertaker's enforcer in the "
        "Ministry of Darkness, and won the WWF Tag Team Championship three times. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">280</span>'
        '<span class="pull-cap">days as WWE Champion, June 27, 2004 to April 3, 2005, billed as the longest reign in a decade</span></span>'
        "In 2004 SmackDown repackaged him as a Texas millionaire who arrived by limousine, a "
        "character built on his real stock-market investing. He beat Eddie Guerrero for the title "
        "in a Texas Bull Rope match at The Great American Bash on June 27, 2004, and kept it until "
        "John Cena took it at WrestleMania 21.",

        "Football came first. He was a two-year starter on the offensive line at Abilene Christian "
        "and made first-team All-Lone Star Conference twice. The Los Angeles Raiders signed and "
        "released him in 1990, and in 1991 he started all 10 games at right tackle for the World "
        "League's San Antonio Riders, with Jason Garrett at quarterback. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">GWF Tag Team Championship reigns, with Bobby Duncum Jr. in 1992 and Black Bart in 1993</span></span>'
        "Trained by Black Bart and Brad Rheingans, he debuted in the Global Wrestling Federation "
        "on September 23, 1992. He worked as Vampiro Americano in Mexico, as Death Mask in Japan, "
        "won the CWA tag titles in Austria and Germany, and beat Kevin Von Erich for the NWA North "
        "American title in Dallas in January 1995.",

        "The WWF put him on TV on January 27, 1996 as Justin \"Hawk\" Bradshaw, a cowboy who "
        "branded beaten opponents. In 1997 he and Barry Windham were the New Blackjacks. The APA "
        "years followed, and so did 17 Hardcore Championship reigns, which he renamed the Texas "
        "Hardcore title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10th</span>'
        '<span class="pull-cap">WWE Grand Slam champion, after the Intercontinental title win over CM Punk on March 9, 2009</span></span>'
        "He beat Chris Benoit for the United States Championship at WrestleMania 22 and beat CM "
        "Punk for the Intercontinental title in 2009. Rey Mysterio took that belt from him in 21 "
        "seconds at WrestleMania 25, and he quit full-time wrestling the next day. He became a "
        "SmackDown commentator in 2006 and called Raw, SmackDown and NXT, where he was general "
        "manager, until September 2017. WWE announced him for its Hall of Fame Class of 2020; "
        "the pandemic pushed the ceremony to April 6, 2021, where he thanked Eddie Guerrero.",

        "Parts of his record are not flattering, and the page states them plainly. At a June 2004 "
        "house show in Munich he gave Nazi salutes and goose-stepped in the ring, and CNBC dropped "
        "him as a contributor. Sports Illustrated wrote that he had been accused for years of "
        "being a locker room bully, and Mark Henry and Matt Hardy have described him that way. He "
        "admitted hazing The Miz in 2010. When Mauro Ranallo left WWE in 2017 after reported "
        "friction, Ranallo said his exit had nothing to do with JBL, and Layfield apologized for "
        "\"locker room pranks.\"",

        "Outside wrestling he is a finance commentator. He wrote Have More Money Now in 2003 and "
        "has appeared on CNBC and Fox Business. He has lived in Bermuda since retiring, where he "
        "founded the youth program Beyond Rugby Bermuda in 2011. He is married to the financial "
        "analyst Meredith Whitney. In 2025 he joined AAA's English broadcast for TripleMania "
        "XXXIII, and he has called its weekly show with Corey Graves and Rey Mysterio since "
        "January 2026. His last match, he said in March 2026, was a battle royal at WrestleCade "
        "in 2025.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WWE"],
        promo_labels={"IND": "GWF &amp; territories", "WWF": "WWF", "WWE": "WWE"},
        stats=[
            ("1&times;",  "WWE Champion"),
            ("280",       "Day reign"),
            ("3&times;",  "WWF Tag titles"),
            ("17&times;", "Hardcore titles"),
            ("10th",      "Grand Slam"),
            ("2009",      "Last full-time match"),
        ],
        lead=("Thirty-seven documented bouts and title changes from 1992 to 2014, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. Fifteen of the 17 Hardcore reigns are not listed because their "
              "dates were not sourced. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;",  "WWE Championship"),
            ("3&times;",  "WWF Tag Team"),
            ("17&times;", "Hardcore"),
            ("2020",      "Hall of Fame"),
        ],
        lead=("One world title, three tag titles with Faarooq, and every other belt WWE had in "
              "his era. The Intercontinental win in 2009 made him the 20th Triple Crown and 10th "
              "Grand Slam champion."),
        rows=[
            dict(ic="W", name="WWE Championship", count="1",
                 sub="Won June 27, 2004, The Great American Bash, from Eddie Guerrero in a Texas Bull "
                     "Rope match &middot; lost April 3, 2005, WrestleMania 21, to John Cena &middot; "
                     "<b>280 days</b>"),
            dict(ic="T", name="WWF Tag Team Championship", count="3",
                 sub="With Faarooq &middot; May 31, 1999 from Kane and X-Pac &middot; July 25, 1999 "
                     "at Fully Loaded from the Hardy Boyz &middot; July 9, 2001 from the Dudley Boyz, "
                     "lost August 9, 2001 to Diamond Dallas Page and Chris Kanyon"),
            dict(ic="US", name="United States Championship", count="1",
                 sub="April 2, 2006, WrestleMania 22 &middot; lost May 26, 2006 to Bobby Lashley"),
            dict(ic="IC", name="Intercontinental Championship", count="1",
                 sub="March 9, 2009, Raw, from CM Punk &middot; lost April 5, 2009, WrestleMania 25, "
                     "to Rey Mysterio in 21 seconds"),
            dict(ic="H", name="Hardcore Championship", count="17",
                 sub="First on June 3, 2002, Raw, over Steven Richards &middot; renamed it the Texas "
                     "Hardcore Championship &middot; count per Wikipedia"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="August 27, 2001, Raw &middot; lost to Christian in a match taped October 30, "
                     "2001 that never aired"),
            dict(ic="G", name="GWF Tag Team Championship", count="2",
                 sub="With Bobby Duncum Jr., November 27, 1992 &middot; with Black Bart, December "
                     "25, 1993"),
            dict(ic="NA", name="NWA North American Heavyweight Championship", count="1",
                 sub="January 14, 1995, NWA Dallas, from Kevin Von Erich; lost to Greg Valentine"),
            dict(ic="CW", name="CWA World Tag Team Championship", count="1",
                 sub="With Cannonball Grizzly, November 1995, Austria and Germany"),
            dict(ic="F", name="FILL Heavyweight Championship", count="1",
                 sub="Mexico, 1993, as Vampiro Americano"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2020 &middot; announced March 3, 2020 &middot; ceremony streamed "
                     "April 6, 2021 from Tampa"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He did his best work with a partner, a manager or an employer.",
        cards=[
            dict(era="WWF &middot; 1997",
                 name="The New Blackjacks",
                 members="Blackjack Bradshaw, Blackjack Windham",
                 desc="A revival of the original Blackjacks with his storyline cousin Barry Windham. "
                      "They worked the WrestleMania 13 four-way tag and feuded with the Godwinns."),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Acolytes",
                 members="Bradshaw, Faarooq; The Jackyl; The Ministry of Darkness",
                 desc="Formed before Survivor Series 1998 and enlisted as The Undertaker's enforcers. "
                      "Two tag title reigns in 1999, trading the belts with Kane and X-Pac and the "
                      "Hardy Boyz."),
            dict(era="WWF/WWE &middot; 1999&ndash;2004",
                 name="The APA",
                 members="Bradshaw, Faarooq",
                 desc="The Acolytes Protection Agency: protection for hire, paid in beer money. A "
                      "third tag title reign in July 2001. Faarooq broke it up after a \"You're "
                      "Fired\" match on March 18, 2004. They reunited at Raw 1000 in 2012."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Nine ring names, two careers that mattered.",
        cards=[
            dict(mono="JH", era="GWF &middot; 1992&ndash;1995", name="Johnny Hawk",
                 desc="A Texas Mustang with Bobby Duncum Jr. and a tag partner of his trainer Black "
                      "Bart. Two GWF tag title reigns."),
            dict(mono="VA", era="Mexico &middot; Japan &middot; 1993&ndash;1995", name="Vampiro Americano &middot; Death Mask",
                 desc="Masked names abroad: Vampiro Americano in CMLL, Death Mask in WAR."),
            dict(mono="HB", era="WWF &middot; 1996", name="Justin \"Hawk\" Bradshaw",
                 desc="A cowboy from the Bradshaw Ranch in Roscoe, Texas, managed by Uncle Zebekiah, "
                      "who stamped \"JB\" on beaten opponents."),
            dict(mono="BB", era="WWF &middot; 1997&ndash;1998", name="Blackjack Bradshaw",
                 desc="One half of the New Blackjacks with Barry Windham, billed from Sweetwater."),
            dict(mono="AP", era="WWF/WWE &middot; 1998&ndash;2004", name="Bradshaw of the APA",
                 desc="The Acolyte, then the beer-drinking bodyguard for hire. Three tag titles and "
                      "17 Hardcore reigns."),
            dict(mono="JBL", era="WWE &middot; 2004&ndash;2009", name="John \"Bradshaw\" Layfield",
                 desc="The stock-market millionaire in the limousine, billed from New York City. "
                      "WWE Champion for 280 days."),
            dict(mono="MIC", era="2006&ndash;2017 &middot; 2025&ndash;", name="The commentator",
                 desc="SmackDown, Raw, NXT general manager, and from 2025 the English broadcast of "
                      "AAA."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Right tackle to world champion to the voice of AAA in English.",
        rows=[
            dict(year="1991", title="San Antonio Riders",
                 desc="After first-team All-Lone Star seasons at Abilene Christian and a 1990 release "
                      "by the Raiders, he starts all 10 World League games at right tackle."),
            dict(year="1992", title="Debut in the GWF",
                 desc="Debuts September 23 and wins the GWF tag titles on November 27 with Bobby "
                      "Duncum Jr."),
            dict(year="1993", title="Mexico and Japan",
                 desc="Works CMLL as Vampiro Americano and wins a second GWF tag title with Black Bart "
                      "on December 25."),
            dict(year="1995", title="Dallas and Europe",
                 desc="Beats Kevin Von Erich for the NWA North American title on January 14 and wins "
                      "the CWA tag titles in November."),
            dict(year="1996", title="WWF debut",
                 desc="Debuts on Superstars on January 27 as Justin \"Hawk\" Bradshaw."),
            dict(year="1997", title="The New Blackjacks",
                 desc="Teams with Barry Windham, including the WrestleMania 13 four-way on March 23."),
            dict(year="1998", title="The Acolytes",
                 desc="Forms the team with Faarooq on Sunday Night Heat before Survivor Series."),
            dict(year="1999", title="Two tag title reigns",
                 desc="Wins the belts May 31 and again July 25 at Fully Loaded."),
            dict(year="2001", title="Third reign, European title",
                 desc="Beats the Dudley Boyz for the tag titles on July 9 and wins the European "
                      "title on August 27."),
            dict(year="2002", title="Hardcore champion",
                 desc="First Hardcore reign June 3, the first of 17. A torn biceps in September "
                      "costs him about six months."),
            dict(year="2004", title="JBL and the WWE title",
                 desc="The APA splits on March 18. As JBL he beats Eddie Guerrero for the WWE "
                      "Championship on June 27 and defends it against The Undertaker and Booker T."),
            dict(year="2005", title="WrestleMania 21",
                 desc="Loses the title to John Cena on April 3 after 280 days, then the \"I Quit\" "
                      "rematch on May 22. Marries Meredith Whitney on February 11."),
            dict(year="2006", title="US champion, then commentator",
                 desc="Wins the US title at WrestleMania 22, loses it to Bobby Lashley on May 26, "
                      "and joins SmackDown commentary on June 16."),
            dict(year="2009", title="Grand Slam, then retirement",
                 desc="Beats CM Punk for the IC title on March 9, loses it to Rey Mysterio in 21 "
                      "seconds at WrestleMania 25 on April 5, and retires."),
            dict(year="2012", title="Back on the headset",
                 desc="APA reunion at Raw 1000 on July 23; back on commentary at Night of Champions "
                      "on September 16."),
            dict(year="2013", title="NXT general manager",
                 desc="Third man on Raw from April 1, then named to run NXT on September 12. William "
                      "Regal succeeds him in July 2014."),
            dict(year="2017", title="Steps away",
                 desc="Leaves SmackDown commentary on September 1 to focus on youth work in Bermuda."),
            dict(year="2021", title="Hall of Fame",
                 desc="The Class of 2020 ceremony streams April 6 from Tampa. He thanks Eddie "
                      "Guerrero."),
            dict(year="2025", title="AAA",
                 desc="Joins Corey Graves on the English call of TripleMania XXXIII in August. Wins "
                      "a battle royal at WrestleCade."),
            dict(year="2026", title="AAA every week",
                 desc="Color commentator on the weekly Lucha Libre AAA program, which began January "
                      "17, beside Graves and Rey Mysterio."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made the limousine matter.",
        cards=[
            dict(name="Eddie Guerrero", slug="eddie-guerrero",
                 desc="The feud that made him. A DQ win at Judgment Day 2004, the Texas Bull Rope "
                      "title win at The Great American Bash, a cage rematch on SmackDown, and "
                      "Armageddon. He credited Guerrero in his Hall of Fame speech."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="His old Ministry boss. JBL kept the title by DQ at SummerSlam 2004, took a "
                      "chokeslam through his limousine roof, and won the Last Ride match at No "
                      "Mercy with Heidenreich's help."),
            dict(name="John Cena", slug="john-cena",
                 desc="Ended the 280-day reign at WrestleMania 21 on April 3, 2005, and made JBL say "
                      "\"I quit\" at Judgment Day seven weeks later."),
            dict(name="Kane &amp; X-Pac",
                 desc="The Acolytes took the tag titles from them on May 31, 1999 and lost them back "
                      "on August 9."),
            dict(name="The Hardy Boyz",
                 desc="Took the belts from the Acolytes on July 5, 1999 and lost them at Fully Loaded "
                      "20 days later."),
            dict(name="Rey Mysterio", slug="rey-mysterio",
                 desc="Took the Intercontinental title from him in 21 seconds at WrestleMania 25, the "
                      "last match of his full-time career. Now his partner on the AAA broadcast."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Broadcast &amp; Business",
        lead="The headset outlasted the boots.",
        rows=[
            dict(when="2003", title="Have More Money Now", kind="Book",
                 desc="A personal finance book. He later worked as a CNBC contributor and, after "
                      "CNBC dropped him in 2004, as a Fox Business commentator."),
            dict(when="2006&ndash;07", title="SmackDown commentary", kind="TV",
                 desc="Color commentator from June 16, 2006 to December 21, 2007."),
            dict(when="2012&ndash;17", title="Raw, SmackDown, NXT", kind="TV",
                 desc="Back from Night of Champions 2012. SmackDown, then Raw from April 2013, NXT "
                      "general manager 2013&ndash;14, SmackDown again after the 2016 draft."),
            dict(when="2012&ndash;15", title="The JBL Show", kind="Web",
                 desc="Later The JBL and Cole Show and The JBL and Renee Show. A 2013 Slammy for "
                      "Favorite Web Show."),
            dict(when="2021&ndash;", title="Podcast with Gerald Brisco", kind="Podcast",
                 desc="Started in 2021."),
            dict(when="2025&ndash;", title="AAA English broadcast", kind="TV",
                 desc="TripleMania XXXIII in August 2025, then the weekly show from January 2026 with "
                      "Corey Graves and Rey Mysterio."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="Playable from WWF Attitude through WWE 2K26, and a commentator voice in "
                      "SmackDown vs. Raw 2008, WWE 2K16 and WWE 2K17."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("280", "Day WWE title reign"),
            ("17",  "Hardcore reigns"),
            ("10th", "Grand Slam champion"),
        ],
        rows=[
            dict(name="A 280-day WWE Championship reign",
                 sub="June 27, 2004 to April 3, 2005, billed at the time as the longest in a decade."),
            dict(name="Six pay-per-view title defenses",
                 sub="SummerSlam, No Mercy, Survivor Series, Armageddon, Royal Rumble and No Way Out, "
                     "2004&ndash;05. Counted from the record table."),
            dict(name="10th Grand Slam and 20th Triple Crown champion",
                 sub="Clinched with the Intercontinental title win over CM Punk, March 9, 2009."),
            dict(name="17 Hardcore Championship reigns",
                 sub="Starting June 3, 2002, per Wikipedia's count."),
            dict(name="Three WWF tag title reigns with Faarooq",
                 sub="May 1999, July 1999 and July 2001."),
            dict(name="First-team All-Lone Star Conference, twice",
                 sub="As an Abilene Christian offensive lineman, junior and senior seasons."),
            dict(name="Started every 1991 game for the San Antonio Riders",
                 sub="Ten starts at right tackle in the World League."),
            dict(name="Wrestling Observer Best Gimmick, 2004",
                 sub="For the JBL repackage."),
            dict(name="Cauliflower Alley Club Iron Mike Mazurki Award, 2022",
                 sub="Also the George Tragos/Lou Thesz award in 2012."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The Hardcore "
                  "count is Wikipedia's and is not itemized here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/jbl"),
        dict(k="WWE.com", v="Hall of Fame 2020 announcement",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2020/article/jbl-wwe-hall-of-fame-2020-inductee"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/John_Layfield"),
        dict(k="ESPN", v="Late-career work in Bermuda, 2017",
             href="https://www.espn.com/wwe/story/_/id/18774418/wwe-john-bradshaw-layfield-late-career-renaissance-work-risk-bermudian-youths-through"),
        dict(k="PWTorch / PW.net", v="Hall of Fame ceremony review, April 6, 2021",
             href="https://prowrestling.net/site/?p=89420"),
        dict(k="POST Wrestling", v="Joins the TripleMania XXXIII broadcast",
             href="https://www.postwrestling.com/2025/08/11/john-layfield-to-be-part-of-triplemania-xxxiii-commentary-team/"),
        dict(k="Slam Wrestling", v="Why the TNA and AAA comebacks fell through, March 2026",
             href="https://slamwrestling.net/news/wwe-hall-of-famer-explains-why-their-wrestling-comeback-was-scrapped"),
        dict(k="Wikipedia", v="Lucha Libre AAA TV program",
             href="https://en.wikipedia.org/wiki/Lucha_Libre_AAA_(TV_program)"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jbl.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is JBL's real name?",
            a="John Charles Layfield. He was born November 29, 1966 in Sweetwater, Texas. JBL stands "
              "for John \"Bradshaw\" Layfield, the name he took in 2004.",
            q_ld="What is JBL's real name?",
            a_ld="JBL's real name is John Charles Layfield. He was born on November 29, 1966 in "
                 "Sweetwater, Texas, and wrestled as Bradshaw before becoming John \"Bradshaw\" "
                 "Layfield, or JBL, in 2004."),
        dict(
            q="How long was JBL WWE Champion?",
            a="280 days. He won the title from Eddie Guerrero at The Great American Bash on June 27, "
              "2004 and lost it to John Cena at WrestleMania 21 on April 3, 2005. It was his only "
              "world title reign.",
            q_ld="How long was JBL WWE Champion?",
            a_ld="JBL held the WWE Championship for 280 days, from June 27, 2004, when he beat Eddie "
                 "Guerrero at The Great American Bash, to April 3, 2005, when John Cena beat him at "
                 "WrestleMania 21."),
        dict(
            q="How did JBL beat Eddie Guerrero for the title?",
            a="In a Texas Bull Rope match at The Great American Bash on June 27, 2004. He had beaten "
              "Guerrero by disqualification at Judgment Day in May, which does not change a title, "
              "and he beat him again in a steel cage on SmackDown on July 15.",
            q_ld="How did JBL win the WWE Championship from Eddie Guerrero?",
            a_ld="JBL beat Eddie Guerrero for the WWE Championship in a Texas Bull Rope match at "
                 "The Great American Bash on June 27, 2004, then beat him in a steel cage rematch "
                 "on SmackDown on July 15, 2004."),
        dict(
            q="How many tag titles did the APA win?",
            a="Three WWF Tag Team Championship reigns, Bradshaw and Faarooq: May 31, 1999 from Kane "
              "and X-Pac, July 25, 1999 at Fully Loaded from the Hardy Boyz, and July 9, 2001 from "
              "the Dudley Boyz.",
            q_ld="How many times did the APA win the WWF Tag Team Championship?",
            a_ld="Bradshaw and Faarooq, the Acolytes and later the APA, won the WWF Tag Team "
                 "Championship three times: May 31, 1999, July 25, 1999 and July 9, 2001."),
        dict(
            q="How many times was Bradshaw Hardcore Champion?",
            a="Seventeen, by Wikipedia's count. The first was June 3, 2002 on Raw against Steven "
              "Richards. He called it the Texas Hardcore Championship until Rob Van Dam unified it "
              "in August 2002.",
            q_ld="How many times was Bradshaw the WWE Hardcore Champion?",
            a_ld="Bradshaw held the WWE Hardcore Championship 17 times, according to Wikipedia, "
                 "starting with a win over Steven Richards on Raw on June 3, 2002."),
        dict(
            q="Is JBL a Grand Slam champion?",
            a="Yes. Beating CM Punk for the Intercontinental title on March 9, 2009 made him the "
              "10th Grand Slam and 20th Triple Crown champion. He had already held the WWE, United "
              "States, tag team, European and Hardcore titles.",
            q_ld="Is JBL a WWE Grand Slam champion?",
            a_ld="Yes. JBL became WWE's 10th Grand Slam champion and 20th Triple Crown champion when "
                 "he won the Intercontinental Championship from CM Punk on March 9, 2009."),
        dict(
            q="When was JBL inducted into the WWE Hall of Fame?",
            a="WWE announced him for the Class of 2020 on March 3, 2020. The pandemic postponed the "
              "ceremony, and he was inducted at the combined 2020 and 2021 ceremony that streamed "
              "April 6, 2021 from Tampa.",
            q_ld="When was JBL inducted into the WWE Hall of Fame?",
            a_ld="JBL was announced as part of the WWE Hall of Fame Class of 2020 on March 3, 2020 "
                 "and inducted at the delayed ceremony streamed on April 6, 2021."),
        dict(
            q="What is JBL doing in 2026?",
            a="He is the English color commentator on the weekly Lucha Libre AAA show, which began "
              "January 17, 2026, with Corey Graves and Rey Mysterio. In March 2026 he said planned "
              "ring returns for TNA and AAA did not happen.",
            q_ld="What is JBL doing in 2026?",
            a_ld="As of November 9, 2026, JBL is the English-language color commentator on the "
                 "weekly Lucha Libre AAA television program alongside Corey Graves and Rey Mysterio."),
        dict(
            q="Did JBL play football?",
            a="Yes. He was a two-year starting offensive lineman at Abilene Christian, signed with "
              "the Los Angeles Raiders in 1990 and was released, then started all 10 games at right "
              "tackle for the World League's San Antonio Riders in 1991.",
            q_ld="Did JBL play professional football?",
            a_ld="Yes. John Layfield played offensive line at Abilene Christian University, was "
                 "signed and released by the Los Angeles Raiders in 1990, and started 10 games for "
                 "the San Antonio Riders of the World League in 1991."),
        dict(
            q="What was JBL's finishing move?",
            a="The Clothesline From Hell, a running lariat. During the 2004 repackage it was briefly "
              "called the Clothesline From Wall Street.",
            q_ld="What was JBL's finishing move?",
            a_ld="JBL's finishing move was the Clothesline From Hell, a running lariat."),
        dict(
            q="When did JBL retire?",
            a="After losing the Intercontinental title to Rey Mysterio in 21 seconds at WrestleMania "
              "25 on April 5, 2009. He made a surprise Royal Rumble appearance in 2014 and won a "
              "WrestleCade battle royal in 2025.",
            q_ld="When did JBL retire from wrestling?",
            a_ld="JBL retired from full-time wrestling after losing to Rey Mysterio at WrestleMania "
                 "25 on April 5, 2009."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="John Charles Layfield"),
        dict(label="Born", value="November 29, 1966", sub="Sweetwater, Texas &middot; age 59"),
        dict(label="Billed from", value="New York City", sub="as JBL; Sweetwater, Texas as Bradshaw"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm &middot; as billed"),
        dict(label="Weight", value="290 lb", sub="132 kg &middot; as billed"),
        dict(label="College", value="Abilene Christian", sub="offensive line, first-team All-Lone Star twice"),
        dict(label="Trained by", value="Black Bart &middot; Brad Rheingans"),
        dict(label="Debut", value="September 23, 1992", sub="Global Wrestling Federation"),
        dict(label="WWF TV debut", value="January 27, 1996", sub="Superstars, as Justin \"Hawk\" Bradshaw"),
        dict(label="Last full-time match", value="April 5, 2009", sub="L to Rey Mysterio, WrestleMania 25"),
        dict(label="Finisher", value="Clothesline From Hell"),
        dict(label="Hall of Fame", value="Class of 2020", sub="ceremony April 6, 2021"),
        dict(label="Also known as", value="Bradshaw &middot; Blackjack Bradshaw &middot; Justin \"Hawk\" Bradshaw"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1966-11-29",
    bornplace="Sweetwater, Texas, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=132,
    ld=dict(
        alternateName=["John Bradshaw Layfield", "John \"Bradshaw\" Layfield", "Bradshaw",
                       "Blackjack Bradshaw", "Justin \"Hawk\" Bradshaw", "John Layfield"],
        award=["WWE Championship (1 reign, 280 days, 2004-2005)",
               "WWF Tag Team Championship (3 reigns, with Faarooq)",
               "WWE United States Championship (1 reign, 2006)",
               "WWE Intercontinental Championship (1 reign, 2009)",
               "WWE Hardcore Championship (17 reigns)",
               "WWF European Championship (1 reign, 2001)",
               "GWF Tag Team Championship (2 reigns)",
               "NWA North American Heavyweight Championship (1 reign, 1995)",
               "WWE Hall of Fame (Class of 2020)"],
        knowsAbout=["Professional wrestling", "WWE", "Sports commentary", "Finance",
                    "American football", "Lucha Libre AAA"],
        description="JBL, John \"Bradshaw\" Layfield, is an American retired professional "
                    "wrestler, commentator and finance commentator. A former Abilene Christian "
                    "offensive lineman, he won three WWF Tag Team Championships with Faarooq as "
                    "the Acolytes and APA, held the WWE Championship for 280 days from 2004 to "
                    "2005, and won the United States and Intercontinental titles. He was a WWE "
                    "commentator and NXT general manager, entered the WWE Hall of Fame in the "
                    "Class of 2020, and calls Lucha Libre AAA in English.",
        sameAs=["https://en.wikipedia.org/wiki/John_Layfield",
                "https://www.wwe.com/superstars/jbl"],
    ),
)
