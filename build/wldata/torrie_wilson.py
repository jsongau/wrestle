# -*- coding: utf-8 -*-
"""Torrie Wilson - dossier data.

Compiled November 9, 2026 from data/torrie-wilson.md, which carries a source URL
on every claim. New page: there was no earlier /wrestlers/torrie-wilson/ to
harvest. Shared facts (Invasion 2001, No Mercy 2001, Rebellion 2001, WrestleMania
XX, the two Hall of Fame inductions) are kept identical to data/stacy-keibler.md.

The record is a verified sample. Cagematch's match list is JavaScript-gated and
did not load, so rows come from Wikipedia event articles, thehistoryofwwe.com,
Blog of Doom and KB Wrestling Reviews. House shows are left out.

Brief premises that did not survive checking:
  * Nitro Girl: no source says she was one. She debuted on Nitro on February 8,
    1999 as an nWo recruit sent after David Flair. Not stated on the page.
  * nWo "2000": the nWo angle was 1999. The page says 1999.
  * Royal Rumble 2022 and 2023: she is not among the 30 entrants of either
    women's Rumble. Her Rumbles are 2018 and 2021. Not stated on the page.
  * Divas magazine covers: not verified in this pass. Not stated on the page.

Deliberate omissions:
  * No Signature section: no star rating exists for any of her matches.
  * No walk-out theme band: the entrance theme title was not verified.
  * No social links, no pulse section, no win-loss total.
  * Wikipedia's "USWA Women's Championship" fragment is discarded as unsupported.
"""

ROWS = [
    # ---------------- WCW 2000
    dict(result="W", date="2000-09-17", promo="WCW", type="tag", landmark=True,
         event="Fall Brawl", opponent="Billy Kidman & Madusa",
         stip="Scaffold match with Shane Douglas, against her former client", title=""),
    dict(result="L", date="2000-09-20", promo="WCW",
         event="Thunder", opponent="Paisley", stip="Singles, lost to a roll-up", title=""),
    dict(result="L", date="2000-10-29", promo="WCW", type="tag",
         event="Halloween Havoc", opponent="Konnan & Tygress",
         stip="Mixed tag with Shane Douglas", title=""),
    # ---------------- WWF 2001
    dict(result="L", date="2001-07-22", promo="WWE", type="tag", landmark=True,
         event="Invasion", opponent="Lita & Trish Stratus",
         stip="First tag team bra and panties match, with Stacy Keibler; Mick Foley referees", title=""),
    dict(result="W", date="2001-07-23", promo="WWE",
         event="Raw", opponent="Trish Stratus", stip="Paddle on a pole match", title=""),
    dict(result="W", date="2001-07-30", promo="WWE", type="tag",
         event="Raw", opponent="Matt Hardy & Lita", stip="Mixed tag with Gregory Helms", title=""),
    dict(result="W", date="2001-08-06", promo="WWE", type="tag",
         event="Raw", opponent="Jacqueline", stip="Two-on-one handicap with Stacy Keibler", title=""),
    dict(result="L", date="2001-08-20", promo="WWE", type="tag",
         event="Raw", opponent="Jacqueline, Lita & Molly Holly",
         stip="Six-woman tag with Ivory and Stacy Keibler", title=""),
    dict(result="L", date="2001-10-01", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler & Tazz",
         stip="Mixed tag with Tajiri; Stacy pinned her", title=""),
    dict(result="W", date="2001-10-21", promo="WWE", landmark=True,
         event="No Mercy", opponent="Stacy Keibler",
         stip="The first lingerie match in WWF history", title=""),
    dict(result="W", date="2001-11-03", promo="WWE", type="tag",
         event="Rebellion", opponent="Stacy Keibler & Mighty Molly",
         stip="Tag with Lita; Trish Stratus referees", title=""),
    dict(result="W", date="2001-12-24", promo="WWE",
         event="Raw", opponent="Stacy Keibler", stip="Eggnog match, taped December 21", title=""),
    # ---------------- WWE 2002
    dict(result="L", date="2002-02-11", promo="WWE",
         event="Raw", opponent="Stacy Keibler", stip="Bikini match", title=""),
    dict(result="W", date="2002-07-02", promo="WWE",
         event="SmackDown", opponent="Stacy Keibler",
         stip="Bra and panties match (taping date)", title=""),
    dict(result="L", date="2002-07-09", promo="WWE", landmark=True,
         event="SmackDown", opponent="Molly Holly",
         stip="Atlantic City, aired July 11; her only verified title shot", title="WWE Women's Championship"),
    dict(result="L", date="2002-08-15", promo="WWE",
         event="SmackDown", opponent="Nidia", stip="Singles; Jamie Noble interfered", title=""),
    dict(result="W", date="2002-09-10", promo="WWE",
         event="SmackDown", opponent="Nidia", stip="Singles, neckbreaker (taping date)", title=""),
    dict(result="W", date="2002-09-17", promo="WWE", type="tag",
         event="SmackDown", opponent="Jamie Noble & Nidia",
         stip="Mixed tag with Rey Mysterio (taping date)", title=""),
    dict(result="W", date="2002-10-20", promo="WWE", landmark=True,
         event="No Mercy", opponent="Dawn Marie",
         stip="Singles, the first pay-per-view match of the Al Wilson feud", title=""),
    dict(result="W", date="2002-10-26", promo="WWE", type="tag",
         event="Rebellion", opponent="John Cena & Dawn Marie",
         stip="Mixed tag with Billy Kidman, who pinned Cena", title=""),
    dict(result="W", date="2002-10-29", promo="WWE",
         event="SmackDown", opponent="Dawn Marie", stip="Pool of mud match (taping date)", title=""),
    dict(result="W", date="2002-11-05", promo="WWE", type="tag",
         event="SmackDown", opponent="Jamie Noble & Nidia",
         stip="Mixed tag with Billy Kidman (taping date)", title=""),
    dict(result="W", date="2002-11-26", promo="WWE",
         event="SmackDown", opponent="Dawn Marie", stip="Pilgrim match (taping date)", title=""),
    # ---------------- WWE 2003-2004
    dict(result="W", date="2003-01-19", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="Dawn Marie",
         stip="Stepmother against stepdaughter, after Al Wilson's storyline death", title=""),
    dict(result="W", date="2003-06-05", promo="WWE", type="tag",
         event="SmackDown", opponent="Jamie Noble & Nidia", stip="Mixed tag with Rikishi", title=""),
    dict(result="W", date="2004-03-14", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XX", opponent="Stacy Keibler & Miss Jackie",
         stip="Playboy Evening Gown match with Sable, Madison Square Garden", title=""),
    dict(result="W", date="2004-05-16", promo="WWE", landmark=True,
         event="Judgment Day", opponent="Dawn Marie",
         stip="Backslide pin; Wikipedia says Kurt Angle made careers the stakes", title=""),
    dict(result="L", date="2004-06-27", promo="WWE",
         event="The Great American Bash", opponent="Sable", stip="Singles, lost to a roll-up", title=""),
    # ---------------- WWE 2005
    dict(result="W", date="2005-09-05", promo="WWE",
         event="Raw", opponent="Ashley Massaro",
         stip="Singles, her first Raw match after the trade", title=""),
    dict(result="L", date="2005-09-18", promo="WWE", type="tag",
         event="Unforgiven", opponent="Ashley Massaro & Trish Stratus",
         stip="Tag with Victoria", title=""),
    dict(result="L", date="2005-09-19", promo="WWE",
         event="Raw", opponent="Trish Stratus", stip="Non-title singles", title=""),
    dict(result="L", date="2005-10-03", promo="WWE",
         event="Raw", opponent="Trish Stratus & Ashley Massaro",
         stip="Bra and panties handicap match, WWE Homecoming, Dallas", title=""),
    # ---------------- WWE 2006
    dict(result="W", date="2006-01-16", promo="WWE", type="tag",
         event="Raw", opponent="Trish Stratus, Mickie James & Ashley Massaro",
         stip="Six-woman tag with Candice Michelle and Victoria", title=""),
    dict(result="L", date="2006-02-20", promo="WWE", type="tag",
         event="Raw", opponent="Candice Michelle, Victoria and others",
         stip="Battle royal for a Women's Championship shot, won by Candice Michelle", title=""),
    dict(result="W", date="2006-03-27", promo="WWE", type="tag",
         event="Raw", opponent="Victoria & Candice Michelle", stip="Tag with Trish Stratus", title=""),
    dict(result="W", date="2006-04-02", promo="WWE", landmark=True,
         event="WrestleMania 22", opponent="Candice Michelle",
         stip="Playboy Pillow Fight, Allstate Arena, Rosemont", title=""),
    dict(result="L", date="2006-04-03", promo="WWE", type="tag",
         event="Raw", opponent="Mickie James & Candice Michelle",
         stip="Tag with Trish Stratus; Mickie pinned her", title=""),
    dict(result="L", date="2006-05-22", promo="WWE",
         event="Raw", opponent="Mickie James", stip="Non-title singles", title=""),
    dict(result="W", date="2006-06-12", promo="WWE",
         event="Raw", opponent="Candice Michelle",
         stip="Winner got a WWE Summer Special cover", title=""),
    dict(result="L", date="2006-07-03", promo="WWE",
         event="Raw", opponent="Lita", stip="Singles", title=""),
    # ---------------- WWE 2007
    dict(result="L", date="2007-03-12", promo="WWE",
         event="Raw", opponent="Melina",
         stip="Champion against challenger; sources split on whether the title was on the line", title=""),
    dict(result="L", date="2007-08-26", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="Beth Phoenix and nine others",
         stip="Battle royal for a Women's Championship match; Beth Phoenix eliminated her", title=""),
    dict(result="W", date="2007-11-18", promo="WWE", type="tag",
         event="Survivor Series", opponent="Beth Phoenix, Melina, Jillian Hall, Victoria & Layla",
         stip="Ten-woman tag with Mickie James, Maria, Michelle McCool and Kelly Kelly", title=""),
    dict(result="W", date="2007-11-23", promo="WWE", landmark=True,
         event="SmackDown", opponent="Victoria",
         stip="The last match of her full-time run (air date)", title=""),
    # ---------------- Legend appearances
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="24 others",
         stip="25-Diva battle royal for Miss WrestleMania, won by Santina", title=""),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="29 others",
         stip="The first women's Royal Rumble; entrant 9, eliminated by Sonya Deville", title=""),
    dict(result="L", date="2018-10-28", promo="WWE", type="tag",
         event="Evolution", opponent="19 others",
         stip="Battle royal won by Nia Jax; fifth eliminated", title=""),
    dict(result="L", date="2021-01-31", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="29 others",
         stip="Entrant 17, eliminated by Shayna Baszler; her most recent match", title=""),
]

DATA = dict(
    slug="torrie-wilson",
    name="Torrie Wilson",
    realname="Torrie Anne Wilson",
    epithet="Boise to the Hall of Fame",
    hook="WCW, WWE & Hall of Fame",
    art="torrie-wilson",

    meta_desc=("Torrie Wilson debuted in WCW in 1999 as an nWo recruit, won the first lingerie match "
               "in WWF history, feuded with Dawn Marie and Sable, and entered the WWE Hall of Fame in "
               "2019, inducted by Stacy Keibler. Verified record, career and FAQ."),
    og_desc=("nWo recruit, Alliance heel, Tajiri's girlfriend, two Playboy covers, WrestleMania 22 "
             "winner, and the 2019 WWE Hall of Fame."),
    tw_desc="Torrie Wilson: WCW 1999, WWE 2001 to 2008, Hall of Fame 2019, inducted by Stacy Keibler.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1999",
    height_imp="5&#8242;7&#8243;",
    weight_lb="133",
    vitals_tagline="Hall of Fame 2019",
    support_note="Profile &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com Hall of Fame page", tag="Visit",
             href="https://www.wwe.com/superstars/torriewilson"),
        dict(ic="WM", title="WrestleMania 22", sub="Her pillow fight win on WWE.com", tag="Watch",
             href="https://www.wwe.com/shows/wrestlemania/22/matches/2341766"),
        dict(ic="2K", title="WWE 2K26", sub="Ringside Pass Season 3, June 2026", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="nWo recruit &middot; Alliance &middot; Vince's Devils &middot; Hall of Fame 2019",
    hero_tag="Boise, Idaho &middot; <em>WCW 1999&ndash;2000 &middot; WWF/WWE 2001&ndash;2008</em>",
    now_label="NOW",
    now_bold="Hall of Famer, retired from full-time wrestling since 2008",
    now_tail=(" &middot; inducted April 6, 2019 by Stacy Keibler; last wrestled in the 2021 Royal "
              "Rumble; playable in WWE 2K26 since June 2026. No return has been announced."),
    hstats=[
        dict(value="2019", x=False, label="Hall of Fame Class"),
        dict(value="1999", x=False, label="WCW Debut"),
        dict(value="2",    x=False, label="Playboy Covers"),
        dict(value="2",    x=False, label="Women's Royal Rumbles"),
    ],
    ghost_link="From Boise fitness stages to the Hall of Fame",
    vlabel="Est. 1999 &middot; Boise, Idaho",
    mono="TW",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Torrie Wilson</b> came to wrestling from fitness competition. She debuted on WCW Nitro "
        "on February 8, 1999, as the woman the nWo sent to pull David Flair away from his father, "
        "Ric Flair. Over the next two years she valeted for Billy Kidman and the Filthy Animals, "
        "joined the New Blood, and turned on Kidman to side with Shane Douglas. WCW released her "
        "in December 2000. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2019</span>'
        '<span class="pull-cap">her WWE Hall of Fame class, inducted by Stacy Keibler</span></span>'
        "She reached the WWF in June 2001 as an Alliance heel paired with Stacy Keibler. A romance "
        "with Tajiri made her a fan favorite, and from 2002 to 2008 she was one of the most featured "
        "women on SmackDown and Raw. WWE inducted her into its Hall of Fame on April 6, 2019.",

        "A few things about her get repeated that the record does not support. She was not a Nitro "
        "Girl. No source puts her in the troupe; she arrived as part of the nWo's David Flair story, "
        "and the Nitro Girl in this pair is Stacy Keibler. She never held a championship. Her one "
        "verified title shot was a loss to Molly Holly on SmackDown in July 2002. And she has not "
        "wrestled in a Royal Rumble since 2021. Her Rumble entries are 2018 and 2021, not 2022 or "
        "2023.",

        "She was born Torrie Anne Wilson on July 24, 1975 in Boise, Idaho, and won fitness titles "
        "before moving to Los Angeles in late 1998. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2001</span>'
        '<span class="pull-cap">the first lingerie match in WWF history, No Mercy, October 21, against Stacy Keibler</span></span>'
        "Her first big WWF night was a loss. She and Keibler fell to Lita and Trish Stratus in the "
        "first tag team bra and panties match at Invasion on July 22, 2001. Three months later she "
        "beat Keibler in the first lingerie match at No Mercy. On SmackDown, Dawn Marie dated and "
        "then married her real father, Al Wilson, and Torrie beat her at No Mercy 2002, the 2003 "
        "Royal Rumble and Judgment Day 2004.",

        "Playboy put her on its May 2003 cover and again in March 2004, that time with Sable. The "
        "two won the Playboy Evening Gown match at WrestleMania XX. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">Playboy covers, May 2003 and March 2004 with Sable</span></span>'
        "Traded to Raw in August 2005, she joined Candice Michelle and Victoria as Vince's Devils, "
        "then beat Candice in a pillow fight at WrestleMania 22. A back injury took her off TV in "
        "late 2007, and WWE released her on May 8, 2008. She came back for the first women's Royal "
        "Rumble in 2018, the Evolution battle royal and the 2021 Rumble. Keibler inducted her in "
        "2019, and she returned the favor in 2023. In June 2026 she became playable in WWE 2K26.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified sample",
        promo_order=["WCW", "WWE"],
        promo_labels={"WCW": "WCW", "WWE": "WWF/WWE"},
        stats=[
            (str(len(ROWS)), "Bouts in this sample"),
            ("0",    "Championships"),
            ("1",    "Verified title shot"),
            ("2000", "First match in sample"),
            ("2007", "Last full-time match"),
            ("2021", "Most recent match"),
        ],
        lead=("This table is a verified sample, not her full record. Cagematch's match list did not "
              "load for this build, so the rows come from event articles and episode results. "
              "Listed here: every pay-per-view match found for her, the legend appearances, and TV "
              "bouts with a published result. House shows are left out. No win-loss total is "
              "published. A March 2007 match with Melina is listed without a title because sources "
              "disagree on whether it was on the line. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",    "Championships"),
            ("2019", "Hall of Fame"),
            ("2",    "Playboy covers"),
            ("2012", "Tri-Fitness Hall of Fame"),
        ],
        lead=("No belts. Her honors are the Hall of Fame and the fitness titles that came before "
              "wrestling."),
        rows=[
            dict(ic="W", name="Women's Championship: challenged, never won", count="0",
                 sub="Lost to champion Molly Holly on SmackDown, taped July 9, 2002 in Atlantic City. "
                     "Also lost the battle royals for title shots on Raw on February 20, 2006 and at "
                     "SummerSlam on August 26, 2007"),
            dict(ic="H", name="WWE Hall of Fame, Class of 2019", count="&mdash;",
                 sub="Inducted April 6, 2019 at Barclays Center, Brooklyn, by Stacy Keibler. Classmates "
                     "included D-Generation X, Harlem Heat and The Hart Foundation"),
            dict(ic="B", name="Judgment Day 2003 bikini contest", count="&mdash;",
                 sub="Beat Sable on May 18, 2003 in Charlotte"),
            dict(ic="F", name="Fitness titles", count="&mdash;",
                 sub="Miss Galaxy (Wikipedia gives both 1998 and 1999) and the Grace and Physique "
                     "round of the 1998 Women's Tri-Fitness Championships. Tri-Fitness Hall of Fame "
                     "in 2012"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Five groups in seven years, in two companies.",
        cards=[
            dict(era="WCW &middot; 1999",
                 name="nWo",
                 members="Recruited by the New World Order",
                 desc="Sent to seduce David Flair away from Ric Flair. David turned on his father at "
                      "SuperBrawl IX on February 21, 1999 and joined the nWo."),
            dict(era="WCW &middot; 1999&ndash;2000",
                 name="Filthy Animals",
                 members="Billy Kidman, Eddie Guerrero, Konnan and others",
                 desc="She turned on Flair on October 18, 1999 and became Billy Kidman's valet."),
            dict(era="WCW &middot; 2000",
                 name="New Blood",
                 members="Billy Kidman, Horace Hogan and others",
                 desc="Joined with Kidman in April 2000, then cost him his Great American Bash match "
                      "with Hulk Hogan and left with Shane Douglas."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="With Stacy Keibler",
                 desc="Debuted on SmackDown on June 28, 2001 as a heel during the WCW and ECW "
                      "Invasion, paired with Stacy Keibler."),
            dict(era="WWE &middot; 2005&ndash;06",
                 name="Vince's Devils",
                 members="Candice Michelle, Victoria",
                 desc="A heel trio on Raw that feuded with Trish Stratus and Ashley Massaro. It ended "
                      "when Candice turned on her before WrestleMania 22."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Valet, seductress, girlfriend, daughter, devil. Most of her stories came with a partner.",
        cards=[
            dict(mono="DF", era="WCW &middot; 1999", name="David Flair's girlfriend",
                 desc="The nWo's plant in the Flair family. Cagematch also lists the WCW name "
                      "Samantha."),
            dict(mono="VL", era="WCW &middot; 1999&ndash;2000", name="Valet for hire",
                 desc="Managed Billy Kidman, the Filthy Animals and then Shane Douglas, with whom she "
                      "won a scaffold match at Fall Brawl 2000."),
            dict(mono="TJ", era="WWF &middot; 2001&ndash;02", name="Tajiri's girlfriend",
                 desc="The romance that turned her face and broke up her pairing with Stacy Keibler."),
            dict(mono="AW", era="WWE &middot; 2002&ndash;04", name="Al Wilson's daughter",
                 desc="Dawn Marie married her real father on SmackDown on January 2, 2003. He died "
                      "in the storyline a week later."),
            dict(mono="VD", era="WWE &middot; 2005", name="Vince's Devil",
                 desc="Heel again on Raw with Candice Michelle and Victoria after the August 2005 "
                      "trade."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Nine years full-time, then a decade of legend appearances.",
        rows=[
            dict(year="1999", title="WCW debut",
                 desc="Debuts on Nitro on February 8 in the nWo's David Flair story, then joins the "
                      "Filthy Animals with Billy Kidman on October 18."),
            dict(year="2000", title="New Blood and Shane Douglas",
                 desc="Joins the New Blood, turns on Kidman, and wins a scaffold match with Shane "
                      "Douglas at Fall Brawl on September 17. WCW releases her in December."),
            dict(year="2001", title="WWF debut, Invasion, No Mercy",
                 desc="Debuts on SmackDown on June 28. Loses the first tag team bra and panties match "
                      "at Invasion on July 22, then beats Stacy Keibler in the first lingerie match at "
                      "No Mercy on October 21."),
            dict(year="2002", title="SmackDown and Dawn Marie",
                 desc="Drafted to SmackDown in March. Loses to Women's Champion Molly Holly in July. "
                      "Dawn Marie starts dating her father, and Torrie beats her at No Mercy on "
                      "October 20."),
            dict(year="2003", title="Royal Rumble and Playboy",
                 desc="Beats Dawn Marie at the Royal Rumble on January 19. Covers Playboy in May and "
                      "beats Sable in the Judgment Day bikini contest. Marries Billy Kidman on July 11."),
            dict(year="2004", title="WrestleMania XX",
                 desc="Second Playboy cover, with Sable, in March. They win the Playboy Evening Gown "
                      "match at Madison Square Garden on March 14. Beats Dawn Marie again at Judgment "
                      "Day."),
            dict(year="2005", title="Raw and Vince's Devils",
                 desc="Traded to Raw with Candice Michelle in August. Feuds with Trish Stratus and "
                      "Ashley Massaro alongside Victoria and Candice."),
            dict(year="2006", title="WrestleMania 22",
                 desc="Beats Candice Michelle in the Playboy Pillow Fight on April 2."),
            dict(year="2007", title="Last full-time run",
                 desc="Back to SmackDown. Survivor Series ten-woman win on November 18, then a win over "
                      "Victoria on the November 23 SmackDown before a back injury."),
            dict(year="2008", title="Released",
                 desc="WWE releases her on May 8, and she retires the same day."),
            dict(year="2018", title="First women's Royal Rumble",
                 desc="Entrant 9 on January 28, then the Evolution battle royal on October 28."),
            dict(year="2019", title="Hall of Fame",
                 desc="Inducted April 6 by Stacy Keibler. Marries Justin Tupper on September 19."),
            dict(year="2021", title="Royal Rumble",
                 desc="Entrant 17 on January 31. Her most recent match."),
            dict(year="2023", title="Inducts Stacy Keibler",
                 desc="Inducts her old partner on March 31, with Mick Foley."),
            dict(year="2026", title="WWE 2K26",
                 desc="Playable from June 4 in Ringside Pass Season 3, her first licensed WWE game "
                      "since SmackDown vs. Raw 2008."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="A partner who became a rival, a stepmother, and a Playboy rival who became a partner.",
        cards=[
            dict(name="Stacy Keibler",
                 desc="Alliance partner in 2001, then rival after the Tajiri romance. Torrie won the "
                      "No Mercy lingerie match. Each inducted the other into the Hall of Fame, in 2019 "
                      "and 2023."),
            dict(name="Dawn Marie",
                 desc="The Al Wilson storyline. Torrie beat her at No Mercy 2002, the 2003 Royal Rumble "
                      "and Judgment Day 2004."),
            dict(name="Sable",
                 desc="Bikini contest rival at Judgment Day 2003, Playboy cover partner in March 2004, "
                      "WrestleMania XX tag partner, and the winner of their Great American Bash 2004 "
                      "match."),
            dict(name="Candice Michelle",
                 desc="Vince's Devils partner who turned on her. Torrie won the WrestleMania 22 pillow "
                      "fight and a June 2006 Raw match for a magazine cover."),
            dict(name="Trish Stratus",
                 desc="Across the ring at Invasion 2001, a rival again in 2005, and a tag partner in "
                      "2006."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Business",
        lead="Magazine covers during the run, a fitness business after it.",
        rows=[
            dict(when="May 2003", title="Playboy cover", kind="Magazine",
                 desc="Cover and pictorial while on SmackDown."),
            dict(when="March 2004", title="Playboy cover with Sable", kind="Magazine",
                 desc="The shared cover that set up their WrestleMania XX tag match."),
            dict(when="2006", title="WWE Summer Special cover", kind="Magazine",
                 desc="Won by beating Candice Michelle on Raw on June 12, 2006."),
            dict(when="2007", title="Officially Jaded", kind="Business",
                 desc="A clothing line launched in September 2007, with a store in The Woodlands, "
                      "Texas."),
            dict(when="Since 2008", title="Torrie Wilson Fit", kind="Fitness",
                 desc="The fitness business she founded after leaving WWE. Wrestling Inc described her "
                      "in 2025 as a full-time online fitness instructor."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="Playable from June 4, 2026 in Ringside Pass Season 3. Her last licensed WWE "
                      "console game before that was SmackDown vs. Raw 2008."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and returns, with the counting rules that make them true.",
        stats=[
            ("1",  "First WWF lingerie match, won"),
            ("2",  "Women's Royal Rumbles"),
            ("18", "Years between licensed WWE games"),
        ],
        rows=[
            dict(name="The first tag team bra and panties match",
                 sub="Invasion, July 22, 2001, with Stacy Keibler against Lita and Trish Stratus, "
                     "refereed by Mick Foley. She lost."),
            dict(name="The first lingerie match in WWF history",
                 sub="No Mercy, October 21, 2001, against Stacy Keibler. She won."),
            dict(name="WrestleMania wins in 2004 and 2006",
                 sub="The Playboy Evening Gown tag with Sable at WrestleMania XX and the Playboy Pillow "
                     "Fight against Candice Michelle at WrestleMania 22."),
            dict(name="In the first women's Royal Rumble",
                 sub="Entrant 9 on January 28, 2018 in Philadelphia, eliminated by Sonya Deville."),
            dict(name="First female individual inductee announced for 2019",
                 sub="Wikipedia's 2019 Hall of Fame article; she was inducted by Stacy Keibler."),
            dict(name="Hall of Fame inductions both ways",
                 sub="Keibler inducted her in 2019. She and Mick Foley inducted Keibler in 2023."),
        ],
        footnote=("No win-loss total appears on this page because none is verified. Cagematch's match "
                  "list did not load for this build, and a user comment's estimate of nearly 300 "
                  "matches is not a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/torriewilson"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Torrie_Wilson"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2019)",
             href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2019)"),
        dict(k="Cagematch", v="Profile", href="https://www.cagematch.net/?id=2&nr=963"),
        dict(k="Bleacher Report", v="2014 career retrospective",
             href="https://bleacherreport.com/articles/2131328-full-career-retrospective-and-greatest-moments-for-torrie-wilson"),
        dict(k="Wrestling Inc", v="2025: where she is now",
             href="https://www.wrestlinginc.com/1846875/wwe-diva-torrie-wilson-doing-now/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/torrie-wilson.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Torrie Wilson in the WWE Hall of Fame?",
            a="Yes. She went in with the <b>Class of 2019</b>, inducted by Stacy Keibler on April 6, "
              "2019 at Barclays Center in Brooklyn. D-Generation X, Harlem Heat and The Hart "
              "Foundation were in the same class.",
            q_ld="Is Torrie Wilson in the WWE Hall of Fame?",
            a_ld="Yes. Torrie Wilson was inducted into the WWE Hall of Fame as part of the Class of "
                 "2019 by Stacy Keibler on April 6, 2019 at Barclays Center in Brooklyn, New York."),
        dict(
            q="Was Torrie Wilson a Nitro Girl?",
            a="No source consulted says so. She debuted on Nitro on February 8, 1999 as the woman the "
              "nWo sent after David Flair, then valeted for Billy Kidman and Shane Douglas. Stacy "
              "Keibler is the one who won the Nitro Girl Search.",
            q_ld="Was Torrie Wilson a Nitro Girl in WCW?",
            a_ld="No source consulted lists Torrie Wilson as a Nitro Girl. She debuted on WCW Nitro on "
                 "February 8, 1999 as part of the nWo's David Flair storyline and later valeted for "
                 "Billy Kidman and Shane Douglas."),
        dict(
            q="Did Torrie Wilson ever win a championship?",
            a="No. Her one verified title shot was a loss to Women's Champion Molly Holly on SmackDown, "
              "taped July 9, 2002 in Atlantic City. She also lost battle royals for title shots in "
              "February 2006 and at SummerSlam 2007.",
            q_ld="Did Torrie Wilson ever win a championship in WWE or WCW?",
            a_ld="No. Torrie Wilson never held a championship in WCW or WWE. She lost a WWE Women's "
                 "Championship match to Molly Holly on SmackDown in July 2002."),
        dict(
            q="What was the first lingerie match in WWF history?",
            a="Torrie Wilson against Stacy Keibler at <b>No Mercy</b> on October 21, 2001 in St. Louis. "
              "Torrie won. Three months earlier the two had lost the first tag team bra and panties "
              "match to Lita and Trish Stratus at Invasion.",
            q_ld="Who won the first lingerie match in WWF history?",
            a_ld="Torrie Wilson beat Stacy Keibler in the first lingerie match in WWF history at No "
                 "Mercy on October 21, 2001 in St. Louis."),
        dict(
            q="How many times was Torrie Wilson on the cover of Playboy?",
            a="Twice: the <b>May 2003</b> issue, with a pictorial, and the <b>March 2004</b> issue, "
              "which she shared with Sable.",
            q_ld="How many times was Torrie Wilson on the cover of Playboy?",
            a_ld="Torrie Wilson was on the cover of Playboy twice, in May 2003 and in March 2004, the "
                 "second time with Sable."),
        dict(
            q="What was the Torrie Wilson and Dawn Marie storyline?",
            a="Starting in September 2002, Dawn Marie dated Torrie's real father, Al Wilson, and "
              "married him on SmackDown on January 2, 2003. He died in the storyline a week later. "
              "Torrie beat Dawn Marie at No Mercy 2002, the 2003 Royal Rumble and Judgment Day 2004.",
            q_ld="What was the Torrie Wilson and Dawn Marie storyline?",
            a_ld="In 2002 and 2003 Dawn Marie dated and married Torrie Wilson's real father, Al Wilson, "
                 "on SmackDown. Torrie Wilson beat Dawn Marie at No Mercy 2002, the 2003 Royal Rumble "
                 "and Judgment Day 2004."),
        dict(
            q="Why did Torrie Wilson leave WWE?",
            a="A back injury. She left TV in late 2007 for physical therapy, and WWE released her on "
              "May 8, 2008. She retired the same day and later founded Torrie Wilson Fit.",
            q_ld="Why did Torrie Wilson leave WWE?",
            a_ld="Torrie Wilson left WWE because of a back injury. She stepped away in November 2007 "
                 "and was released on May 8, 2008."),
        dict(
            q="When was Torrie Wilson's last match?",
            a="The <b>2021 Royal Rumble</b> on January 31, 2021, where she entered 17th and was "
              "eliminated by Shayna Baszler. Her last match as a full-timer was a win over Victoria "
              "on SmackDown on November 23, 2007. She was not in the 2022, 2023 or 2026 Rumbles.",
            q_ld="When was Torrie Wilson's last wrestling match?",
            a_ld="Torrie Wilson's most recent match was the women's Royal Rumble on January 31, 2021. "
                 "Her last match as a full-time wrestler was a win over Victoria on SmackDown on "
                 "November 23, 2007."),
        dict(
            q="Who is Torrie Wilson married to?",
            a="Justin Tupper, since September 19, 2019. In November 2025 they announced their daughter, "
              "Poppi Wilson Tupper, born via surrogate. She was married to Billy Kidman from 2003 to "
              "2008.",
            q_ld="Who is Torrie Wilson married to?",
            a_ld="Torrie Wilson has been married to Justin Tupper since September 19, 2019. She was "
                 "previously married to wrestler Billy Kidman from 2003 to 2008."),
        dict(
            q="Is Torrie Wilson in WWE 2K26?",
            a="Yes. She was announced on March 5, 2026 and became playable on June 4, 2026 in "
              "Ringside Pass Season 3. It was her first licensed WWE game since SmackDown vs. Raw "
              "2008.",
            q_ld="Is Torrie Wilson in WWE 2K26?",
            a_ld="Yes. Torrie Wilson was added to WWE 2K26 on June 4, 2026 in Ringside Pass Season 3, "
                 "her first licensed WWE game since SmackDown vs. Raw 2008."),
        dict(
            q="Is Torrie Wilson coming back to WWE?",
            a="Nothing is announced as of November 9, 2026. In August 2025 she told SHAK Wrestling "
              "that the door is never completely closed on one more match. Her last WWE TV appearance "
              "found was the April 2024 Draft, alongside Michelle McCool.",
            q_ld="Is Torrie Wilson returning to WWE in 2026?",
            a_ld="No return has been announced as of November 9, 2026. Torrie Wilson said in August "
                 "2025 that the door is never completely closed on one more match. Her most recent "
                 "match was the 2021 Royal Rumble."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Torrie Anne Wilson"),
        dict(label="Born", value="July 24, 1975", sub="Boise, Idaho"),
        dict(label="Billed from", value="Boise, Idaho"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="171 cm &middot; WWE.com and Wikipedia agree"),
        dict(label="Weight", value="133 lb", sub="60 kg billed per Wikipedia &middot; WWE.com lists none"),
        dict(label="WCW debut", value="February 8, 1999", sub="Nitro, in the nWo's David Flair story"),
        dict(label="WWF debut", value="June 28, 2001", sub="SmackDown, as an Alliance heel"),
        dict(label="Released", value="May 8, 2008", sub="back injury; retired the same day"),
        dict(label="Most recent match", value="January 31, 2021", sub="Royal Rumble, entrant 17"),
        dict(label="Signature move", value="Springboard elbow", sub="per WWE.com"),
        dict(label="Hall of Fame", value="Class of 2019", sub="inducted by Stacy Keibler"),
        dict(label="Trained by", value="Fit Finlay, John Laurinaitis, Billy Kidman",
             sub="Cagematch adds Madusa"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1975-07-24",
    bornplace="Boise, Idaho, United States",
    nationality="United States",
    height_cm=171,
    weight_kg=60,
    ld=dict(
        alternateName=["Torrie Anne Wilson", "Samantha"],
        award=["WWE Hall of Fame (Class of 2019)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "Fitness competition", "Fitness training"],
        description="Torrie Wilson is an American former professional wrestler, valet and fitness "
                    "model. She debuted in WCW in 1999, worked for WWF/WWE from 2001 to 2008, won the "
                    "first lingerie match in WWF history in 2001, appeared on two Playboy covers, and "
                    "was inducted into the WWE Hall of Fame in 2019 by Stacy Keibler.",
        sameAs=["https://en.wikipedia.org/wiki/Torrie_Wilson",
                "https://www.wwe.com/superstars/torriewilson",
                "https://www.cagematch.net/?id=2&nr=963"],
    ),
)
