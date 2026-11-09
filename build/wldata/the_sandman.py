# -*- coding: utf-8 -*-
"""The Sandman - dossier data.

Compiled November 9, 2026, from data/the-sandman.md (every fact there carries a
URL). He retired from the ring on April 17, 2026, losing to The Invisible Man at
GCW Joey Janela's Spring Break X. The "now" fields describe that retirement and
nothing newer, because no later activity was found.

Deliberate omissions:
  * No career win-loss total. Cagematch was not reachable; record.total is the
    honest row count of a highlight set.
  * No Signature section. No star rating for any Sandman match was verified.
  * No social links or pulse. No official account was verified.
  * Undated bouts (Stairway to Hell vs Sabu 1997, Living Dangerously 1998,
    Spring Stampede 1999, the 2003 Hard 10 final, the 2000 Rhyno losses) are in
    the prose, not the record table.
  * The 2008 Yonkers case on Wikipedia is left off the page as non-career detail.
  * The walk-out band ships links only. Metallica's "Enter Sandman" is verified as
    his entrance music; no Spotify track id was verified, and no live band was.
"""

ROWS = [
    # ---- ECW, first run
    dict(result="W", date="1992-11-16", promo="ECW", landmark=True,
         event="ECW live event, Philadelphia", opponent="Don Muraco",
         stip="Title change, his first reign, 138 days", title="ECW Heavyweight Championship"),
    dict(result="L", date="1993-04-03", promo="ECW",
         event="Hardcore TV, Radnor, Pennsylvania", opponent="Don Muraco",
         stip="Title change", title="ECW Heavyweight Championship"),
    dict(result="W", date="1995-04-15", promo="ECW", landmark=True,
         event="Hostile City Showdown", opponent="Shane Douglas",
         stip="Title change after Woman turned on Douglas; second reign, 196 days",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1995-10-28", promo="ECW", type="tag",
         event="Hardcore TV, Philadelphia", opponent="The Public Enemy",
         stip="2 Cold Scorpio beat Rocco Rock title for title and picked Sandman as his partner; 62 days",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1995-10-28", promo="ECW",
         event="ECW, Philadelphia", opponent="Mikey Whipwreck",
         stip="Ladder match, title change; Wikipedia's biography dates it October 25",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1995-12-09", promo="ECW", type="tag", landmark=True,
         event="December to Dismember", opponent="Mikey Whipwreck & Steve Austin",
         stip="Three-way; the first man to win the title three times; 49 days",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1996-01-27", promo="ECW", landmark=True,
         event="Hardcore TV, Philadelphia", opponent="Raven",
         stip="Title change", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1996-10-05", promo="ECW", type="tag", landmark=True,
         event="Ultimate Jeopardy", opponent="Stevie Richards",
         stip="Tag match, pins Richards for the title; fourth reign, 63 days",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1996-12-07", promo="ECW", landmark=True,
         event="Holiday Hell", opponent="Raven",
         stip="Barbed wire match, title change", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-04-13", promo="ECW", type="tag",
         event="Barely Legal", opponent="Terry Funk & Stevie Richards",
         stip="Three-way for a title shot, won by Funk", title=""),
    dict(result="NC", date="1997-07-19", promo="ECW", type="tag",
         event="Heat Wave", opponent="Jerry Lawler, Rob Van Dam & Sabu",
         stip="Steel cage, 32:24, with Tommy Dreamer and Rick Rude; Rude turns on them", title=""),
    dict(result="L", date="1997-11-30", promo="ECW",
         event="November to Remember", opponent="Sabu",
         stip="Return match after Sabu burned him in September", title=""),
    dict(result="W", date="1998-08-02", promo="ECW", type="tag", landmark=True,
         event="Heat Wave", opponent="The Dudley Boyz",
         stip="Street fight main event, with Tommy Dreamer and Spike Dudley, Dayton, Ohio", title=""),
    # ---- WCW, as Hak
    dict(result="W", date="1999-03-14", promo="WCW", type="tag", landmark=True,
         event="Uncensored", opponent="Bam Bam Bigelow & Raven",
         stip="As Hak; falls count anywhere three-way, 14:29, Louisville", title=""),
    dict(result="W", date="1999-06-13", promo="WCW",
         event="The Great American Bash", opponent="Brian Knobbs",
         stip="As Hak; hardcore match, 5:41, Chastity in his corner", title=""),
    dict(result="L", date="1999-07-11", promo="WCW", type="tag",
         event="Bash at the Beach", opponent="Junkyard Invitational field",
         stip="As Hak; won by Fit Finlay; injured; his last WCW TV appearance", title=""),
    # ---- ECW, second run
    dict(result="W", date="2001-01-07", promo="ECW", type="tag", landmark=True,
         event="Guilty as Charged", opponent="Steve Corino & Justin Credible",
         stip="Tables, ladders, chairs and canes three-way; fifth reign", title="ECW World Heavyweight Championship"),
    dict(result="L", date="2001-01-07", promo="ECW", landmark=True,
         event="Guilty as Charged", opponent="Rhyno",
         stip="Impromptu match of about 60 seconds, minutes after the title win",
         title="ECW World Heavyweight Championship"),
    # ---- TNA
    dict(result="L", date="2003-02-12", promo="TNA",
         event="TNA", opponent="Raven",
         stip="TNA debut, as part of Team Extreme", title=""),
    # ---- 2005 reunions and WWE
    dict(result="L", date="2005-06-10", promo="IND",
         event="Hardcore Homecoming, Philadelphia", opponent="Raven",
         stip="Singles, 9:56, in the former ECW Arena", title=""),
    dict(result="L", date="2005-06-12", promo="WWE", type="tag", landmark=True,
         event="ECW One Night Stand", opponent="The Dudley Boyz",
         stip="Main event, with Tommy Dreamer, 10:13; Dreamer powerbombed through a flaming table", title=""),
    dict(result="W", date="2005-09-16", promo="IND",
         event="Hardcore Homecoming, Cleveland", opponent="Justin Credible",
         stip="Singapore cane match", title=""),
    dict(result="L", date="2005-09-17", promo="IND",
         event="Hardcore Homecoming, Monaca", opponent="Sabu",
         stip="Stairway to Hell", title=""),
    dict(result="W", date="2007-04-01", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 23", opponent="Monty Brown, Elijah Burke, Matt Striker & Kevin Thorn",
         stip="Eight-man tag, with Rob Van Dam, Sabu and Tommy Dreamer", title=""),
    dict(result="L", date="2007-07-02", promo="WWE",
         event="Raw", opponent="Carlito",
         stip="Disqualification, two weeks after his Raw debut", title=""),
    dict(result="L", date="2007-07-22", promo="WWE",
         event="The Great American Bash", opponent="Carlito",
         stip="Singapore Cane on a Pole match", title=""),
    dict(result="W", date="2007-09-10", promo="WWE",
         event="Raw", opponent="Santino Marella",
         stip="Disqualification; his last WWE match, released two days later", title=""),
    # ---- independents
    dict(result="W", date="2007-12-08", promo="IND",
         event="IWC", opponent="Dennis Gregory",
         stip="Title change", title="IWC Heavyweight Championship"),
    dict(result="W", date="2008-01-03", promo="IND",
         event="AEAW", opponent="Hans Wilkshire",
         stip="Wins two titles in one match", title="AEAW American Heavyweight &amp; Hardcore"),
    dict(result="L", date="2016-07-02", promo="IND",
         event="Independent card", opponent="Sabu",
         stip="Steel cage", title=""),
    dict(result="L", date="2019-06-14", promo="TNA",
         event="Impact Wrestling", opponent="Killer Kross",
         stip="Singles, inside a storyline with Kross and Eddie Edwards", title=""),
    dict(result="L", date="2026-04-17", promo="IND", landmark=True,
         event="GCW Joey Janela's Spring Break X", opponent="The Invisible Man",
         stip="Final match, 20:46; Mick Foley made the save; he left one Budweiser in the ring",
         title=""),
]

DATA = dict(
    slug="the-sandman",
    name="The Sandman",
    realname="James Fullington",
    epithet="Hardcore Icon",
    hook="Five ECW Titles, the Cane & the Walk",
    art="the-sandman",

    meta_desc=("The Sandman, Jim Fullington: five-time ECW World Heavyweight Champion, the most "
               "reigns in the title's history, ECW tag champion with 2 Cold Scorpio, Hak in WCW, "
               "One Night Stand and WrestleMania 23 in WWE, final match April 17, 2026. Sourced "
               "record and career."),
    og_desc=("Hardcore Icon of ECW: five world title reigns, the Singapore cane, the Raven and "
             "Tommy Dreamer feuds, Enter Sandman through the crowd, and a last match at Spring "
             "Break X in 2026, all sourced."),
    tw_desc="The Sandman: five ECW world titles, a Singapore cane, a beer, and the longest walk to the ring in wrestling.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    height_imp="6&#8242;4&#8243;",
    weight_lb="240",
    world_titles="5",
    vitals_tagline="Enter Sandman",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/sandman"),
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Five-time ECW World Heavyweight Champion &middot; Singapore cane &middot; through the crowd",
    hero_tag="Philadelphia, Pennsylvania &middot; <em>Tri-State &middot; ECW &middot; WCW &middot; TNA "
             "&middot; WWE &middot; 1989&ndash;2026 in the ring</em>",
    now_label="NOW",
    now_bold="Retired",
    now_tail=(" &middot; last match April 17, 2026, a loss to The Invisible Man at GCW Joey "
              "Janela&rsquo;s Spring Break X, with Mick Foley making the save"),
    hstats=[
        dict(value="5",    x=True,  label="ECW World Titles"),
        dict(value="446",  x=False, label="Days as ECW Champion"),
        dict(value="1",    x=True,  label="ECW Tag Title"),
        dict(value="2026", x=False, label="Final Match"),
    ],
    ghost_link="From the surfer in 1992 to the last beer in 2026",
    vlabel="Est. 1989 &middot; Philadelphia",
    mono="S",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>The Sandman</b> held the ECW World Heavyweight Championship five times, more than "
        "anyone else in the title's history. His first reign began on November 16, 1992, when "
        "he beat Don Muraco. His last lasted a few minutes on January 7, 2001, at Guilty as "
        "Charged. He won a tables, ladders, chairs and canes three-way over Steve Corino and "
        "Justin Credible, then lost the belt to Rhyno in about a minute. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">ECW World Heavyweight Championship reigns, 1992&ndash;2001, the record for the title</span></span>'
        "In between he took it from Shane Douglas at Hostile City Showdown in April 1995 and won "
        "a three-way over Mikey Whipwreck and Steve Austin at December to Dismember that December. "
        "He pinned Stevie Richards for it at Ultimate Jeopardy in October 1996. Across the five "
        "reigns he held it for 446 days.",

        "He was born James Fullington in Philadelphia on June 16, 1963, and debuted in 1989 in "
        "the Tri-State Wrestling Alliance as Mr. Sandman, a surfer managed by his then-wife "
        "Lori, billed as Peaches. He arrived in Eastern Championship Wrestling in April 1992 "
        "with a surfboard and a wetsuit. In 1993 he dropped the &ldquo;Mr.&rdquo; and picked up "
        "a Singapore cane. Paul Heyman suggested it after the Michael Fay caning case made news. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Cane</span>'
        '<span class="pull-cap">the Singapore cane he carried from 1993, Paul Heyman&rsquo;s idea</span></span>'
        "The beer, the cigarettes and the walk through the crowd to Metallica's &ldquo;Enter "
        "Sandman&rdquo; did the rest. Heyman called him &ldquo;the embodiment of Extreme "
        "Championship Wrestling.&rdquo;",

        "His stories ran long. Tommy Dreamer refused to beg in a 1994 caning match and later "
        "became his regular partner. Raven took the title from him twice in 1996, turned his "
        "wife and son Tyler against him, and at High Incident on October 26, 1996 had Stevie "
        "Richards and The Blue Meanie tie him to a cross. In 1995 he fought Cactus Jack in "
        "barbed wire matches. In 1997 Sabu burned him, and he beat Sabu in the first Stairway to "
        "Hell match. With Dreamer and Spike Dudley he beat the Dudley Boyz in the Heat Wave 1998 "
        "street fight. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">62</span>'
        '<span class="pull-cap">days as ECW World Tag Team Champion with 2 Cold Scorpio, October&ndash;December 1995</span></span>'
        "His one ECW tag title came in October 1995, when 2 Cold Scorpio won the belts and chose "
        "him as partner. They held them 62 days.",

        "His WCW run is often dated to 1998. WCW signed him in September 1998, but he did not "
        "wrestle on its television until early 1999, as Hak, because ECW owned the Sandman name. "
        "His first pay-per-view match was a falls count anywhere win over Bam Bam Bigelow and "
        "Raven at Uncensored on March 14, 1999. He beat Brian Knobbs at the Great American Bash "
        "on June 13, 1999. He was hurt in the Junkyard Invitational at Bash at the Beach on July "
        "11, 1999, his last WCW appearance, and WCW released him in September 1999. He was back "
        "in ECW in October.",

        "WWE brought him back for ECW One Night Stand on June 12, 2005, where he walked through "
        "the Hammerstein Ballroom crowd to the full song and lost the main event with Dreamer to "
        "the Dudley Boyz. On WWE's ECW brand he came out of the crowd as an enforcer. At "
        "WrestleMania 23 on April 1, 2007 he won an eight-man tag with Rob Van Dam, Sabu and "
        "Dreamer, which WWE.com calls his biggest WWE win. He moved to Raw in June 2007 and was "
        "released on September 12, 2007. He kept working the independents, TNA and Impact for "
        "nearly two more decades. His last match was at GCW Joey Janela's Spring Break X on April "
        "17, 2026. He lost to The Invisible Man, Mick Foley came out for the save, and he left a "
        "single Budweiser in the ring.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ECW", "WCW", "TNA", "WWE", "IND"],
        promo_labels={"ECW": "ECW", "WCW": "WCW", "TNA": "TNA &amp; Impact", "WWE": "WWE",
                      "IND": "Independents"},
        stats=[
            ("5&times;", "ECW World titles"),
            ("446",      "Days as champion"),
            ("1&times;", "ECW Tag title"),
            ("1999",     "Hak in WCW"),
            ("2007",     "WrestleMania 23 win"),
            ("2026",     "Last match"),
        ],
        lead=("Thirty-two documented bouts and title changes from 1992 to 2026, a highlight set and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. The High Incident crucifixion is not in the table because it was an angle, "
              "not a match. Two title changes in October 1995 carry the title list's date. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5&times;", "ECW World Heavyweight"),
            ("1&times;", "ECW World Tag Team"),
            ("446",      "Days as world champion"),
            ("2007",     "Hardcore Hall of Fame"),
        ],
        lead=("Five world title reigns in one promotion, spread over eight years. WWE.com counts all "
              "five, including the 1992 reign from before the belt was called a world title."),
        rows=[
            dict(ic="W", name="ECW World Heavyweight Championship", count="5",
                 sub="November 16, 1992, from Don Muraco, 138 days &middot; April 15, 1995, Hostile City "
                     "Showdown, from Shane Douglas, 196 days &middot; December 9, 1995, December to "
                     "Dismember, three-way over Mikey Whipwreck and Steve Austin, 49 days &middot; "
                     "October 5, 1996, Ultimate Jeopardy, pinned Stevie Richards, 63 days &middot; "
                     "January 7, 2001, Guilty as Charged, over Steve Corino and Justin Credible, lost "
                     "to Rhyno minutes later &middot; <b>446 days</b> in all"),
            dict(ic="T", name="ECW World Tag Team Championship", count="1",
                 sub="With 2 Cold Scorpio &middot; October 28, 1995, after Scorpio beat Rocco Rock of "
                     "The Public Enemy title for title &middot; lost December 29, 1995 at Holiday Hell "
                     "when Mikey Whipwreck beat Scorpio &middot; 62 days"),
            dict(ic="KD", name="XPW King of the Deathmatch Championship", count="1",
                 sub="From Supreme at Free Fall, February 2002"),
            dict(ic="10", name="TNA Hard 10 Tournament", count="1",
                 sub="June 2003 &middot; beat Devon Storm, Sonny Siaki and New Jack"),
            dict(ic="IW", name="IWC Heavyweight Championship", count="1",
                 sub="December 8, 2007, from Dennis Gregory"),
            dict(ic="AE", name="AEAW American Heavyweight Championship", count="2",
                 sub="First won January 3, 2008 from Hans Wilkshire, together with the AEAW "
                     "Hardcore Championship (1 reign)"),
            dict(ic="IN", name="Other independent titles", count="4",
                 sub="SSCW Heavyweight, USA Pro United States, UWF Universal Heavyweight and wXw "
                     "Hardcore, one reign each, as listed by Wikipedia without dates"),
            dict(ic="HOF", name="Hardcore Hall of Fame", count="1", sub="Class of 2007"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, a manager, and the crew that came back for One Night Stand.",
        cards=[
            dict(era="ECW &middot; 1994&ndash;1995",
                 name="The Sandman and Woman",
                 members="The Sandman; managed by Woman",
                 desc="Woman became his manager in 1994 and carried a Singapore cane of her own. In "
                      "April 1995 she turned on Shane Douglas at Hostile City Showdown and handed "
                      "Sandman the world title."),
            dict(era="ECW &middot; 1995",
                 name="2 Cold Scorpio and The Sandman",
                 members="2 Cold Scorpio, The Sandman",
                 desc="ECW World Tag Team Champions for 62 days, from October 28 to December 29, "
                      "1995. Scorpio won the belts and chose Sandman as his partner."),
            dict(era="ECW &middot; WWE &middot; 1996&ndash;2019",
                 name="Tommy Dreamer and The Sandman",
                 members="Tommy Dreamer, The Sandman",
                 desc="Opponents in 1994, partners from 1996. They won the Heat Wave 1998 street "
                      "fight with Spike Dudley, lost the One Night Stand 2005 main event, won at "
                      "WrestleMania 23, and teamed again in MLW in 2019."),
            dict(era="TNA &middot; 2002&ndash;2004",
                 name="Team Extreme / Extreme Revolution",
                 members="Raven, The Sandman, Justin Credible, New Jack, Perry Saturn",
                 desc="ECW alumni in TNA. Sandman debuted on February 12, 2003 and won the Hard 10 "
                      "Tournament that June."),
            dict(era="WWE &middot; 2006&ndash;2007",
                 name="The ECW Originals",
                 members="Rob Van Dam, Sabu, Tommy Dreamer, The Sandman",
                 desc="The original ECW names on WWE's ECW brand. They beat the New Breed's Monty "
                      "Brown, Elijah Burke, Matt Striker and Kevin Thorn at WrestleMania 23."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One man, three names, and a cane from 1993 on.",
        cards=[
            dict(mono="MS", era="Tri-State &middot; USWA &middot; ECW &middot; 1989&ndash;1993", name="Mr. Sandman",
                 desc="A surfer with a board and a wetsuit, managed by Peaches. He feuded with Jerry "
                      "Lawler in Memphis and won his first ECW title as Mr. Sandman in 1992."),
            dict(mono="S", era="ECW &middot; 1993&ndash;2001", name="The Sandman",
                 desc="No more &ldquo;Mr.&rdquo; Beer, cigarettes, a Singapore cane and a walk through "
                      "the crowd to &ldquo;Enter Sandman.&rdquo; Five world titles."),
            dict(mono="H", era="WCW &middot; 1999", name="Hak",
                 desc="The WCW name, because ECW owned &ldquo;Sandman.&rdquo; WWE.com calls him "
                      "&ldquo;Hardcore Hak.&rdquo; Wins at Uncensored and the Great American Bash, "
                      "then an injury at Bash at the Beach."),
            dict(mono="EO", era="WWE &middot; 2005&ndash;2007", name="The ECW Original",
                 desc="One Night Stand in 2005, then the ECW brand enforcer who came out of the "
                      "crowd. A WrestleMania 23 win and a short Raw run."),
            dict(mono="HI", era="Independents &middot; 2007&ndash;2026", name="Hardcore Icon",
                 desc="The reunion shows, the indie titles and the last walk at Spring Break X in "
                      "2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Surfer to Hardcore Icon, 1989 to 2026.",
        rows=[
            dict(year="1989", title="Debut as Mr. Sandman",
                 desc="Starts in the Tri-State Wrestling Alliance, managed by his then-wife, Peaches. "
                      "Trained by Larry Winters, Mark Tendler and J.T. Smith."),
            dict(year="1991", title="Memphis",
                 desc="Works the USWA through 1992 and feuds with Jerry Lawler."),
            dict(year="1992", title="ECW, and a first title",
                 desc="Arrives in April as a surfer and beats Don Muraco for the title on November 16."),
            dict(year="1993", title="The cane",
                 desc="Loses the title back to Muraco on April 3, drops the &ldquo;Mr.&rdquo; and "
                      "starts carrying a Singapore cane."),
            dict(year="1994", title="Woman, Cairo, Dreamer",
                 desc="Woman becomes his manager. He feuds with Tommy Cairo, then loses a caning match "
                      "to Tommy Dreamer, who will not beg."),
            dict(year="1995", title="Champion twice more",
                 desc="Takes the title from Shane Douglas on April 15, loses it to Mikey Whipwreck in "
                      "October, wins the tag belts with 2 Cold Scorpio on October 28, and wins the title "
                      "back on December 9 over Whipwreck and Steve Austin."),
            dict(year="1996", title="Raven",
                 desc="Loses the title to Raven on January 27, wins it back on October 5, is crucified "
                      "at High Incident on October 26, and loses it to Raven in barbed wire on December 7."),
            dict(year="1997", title="Barely Legal, then Sabu",
                 desc="Loses the Barely Legal three-way won by Terry Funk on April 13. Rick Rude turns "
                      "on him and Dreamer at Heat Wave on July 19. Sabu burns him in September."),
            dict(year="1998", title="Heat Wave, then WCW",
                 desc="Wins the August 2 Heat Wave street fight over the Dudley Boyz with Dreamer and "
                      "Spike Dudley. Signs with WCW in September."),
            dict(year="1999", title="Hak",
                 desc="Wins at Uncensored on March 14 and the Great American Bash on June 13. Hurt at "
                      "Bash at the Beach on July 11, released in September, back in ECW in October."),
            dict(year="2001", title="Fifth title, for minutes",
                 desc="Wins the title at Guilty as Charged on January 7 and loses it to Rhyno the same "
                      "night."),
            dict(year="2002", title="XPW",
                 desc="Wins the King of the Deathmatch title from Supreme in February."),
            dict(year="2003", title="TNA",
                 desc="Debuts on February 12 against Raven and wins the Hard 10 Tournament in June. "
                      "Leaves in February 2004."),
            dict(year="2005", title="One Night Stand",
                 desc="Loses to Raven at Hardcore Homecoming on June 10, then main-events ECW One "
                      "Night Stand with Dreamer on June 12."),
            dict(year="2006", title="WWE's ECW brand",
                 desc="Canes Eugene at One Night Stand on June 11 and works the new ECW brand as an "
                      "enforcer, feuding with Test and Mike Knox."),
            dict(year="2007", title="WrestleMania, Raw, release",
                 desc="Wins at WrestleMania 23 on April 1, is drafted to Raw in June, loses a Singapore "
                      "Cane on a Pole match to Carlito on July 22, and is released on September 12."),
            dict(year="2010", title="TNA again",
                 desc="Returns at Hardcore Justice on August 8 as part of EV 2.0."),
            dict(year="2019", title="MLW and Impact",
                 desc="Loses with Dreamer in MLW in February and to Killer Kross on June 14."),
            dict(year="2026", title="The last match",
                 desc="Loses to The Invisible Man at GCW Joey Janela&rsquo;s Spring Break X on April "
                      "17. Mick Foley makes the save. He leaves a Budweiser in the ring."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of his feuds lasted years.",
        cards=[
            dict(name="Raven",
                 desc="Took the ECW title from him on January 27, 1996 and again in barbed wire on "
                      "December 7, 1996. In between he turned Sandman's wife and son against him and "
                      "staged the High Incident crucifixion. They met again in WCW in 1999, TNA in "
                      "2003 and Hardcore Homecoming in 2005."),
            dict(name="Tommy Dreamer",
                 desc="Beat him in a 1994 caning match without begging, then became his longest "
                      "partner: Heat Wave 1998, One Night Stand 2005, WrestleMania 23."),
            dict(name="Sabu",
                 desc="Burned him at As Good as It Gets in 1997 and lost the first Stairway to Hell "
                      "match to him. They kept meeting through a 2016 cage match."),
            dict(name="Cactus Jack", slug="mick-foley",
                 desc="Barbed wire matches in 1995. Thirty-one years later, Mick Foley came out to "
                      "save him in his final match."),
            dict(name="Shane Douglas",
                 desc="Lost the world title to him at Hostile City Showdown on April 15, 1995, when "
                      "Woman turned on Douglas."),
            dict(name="Rhyno",
                 desc="Beat him at Hardcore Heaven and Heat Wave in 2000, then took the title from him "
                      "minutes after he won it at Guilty as Charged 2001."),
            dict(name="The Dudley Boyz",
                 desc="Lost the Heat Wave 1998 street fight to Sandman, Dreamer and Spike Dudley. "
                      "Won the One Night Stand 2005 main event."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Games, books and the WWE catalog.",
        rows=[
            dict(when="Game", title="ECW Anarchy Rulz", kind="Game",
                 desc="One of the ECW-licensed video games."),
            dict(when="Game", title="Backyard Wrestling 2: There Goes the Neighborhood", kind="Game",
                 desc="Playable character."),
            dict(when="Game", title="WWE SmackDown vs. Raw 2008", kind="Game",
                 desc="On the roster during his WWE run."),
            dict(when="Game", title="WWE 2K24 and WWE 2K25", kind="Game",
                 desc="A DLC character in 2K24 and on the 2K25 roster."),
            dict(when="Books", title="The Rise &amp; Fall of ECW", kind="Book",
                 desc="Thom Loverro's history of the promotion covers him."),
            dict(when="2005", title="ECW One Night Stand", kind="Event",
                 desc="The WWE reunion where he walked to the full song through the Hammerstein "
                      "Ballroom crowd."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("5",   "ECW world title reigns"),
            ("446", "Days as champion"),
            ("37",  "Years, debut to last match"),
        ],
        rows=[
            dict(name="Most ECW World Heavyweight Championship reigns",
                 sub="Five, from November 16, 1992 to January 7, 2001."),
            dict(name="First three-time ECW champion",
                 sub="December 9, 1995, December to Dismember, as WWE.com puts it."),
            dict(name="Won the first Stairway to Hell match",
                 sub="Pinned Sabu with a cane, 1997."),
            dict(name="Headlined ECW One Night Stand",
                 sub="June 12, 2005, with Tommy Dreamer against the Dudley Boyz."),
            dict(name="WrestleMania 23 winner",
                 sub="April 1, 2007, eight-man tag with Rob Van Dam, Sabu and Tommy Dreamer."),
            dict(name="Won the TNA Hard 10 Tournament",
                 sub="June 2003."),
            dict(name="Hardcore Hall of Fame",
                 sub="Class of 2007."),
            dict(name="Thirty-seven years in the ring",
                 sub="1989 debut to April 17, 2026, by year count."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 446-day "
                  "total adds the five reign lengths in Wikipedia's title list."),
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="ECW &middot; through the crowd",
        track="Enter Sandman",
        artist="Metallica",
        meta="Metallica (1991) &middot; single July 29, 1991 &middot; Elektra &middot; 5:31",
        note=("He walked to it through the crowd, beer in hand, for his whole ECW run and on the "
              "independents. At ECW One Night Stand in 2005 it played in full and the Hammerstein "
              "Ballroom sang along. James Hetfield, Lars Ulrich and Kirk Hammett wrote it. In WCW, "
              "as Hak, he could not use the Sandman name."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Wikipedia", sub="The song, and his use of it",
                 href="https://en.wikipedia.org/wiki/Enter_Sandman"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Enter%20Sandman%20Metallica"),
            dict(svc="YouTube", sub="Search the entrance",
                 href="https://www.youtube.com/results?search_query=The+Sandman+ECW+entrance+Enter+Sandman"),
        ],
        lineage=[
            dict(date="ECW", title="Enter Sandman", who="Metallica &middot; ECW, through the crowd"),
            dict(date="2005", title="Played in full", who="WWE &middot; ECW One Night Stand, Hammerstein Ballroom"),
            dict(date="2007&ndash;26", title="Enter Sandman", who="Independents"),
        ],
        foot=('Sources: <a href="https://en.wikipedia.org/wiki/Enter_Sandman" target="_blank" '
              'rel="noopener">Wikipedia, Enter Sandman</a>, '
              '<a href="https://en.wikipedia.org/wiki/ECW_One_Night_Stand_(2005)" target="_blank" '
              'rel="noopener">Wikipedia, ECW One Night Stand (2005)</a>.'),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/sandman"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/The_Sandman_(wrestler)"),
        dict(k="Wikipedia", v="ECW World Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="ECW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="ECW One Night Stand (2005)",
             href="https://en.wikipedia.org/wiki/ECW_One_Night_Stand_(2005)"),
        dict(k="Wrestling Recaps", v="Why Hak fizzled in WCW",
             href="https://wrestlingrecaps.com/2016/01/18/why-did-hak-fizzle-in-wcw/"),
        dict(k="POST Wrestling", v="Spring Break X: the final match, April 17, 2026",
             href="https://www.postwrestling.com/?p=133529"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/the-sandman.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was The Sandman ECW World Heavyweight Champion?",
            a="Five, the most in the title's history: November 16, 1992 (from Don Muraco), April 15, "
              "1995 (from Shane Douglas), December 9, 1995 (three-way over Mikey Whipwreck and Steve "
              "Austin), October 5, 1996 (pinning Stevie Richards), and January 7, 2001 at Guilty as "
              "Charged. The five reigns add up to 446 days.",
            q_ld="How many times was The Sandman ECW World Heavyweight Champion?",
            a_ld="The Sandman won the ECW World Heavyweight Championship five times, a record for the "
                 "title: November 16, 1992, April 15, 1995, December 9, 1995, October 5, 1996, and "
                 "January 7, 2001. His reigns total 446 days."),
        dict(
            q="Who beat The Sandman for the title at Guilty as Charged 2001?",
            a="Rhyno. Sandman won the title in a tables, ladders, chairs and canes three-way over "
              "Steve Corino and Justin Credible on January 7, 2001, and Rhyno beat him in an impromptu "
              "match of about a minute later that night.",
            q_ld="Who beat The Sandman at ECW Guilty as Charged 2001?",
            a_ld="Rhyno beat The Sandman for the ECW World Heavyweight Championship on January 7, 2001 "
                 "at Guilty as Charged, minutes after The Sandman won it in a three-way over Steve "
                 "Corino and Justin Credible."),
        dict(
            q="What is The Sandman's entrance music?",
            a="Metallica's &ldquo;Enter Sandman,&rdquo; from the 1991 album Metallica. He used it "
              "throughout his ECW run and on the independents, walking through the crowd with a beer "
              "and his Singapore cane.",
            q_ld="What is The Sandman's entrance music?",
            a_ld="The Sandman walked to the ring through the crowd to Metallica's Enter Sandman, a song "
                 "from the band's 1991 album Metallica. He used it throughout his ECW career and on "
                 "the independent circuit."),
        dict(
            q="Why was The Sandman called Hak in WCW?",
            a="ECW owned the Sandman trademark. WCW signed him in September 1998 and he wrestled as "
              "Hak in 1999, beating Bam Bam Bigelow and Raven at Uncensored on March 14 and Brian "
              "Knobbs at the Great American Bash on June 13. WCW released him in September 1999.",
            q_ld="Why was The Sandman called Hak in WCW?",
            a_ld="The Sandman wrestled as Hak in WCW in 1999 because ECW owned the trademark on the "
                 "Sandman name. He signed with WCW in September 1998 and was released in September "
                 "1999."),
        dict(
            q="What happened between Raven and The Sandman?",
            a="Raven beat him for the ECW title on January 27, 1996, turned his wife Lori and son "
              "Tyler against him, and at High Incident on October 26, 1996 had Stevie Richards and "
              "The Blue Meanie crucify him. Raven took the title from him again in a barbed wire "
              "match on December 7, 1996.",
            q_ld="What was the Raven and Sandman feud in ECW?",
            a_ld="Raven and The Sandman feuded in ECW from late 1995 to 1997. Raven won the ECW World "
                 "Heavyweight Championship from The Sandman twice in 1996, brought The Sandman's wife "
                 "and son into the storyline, and staged a crucifixion angle at High Incident on "
                 "October 26, 1996."),
        dict(
            q="Did The Sandman hold the ECW tag team titles?",
            a="Once, with 2 Cold Scorpio. Scorpio beat Rocco Rock of The Public Enemy title for title "
              "on October 28, 1995 and chose Sandman as his partner. They lost the belts on December "
              "29, 1995 after 62 days.",
            q_ld="Did The Sandman win the ECW World Tag Team Championship?",
            a_ld="Yes. The Sandman held the ECW World Tag Team Championship once, with 2 Cold Scorpio, "
                 "from October 28 to December 29, 1995, a reign of 62 days."),
        dict(
            q="Did The Sandman wrestle at ECW One Night Stand?",
            a="Yes. He and Tommy Dreamer lost the main event to the Dudley Boyz on June 12, 2005, at "
              "the Hammerstein Ballroom, after Bubba Ray powerbombed Dreamer through a flaming table. "
              "At the 2006 show he caned Eugene.",
            q_ld="Did The Sandman wrestle at ECW One Night Stand 2005?",
            a_ld="Yes. The Sandman and Tommy Dreamer lost to the Dudley Boyz in the main event of ECW "
                 "One Night Stand on June 12, 2005 at the Hammerstein Ballroom in New York."),
        dict(
            q="When did The Sandman leave WWE?",
            a="WWE released him on September 12, 2007, two days after his last match, a "
              "disqualification win over Santino Marella on Raw. His biggest WWE win was the eight-man "
              "tag at WrestleMania 23 on April 1, 2007.",
            q_ld="When was The Sandman released by WWE?",
            a_ld="WWE released The Sandman on September 12, 2007. He had wrestled on WWE's ECW brand "
                 "from 2006, won an eight-man tag at WrestleMania 23, and moved to Raw in June 2007."),
        dict(
            q="Is The Sandman retired?",
            a="Yes. His final match was on April 17, 2026 at GCW Joey Janela's Spring Break X, a loss "
              "to The Invisible Man. Mick Foley came out for the save, and Sandman left a single "
              "Budweiser in the ring. He had announced a retirement once before, in October 2008, "
              "and came back.",
            q_ld="Is The Sandman retired from wrestling?",
            a_ld="Yes. The Sandman wrestled his final match on April 17, 2026 at GCW Joey Janela's "
                 "Spring Break X, losing to The Invisible Man. Mick Foley appeared during the match."),
        dict(
            q="What was The Sandman's finishing move?",
            a="The White Russian legsweep. His real weapon was the Singapore cane, which he carried "
              "from 1993 on Paul Heyman's suggestion.",
            q_ld="What was The Sandman's finishing move?",
            a_ld="The Sandman's finishing move was the White Russian legsweep. He was also known for "
                 "the Singapore cane."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="James Fullington"),
        dict(label="Born", value="June 16, 1963",
             sub="Philadelphia, Pennsylvania &middot; age 63"),
        dict(label="Billed from", value="Philadelphia", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="193 cm, as billed by WWE.com and Wikipedia"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Larry Winters &middot; Mark Tendler &middot; J.T. Smith",
             sub="and the Tri-State Wrestling Academy"),
        dict(label="Debut", value="1989", sub="Tri-State Wrestling Alliance, as Mr. Sandman"),
        dict(label="Last match", value="April 17, 2026",
             sub="L to The Invisible Man, GCW Spring Break X, 20:46"),
        dict(label="Finisher", value="White Russian legsweep"),
        dict(label="Weapon", value="Singapore cane", sub="from 1993, Paul Heyman's suggestion"),
        dict(label="Entrance", value="Enter Sandman", sub="Metallica, through the crowd"),
        dict(label="Also known as", value="Mr. Sandman &middot; Hak &middot; Hardcore Icon"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-06-16",
    bornplace="Philadelphia, Pennsylvania, United States",
    nationality="United States",
    height_cm=193,
    weight_kg=109,
    ld=dict(
        alternateName=["James Fullington", "Jim Fullington", "Mr. Sandman", "Hak", "Hardcore Hak",
                       "Hardcore Icon"],
        award=["ECW World Heavyweight Championship (5 reigns, 1992-2001)",
               "ECW World Tag Team Championship (1 reign, with 2 Cold Scorpio, 1995)",
               "XPW King of the Deathmatch Championship (1 reign, 2002)",
               "TNA Hard 10 Tournament (2003)",
               "IWC Heavyweight Championship (1 reign, 2007)",
               "AEAW American Heavyweight Championship (2 reigns)",
               "AEAW Hardcore Championship (1 reign)",
               "Hardcore Hall of Fame (Class of 2007)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "Hardcore wrestling",
                    "WCW", "WWE", "TNA"],
        description="The Sandman (James Fullington) is an American retired professional wrestler from "
                    "Philadelphia, known as the Hardcore Icon of Extreme Championship Wrestling. He "
                    "won the ECW World Heavyweight Championship five times, a record, and the ECW "
                    "World Tag Team Championship with 2 Cold Scorpio. He wrestled in WCW as Hak in "
                    "1999, for TNA, and for WWE from 2005 to 2007, including ECW One Night Stand and "
                    "WrestleMania 23. He walked to the ring through the crowd to Metallica's Enter "
                    "Sandman with a Singapore cane. His final match was on April 17, 2026.",
        sameAs=["https://en.wikipedia.org/wiki/The_Sandman_(wrestler)",
                "https://www.wwe.com/superstars/sandman"],
    ),
)
