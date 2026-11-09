# -*- coding: utf-8 -*-
"""The Great Khali - dossier data.

Compiled November 9, 2026, FROM data/the-great-khali.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 he is retired from in-ring
competition. He confirmed it on Insight with Chris Van Vliet (Fightful report,
July 7, 2026), naming the 2018 Greatest Royal Rumble as his last match. On
August 29, 2026 he walked away unhurt from an SUV collision in Panipat, Haryana
(Slam Wrestling). He runs Continental Wrestling Entertainment (CWE), founded in
Jalandhar in February 2015.

Sections and deliberate omissions:
  * Slot 5 is "before": Punjab Police, APW, New Japan's Club 7, and CMLL/All
    Japan. He had no long-running WWE faction, and the before-WWE story is the
    one most profiles skip.
  * Slot 10 is "feats": first Indian signed by WWE, first Indian world champion
    in WWE, founder of the Punjabi Prison match, the 2008 Slammy, CWE.
  * No Signature section: no star rating for any Khali match was verified.
  * No walk-out theme band: entrance theme not confirmed in an opened source.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Royal Rumble entries other than 2010 are not rows: entry numbers and
    eliminations were not verified this pass.
  * Wrestling World 2002 and the March 2002 IWGP tag tournament bouts have no
    exact date in an opened source, so they live in the prose, not the table.
  * The title-win row is dated July 20, 2007 (broadcast). The title list dates
    the reign from the July 17 taping. Flagged in the .md.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- New Japan (2001-2002), as Giant Singh
    dict(result="W", date="2001-10-08", promo="NJPW", type="tag", landmark=True,
         event="Indicate of Next", opponent="Hiroshi Tanahashi, Kenzo Suzuki, Yutaka Yoshie & Wataru Inoue",
         stip="4-on-2 handicap, with Giant Silva. Club 7 debut", title=""),
    dict(result="W", date="2002-02-03", promo="NJPW", type="tag",
         event="Teisen Hall Six-Man Tournament", opponent="The tournament field",
         stip="Six-man tournament, with Masahiro Chono & Giant Silva. Won the tournament",
         title="Teisen Hall Six-Man Tournament"),
    dict(result="L", date="2002-08-29", promo="NJPW",
         event="Cross Road", opponent="Giant Silva",
         stip="Singles. The Club 7 split", title=""),
    # ---- WWE (2006-2014)
    dict(result="W", date="2006-04-21", promo="WWE", landmark=True,
         event="SmackDown", opponent="Funaki",
         stip="Singles. First televised WWE match", title=""),
    dict(result="W", date="2006-05-12", promo="WWE",
         event="SmackDown", opponent="Rey Mysterio",
         stip="Singles, non-title", title=""),
    dict(result="W", date="2006-05-21", promo="WWE", landmark=True,
         event="Judgment Day", opponent="The Undertaker",
         stip="Singles. Boot to the head, then a foot on the chest for the pin", title=""),
    dict(result="L", date="2006-08-18", promo="WWE", landmark=True,
         event="SmackDown", opponent="The Undertaker",
         stip="Last Man Standing. First televised WWE loss", title=""),
    dict(result="W", date="2007-04-01", promo="WWE", landmark=True,
         event="WrestleMania 23", opponent="Kane",
         stip="Singles", title=""),
    dict(result="W", date="2007-05-07", promo="WWE",
         event="Raw", opponent="Shawn Michaels",
         stip="Singles. Earned a WWE Championship match", title=""),
    dict(result="L", date="2007-05-20", promo="WWE", landmark=True,
         event="Judgment Day", opponent="John Cena",
         stip="Singles", title="WWE Championship"),
    dict(result="L", date="2007-06-03", promo="WWE",
         event="One Night Stand", opponent="John Cena",
         stip="Falls Count Anywhere", title="WWE Championship"),
    dict(result="W", date="2007-07-20", promo="WWE", type="tag", landmark=True,
         event="SmackDown, Laredo", opponent="The 20-man battle royal field",
         stip="Battle royal for the vacant title; beat Kane and Batista at the finish. Aired July 20, taped July 17",
         title="World Heavyweight Championship"),
    dict(result="W", date="2007-07-22", promo="WWE", type="tag",
         event="The Great American Bash", opponent="Batista & Kane",
         stip="Triple threat. Retained", title="World Heavyweight Championship"),
    dict(result="L", date="2007-08-26", promo="WWE",
         event="SummerSlam", opponent="Batista",
         stip="Singles. Lost by disqualification, kept the title", title="World Heavyweight Championship"),
    dict(result="L", date="2007-09-16", promo="WWE", type="tag", landmark=True,
         event="Unforgiven", opponent="Batista & Rey Mysterio",
         stip="Triple threat. Batista won the title", title="World Heavyweight Championship"),
    dict(result="L", date="2007-10-07", promo="WWE", landmark=True,
         event="No Mercy", opponent="Batista",
         stip="Punjabi Prison. His first match inside his own structure", title="World Heavyweight Championship"),
    dict(result="L", date="2008-02-17", promo="WWE", type="tag",
         event="No Way Out", opponent="The SmackDown Elimination Chamber field",
         stip="Elimination Chamber for a World title match at WrestleMania XXIV", title=""),
    dict(result="L", date="2008-03-30", promo="WWE", type="tag",
         event="WrestleMania XXIV", opponent="The 24-man battle royal field",
         stip="Battle royal tied to the ECW Championship", title=""),
    dict(result="L", date="2008-04-27", promo="WWE",
         event="Backlash", opponent="Big Show",
         stip="Singles", title=""),
    dict(result="W", date="2008-07-25", promo="WWE", type="tag",
         event="SmackDown", opponent="The battle royal field",
         stip="Battle royal. Earned a WWE Championship match", title=""),
    dict(result="L", date="2008-08-17", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Triple H",
         stip="Singles", title="WWE Championship"),
    dict(result="L", date="2009-06-28", promo="WWE",
         event="The Bash", opponent="Dolph Ziggler",
         stip="Singles. Kane interfered", title=""),
    dict(result="NC", date="2009-07-31", promo="WWE",
         event="SmackDown", opponent="Charlie Haas",
         stip="No contest after Kane interfered", title=""),
    dict(result="L", date="2009-08-23", promo="WWE",
         event="SummerSlam", opponent="Kane",
         stip="Singles", title=""),
    dict(result="L", date="2009-09-13", promo="WWE",
         event="Breaking Point", opponent="Kane",
         stip="Singles", title=""),
    dict(result="L", date="2010-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2010 Rumble field",
         stip="Royal Rumble. Eliminated by Beth Phoenix", title=""),
    dict(result="W", date="2010-04-19", promo="WWE", type="tag",
         event="Raw", opponent="Vladimir Kozlov",
         stip="Handicap match as Khaluber, with guest host Will Forte", title=""),
    dict(result="W", date="2011-04-03", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XXVII pre-show", opponent="The battle royal field",
         stip="Over-the-top-rope battle royal. Won", title=""),
    dict(result="L", date="2012-02-19", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Daniel Bryan, Big Show, Wade Barrett, Santino Marella & Cody Rhodes",
         stip="SmackDown Elimination Chamber. Bryan retained", title="World Heavyweight Championship"),
    dict(result="L", date="2012-04-01", promo="WWE", type="tag",
         event="WrestleMania XXVIII", opponent="Team Johnny",
         stip="12-man tag, on Team Teddy", title=""),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="The battle royal field",
         stip="The first Andre the Giant Memorial Battle Royal", title="Andre the Giant Memorial Trophy"),
    dict(result="L", date="2018-04-27", promo="WWE", type="tag", landmark=True,
         event="Greatest Royal Rumble, Jeddah", opponent="The 50-man Rumble field",
         stip="50-man Royal Rumble. His last match", title=""),
]

DATA = dict(
    slug="the-great-khali",
    name="The Great Khali",
    realname="Dalip Singh Rana",
    epithet="WWE Hall of Famer",
    hook="Record, Titles & the Punjabi Prison",
    art="the-great-khali",

    meta_desc=("The Great Khali: Punjab Police officer, New Japan giant, 2006 Undertaker attacker, "
               "2007 World Heavyweight Champion and 2021 Hall of Famer. Sourced record, the Punjabi "
               "Prison, the Kiss Cam and CWE."),
    og_desc=("Dalip Singh Rana went from the Punjab Police to WWE's first Indian world champion. "
             "The sourced record, from New Japan to the Hall of Fame."),
    tw_desc="The Great Khali: Punjab Police, 2007 World Heavyweight Champion, Hall of Fame 2021. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="7&#8242;1&#8243;",
    weight_lb="347",
    world_titles="1",
    vitals_tagline="WWE's first Indian world champion",
    support_note="Watch &middot; Read &middot; Train",
    sp_items=[
        dict(ic="WWE", title="Judgment Day 2006", sub="WWE.com match page", tag="Read",
             href="https://www.wwe.com/shows/judgmentday/2006/matches/23848443"),
        dict(ic="WHC", title="The 2007 title win", sub="WWE.com, July 20, 2007", tag="Read",
             href="https://wwe.com/shows/smackdown/archive/07202007/articles/khalichampion"),
        dict(ic="HOF", title="Hall of Fame 2021", sub="Class of 2021", tag="Read",
             href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2021)"),
        dict(ic="CVV", title="2026 retirement interview", sub="Fightful report", tag="Read",
             href="https://www.fightful.com/wrestling/the-great-khali-confirms-hes-retired-from-in-ring-compeition/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Punjab Police &middot; New Japan's Club 7 &middot; World Heavyweight Champion 2007 &middot; Hall of Fame 2021",
    hero_tag="Dhiraina, Himachal Pradesh &middot; <em>billed from Punjab, India &middot; APW and New "
             "Japan 2000&ndash;2002, WWE 2006&ndash;2014, CWE 2015&ndash;present</em>",
    now_label="NOW",
    now_bold="Retired, running CWE",
    now_tail=(" &middot; confirmed his in-ring retirement in July 2026; his last match was the 2018 "
              "Greatest Royal Rumble. He came through an August 29, 2026 car accident unhurt"),
    hstats=[
        dict(value="1",    x=True,  label="World Title"),
        dict(value="1st",  x=False, label="Indian World Champ in WWE"),
        dict(value="2006", x=False, label="WWE Debut"),
        dict(value="2021", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Shimla security post to the World Heavyweight Championship",
    vlabel="Est. 2000 &middot; Dhiraina, Himachal Pradesh",
    mono="GK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>The Great Khali</b> is Dalip Singh Rana, born August 27, 1972 in Dhiraina, a village "
        "in the Sirmaur district of Himachal Pradesh. He was working as a security guard in Shimla "
        "when a Punjab Police officer spotted him, and he joined the Punjab Police in 1993. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1993</span>'
        '<span class="pull-cap">the year the Punjab Police recruited him, after an officer saw him in Shimla</span></span>'
        "WWE billed him from Punjab at 7 feet 1 inch and 347 pounds. His size comes with acromegaly, "
        "and in July 2012 he had surgery to remove a benign pituitary tumor.",

        "His wrestling start came in California. He debuted for All Pro Wrestling in the Bay Area "
        "as Giant Singh in October 2000, and a brief WCW deal ended when the WWF bought WCW in "
        "March 2001. <a href=\"/promotions/njpw/\">New Japan</a> paired him with Giant Silva as Club 7, billed as the tallest tag "
        "team in history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Club 7</span>'
        '<span class="pull-cap">Giant Singh and Giant Silva, New Japan, 2001&ndash;2002</span></span>'
        "They debuted on October 8, 2001 by beating four men, Hiroshi Tanahashi among them, in a "
        "handicap match. They won the Teisen Hall Six-Man Tournament with Masahiro Chono in "
        "February 2002, then split, and Silva beat him in singles that August. Stops in CMLL and "
        "All Japan followed.",

        "WWE signed him on January 2, 2006, the first Indian wrestler it ever signed. He debuted on "
        "SmackDown on April 7, 2006 with Daivari, attacking The Undertaker, and beat him clean at "
        "Judgment Day on May 21. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">58&ndash;61</span>'
        '<span class="pull-cap">days as World Heavyweight Champion in 2007, depending on the start date used</span></span>'
        "In 2007 he beat Kane at WrestleMania 23 and challenged John Cena twice for the WWE "
        "Championship. On SmackDown in Laredo, Texas he won a 20-man battle royal for the vacant "
        "World Heavyweight Championship, aired July 20, 2007. Batista took it from him at "
        "Unforgiven on September 16.",

        "One story gets told wrong. Khali created the Punjabi Prison match, a bamboo cage inside a "
        "second bamboo cage, but he was not in the first one. He was booked against The Undertaker "
        "for The Great American Bash on July 23, 2006, was ruled medically unable to compete, and "
        "Big Show took his place. In a July 2026 interview he said the problem was his blood work. "
        "His first match inside the structure came at No Mercy on October 7, 2007, and he lost it "
        "to Batista.",

        "In October 2008 an angle with Johnny Knoxville turned him into a fan favorite, and the "
        "comedy years began. With Ranjin Singh translating, the weekly Khali Kiss Cam invited women "
        "from the crowd into the ring. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2008</span>'
        '<span class="pull-cap">Slammy for "Damn!" Moment of the Year, the November 7 SmackDown Kiss Cam</span></span>'
        "He played Khaluber next to Will Forte in 2010, finished runner-up on Bigg Boss season 4, "
        "and won the WrestleMania XXVII pre-show battle royal. In 2026 he said he believes Vince "
        "McMahon made him a comedy act because he had asked to leave. His WWE contract expired on "
        "November 13, 2014.",

        "He went home and built a school. Continental Wrestling Entertainment opened in Jalandhar, "
        "Punjab in February 2015 as a promotion and training academy, ran its first show on "
        "December 12, 2015, and sent Dilsher Shanky and Kavita Devi to WWE. He returned to help "
        "Jinder Mahal at Battleground 2017 and wrestled his last match in the 2018 Greatest Royal "
        "Rumble. WWE inducted him into the Hall of Fame with the Class of 2021, and the ceremony "
        "aired April 6, 2021. He joined the BJP in February 2022. As of November 9, 2026 he is "
        "retired from the ring, a status he confirmed in July 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["NJPW", "WWE"],
        promo_labels={"NJPW": "New Japan", "WWE": "WWE"},
        stats=[
            ("1&times;",  "World title"),
            ("2",         "WWE title shots vs Cena"),
            ("4",         "Title matches vs Batista"),
            ("2",         "WrestleMania wins, one pre-show"),
            ("2001",      "First recorded match"),
            ("2018",      "Last match"),
        ],
        lead=("Every row is sourced in the research file, from the Club 7 debut in New Japan on "
              "October 8, 2001 to the 2018 Greatest Royal Rumble. It is a documented subset, not a "
              "career count, and no career win&ndash;loss total is printed because none was "
              "verified. The title win is dated by its July 20, 2007 broadcast; the title list "
              "uses the July 17 taping. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",    "World title reign"),
            ("2021", "Hall of Fame class"),
            ("1",    "Slammy Award"),
            ("1",    "New Japan tournament win"),
        ],
        lead=("One world title, one Hall of Fame ring and a tournament trophy from Japan. "
              "Counts follow the sources in the research file."),
        rows=[
            dict(ic="W", name="World Heavyweight Championship", count="1",
                 sub="Won the vacant title in a 20-man battle royal on SmackDown in Laredo, Texas, "
                     "beating Kane and Batista at the finish &middot; aired July 20, 2007, taped "
                     "July 17 &middot; retained against Batista and Kane at The Great American Bash "
                     "and on a disqualification loss to Batista at SummerSlam &middot; lost to "
                     "Batista in a triple threat with Rey Mysterio at Unforgiven, September 16, "
                     "2007. The first Indian world champion in WWE. Full lineage on the "
                     '<a href="/titles/world-heavyweight-championship/">World Heavyweight '
                     "Championship</a> page"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2021 &middot; announced by Ranjin Singh on WWE Now India, March 24, "
                     "2021 &middot; ceremony taped at the WWE ThunderDome in St. Petersburg, Florida, "
                     "aired April 6, 2021 &middot; classmates Kane, Rob Van Dam, Molly Holly and Eric "
                     "Bischoff"),
            dict(ic="&#9733;", name="Slammy Award", count="1",
                 sub="2008 &ldquo;Damn!&rdquo; Moment of the Year, for the Kiss Cam on the November "
                     "7, 2008 SmackDown"),
            dict(ic="NJ", name="Teisen Hall Six-Man Tournament (New Japan)", count="1",
                 sub="February 3, 2002, with Masahiro Chono and Giant Silva"),
            dict(ic="C", name="CWE Heavyweight Championship", count="&mdash;",
                 sub="His own promotion's title, listed on Wikipedia. The reign count is unclear in "
                     "the source, so no number is printed"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Police work in Punjab, a California school, and a tag team in Japan.",
        cards=[
            dict(era="India &middot; 1993",
                 name="Punjab Police",
                 members="Recruited after an officer spotted him in Shimla",
                 desc="He was a security guard in Shimla when a Punjab Police officer noticed his "
                      "size. He joined the force in 1993."),
            dict(era="California &middot; 2000&ndash;2001",
                 name="All Pro Wrestling",
                 members="Debuted as Giant Singh, October 2000",
                 desc="He started in APW in the Bay Area. Trainee Brian Ong died on May 28, 2001, "
                      "days after a botched move from Singh in training. A jury found APW liable, "
                      "and Singh was not held personally liable. A WCW deal ended with the March "
                      "2001 sale."),
            dict(era="New Japan &middot; 2001&ndash;2002",
                 name="Club 7",
                 members="Giant Singh, Giant Silva; introduced by Masahiro Chono",
                 desc="Billed as the tallest tag team in history. They debuted on October 8, 2001, "
                      "reached the IWGP tag tournament semifinals in March 2002, won the Teisen Hall "
                      "six-man tournament, and split that spring."),
            dict(era="Mexico and Japan &middot; 2002&ndash;2006",
                 name="CMLL and All Japan",
                 members="Before the WWE signing in January 2006",
                 desc="He worked for CMLL in Mexico and All Japan Pro Wrestling before WWE signed "
                      "him and sent him to Deep South Wrestling under his real name."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three ring names and two very different Khalis.",
        cards=[
            dict(mono="GS", era="APW and New Japan &middot; 2000&ndash;2002", name="Giant Singh",
                 desc="The first name, in California and then New Japan as half of Club 7 with "
                      "Giant Silva."),
            dict(mono="DS", era="Deep South &middot; 2006", name="Dalip Singh",
                 desc="His real name, used in WWE's Deep South Wrestling developmental territory "
                      "after the January 2006 signing."),
            dict(mono="GK", era="WWE &middot; 2006&ndash;2008", name="The Great Khali",
                 desc="The monster heel. Debuted attacking The Undertaker with Daivari, then Ranjin "
                      "Singh as translator from May 2007. World Heavyweight Champion that summer."),
            dict(mono="KC", era="WWE &middot; 2008&ndash;2014", name="The Kiss Cam Khali",
                 desc="The fan favorite. The Kiss Cam, a 2010 Khaluber spot with Will Forte, and the "
                      "WrestleMania XXVII battle royal win."),
            dict(mono="CW", era="India &middot; 2015&ndash;present", name="The promoter",
                 desc="Founder of Continental Wrestling Entertainment in Jalandhar, the school that "
                      "sent Dilsher Shanky and Kavita Devi to WWE."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Shimla, California, Tokyo, WWE, and back to Punjab.",
        rows=[
            dict(year="1972", title="Born in Himachal Pradesh",
                 desc="Born August 27 in Dhiraina, Sirmaur district, one of seven children of Jwala "
                      "Ram and Tandi Devi."),
            dict(year="1993", title="Punjab Police",
                 desc="Spotted while working as a security guard in Shimla and recruited into the "
                      "Punjab Police."),
            dict(year="2000", title="Giant Singh in California",
                 desc="Debuts for All Pro Wrestling in the Bay Area in October."),
            dict(year="2001", title="New Japan",
                 desc="A WCW deal ends with the March sale. Club 7 debuts in New Japan on October 8."),
            dict(year="2002", title="Club 7 splits",
                 desc="Wins the Teisen Hall six-man tournament on February 3, reaches the IWGP tag "
                      "tournament semifinals, and loses to Giant Silva on August 29."),
            dict(year="2006", title="WWE debut",
                 desc="Signs January 2, attacks The Undertaker on SmackDown April 7, and beats him at "
                      "Judgment Day May 21. Misses the first Punjabi Prison match in July."),
            dict(year="2007", title="World Heavyweight Champion",
                 desc="Beats Kane at WrestleMania 23, loses twice to John Cena, wins the vacant World "
                      "title in July and loses it to Batista on September 16."),
            dict(year="2008", title="The Kiss Cam",
                 desc="Challenges Triple H at SummerSlam, turns fan favorite after the Johnny "
                      "Knoxville angle, and wins a Slammy for the Kiss Cam."),
            dict(year="2009", title="Kane and knee surgery",
                 desc="Loses to Kane at SummerSlam and Breaking Point, has knee surgery, and judges "
                      "Raw's Got Talent in November."),
            dict(year="2010", title="Khaluber and Bigg Boss",
                 desc="Plays Khaluber with Will Forte in April and enters Bigg Boss season 4 in "
                      "October, finishing runner-up."),
            dict(year="2011", title="WrestleMania XXVII battle royal",
                 desc="Wins the pre-show battle royal on April 3. His team with Jinder Mahal ends in "
                      "September."),
            dict(year="2012", title="Chamber and surgery",
                 desc="Enters the SmackDown Elimination Chamber and has pituitary surgery on July 26."),
            dict(year="2014", title="Leaves WWE",
                 desc="Becomes a U.S. citizen in February, enters the first Andre the Giant Memorial "
                      "Battle Royal, and his contract expires November 13."),
            dict(year="2015", title="CWE opens",
                 desc="Founds Continental Wrestling Entertainment in Jalandhar in February. First "
                      "show December 12."),
            dict(year="2017", title="Battleground",
                 desc="Returns to help Jinder Mahal in a Punjabi Prison match against Randy Orton on "
                      "July 23."),
            dict(year="2018", title="Last match",
                 desc="Wrestles in the 50-man Greatest Royal Rumble in Jeddah on April 27."),
            dict(year="2021", title="Hall of Fame",
                 desc="Announced March 24; the ceremony airs April 6 on Peacock and WWE Network."),
            dict(year="2022", title="Politics",
                 desc="Joins the Bharatiya Janata Party on February 10."),
            dict(year="2026", title="Retirement confirmed",
                 desc="Tells Chris Van Vliet in July he is retired, open only to a one-night return. "
                      "Unhurt in a car accident in Panipat on August 29."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="The Undertaker",
                 desc="Khali's first WWE act was attacking him on April 7, 2006. Khali beat him at "
                      "Judgment Day, and The Undertaker won the Last Man Standing match on August 18. "
                      "The first Punjabi Prison match was booked for them, and Khali missed it."),
            dict(name="Batista",
                 desc="Four title matches in 2007. Khali retained at The Great American Bash and on a "
                      "disqualification at SummerSlam, lost the title in the Unforgiven triple threat, "
                      "and lost the No Mercy Punjabi Prison match."),
            dict(name="John Cena",
                 desc="Two WWE Championship matches in 2007, at Judgment Day and in a Falls Count "
                      "Anywhere match at One Night Stand. Khali lost both and in 2026 named Cena a "
                      "favorite opponent."),
            dict(name="Kane",
                 desc="Khali beat him at WrestleMania 23. Kane cost him at The Bash in 2009, then "
                      "beat him at SummerSlam and Breaking Point."),
            dict(name="Triple H",
                 desc="The SummerSlam 2008 WWE Championship match. Khali lost, and in 2026 named "
                      "Triple H a favorite opponent alongside Cena."),
            dict(name="Big Show",
                 desc="Took his spot in the first Punjabi Prison match in 2006 and beat him at "
                      "Backlash in 2008."),
            dict(name="Giant Silva",
                 desc="His Club 7 partner in New Japan, then his opponent after the 2002 split. Silva "
                      "won their singles match on August 29, 2002."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Hollywood comedies, Indian reality TV and a Disney sitcom.",
        rows=[
            dict(when="2005", title="The Longest Yard", kind="Film",
                 desc="His film debut, as Turley, before he signed with WWE."),
            dict(when="2008", title="Get Smart", kind="Film",
                 desc="A Hollywood comedy role, three years after The Longest Yard."),
            dict(when="2009", title="Raw's Got Talent", kind="TV",
                 desc="Guest judge with Sharon and Ozzy Osbourne on the November 2 Raw."),
            dict(when="2010", title="MacGruber, Kushti, Ramaa: The Saviour", kind="Film",
                 desc="Three film credits in 2010, the year he also played Khaluber on Raw."),
            dict(when="2010&ndash;11", title="Bigg Boss, season 4", kind="TV",
                 desc="Finished first runner-up. The show built him a custom bed."),
            dict(when="2011", title="Outsourced and Pair of Kings", kind="TV",
                 desc="A cameo on NBC's Outsourced and the role of Atog on Disney Channel's Pair of "
                      "Kings."),
            dict(when="2012", title="HOUBA! On the Trail of the Marsupilami", kind="Film",
                 desc="A feature film credit, made while he was still under WWE contract."),
            dict(when="2023", title="MR-9: Do or Die", kind="Film",
                 desc="A Bangladeshi action thriller."),
            dict(when="2026", title="Insight with Chris Van Vliet", kind="Podcast",
                 desc="The July interview where he confirmed his retirement and talked about The "
                      "Longest Yard and the Punjabi Prison."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts that belong to him, sourced in the research file.",
        stats=[
            ("1st", "Indian signed by WWE"),
            ("1st", "Indian world champion in WWE"),
            ("2",   "CWE trainees to WWE"),
            ("20",  "Men in his title battle royal"),
        ],
        rows=[
            dict(name="First Indian wrestler signed by WWE",
                 sub="Signed January 2, 2006."),
            dict(name="First Indian world champion in WWE",
                 sub="World Heavyweight Championship, July 2007."),
            dict(name="Creator of the Punjabi Prison match",
                 sub="A 16-foot inner bamboo cage inside a 20-foot outer one. He lost the 2007 "
                     "version to Batista and helped Jinder Mahal in the 2017 one."),
            dict(name="Beat The Undertaker in his first month on WWE pay-per-view",
                 sub="Judgment Day, May 21, 2006, six weeks after his debut."),
            dict(name="Slammy Award, 2008",
                 sub="Damn! Moment of the Year, for the Kiss Cam."),
            dict(name="Built a pipeline to WWE",
                 sub="CWE, founded 2015 in Jalandhar, trained Dilsher Shanky and Kavita Devi, who "
                     "both signed with WWE."),
            dict(name="Bigg Boss runner-up",
                 sub="Season 4, October 2010 to January 2011."),
        ],
        footnote=("The Wrestling Observer Newsletter named him Most Overrated in 2007 and gave him "
                  "Worst Gimmick in 2008. Both are listed here because they are part of the record."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/The_Great_Khali"),
        dict(k="WWE.com", v="Judgment Day 2006: Khali def. Undertaker",
             href="https://www.wwe.com/shows/judgmentday/2006/matches/23848443"),
        dict(k="WWE.com", v="SmackDown, July 20, 2007: the title win",
             href="https://wwe.com/shows/smackdown/archive/07202007/articles/khalichampion"),
        dict(k="Wikipedia", v="Punjabi Prison match rules",
             href="https://en.wikipedia.org/wiki/Punjabi_Prison_match"),
        dict(k="Wikipedia", v="WWE Hall of Fame 2021",
             href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2021)"),
        dict(k="Wikipedia", v="Giant Silva and Club 7",
             href="https://en.wikipedia.org/wiki/Giant_Silva"),
        dict(k="Fightful", v="Retirement confirmed, July 2026",
             href="https://www.fightful.com/wrestling/the-great-khali-confirms-hes-retired-from-in-ring-compeition/"),
        dict(k="Slam Wrestling", v="Car accident, August 2026",
             href="https://slamwrestling.net/news/great-khali-ok-after-suv-collision/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/the-great-khali.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is The Great Khali still wrestling in 2026?",
            a="No. In a July 2026 interview on Insight with Chris Van Vliet he confirmed he is "
              "retired from in-ring competition. His last match was the 50-man Greatest Royal "
              "Rumble in 2018. He said a one-night Royal Rumble return was possible but never a "
              "full-time run, because of his knee. On <b>August 29, 2026</b> he walked away "
              "unhurt from an SUV collision in Panipat, Haryana.",
            q_ld="Is The Great Khali still wrestling in 2026?",
            a_ld="No. The Great Khali confirmed in a July 2026 interview on Insight with Chris Van "
                 "Vliet that he is retired from in-ring competition. His last match was the 2018 "
                 "Greatest Royal Rumble. He said a one-off Royal Rumble appearance was possible but "
                 "not full-time work, because of his knee."),
        dict(
            q="What is The Great Khali's real name, and where is he from?",
            a="Dalip Singh Rana. He was born August 27, 1972 in Dhiraina, in the Sirmaur district of "
              "Himachal Pradesh. WWE billed him from Punjab, which is where the Punjabi Prison "
              "match got its name.",
            q_ld="What is The Great Khali's real name?",
            a_ld="The Great Khali's real name is Dalip Singh Rana. He was born on August 27, 1972 in "
                 "Dhiraina, Sirmaur district, Himachal Pradesh, India. WWE billed him from Punjab."),
        dict(
            q="Was The Great Khali a police officer?",
            a="Yes. He was a security guard in Shimla when a Punjab Police officer spotted him, and "
              "he joined the <b>Punjab Police</b> in 1993, before he started wrestling in 2000.",
            q_ld="Was The Great Khali a police officer?",
            a_ld="Yes. Dalip Singh Rana, The Great Khali, was recruited into the Punjab Police in "
                 "1993 after an officer saw him working as a security guard in Shimla. He began "
                 "wrestling in 2000."),
        dict(
            q="When was The Great Khali World Heavyweight Champion?",
            a="In the summer of 2007. He won the vacant title in a 20-man battle royal on SmackDown "
              "in Laredo, Texas, aired July 20, 2007, and lost it to Batista in a triple threat "
              "with Rey Mysterio at Unforgiven on <b>September 16, 2007</b>. The reign runs 58 or "
              "61 days depending on whether it is counted from the broadcast or the July 17 taping. "
              "He was the first Indian world champion in WWE.",
            q_ld="When was The Great Khali World Heavyweight Champion?",
            a_ld="The Great Khali won the vacant World Heavyweight Championship in a 20-man battle "
                 "royal on SmackDown that aired July 20, 2007, and lost it to Batista in a triple "
                 "threat with Rey Mysterio at Unforgiven on September 16, 2007. He was the first "
                 "Indian world champion in WWE."),
        dict(
            q="Did The Great Khali beat The Undertaker?",
            a="Yes, at Judgment Day on <b>May 21, 2006</b>, six weeks after his debut attack on "
              "The Undertaker. WWE.com described a boot to the head and a pin with a foot on the "
              "chest. The Undertaker won their Last Man Standing match on SmackDown on August 18, "
              "2006, Khali's first televised loss.",
            q_ld="Did The Great Khali beat The Undertaker?",
            a_ld="Yes. The Great Khali beat The Undertaker at Judgment Day on May 21, 2006. The "
                 "Undertaker won their Last Man Standing rematch on SmackDown on August 18, 2006."),
        dict(
            q="Did The Great Khali wrestle in the first Punjabi Prison match?",
            a="No. He created the match and was booked against The Undertaker in it at The Great "
              "American Bash on July 23, 2006, but he was ruled medically unable to compete and "
              "Big Show replaced him. In 2026 he said the issue was his blood work. His first "
              "Punjabi Prison match was against Batista at No Mercy on October 7, 2007, and he lost.",
            q_ld="Did The Great Khali wrestle in the first Punjabi Prison match?",
            a_ld="No. The Great Khali was booked against The Undertaker in the first Punjabi Prison "
                 "match at The Great American Bash on July 23, 2006, but was ruled medically unable "
                 "to compete and Big Show replaced him. Khali's first Punjabi Prison match was a "
                 "loss to Batista at No Mercy on October 7, 2007."),
        dict(
            q="What was the Khali Kiss Cam?",
            a="A weekly comedy segment from late 2008. Ranjin Singh invited women from the crowd to "
              "kiss Khali in the ring. The November 7, 2008 SmackDown segment won the 2008 Slammy "
              "for &ldquo;Damn!&rdquo; Moment of the Year.",
            q_ld="What was the Khali Kiss Cam?",
            a_ld="The Khali Kiss Cam was a weekly WWE comedy segment from late 2008 in which Ranjin "
                 "Singh invited women from the crowd to kiss The Great Khali. It won the 2008 Slammy "
                 "Award for Damn! Moment of the Year for the November 7, 2008 SmackDown segment."),
        dict(
            q="When was The Great Khali inducted into the WWE Hall of Fame?",
            a="With the <b>Class of 2021</b>. Ranjin Singh announced it on WWE Now India on March "
              "24, 2021, and the ceremony aired April 6, 2021 on Peacock and WWE Network. His "
              "classmates were Kane, Rob Van Dam, Molly Holly and Eric Bischoff.",
            q_ld="When was The Great Khali inducted into the WWE Hall of Fame?",
            a_ld="The Great Khali was inducted into the WWE Hall of Fame with the Class of 2021. "
                 "The ceremony aired April 6, 2021 on Peacock and WWE Network, alongside Kane, Rob "
                 "Van Dam, Molly Holly and Eric Bischoff."),
        dict(
            q="What is Continental Wrestling Entertainment?",
            a="Khali's promotion and training academy, founded in February 2015 in Jalandhar, "
              "Punjab. It ran its first event on December 12, 2015. Two of its trainees, Dilsher "
              "Shanky and Kavita Devi, later signed with WWE.",
            q_ld="What is Continental Wrestling Entertainment (CWE)?",
            a_ld="Continental Wrestling Entertainment is a wrestling promotion and training academy "
                 "founded by The Great Khali in Jalandhar, Punjab in February 2015. It held its first "
                 "event on December 12, 2015, and trainees Dilsher Shanky and Kavita Devi later "
                 "signed with WWE."),
        dict(
            q="What movies has The Great Khali been in?",
            a="His debut was <b>The Longest Yard</b> (2005), as Turley. He also appeared in Get "
              "Smart (2008), MacGruber (2010), Kushti (2010), Ramaa: The Saviour (2010), HOUBA! On "
              "the Trail of the Marsupilami (2012) and MR-9: Do or Die (2023).",
            q_ld="What movies has The Great Khali been in?",
            a_ld="The Great Khali made his film debut as Turley in The Longest Yard (2005) and "
                 "appeared in Get Smart (2008), MacGruber (2010), Kushti (2010), Ramaa: The Saviour "
                 "(2010), HOUBA! On the Trail of the Marsupilami (2012) and MR-9: Do or Die (2023)."),
        dict(
            q="Did The Great Khali wrestle in Japan?",
            a="Yes. As Giant Singh he teamed with Giant Silva in New Japan as Club 7 from October "
              "2001, won the Teisen Hall Six-Man Tournament with Masahiro Chono on February 3, "
              "2002, and lost to Silva in singles on August 29, 2002 after the team split. He "
              "also worked for All Japan before WWE.",
            q_ld="Did The Great Khali wrestle in Japan?",
            a_ld="Yes. As Giant Singh, The Great Khali teamed with Giant Silva in New Japan Pro-"
                 "Wrestling as Club 7 from October 2001, won the 2002 Teisen Hall Six-Man Tournament "
                 "with Masahiro Chono, and later wrestled for All Japan Pro Wrestling."),
        dict(
            q="Is The Great Khali involved in politics?",
            a="He joined the Bharatiya Janata Party (BJP) on February 10, 2022.",
            q_ld="Is The Great Khali involved in politics?",
            a_ld="The Great Khali joined the Bharatiya Janata Party (BJP) on February 10, 2022."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Dalip Singh Rana"),
        dict(label="Born", value="August 27, 1972",
             sub="Dhiraina, Himachal Pradesh &middot; age 54"),
        dict(label="Billed from", value="Punjab, India"),
        dict(label="Height", value="7&#8242;1&#8243;", sub="215 cm &middot; billed"),
        dict(label="Weight", value="347 lb", sub="157 kg &middot; billed"),
        dict(label="Before wrestling", value="Punjab Police", sub="Recruited 1993"),
        dict(label="Debut", value="October 2000", sub="All Pro Wrestling, as Giant Singh"),
        dict(label="WWE debut", value="April 7, 2006", sub="SmackDown, attacked The Undertaker"),
        dict(label="Last match", value="April 27, 2018", sub="Greatest Royal Rumble, Jeddah"),
        dict(label="World titles", value="1", sub="World Heavyweight Championship, 2007"),
        dict(label="Hall of Fame", value="Class of 2021"),
        dict(label="Promotion", value="CWE", sub="Founded 2015, Jalandhar"),
        dict(label="Also known as", value="Giant Singh &middot; Dalip Singh"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1972-08-27",
    bornplace="Dhiraina, Himachal Pradesh, India",
    nationality="India",
    alumni="",
    height_cm=215,
    weight_kg=157,
    ld=dict(
        alternateName=["Dalip Singh Rana", "Giant Singh", "Dalip Singh", "Khali"],
        award=["World Heavyweight Championship (1 reign, 2007)",
               "WWE Hall of Fame (Class of 2021)",
               "Slammy Award, Damn! Moment of the Year (2008)",
               "NJPW Teisen Hall Six-Man Tournament (2002)"],
        knowsAbout=["Professional wrestling", "WWE", "New Japan Pro-Wrestling",
                    "Continental Wrestling Entertainment"],
        description="The Great Khali (Dalip Singh Rana) is an Indian former professional wrestler "
                    "and former Punjab Police officer. He wrestled in New Japan as Giant Singh, "
                    "debuted in WWE in 2006, became the first Indian world champion in WWE as "
                    "World Heavyweight Champion in 2007, and was inducted into the WWE Hall of Fame "
                    "in 2021. He founded Continental Wrestling Entertainment in Jalandhar in 2015 "
                    "and confirmed his in-ring retirement in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/The_Great_Khali"],
    ),
)
