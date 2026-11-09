# -*- coding: utf-8 -*-
"""Justin Credible - dossier data.

Compiled November 9, 2026, from data/justin-credible.md (every fact there carries a
URL). New page; there was no earlier Wrestle Lore page to harvest. Status: no 2026
match or announcement was found; the most recent ring work found is a 2025 Memphis
Wrestling singles match against Sycho Simon. He retired on November 20, 2015 and
came back in 2016.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any Credible match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links. No official account was verified.
  * Undated bouts (CyberSlam 1998 first blood, It Ain't Seinfeld and A Matter of
    Respect 1998, the September 2005 Hardcore Homecoming shows, the 2006 WWE ECW
    matches, the 2016 CZW comeback) are in the prose, not the record table.
  * Personal legal matters (2018 protection-order arrests) and an October 2025
    hospitalization are not career-relevant and are left off the page; the .md
    records them with sources.
  * Hardcore title reigns 3 to 5 carry no opponent: the title list extract did not
    give a clean previous champion for them.
"""

ROWS = [
    # ---- WWF, P. J. Walker and Aldo Montoya
    dict(result="L", date="1993-03-01", promo="WWF", landmark=True,
         event="Raw", opponent="Lex Luger",
         stip="His first WWF match, as an enhancement wrestler", title=""),
    dict(result="W", date="1993-09-20", promo="WWF",
         event="Raw", opponent="Irwin R. Schyster",
         stip="Upset after a Razor Ramon distraction", title=""),
    dict(result="W", date="1994-11-14", promo="WWF", landmark=True,
         event="Raw", opponent="The Brooklyn Brawler",
         stip="Televised debut as Aldo Montoya, the Portuguese Man o' War", title=""),
    dict(result="L", date="1995-01-22", promo="WWF",
         event="Royal Rumble", opponent="The 1995 Rumble field",
         stip="PPV debut; entered No. 23, eliminated by Shawn Michaels after 13:21", title=""),
    dict(result="L", date="1995-01-29", promo="WWF",
         event="Action Zone", opponent="Mantaur", stip="Singles", title=""),
    dict(result="W", date="1995-04-08", promo="WWF", landmark=True,
         event="Superstars", opponent="Jeff Jarrett",
         stip="Non-title win over the Intercontinental champion, earning a title shot", title=""),
    dict(result="L", date="1995-04-22", promo="WWF",
         event="WWF", opponent="Jeff Jarrett",
         stip="The title shot he earned on April 8", title="Intercontinental Championship"),
    dict(result="L", date="1996-01-21", promo="WWF",
         event="Royal Rumble", opponent="The 1996 Rumble field",
         stip="Entered No. 15, eliminated by Tatanka after 1:52", title=""),
    dict(result="W", date="1996-07-27", promo="WWF",
         event="Superstars", opponent="Jerry Lawler",
         stip="Pinned him with Jake Roberts' DDT", title=""),
    dict(result="L", date="1996-08-05", promo="WWF",
         event="Raw", opponent="Jerry Lawler",
         stip="Rematch; Lawler poured whiskey down his throat afterward", title=""),
    # ---- ECW
    dict(result="L", date="1997-08-21", promo="ECW",
         event="ECW", opponent="Chris Candido",
         stip="ECW debut, wrestling as PG-187", title=""),
    dict(result="W", date="1997-09-20", promo="ECW", landmark=True,
         event="As Good as It Gets", opponent="Jerry Lynn",
         stip="Debut as Justin Credible; first That's Incredible; starts an unbeaten run", title=""),
    dict(result="W", date="1997-10-24", promo="ECW",
         event="Hardcore TV", opponent="The Great Sasuke", stip="Singles", title=""),
    dict(result="L", date="1997-11-30", promo="ECW",
         event="November to Remember", opponent="Mikey Whipwreck",
         stip="His first ECW loss", title=""),
    dict(result="L", date="1998-03-01", promo="ECW",
         event="Living Dangerously", opponent="Tommy Dreamer",
         stip="Dreamer evens the series after losing a first blood match at CyberSlam", title=""),
    dict(result="W", date="1998-08-02", promo="ECW", landmark=True,
         event="Heat Wave", opponent="Jerry Lynn",
         stip="Ends the respect feud, on ECW's first Heat Wave pay-per-view", title=""),
    dict(result="W", date="1999-01-10", promo="ECW", landmark=True,
         event="Guilty as Charged", opponent="Tommy Dreamer",
         stip="The first Stairway to Hell match; Terry Funk interfered", title=""),
    dict(result="L", date="1999-03-21", promo="ECW", type="tag",
         event="Living Dangerously", opponent="Tommy Dreamer & Shane Douglas",
         stip="Tag, with Lance Storm", title=""),
    dict(result="L", date="1999-04-15", promo="ECW",
         event="ECW", opponent="Shane Douglas",
         stip="Douglas's last ECW match, Pittsburgh Plunge (Wikipedia places a Douglas loss at CyberSlam)",
         title=""),
    dict(result="NC", date="1999-05-16", promo="ECW",
         event="Hardcore Heaven", opponent="Sid Vicious",
         stip="No contest, 2:01", title=""),
    dict(result="L", date="1999-07-18", promo="ECW", type="tag",
         event="Heat Wave", opponent="Jerry Lynn & Rob Van Dam",
         stip="Tag, with Lance Storm", title=""),
    dict(result="W", date="1999-09-19", promo="ECW",
         event="Anarchy Rulz", opponent="Sabu", stip="Singles", title=""),
    dict(result="L", date="1999-11-07", promo="ECW", type="tag",
         event="November to Remember", opponent="The Sandman, Raven & Tommy Dreamer",
         stip="Six-man, with Lance Storm and Rhino", title=""),
    dict(result="W", date="2000-01-07", promo="ECW",
         event="ECW on TNN", opponent="Tommy Dreamer",
         stip="The second Stairway to Hell match", title=""),
    dict(result="W", date="2000-01-09", promo="ECW", type="tag", landmark=True,
         event="Guilty as Charged", opponent="Tommy Dreamer & Raven",
         stip="The Impact Players win the tag titles, with Lance Storm", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-02-26", promo="ECW", type="tag",
         event="Hardcore TV taping", opponent="Tommy Dreamer & Masato Tanaka",
         stip="Titles lost after 48 days (Wikipedia's Credible article says March 3)",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="2000-03-12", promo="ECW", type="tag",
         event="Living Dangerously", opponent="Mike Awesome & Raven; Tommy Dreamer & Masato Tanaka",
         stip="Three-way dance; second tag title reign", title="ECW World Tag Team Championship"),
    dict(result="W", date="2000-04-22", promo="ECW", landmark=True,
         event="CyberSlam", opponent="Tommy Dreamer",
         stip="Threw down his tag belt and challenged Dreamer minutes after Dreamer won; Francine turned on Dreamer",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-05-14", promo="ECW", landmark=True,
         event="Hardcore Heaven", opponent="Lance Storm",
         stip="Main event against his former partner; Storm's last ECW appearance",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-07-16", promo="ECW",
         event="Heat Wave", opponent="Tommy Dreamer",
         stip="The third Stairway to Hell match; title retained", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-09-29", promo="ECW",
         event="ECW on TNN", opponent="Steve Corino & Jerry Lynn",
         stip="Elimination match; title retained", title="ECW World Heavyweight Championship"),
    dict(result="L", date="2000-10-01", promo="ECW", landmark=True,
         event="Anarchy Rulz", opponent="Jerry Lynn",
         stip="Lynn beats him with his own That's Incredible; ends a 162-day reign",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="2000-11-05", promo="ECW",
         event="November to Remember", opponent="Steve Corino",
         stip="Double jeopardy match", title=""),
    dict(result="L", date="2000-12-03", promo="ECW",
         event="Massacre on 34th Street", opponent="Steve Corino",
         stip="Three-way won by Corino", title=""),
    dict(result="L", date="2001-01-07", promo="ECW",
         event="Guilty as Charged", opponent="The Sandman & Steve Corino",
         stip="Tables, ladders, chairs and canes three-way; Sandman won the title; ECW's last PPV",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="2001-01-13", promo="ECW",
         event="ECW", opponent="The Sandman",
         stip="Won, then lost the rematch Sandman asked for; his last ECW matches", title=""),
    dict(result="L", date="2001-01-13", promo="ECW",
         event="ECW", opponent="The Sandman",
         stip="Immediate rematch", title=""),
    # ---- WWF / WWE 2001-2002
    dict(result="W", date="2001-04-29", promo="WWF", type="tag", landmark=True,
         event="Backlash", opponent="The Dudley Boyz",
         stip="X-Factor six-man with X-Pac and Albert; double superkick on Bubba Ray", title=""),
    dict(result="L", date="2001-05-20", promo="WWF", type="tag",
         event="Judgment Day", opponent="Tag team turmoil field",
         stip="With X-Pac; eliminated the APA and the Hardy Boyz before Chris Jericho's team eliminated them",
         title=""),
    dict(result="W", date="2002-05-02", promo="WWE", landmark=True,
         event="House show, Glasgow", opponent="Shawn Stasiak",
         stip="First Hardcore title, 24/7 rule; lost to Crash Holly the same day", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-05-06", promo="WWE",
         event="Raw", opponent="Raven",
         stip="Second reign, 24/7 rule; lost to Crash Holly the same night", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-07-12", promo="WWE",
         event="House show, Lakeland", opponent="24/7 title scramble",
         stip="Third reign; lost to Spike Dudley the same day", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-07-13", promo="WWE",
         event="House show, Daytona Beach", opponent="24/7 title scramble",
         stip="Fourth reign; lost to Shawn Stasiak the same day", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-07-14", promo="WWE",
         event="House show, Bethlehem", opponent="24/7 title scramble",
         stip="Fifth reign; lost to Shawn Stasiak the same day", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-07-26", promo="WWE",
         event="House show, Houston", opponent="Raven",
         stip="Sixth reign; lost to Shawn Stasiak the same day", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-07-27", promo="WWE",
         event="House show, San Antonio", opponent="Raven",
         stip="Seventh reign; lost to Shawn Stasiak the same day", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-07-28", promo="WWE",
         event="House show, Columbia, SC", opponent="Raven",
         stip="Eighth and last reign; lost to Shawn Stasiak the same day", title="WWE Hardcore Championship"),
    dict(result="L", date="2002-07-29", promo="WWE",
         event="Sunday Night Heat", opponent="Shelton Benjamin",
         stip="Benjamin's Heat debut", title=""),
    dict(result="L", date="2002-12-08", promo="WWE", landmark=True,
         event="Sunday Night Heat", opponent="Test",
         stip="His last televised WWE match before his January 2003 release", title=""),
    # ---- TNA and independents
    dict(result="L", date="2005-06-10", promo="IND",
         event="Hardcore Homecoming", opponent="Jerry Lynn",
         stip="The ECW reunion tour's first show", title=""),
    dict(result="L", date="2005-11-13", promo="TNA",
         event="Genesis", opponent="Raven",
         stip="Wrestling as P. J. Polaco; Raven's DDT", title=""),
    dict(result="W", date="2009-03-29", promo="IND",
         event="Big Time Wrestling", opponent="John Walters",
         stip="Ric Flair guest referee", title="BTW Heavyweight Championship"),
    dict(result="L", date="2010-08-08", promo="TNA",
         event="Hardcore Justice", opponent="Stevie Richards",
         stip="As P. J. Polaco; The Sandman caned him afterward", title=""),
    dict(result="L", date="2012-01-14", promo="IND",
         event="Evolve", opponent="Sabu",
         stip="The last match ever held at the ECW Arena", title=""),
    dict(result="L", date="2012-09-14", promo="IND", type="tag",
         event="Chikara King of Trios", opponent="The Extreme Trio",
         stip="First round, back as Aldo Montoya with the 1-2-3 Kid and Tatanka", title=""),
    dict(result="L", date="2015-11-20", promo="IND", landmark=True,
         event="Pro Wrestling Syndicate", opponent="Tommy Dreamer",
         stip="Billed as his retirement match; he returned in August 2016", title=""),
]

DATA = dict(
    slug="justin-credible",
    name="Justin Credible",
    realname="Peter Joseph Polaco",
    epithet="The Impact Player",
    hook="Record, Titles & the Stairway",
    art="justin-credible",

    meta_desc=("Justin Credible, born Peter Polaco: WWF's Aldo Montoya, ECW World Heavyweight "
               "Champion for 162 days in 2000, two-time ECW tag champion with Lance Storm as the "
               "Impact Players, eight-time WWE Hardcore Champion. Full sourced record and career."),
    og_desc=("From the Portuguese Man o' War to ECW World Champion: the Jerry Lynn feud, three "
             "Stairway to Hell wins over Tommy Dreamer, the Impact Players and the 2000 title run, all sourced."),
    tw_desc="Justin Credible: WWF jobber in a mask, then ECW World Champion for 162 days. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1992",
    height_imp="6&#8242;0&#8243;",
    weight_lb="225",
    world_titles="1",
    vitals_tagline="That's Incredible",
    support_note="Read &middot; Explore",
    sp_items=[
        dict(ic="ECW", title="ECW on Wrestle Lore", sub="The promotion hub",
             tag="Explore", href="/promotions/ecw/"),
        dict(ic="WT", title="ECW World Championship", sub="Every reign",
             tag="Explore", href="/titles/ecw-world-championship/"),
        dict(ic="PWS", title="The Rise, Fall, and Rise Again", sub="Pro Wrestling Stories feature",
             tag="Read", href="https://prowrestlingstories.com/pro-wrestling-stories/justin-credible"),
        dict(ic="W", title="Biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Justin_Credible"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW World Champion 2000 &middot; two ECW tag titles &middot; eight Hardcore titles",
    hero_tag="Waterbury, Connecticut &middot; billed from Ozone Park, New York &middot; <em>WWF "
             "&middot; ECW &middot; TNA &middot; independents &middot; since 1992</em>",
    now_label="NOW",
    now_bold="Part-time on the independents",
    now_tail=(" &middot; retired in 2015 and came back in 2016; his most recent match found is a "
              "2025 Memphis Wrestling singles bout; no 2026 booking found as of November 9, 2026"),
    hstats=[
        dict(value="1",   x=True,  label="ECW World Title"),
        dict(value="162", x=False, label="Day World Title Reign"),
        dict(value="2",   x=True,  label="ECW Tag Titles"),
        dict(value="8",   x=True,  label="WWE Hardcore Titles"),
    ],
    ghost_link="From the Portuguese Man o' War to the top of ECW",
    vlabel="Est. 1992 &middot; Waterbury, Connecticut",
    mono="JC",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Justin Credible</b> is the rare wrestler who went from the bottom of the WWF card "
        "to the top of ECW. Peter Polaco was born in Waterbury, Connecticut on October 16, "
        "1973, to parents who had emigrated from Portugal. He trained at the Hart Brothers camp "
        "in Calgary in 1992, where his main teachers were Lance Storm and Chris Jericho, and he "
        "debuted on his 19th birthday. His first WWF match was a loss to Lex Luger on Raw on "
        "March 1, 1993. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13:21</span>'
        '<span class="pull-cap">Aldo Montoya&rsquo;s time in the 1995 Royal Rumble, his pay-per-view debut</span></span>'
        "In November 1994 Pat Patterson hired him full time as <b>Aldo Montoya</b>, the "
        "Portuguese Man o' War, billed from Lous&atilde;, Portugal, in a yellow mask his peers "
        "mocked. He lasted 13:21 in the 1995 Royal Rumble and beat Intercontinental champion "
        "Jeff Jarrett in a non-title match on April 8, 1995. He was rarely booked after that, "
        "asked for his release in June 1997, and went to ECW in a talent exchange.",

        "Paul Heyman's ECW rebuilt him. After a debut loss as PG-187, he shaved his head and "
        "became Justin Credible at As Good as It Gets on September 20, 1997, beating Jerry Lynn "
        "with a new kneeling reverse piledriver called That's Incredible. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">Stairway to Hell wins over Tommy Dreamer, 1999&ndash;2000</span></span>'
        "His feud with Lynn ran through 1998 and ended with his win at Heat Wave on August 2. "
        "Against Tommy Dreamer he won all three Stairway to Hell matches, the first on January "
        "10, 1999. In 1999 he and Lance Storm became the <b>Impact Players</b>. They won the "
        "ECW World Tag Team Championship from Dreamer and Raven on January 9, 2000, lost it, "
        "and won it back on March 12.",

        "On April 22, 2000 at CyberSlam, Dreamer beat Taz for the ECW World Heavyweight "
        "Championship. Credible threw down his tag belt, challenged him on the spot, and won "
        "the title minutes later after Francine turned on Dreamer. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">162</span>'
        '<span class="pull-cap">days as ECW World Heavyweight Champion, April 22 to October 1, 2000</span></span>'
        "He beat Storm, his former partner, at Hardcore Heaven on May 14 and Dreamer again at "
        "Heat Wave on July 16. Jerry Lynn ended the reign at Anarchy Rulz on October 1, 2000 "
        "with Credible's own finisher, after 162 days. He was in the three-way that closed "
        "ECW's last pay-per-view on January 7, 2001, and he returned to the WWF that February "
        "beside X-Pac in X-Factor. When the Invasion began he joined Paul Heyman's ECW side of "
        "the Alliance.",

        "His eight WWE Hardcore Championship reigns are often listed as eight title wins, which "
        "they are. They all came in 2002 under the 24/7 rule, which let anyone pin the champion "
        "anywhere at any time, and every one of them ended the same day it began. Seven were at "
        "house shows. The second, on Raw in Hartford on May 6, 2002, is the only one that aired "
        "on WWE television. The ECW World Heavyweight Championship is the long reign on his "
        "record.",

        "WWE released him on January 20, 2003, two months after his last televised match, a "
        "loss to Test on Sunday Night Heat. He wrestled for TNA as P. J. Polaco, because WWE "
        "owned the Justin Credible name, and for ROH, XPW and MLW. He returned to WWE for its "
        "relaunched ECW brand from June to September 2006, then worked the independents as "
        "Justin Time and under his old names. He lost to Sabu in the last match ever held at "
        "the ECW Arena on January 14, 2012, put the Aldo Montoya mask back on for Chikara that "
        "fall, and lost a retirement match to Dreamer on November 20, 2015. He came back in "
        "2016. In 2025 several promoters said he took booking money and did not appear; he "
        "disputed many of the claims in a video with Maven. His most recent match found is a "
        "2025 Memphis Wrestling bout against Sycho Simon.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "ECW", "WWE", "TNA", "IND"],
        promo_labels={"WWF": "WWF", "ECW": "ECW", "WWE": "WWE", "TNA": "TNA", "IND": "Independents"},
        stats=[
            ("1&times;", "ECW World title"),
            ("162",      "Day reign"),
            ("2&times;", "ECW Tag titles"),
            ("8&times;", "Hardcore titles"),
            ("3",        "Stairway to Hell wins"),
            ("1992",     "Debut"),
        ],
        lead=("Fifty-six documented bouts and title changes from 1993 to 2015, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Undated matches, including the 1998 CyberSlam first blood win, stay "
              "in the prose. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "ECW World"),
            ("2&times;", "ECW Tag Team"),
            ("8&times;", "WWE Hardcore"),
            ("2009",     "N.E. Hall of Fame"),
        ],
        lead=("One world title, held for 162 days. The rest is tag gold with Lance Storm, a run "
              "of 24/7-rule Hardcore reigns, and a list of independent belts."),
        rows=[
            dict(ic="W", name="ECW World Heavyweight Championship", count="1",
                 sub="Won April 22, 2000 at CyberSlam, ECW Arena, Philadelphia, from Tommy Dreamer, "
                     "minutes after Dreamer beat Taz &middot; beat Lance Storm at Hardcore Heaven and "
                     "Dreamer at Heat Wave &middot; lost October 1, 2000 to Jerry Lynn at Anarchy "
                     "Rulz, Saint Paul &middot; <b>162 days</b>"),
            dict(ic="T", name="ECW World Tag Team Championship", count="2",
                 sub="With Lance Storm as the Impact Players &middot; won January 9, 2000 at Guilty "
                     "as Charged from Dreamer and Raven, lost to Dreamer and Masato Tanaka after 48 "
                     "days &middot; won March 12, 2000 at Living Dangerously in a three-way, vacated "
                     "April 22 when Credible threw down his belt to challenge for the world title"),
            dict(ic="H", name="WWE Hardcore Championship", count="8",
                 sub="All in 2002, all under the 24/7 rule, all lost the same day &middot; first May "
                     "2 in Glasgow; second May 6 on Raw in Hartford; six more at house shows from July "
                     "12 to July 28"),
            dict(ic="BT", name="Big Time Wrestling Heavyweight Championship", count="1",
                 sub="March 29, 2009, from John Walters with Ric Flair as "
                     "guest referee &middot; stripped in August 2009"),
            dict(ic="HOF", name="New England Pro Wrestling Hall of Fame", count="1",
                 sub="Inducted July 12, 2009"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Best known as one half of a team, and twice part of an invasion.",
        cards=[
            dict(era="ECW &middot; 1999&ndash;2000",
                 name="The Impact Players",
                 members="Justin Credible, Lance Storm; Dawn Marie, Jason",
                 desc="Formed in 1999, they called themselves the New Franchise after Shane Douglas "
                      "chose Tommy Dreamer as his successor. Two ECW World Tag Team Championship "
                      "reigns in 2000. The team ended when Credible threw down his belt to win the "
                      "world title at CyberSlam, and he beat Storm for it at Hardcore Heaven."),
            dict(era="ECW &middot; 2000",
                 name="The Network",
                 members="Justin Credible, with Francine as his valet",
                 desc="Francine turned on Dreamer to help him win the world title, and Credible then "
                      "aligned with The Network for his title reign and the feud with Storm."),
            dict(era="WWF &middot; 2001",
                 name="X-Factor",
                 members="X-Pac, Justin Credible, Albert",
                 desc="Formed when Credible ran in to help X-Pac against Chris Jericho on Raw is War "
                      "on February 12, 2001. They beat the Dudley Boyz at Backlash and split in July "
                      "when Credible joined the Alliance."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="Paul Heyman's ECW side of the WCW/ECW Invasion",
                 desc="He worked the B shows with Raven until the Alliance lost at Survivor Series "
                      "2001, then went to Raw in March 2002 after Ric Flair intervened."),
            dict(era="TNA &middot; MLW &middot; 2003",
                 name="Extreme Revolution and the Xtreme Horsemen",
                 members="Raven, New Jack, Perry Saturn (TNA); C. W. Anderson, Steve Corino, Simon Diamond, J. J. Dillon (MLW)",
                 desc="After WWE released him he ran with other ECW alumni in TNA, where he revived "
                      "the Jerry Lynn feud, and briefly in MLW's Xtreme Horsemen."),
            dict(era="Chikara &middot; 2012",
                 name="Team WWF",
                 members="Aldo Montoya, the 1-2-3 Kid, Tatanka",
                 desc="A one-tournament reunion of mid-1990s WWF characters for the King of Trios. "
                      "They lost in the first round on September 14, 2012."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Eight names on one man. Two of them stuck.",
        cards=[
            dict(mono="PJ", era="New England &middot; WWF &middot; 1992&ndash;1994", name="P. J. Walker",
                 desc="Unpaid starts in New England, WCW enhancement matches in 1994, and WWF losses "
                      "from March 1993, with one upset of Irwin R. Schyster."),
            dict(mono="AM", era="WWF &middot; 1994&ndash;1997", name="Aldo Montoya",
                 desc="The Portuguese Man o' War, billed from Lousã, Portugal. A planned soccer "
                      "gimmick became the masked Man o' War instead."),
            dict(mono="PG", era="ECW &middot; August 1997", name="PG-187",
                 desc="His first ECW name, used for a debut loss to Chris Candido. He briefly went "
                      "back to P. J. Walker before the change."),
            dict(mono="JC", era="ECW &middot; WWF &middot; 1997&ndash;2006", name="Justin Credible",
                 desc="Named by Jason Knight at As Good as It Gets in 1997: shaved head, grunge "
                      "gear, That's Incredible, and the attitude that won the ECW World title."),
            dict(mono="PP", era="TNA &middot; 2005, 2010", name="P. J. Polaco",
                 desc="His own name, used in TNA because WWE owned Justin Credible."),
            dict(mono="JT", era="Independents &middot; 2006&ndash;", name="Justin Time",
                 desc="His independent name after the 2006 WWE release, used for Pro Wrestling "
                      "Syndicate and Juggalo Championship Wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Hart camp, WWF undercard, ECW main event, and a long independent tail.",
        rows=[
            dict(year="1992", title="Hart Brothers camp",
                 desc="Trains in Calgary under Lance Storm and Chris Jericho and debuts on October 16, his 19th birthday."),
            dict(year="1993", title="WWF enhancement work",
                 desc="Loses to Lex Luger on Raw on March 1 in his first WWF match and upsets Irwin R. Schyster on September 20."),
            dict(year="1994", title="Aldo Montoya",
                 desc="Hired full time by Pat Patterson; debuts the Portuguese Man o' War on Raw on November 14 with a win over the Brooklyn Brawler."),
            dict(year="1995", title="Royal Rumble and a Jarrett upset",
                 desc="Lasts 13:21 in the Royal Rumble in his pay-per-view debut and beats Jeff Jarrett in a non-title match on April 8."),
            dict(year="1996", title="The Lawler series",
                 desc="Pins Jerry Lawler on Superstars on July 27 and loses the Raw rematch on August 5."),
            dict(year="1997", title="To ECW, as Justin Credible",
                 desc="Asks for his WWF release in June, debuts in ECW as PG-187 on August 21, and becomes Justin Credible on September 20 with a win over Jerry Lynn."),
            dict(year="1998", title="Lynn and Dreamer",
                 desc="Beats Dreamer in a first blood match at CyberSlam, loses at Living Dangerously, and ends the Lynn feud at Heat Wave on August 2."),
            dict(year="1999", title="Stairway to Hell and the Impact Players",
                 desc="Wins the first Stairway to Hell match over Dreamer on January 10 and forms the Impact Players with Lance Storm."),
            dict(year="2000", title="ECW World Heavyweight Champion",
                 desc="Tag titles on January 9 and March 12; the world title from Dreamer on April 22; loses it to Jerry Lynn on October 1 after 162 days."),
            dict(year="2001", title="ECW closes; X-Factor and the Alliance",
                 desc="Works ECW's last pay-per-view on January 7, returns to the WWF on February 12 beside X-Pac, and joins the Alliance in July."),
            dict(year="2002", title="Eight Hardcore titles",
                 desc="Wins the Hardcore Championship eight times between May 2 and July 28 under the 24/7 rule. Last televised match December 8."),
            dict(year="2003", title="Released; TNA",
                 desc="WWE releases him on January 20. He joins other ECW alumni in TNA and works ROH, XPW and MLW."),
            dict(year="2005", title="Hardcore Homecoming and One Night Stand",
                 desc="Faces Jerry Lynn on the reunion tour from June 10 and runs in on Chris Jericho at ECW One Night Stand on June 12."),
            dict(year="2006", title="WWE's ECW brand",
                 desc="Rehired in June; loses to CM Punk in Punk's ECW debut; released September 28."),
            dict(year="2009", title="BTW champion, Hall of Famer",
                 desc="Wins the Big Time Wrestling title on March 29 with Ric Flair refereeing and enters the New England Pro Wrestling Hall of Fame on July 12."),
            dict(year="2012", title="Last night at the ECW Arena",
                 desc="Loses to Sabu at Evolve on January 14 in the building's final match, then wears the Aldo Montoya mask again at Chikara's King of Trios."),
            dict(year="2015", title="Retirement match",
                 desc="Loses to Tommy Dreamer at Pro Wrestling Syndicate on November 20."),
            dict(year="2016", title="Back in the ring",
                 desc="Beats Matt Tremont at a CZW show in August."),
            dict(year="2021", title="The book",
                 desc="Publishes Just a Dream to... Justin Credible! with Kenny Casanova in November."),
            dict(year="2025", title="Promoter disputes and a Memphis match",
                 desc="Disputes promoters' no-show and unpaid-merchandise claims in a March video with Maven, and wrestles Sycho Simon for Memphis Wrestling in his first singles match in over three years."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made Justin Credible believable.",
        cards=[
            dict(name="Tommy Dreamer",
                 desc="His defining opponent. Credible won a first blood match at CyberSlam 1998, "
                      "lost at Living Dangerously, and won all three Stairway to Hell matches. He took "
                      "the ECW World title from Dreamer minutes after Dreamer won it on April 22, 2000. "
                      "Dreamer won his retirement match in 2015."),
            dict(name="Jerry Lynn",
                 desc="The 1997–98 respect feud began the night he became Justin Credible and "
                      "ended with his win at Heat Wave 1998. Lynn took the world title from him with "
                      "That's Incredible on October 1, 2000, and they met again in TNA and on the 2005 "
                      "Hardcore Homecoming tour."),
            dict(name="Lance Storm",
                 desc="His trainer at the Hart camp, then his partner in the Impact Players for two "
                      "tag title reigns. Credible beat him for the world title at Hardcore Heaven on "
                      "May 14, 2000, Storm's last ECW match."),
            dict(name="The Sandman",
                 desc="Won the world title in the three-way that closed ECW's last pay-per-view, beat "
                      "him in the final ECW rematch, caned him at TNA Hardcore Justice in 2010, and "
                      "teamed with him in 2017."),
            dict(name="Steve Corino",
                 desc="The man who took the world title from Jerry Lynn. Corino beat Credible at "
                      "November to Remember 2000 and Massacre on 34th Street before the Guilty as "
                      "Charged three-way."),
            dict(name="Mikey Whipwreck",
                 desc="Handed him his first ECW loss at November to Remember 1997. They traded wins "
                      "into 1998."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A small shelf, all of it verifiable.",
        rows=[
            dict(when="2000", title="ECW Hardcore Revolution", kind="Game",
                 desc="Acclaim's ECW game for PlayStation, Dreamcast, Nintendo 64 and Game Boy Color. He is on the roster."),
            dict(when="2006", title="Wrestling Society X", kind="TV",
                 desc="Signed to MTV's wrestling series; first in and last eliminated in its Rumble match. Released June 5, 2006."),
            dict(when="2021", title="Just a Dream to... Justin Credible!", kind="Book",
                 desc="His life and career to that point, written with Kenny Casanova."),
            dict(when="Film", title="The Price of Fame", kind="Film",
                 desc="Documentary that Wikipedia lists with Credible, Ted DiBiase and Sean Waltman among its subjects."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("162", "Day ECW title reign"),
            ("3",   "Stairway to Hell wins"),
            ("8",   "Hardcore reigns in 88 days"),
        ],
        rows=[
            dict(name="Won the first Stairway to Hell match",
                 sub="Over Tommy Dreamer at Guilty as Charged, January 10, 1999, then won the second (January 7, 2000) and third (July 16, 2000)."),
            dict(name="Tag champion to world champion in one night",
                 sub="Threw down his ECW tag belt at CyberSlam on April 22, 2000 and won the world title from Dreamer minutes later."),
            dict(name="162 days as ECW World Heavyweight Champion",
                 sub="April 22 to October 1, 2000, with defenses against Lance Storm, Tommy Dreamer, Steve Corino and Jerry Lynn."),
            dict(name="Eight Hardcore title reigns in 88 days",
                 sub="May 2 to July 28, 2002, under the 24/7 rule; each lasted less than a day."),
            dict(name="Beat the reigning Intercontinental champion",
                 sub="Non-title win over Jeff Jarrett on Superstars, April 8, 1995, as Aldo Montoya."),
            dict(name="In the last match at the ECW Arena",
                 sub="Lost to Sabu at Evolve, January 14, 2012."),
            dict(name="New England Pro Wrestling Hall of Fame",
                 sub="Inducted July 12, 2009."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Independent "
                  "titles listed by Wikipedia are not counted here because its list contains duplicates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Justin_Credible"),
        dict(k="Wikipedia", v="WWE Hardcore Champions list", href="https://en.wikipedia.org/wiki/List_of_WWE_Hardcore_Champions"),
        dict(k="Wikipedia", v="ECW World Tag Team Champions list", href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="X-Factor", href="https://en.wikipedia.org/wiki/X-Factor_(professional_wrestling)"),
        dict(k="SEScoops", v="Memphis Wrestling singles return",
             href="https://www.sescoops.com/news/wwe/ecw-legend-justin-credible-returns-to-the-ring-for-first-singles-match-in-years/"),
        dict(k="Pro Wrestling Stories", v="The Rise, Fall, and Rise Again",
             href="https://prowrestlingstories.com/pro-wrestling-stories/justin-credible"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/justin-credible.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Justin Credible's real name?",
            a="Peter Joseph Polaco. He was born on October 16, 1973 in Waterbury, Connecticut, to "
              "parents who had emigrated from Portugal.",
            q_ld="What is Justin Credible's real name?",
            a_ld="Justin Credible's real name is Peter Joseph Polaco. He was born on October 16, "
                 "1973 in Waterbury, Connecticut."),
        dict(
            q="Was Justin Credible Aldo Montoya?",
            a="Yes. He wrestled in the WWF as Aldo Montoya, the Portuguese Man o' War, from November "
              "1994 until his release in 1997, and wore the mask again for Chikara in 2012.",
            q_ld="Was Justin Credible Aldo Montoya in the WWF?",
            a_ld="Yes. Peter Polaco wrestled in the WWF as Aldo Montoya, the Portuguese Man o' War, "
                 "from November 1994 until 1997, before becoming Justin Credible in ECW in September 1997."),
        dict(
            q="When did Justin Credible win the ECW World Heavyweight Championship?",
            a="April 22, 2000 at CyberSlam in Philadelphia. Tommy Dreamer had just beaten Taz for the "
              "title; Credible threw down his tag belt, challenged him, and won after Francine turned "
              "on Dreamer. He held it 162 days and lost it to Jerry Lynn at Anarchy Rulz on October 1, 2000.",
            q_ld="When did Justin Credible win the ECW World Heavyweight Championship?",
            a_ld="Justin Credible won the ECW World Heavyweight Championship from Tommy Dreamer at "
                 "CyberSlam on April 22, 2000 in Philadelphia. He held it for 162 days and lost it to "
                 "Jerry Lynn at Anarchy Rulz on October 1, 2000."),
        dict(
            q="Who were the Impact Players?",
            a="Justin Credible and Lance Storm, formed in ECW in 1999, with Dawn Marie and Jason. They "
              "won the ECW World Tag Team Championship twice in 2000, on January 9 and March 12.",
            q_ld="Who were the Impact Players in ECW?",
            a_ld="The Impact Players were the ECW tag team of Justin Credible and Lance Storm, formed "
                 "in 1999. They won the ECW World Tag Team Championship twice, on January 9, 2000 and "
                 "March 12, 2000."),
        dict(
            q="How many times was Justin Credible Hardcore Champion?",
            a="Eight, all between May 2 and July 28, 2002 under the 24/7 rule. Each reign ended the "
              "same day it began, and only the second, on Raw on May 6, 2002, aired on television.",
            q_ld="How many times was Justin Credible WWE Hardcore Champion?",
            a_ld="Justin Credible held the WWE Hardcore Championship eight times between May 2 and "
                 "July 28, 2002, all under the 24/7 rule, and each reign lasted less than one day."),
        dict(
            q="What was Justin Credible's finishing move?",
            a="That's Incredible, a kneeling reverse piledriver. He debuted it against Jerry Lynn on "
              "September 20, 1997, and Lynn used it on him to win the ECW World title in 2000.",
            q_ld="What was Justin Credible's finishing move?",
            a_ld="Justin Credible's finishing move was That's Incredible, a kneeling reverse piledriver."),
        dict(
            q="What was the Stairway to Hell match?",
            a="A gimmick match series between Credible and Tommy Dreamer. Credible won all "
              "three: January 10, 1999 at Guilty as Charged, January 7, 2000 on ECW on TNN, and July 16, "
              "2000 at Heat Wave, where he retained the world title.",
            q_ld="Who won the Stairway to Hell matches between Justin Credible and Tommy Dreamer?",
            a_ld="Justin Credible won all three Stairway to Hell matches against Tommy Dreamer, on "
                 "January 10, 1999, January 7, 2000 and July 16, 2000."),
        dict(
            q="Who trained Justin Credible?",
            a="He trained at the Hart Brothers camp in Calgary in 1992. His main trainers were Lance "
              "Storm and Chris Jericho, who had graduated the year before; Keith Hart nominally ran the camp.",
            q_ld="Who trained Justin Credible?",
            a_ld="Justin Credible trained at the Hart Brothers camp in Calgary in 1992, mainly under "
                 "Lance Storm and Chris Jericho."),
        dict(
            q="Did Justin Credible wrestle in TNA?",
            a="Yes, as P. J. Polaco, because WWE owned the Justin Credible name. He ran with other ECW "
              "alumni in 2003, lost to Raven at Genesis on November 13, 2005, and lost to Stevie Richards "
              "at Hardcore Justice on August 8, 2010.",
            q_ld="Did Justin Credible wrestle in TNA?",
            a_ld="Yes. Justin Credible wrestled in TNA in 2003, 2005 and 2010, using the name P. J. "
                 "Polaco in 2005 and 2010 because WWE owned the Justin Credible name."),
        dict(
            q="Is Justin Credible still wrestling in 2026?",
            a="No 2026 match or booking was found as of November 9, 2026. He retired in 2015, came back "
              "in 2016, and his most recent match found is a 2025 Memphis Wrestling singles bout against "
              "Sycho Simon, billed as his first singles match in over three years.",
            q_ld="Is Justin Credible still wrestling in 2026?",
            a_ld="As of November 9, 2026, no 2026 match by Justin Credible had been reported. His most "
                 "recent reported match was a 2025 Memphis Wrestling singles bout against Sycho Simon."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Peter Joseph Polaco"),
        dict(label="Born", value="October 16, 1973",
             sub="Waterbury, Connecticut &middot; age 53 &middot; Portuguese parents"),
        dict(label="Billed from", value="Ozone Park, New York",
             sub="as Aldo Montoya: Lous&atilde;, Portugal"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="225 lb", sub="102 kg, as billed"),
        dict(label="Trained by", value="Lance Storm &middot; Chris Jericho",
             sub="Hart Brothers camp, Calgary, 1992"),
        dict(label="Debut", value="October 16, 1992"),
        dict(label="ECW debut", value="August 21, 1997", sub="as PG-187, loss to Chris Candido"),
        dict(label="Finisher", value="That&rsquo;s Incredible", sub="kneeling reverse piledriver"),
        dict(label="Valets", value="Francine &middot; Dawn Marie", sub="manager Jason Knight named him"),
        dict(label="Also known as", value="Aldo Montoya &middot; P. J. Polaco &middot; Justin Time &middot; PG-187"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-10-16",
    bornplace="Waterbury, Connecticut, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=102,
    ld=dict(
        alternateName=["Peter Polaco", "Aldo Montoya", "P. J. Polaco", "P. J. Walker",
                       "Justin Time", "PG-187", "The Portuguese Man o' War"],
        award=["ECW World Heavyweight Championship (1 reign, 2000)",
               "ECW World Tag Team Championship (2 reigns, with Lance Storm, 2000)",
               "WWE Hardcore Championship (8 reigns, 2002)",
               "Big Time Wrestling Heavyweight Championship (1 reign, 2009)",
               "New England Pro Wrestling Hall of Fame (2009)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "WWE",
                    "Total Nonstop Action Wrestling"],
        description="Justin Credible (Peter Polaco) is an American professional wrestler. He "
                    "wrestled in the WWF as Aldo Montoya from 1994 to 1997, then became Justin "
                    "Credible in ECW, where he won the ECW World Tag Team Championship twice with "
                    "Lance Storm as the Impact Players and held the ECW World Heavyweight "
                    "Championship for 162 days in 2000. He returned to the WWF in 2001, joined the "
                    "Alliance, and won the WWE Hardcore Championship eight times in 2002.",
        sameAs=["https://en.wikipedia.org/wiki/Justin_Credible"],
    ),
)
