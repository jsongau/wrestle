# -*- coding: utf-8 -*-
"""Diamond Dallas Page - dossier data.

Compiled November 9, 2026 from data/diamond-dallas-page.md (every fact there carries a URL).
Sources: Wikipedia (biography, the WCW World, US, tag and European title lists, and the event
page for every dated PPV row), WWE.com profile and its Savage rivalry feature, wrestlingrecaps
(Nitro January 13, 1997; SmackDown August 9, 2001), CBS Sports (AEW, January 15, 2020),
Wrestling Inc, Fightful, Cultaholic, Sports Illustrated, POST Wrestling, Sportskeeda,
Wrestling-Online and Bleacher Report.

He is retired from the ring. Status lines describe what was verified as of November 9, 2026:
last match January 15, 2020 (AEW); WWE Legends deal since October 2024; inducted Lex Luger in
April 2025; AFib and cardioversion in August 2025; reported in June 2026 as discussed for a
one-off WWE TV spot that had not happened by November 9. Nothing else is implied.

Deliberate omissions:
  * No Signature section. No star rating for any of his matches was verified. The old page's
    five-star Savage rating and four-star Hogan card had no source.
  * No walk-out theme band. Wikipedia names his WCW music ("Self High-Five") but no official
    streaming link was verified, and the band's fallback IS the links. The theme is in the tape.
  * No career win-loss total. Cagematch is JS-gated and no total is published elsewhere.
  * slot5 is "factions": the Diamond Mine, the Jersey Triad, The Insiders and the 2001 Alliance.
  * Rows with no verified opponent (Starrcade 1991, WrestleMania 32 battle royal) are left out
    and appear in the timeline instead.
  * Curt Hennig rows use opponent_html so they link to /wrestlers/mr-perfect/ (the auto-linker
    knows him only as Mr. Perfect).
  * The old page's errors (a 74-36 record, invented finish percentages, "champion by 42", a
    Sgt. Slaughter training credit, a Fall Brawl 1998 US title loss, a Judgment Day 2001 debut
    match, tag reigns dated 1996-99, Scott Hall moving in during 2012) are removed; see the .md.
"""

HENNIG = '<a class="opp-link" href="/wrestlers/mr-perfect/">Curt Hennig</a>'

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="L", date="1991-08-22", promo="WCW", landmark=True,
         event="WCW house show, Jacksonville", opponent="Tom Zenk",
         stip="In-ring debut at age 35. About 90 seconds", title=""),
    dict(result="W", date="1995-09-17", promo="WCW", landmark=True,
         event="Fall Brawl, Asheville", opponent="The Renegade",
         stip="Maxx Muscle held Renegade's leg. Diamond Cutter. His first title",
         title="WCW World Television Championship"),
    dict(result="L", date="1995-10-29", promo="WCW",
         event="Halloween Havoc, Detroit", opponent="Johnny B. Badd",
         stip="A fake Badd distracted him from the entrance, 17:01",
         title="WCW World Television Championship"),
    dict(result="W", date="1996-05-19", promo="WCW", type="tag",
         event="Slamboree, Baton Rouge", opponent="The Barbarian and the Battlebowl field",
         stip="Battlebowl battle royal, 9:33. Lord of the Ring. The title shot was revoked the next night",
         title=""),
    dict(result="L", date="1996-12-29", promo="WCW", landmark=True,
         event="Starrcade, Nashville", opponent="Eddie Guerrero",
         stip="Tournament final. Scott Hall's Outsider's Edge, then a frog splash, 15:20",
         title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1997-04-06", promo="WCW", landmark=True,
         event="Spring Stampede, Tupelo", opponent="Randy Savage",
         stip="No disqualification, 15:38. His first PPV main event", title=""),
    dict(result="L", date="1997-06-15", promo="WCW",
         event="The Great American Bash, Moline", opponent="Randy Savage",
         stip="Falls count anywhere. Hall's Outsider's Edge, then the elbow, 16:56", title=""),
    dict(result="L", date="1997-07-13", promo="WCW", type="tag",
         event="Bash at the Beach, Daytona Beach", opponent="Randy Savage & Scott Hall",
         stip="Partnered with Curt Hennig, who hit Page and walked out, 9:35", title=""),
    dict(result="L", date="1997-08-09", promo="WCW",
         event="Road Wild, Sturgis", opponent=HENNIG, opponent_html=True,
         stip="Singles, 9:41", title=""),
    dict(result="L", date="1997-10-26", promo="WCW", landmark=True,
         event="Halloween Havoc, Las Vegas", opponent="Randy Savage",
         stip="Las Vegas Sudden Death (last man standing). Hogan, dressed as Sting, hit him with a bat, 18:07",
         title=""),
    dict(result="W", date="1997-12-28", promo="WCW", landmark=True,
         event="Starrcade, Washington, D.C.", opponent=HENNIG, opponent_html=True,
         stip="Replaced the injured Ric Flair. Diamond Cutter, 10:52",
         title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1998-03-15", promo="WCW", type="tag",
         event="Uncensored, Mobile", opponent="Raven & Chris Benoit",
         stip="Triangle match. Diamond Cutter on Raven through a table, 15:53",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1998-04-19", promo="WCW",
         event="Spring Stampede, Denver", opponent="Raven",
         stip="Raven's Rules, 11:52", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1998-07-12", promo="WCW", type="tag",
         event="Bash at the Beach, San Diego", opponent="Hollywood Hogan & Dennis Rodman",
         stip="Partnered with NBA star Karl Malone, 23:47", title=""),
    dict(result="W", date="1998-08-08", promo="WCW", type="tag",
         event="Road Wild, Sturgis", opponent="Hollywood Hogan & Eric Bischoff",
         stip="Partnered with Jay Leno. Kevin Eubanks hit Bischoff with a Diamond Cutter, 14:31",
         title=""),
    dict(result="W", date="1998-09-13", promo="WCW", type="tag", landmark=True,
         event="Fall Brawl, Winston-Salem", opponent="nWo Hollywood & nWo Wolfpac",
         stip="WarGames, with Roddy Piper and The Warrior. Page pinned Stevie Ray and earned a title shot",
         title=""),
    dict(result="L", date="1998-10-25", promo="WCW", landmark=True,
         event="Halloween Havoc, Las Vegas", opponent="Goldberg",
         stip="Jackhammer, 10:29. Many PPV feeds cut out first; Nitro aired it free the next night",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1998-10-26", promo="WCW",
         event="Nitro, Phoenix", opponent="Bret Hart",
         stip="Singles", title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1998-11-22", promo="WCW",
         event="World War 3, Auburn Hills", opponent="Bret Hart",
         stip="Title defense, 18:31", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1998-11-30", promo="WCW",
         event="Nitro, Chattanooga", opponent="Bret Hart",
         stip="No disqualification", title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1999-04-11", promo="WCW", type="tag", landmark=True,
         event="Spring Stampede, Tacoma", opponent="Ric Flair, Hollywood Hogan & Sting",
         stip="Four corners. Randy Savage was guest referee, 17:27. First world title, age 43",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1999-04-26", promo="WCW", type="tag",
         event="Nitro, Fargo", opponent="Sting, Goldberg & Kevin Nash",
         stip="Sting took the title from him earlier that night. Page won it back in a four corners, pinning Nash",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1999-05-09", promo="WCW", landmark=True,
         event="Slamboree, St. Louis", opponent="Kevin Nash",
         stip="Restarted as no disqualification after Savage interfered. Jackknife Powerbomb, 18:23",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1999-05-31", promo="WCW", type="tag",
         event="Nitro, Houston", opponent="Perry Saturn & Chris Kanyon",
         stip="With Bam Bam Bigelow. Kanyon subbed for Raven", title="WCW World Tag Team Championship"),
    dict(result="W", date="1999-06-13", promo="WCW", type="tag",
         event="The Great American Bash, Baltimore", opponent="Chris Benoit & Perry Saturn",
         stip="With Kanyon as the Jersey Triad, 19:13", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-04-24", promo="WCW", landmark=True,
         event="Nitro, Rochester", opponent="Jeff Jarrett",
         stip="Steel cage. His third world title", title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-04-26", promo="WCW", type="tag", landmark=True,
         event="Thunder, Syracuse", opponent="Jeff Jarrett & Eric Bischoff",
         stip="With actor David Arquette. Whoever scored the pin took the title; Arquette pinned Bischoff",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-05-07", promo="WCW", type="tag",
         event="Slamboree, Kansas City", opponent="Jeff Jarrett & David Arquette",
         stip="Triple Cage. Arquette hit Page with a guitar on the roof, 15:29",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-11-26", promo="WCW", type="tag",
         event="Mayhem, Milwaukee", opponent="The Perfect Event",
         stip="With Kevin Nash as The Insiders, 14:55", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-12-17", promo="WCW", type="tag",
         event="Starrcade, Washington, D.C.", opponent="The Perfect Event",
         stip="The Insiders, 12:04", title="WCW World Tag Team Championship"),
    dict(result="L", date="2001-01-14", promo="WCW", type="tag",
         event="Sin, Indianapolis", opponent="Sean O'Haire & Chuck Palumbo",
         stip="The Insiders. Seanton Bomb on Nash", title="WCW World Tag Team Championship"),
    dict(result="W", date="2001-07-22", promo="WWF", type="tag", landmark=True,
         event="InVasion, Cleveland",
         opponent="Stone Cold Steve Austin, Kurt Angle, The Undertaker, Kane & Chris Jericho",
         stip="Ten-man no DQ for Team WCW/ECW. His WWF PPV debut. Austin turned on Team WWF",
         title=""),
    dict(result="W", date="2001-08-09", promo="WWF", type="tag",
         event="SmackDown, Los Angeles", opponent="The APA",
         stip="With Kanyon", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-08-19", promo="WWF", type="tag", landmark=True,
         event="SummerSlam, San Jose", opponent="The Undertaker & Kane",
         stip="Winners-take-all steel cage with Kanyon. Last Ride, 10:17",
         title="WWF and WCW Tag Team Championships"),
    dict(result="L", date="2001-11-03", promo="WWF",
         event="Rebellion, Manchester", opponent="Big Show",
         stip="His return from injury. Single source (Wikipedia)", title=""),
    dict(result="W", date="2002-01-29", promo="WWF", landmark=True,
         event="SmackDown, Norfolk", opponent="Christian",
         stip="Taped January 29, aired January 31", title="WWF European Championship"),
    dict(result="W", date="2002-03-17", promo="WWF", landmark=True,
         event="WrestleMania X8, Toronto", opponent="Christian",
         stip="Diamond Cutter, 6:10", title="WWF European Championship"),
    dict(result="L", date="2002-03-19", promo="WWF",
         event="SmackDown, Ottawa", opponent="William Regal",
         stip="Taped March 19, aired March 21", title="WWF European Championship"),
    dict(result="W", date="2004-12-05", promo="TNA",
         event="Turning Point, Orlando", opponent="Raven",
         stip="Singles", title=""),
    dict(result="L", date="2005-03-13", promo="TNA", landmark=True,
         event="Destination X, Orlando", opponent="Jeff Jarrett",
         stip="Ringside Revenge. Monty Brown's Pounce, 21:40", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2015-01-25", promo="WWE", type="tag",
         event="Royal Rumble, Philadelphia", opponent="Rusev and the Rumble field",
         stip="Royal Rumble match, entrant 14. Eliminated by Rusev after 2:28", title=""),
    dict(result="L", date="2020-01-15", promo="AEW", type="tag", landmark=True,
         event="Dynamite: Bash at the Beach, Coral Gables", opponent="MJF, The Butcher & The Blade",
         stip="With Dustin Rhodes and QT Marshall. MJF rolled up Marshall. His last match", title=""),
]

DATA = dict(
    slug="diamond-dallas-page",
    name="Diamond Dallas Page",
    realname="Page Joseph Falkinburg Jr.",
    epithet="The Diamond Cutter",
    hook="Record & Legacy",
    art="diamond-dallas-page",

    meta_desc=("Diamond Dallas Page: a manager who debuted in the ring at 35, turned down the nWo, "
               "feuded with Randy Savage, won three WCW World titles, built DDP Yoga, helped Jake "
               "Roberts and Scott Hall recover, and entered the WWE Hall of Fame in 2017."),
    og_desc=("Debut at 35, world champion at 43. The Diamond Cutter on Scott Hall, the Savage feud, "
             "three WCW titles, Ready to Rumble, DDP Yoga. Every row sourced."),
    tw_desc="DDP: debut at 35, three WCW World titles, the Savage feud, DDP Yoga, Hall of Fame 2017.",

    # ---------------------------------------------------------------- identity bar
    debut_label="DEBUT",
    debut_year="1991",
    height_imp="6&#8242;5&#8243;",
    weight_lb="248",
    world_titles="3",
    vitals_tagline="Debut at 35",
    support_note="Watch &middot; Yoga &middot; Profile",
    sp_items=[
        dict(ic="DDP", title="Official site", sub="Diamond Dallas Page and DDP Yoga",
             tag="Visit", href="https://www.diamonddallaspage.com/"),
        dict(ic="WS", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com Hall of Fame profile", tag="Visit",
             charity=True, href="https://www.wwe.com/superstars/ddp"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2017 &middot; 3&times; WCW World Champion &middot; in-ring debut at 35",
    hero_tag="The Jersey Shore (billed) &middot; <em>AWA &middot; WCW &middot; WWF &middot; TNA &middot; AEW &middot; 1988&ndash;2020</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; on a WWE Legends deal since October 2024; reported in June 2026 as discussed "
              "for a one-off WWE TV spot; runs DDP Yoga"),
    hstats=[
        dict(value="3",    x=True,  label="WCW World Titles"),
        dict(value="35",   x=False, label="Age at In-Ring Debut"),
        dict(value="43",   x=False, label="Age at First World Title"),
        dict(value="2017", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the manager's corner to three WCW World titles and the Hall of Fame",
    vlabel="Debut 1991 &middot; Point Pleasant, New Jersey",
    mono="DDP",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Diamond Dallas Page</b> started wrestling when most wrestlers start planning their exit. "
        "He spent the late 1980s as a manager, then lost his first WCW match to Tom Zenk in about 90 "
        "seconds on August 22, 1991. He was 35. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">43</span>'
        '<span class="pull-cap">his age when he won the WCW World title, April 11, 1999</span></span>'
        "On April 11, 1999, at age 43, he won the WCW World Heavyweight Championship in a four corners "
        "match over Ric Flair, Hollywood Hogan and Sting. He held that title three times, the United "
        "States title twice and the WCW tag titles four times. He then built DDP Yoga, took in Jake "
        "Roberts and Scott Hall when both were at their lowest, and entered the WWE Hall of Fame in 2017.",

        "The old version of this page got several things wrong, and they are fixed here. The 74-36 "
        "record and the finish percentages had no source and are gone. He was 43 when he first won the "
        "WCW title, not 42. His first title was the WCW Television Championship in 1995, not the US "
        "title in 1997. His four WCW tag reigns came in 1999 and 2000, not 1996 to 1999. At Fall Brawl "
        "1998 he won the WarGames match; he did not lose the US title to Goldberg. He had no Judgment "
        "Day 2001 match with The Undertaker, because his WWF debut came a month later. Scott Hall moved "
        "in with him in 2013, not 2012. No source supports the Sgt. Slaughter training credit or the "
        "star ratings the old page showed.",

        "He was born Page Joseph Falkinburg Jr. on April 5, 1956, in Point Pleasant, New Jersey. In 1988 "
        "he managed Badd Company to the AWA tag titles. At WrestleMania VI in 1990 he drove The Honky "
        "Tonk Man and Greg Valentine to the ring in a pink Cadillac. In WCW he managed The Fabulous "
        "Freebirds and then the Diamond Mine, where Scott Hall was The Diamond Studd and Kevin Nash was "
        "Vinnie Vegas. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1993</span>'
        '<span class="pull-cap">returned to WCW after training with Jake Roberts, December 19</span></span>'
        "A torn rotator cuff got him cut in 1992. He trained with Jake Roberts and came back on December "
        "19, 1993. He learned the Diamond Cutter from John Laurinaitis, whose Ace Crusher it was, and won "
        "the TV title with it at Fall Brawl 1995.",

        "On Nitro on January 13, 1997, Hall and Nash handed him an nWo shirt. He put it on, shook Hall's "
        "hand and hit him with a Diamond Cutter. That made him the nWo's top target and set up his feud "
        "with Randy Savage, who exposed Page's marriage to his valet Kimberly at Uncensored. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15:38</span>'
        '<span class="pull-cap">his No DQ win over Savage, Spring Stampede 1997, his first PPV main event</span></span>'
        "Page beat Savage in his first PPV main event at Spring Stampede 1997, and PWI named it the Feud "
        "of the Year. He took the US title from Curt Hennig at Starrcade 1997, traded it with Bret Hart in "
        "1998, and lost a world title shot to Goldberg at Halloween Havoc 1998.",

        "His third world title, on April 24, 2000, lasted two days. On Thunder, actor David Arquette, "
        "promoting the film Ready to Rumble, pinned Eric Bischoff in a tag match where the pin took the "
        "title. The WWF debuted Page in June 2001 as the stalker of The Undertaker's wife, and he won the "
        "European title at WrestleMania X8 before a neck injury ended his full-time career in 2002. DDP "
        "Yoga went online in 2012. Roberts moved in that October and Hall followed in February 2013. "
        "Eric Bischoff inducted Page into the Hall of Fame on March 31, 2017. His last match was on AEW "
        "Dynamite on January 15, 2020. He signed a WWE Legends deal in October 2024.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "WWF", "TNA", "WWE", "AEW"],
        promo_labels={"WCW": "WCW", "WWF": "WWF", "TNA": "TNA", "WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("3&times;", "WCW World title reigns"),
            ("2&times;", "WCW US title reigns"),
            ("4&times;", "WCW tag reigns"),
            ("1995",     "First title"),
            ("2002",     "Last full-time year"),
            ("2020",     "Last match"),
        ],
        lead=("Forty-two documented bouts, from his 1991 debut loss to his last match on AEW Dynamite "
              "in 2020. This is a highlight set, not a career count, and no win&ndash;loss total is "
              "shown because none could be verified. Every title change he was part of is here, along "
              "with every PPV match of the Savage feud. Dates come from title histories and event "
              "pages; where a taping date and an air date differ, the row says so. Filter by promotion "
              "or match type, sort any column, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "WCW World Heavyweight"),
            ("2&times;", "WCW United States"),
            ("4&times;", "WCW World Tag Team"),
            ("2017",     "WWE Hall of Fame"),
        ],
        lead=("Every belt he held came after he turned 39. Counts and day totals follow the Wikipedia "
              "title lists. Where WWE recognizes a different length, the row says so."),
        rows=[
            dict(ic="WCW", name="WCW World Heavyweight Championship", count="3",
                 sub="April 11, 1999, Spring Stampede, Tacoma, four corners (15 days) &middot; April 26, "
                     "1999, Nitro, Fargo, regained the same night Sting took it (13 days; WWE says 14), lost "
                     "to Kevin Nash at Slamboree &middot; April 24, 2000, Nitro, Rochester, steel cage over "
                     "Jeff Jarrett, lost two days later when David Arquette scored the pin on Thunder"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="2",
                 sub="December 28, 1997, Starrcade, from Curt Hennig (112 days), lost to Raven at Spring "
                     "Stampede 1998 &middot; October 26, 1998, Nitro, Phoenix, from Bret Hart (35 days), "
                     "lost back to Hart November 30 in a no DQ match"),
            dict(ic="TAG", name="WCW World Tag Team Championship", count="4",
                 sub="With Bam Bam Bigelow, May 31, 1999 &middot; with Chris Kanyon as the Jersey Triad, "
                     "June 13, 1999, The Great American Bash (62 days) &middot; with Kevin Nash as The "
                     "Insiders, November 26, 2000, Mayhem, and December 17, 2000, Starrcade"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="September 17, 1995, Fall Brawl, from The Renegade &middot; lost to Johnny B. Badd "
                     "at Halloween Havoc, October 29, 1995"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="January 29, 2002, from Christian (aired January 31) &middot; defended against "
                     "Christian at WrestleMania X8 &middot; lost to William Regal March 19, 2002 (49 days; "
                     "WWE says 48)"),
            dict(ic="WWF", name="WWF Tag Team Championship", count="1",
                 sub="With Kanyon, August 9, 2001 SmackDown, from the APA &middot; lost to The Undertaker "
                     "and Kane in the SummerSlam 2001 cage"),
            dict(ic="LR", name="Lord of the Ring (WCW, 1996)", count="1",
                 sub="Won the Slamboree Battlebowl on May 19, 1996. The promised world title shot was "
                     "revoked the next night"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="The groups he ran, joined, and refused.",
        cards=[
            dict(era="AWA &middot; 1988", name="Badd Company and the Diamond Exchange",
                 members="Paul Diamond, Pat Tanaka, Curt Hennig, Madusa",
                 desc="As a manager he took Badd Company to the AWA tag titles on March 19, 1988."),
            dict(era="WCW &middot; 1991&ndash;92", name="The Diamond Mine",
                 members="The Diamond Studd, Vinnie Vegas",
                 desc="His stable, where Scott Hall and Kevin Nash first teamed. They later became The "
                      "Outsiders and tried to recruit him."),
            dict(era="WCW &middot; 1999", name="The Jersey Triad",
                 members="Bam Bam Bigelow, Chris Kanyon",
                 desc="Three New Jersey men who held the WCW tag titles under the Freebird Rule from June "
                      "13, 1999 for 62 days."),
            dict(era="WCW &middot; 2000&ndash;01", name="The Insiders",
                 members="Kevin Nash",
                 desc="Won the WCW tag titles at Mayhem and again at Starrcade 2000, and lost them at Sin "
                      "in January 2001."),
            dict(era="WWF &middot; 2001", name="The Alliance",
                 members="Booker T, Rhyno, The Dudley Boyz",
                 desc="Team WCW/ECW beat Team WWF in the InVasion main event on July 22, 2001."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A manager, a heel, a hero, a stalker and a life coach.",
        cards=[
            dict(mono="MG", era="1988&ndash;91", name="The manager",
                 desc="Gold chains and a big mouth in the AWA and WCW, managing Badd Company, the "
                      "Freebirds and the Diamond Mine."),
            dict(mono="DD", era="WCW &middot; 1994&ndash;96", name="Diamond Dallas Page",
                 desc="A flashy heel with Kimberly and the bodyguard Max Muscle. The Diamond Cutter "
                      "became his finish and won him the TV title."),
            dict(mono="DC", era="WCW &middot; 1997&ndash;98", name="The nWo's top target",
                 desc="Turned the nWo down on Nitro on January 13, 1997. The crowd adopted him. One "
                      "night in July 1997 he even wrestled as La Parka to get to Savage."),
            dict(mono="CH", era="WCW &middot; 1999", name="The champion heel",
                 desc="Took a chair to Goldberg's leg on April 19, 1999, a week after his first world "
                      "title, and ran with Bigelow and Kanyon."),
            dict(mono="ST", era="WWF &middot; 2001", name="The stalker",
                 desc="Revealed on Raw on June 18, 2001 as the man filming Sara, The Undertaker's wife. "
                      "The Wrestling Observer voted it Worst Gimmick of 2001."),
            dict(mono="PS", era="WWF &middot; 2001&ndash;02", name="The positive guy",
                 desc="A motivational speaker: \"That's not a bad thing... that's... a good thing.\""),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a manager's suit in 1988 to a Legends deal in 2024.",
        rows=[
            dict(year="1988", title="Manager", desc="Takes Badd Company to the AWA tag titles on March 19."),
            dict(year="1990", title="WrestleMania VI cameo", desc="Drives The Honky Tonk Man and Greg Valentine to the ring in a pink Cadillac."),
            dict(year="1991", title="Debut at 35", desc="Manages the Freebirds and the Diamond Mine in WCW, then loses his first match to Tom Zenk on August 22. First PPV match at Starrcade in December."),
            dict(year="1992", title="Cut", desc="A torn rotator cuff and a release under Bill Watts."),
            dict(year="1993", title="Back with Jake", desc="Trains with Jake Roberts and returns on The Main Event on December 19."),
            dict(year="1995", title="First gold", desc="Wins the TV title from The Renegade at Fall Brawl on September 17 and loses it to Johnny B. Badd at Halloween Havoc."),
            dict(year="1996", title="Lord of the Ring", desc="Wins the Slamboree Battlebowl and has the title shot taken away. Loses the US title tournament final to Eddie Guerrero at Starrcade after Hall interferes."),
            dict(year="1997", title="No to the nWo", desc="Diamond Cutters Scott Hall on Nitro on January 13. Beats Randy Savage at Spring Stampede, loses to him at The Great American Bash and Halloween Havoc, and wins the US title from Curt Hennig at Starrcade."),
            dict(year="1998", title="Celebrity tags and Goldberg", desc="Loses the US title to Raven, teams with Karl Malone and Jay Leno against Hogan, wins WarGames, loses to Goldberg at Halloween Havoc, and trades the US title with Bret Hart."),
            dict(year="1999", title="World champion at 43", desc="Wins the WCW title at Spring Stampede on April 11, regains it on April 26, and loses it to Kevin Nash at Slamboree. Wins the tag titles twice with the Jersey Triad."),
            dict(year="2000", title="Ready to Rumble", desc="Plays the villain in the film, wins his third WCW title on April 24, and loses it two days later to David Arquette's pin. Forms The Insiders with Nash and wins the tag titles twice."),
            dict(year="2001", title="WWF", desc="Debuts on Raw on June 18 as Sara's stalker, headlines InVasion, wins the WWF tag titles with Kanyon, and loses them in the SummerSlam cage."),
            dict(year="2002", title="European champion, then retirement", desc="Wins the European title from Christian, keeps it at WrestleMania X8, loses it to William Regal, hurts his neck on April 18 and announces his retirement in June."),
            dict(year="2004", title="TNA", desc="Debuts on Impact on November 12 and beats Raven at Turning Point."),
            dict(year="2005", title="NWA title shot", desc="Loses to Jeff Jarrett for the NWA World title at Destination X on March 13. Last TNA match on May 15."),
            dict(year="2012", title="DDP Yoga and Jake", desc="DDP Yoga goes online and the Arthur Boorman video goes viral. Jake Roberts moves into his Atlanta house in October."),
            dict(year="2013", title="Scott Hall moves in", desc="Hall arrives in February, 16 days clean by Roberts' count."),
            dict(year="2014", title="Shark Tank and Jake's induction", desc="Turns down Kevin O'Leary on Shark Tank on February 21 and inducts Roberts into the Hall of Fame on April 5."),
            dict(year="2015", title="Rumble and the documentary", desc="Enters the Royal Rumble at No. 14. The Resurrection of Jake the Snake, which he helped produce, is released."),
            dict(year="2017", title="Hall of Fame", desc="Inducted by Eric Bischoff in Orlando on March 31. Credits Dusty Rhodes in his speech."),
            dict(year="2019", title="AEW", desc="Walks with Cody Rhodes at All In in 2018, returns to TNT on Dynamite on October 23, and presents MJF with the Dynamite Diamond Ring."),
            dict(year="2020", title="Last match", desc="Loses a six-man tag with Dustin Rhodes and QT Marshall to MJF, The Butcher and The Blade on January 15."),
            dict(year="2024", title="Legends deal", desc="Signs a WWE Legends contract after Bad Blood in October."),
            dict(year="2025", title="Luger and a heart scare", desc="Inducts Lex Luger into the Hall of Fame on April 18. Goes into AFib in August and has a cardioversion."),
            dict(year="2026", title="Wanting more", desc="Reported in June as discussed for a WWE TV spot. Tells Triple H he wants to do more, and says Roberts is near 14 years sober."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made him a main eventer.",
        cards=[
            dict(name="Randy Savage", slug="randy-savage",
                 desc="Savage exposed his marriage to Kimberly at Uncensored 1997. Page won at Spring "
                      "Stampede and lost at The Great American Bash and Halloween Havoc. PWI's Feud of the "
                      "Year, 1997."),
            dict(name="Scott Hall", slug="razor-ramon",
                 desc="His Diamond Studd in 1991. Hall's Outsider's Edge cost Page at Starrcade 1996, and "
                      "Page answered with the Diamond Cutter on Nitro in January 1997. Hall later moved into "
                      "his house to get sober."),
            dict(name="Kevin Nash", slug="kevin-nash",
                 desc="Took the WCW title from him at Slamboree 1999 with a Jackknife Powerbomb. A year "
                      "later the two were tag champions as The Insiders."),
            dict(name="Curt Hennig", slug="mr-perfect",
                 desc="Walked out on him at Bash at the Beach 1997 and beat him at Road Wild. Page took his "
                      "US title at Starrcade 1997."),
            dict(name="Goldberg", slug="goldberg",
                 desc="Beat him for the WCW title at Halloween Havoc 1998. In April 1999 Page turned heel by "
                      "taking a chair to Goldberg's leg."),
            dict(name="Bret Hart", slug="bret-hart",
                 desc="They traded the US title on Nitro in October and November 1998, with Page keeping it "
                      "at World War 3 in between."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Dressed as Sting to cost him Halloween Havoc 1997, then faced him in the Karl Malone "
                      "and Jay Leno tag matches of 1998."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="The 2001 stalker angle: a King of the Ring brawl, an InVasion fight and a SummerSlam "
                      "cage loss that cost Page and Kanyon the tag titles."),
            dict(name="Jeff Jarrett",
                 desc="Page took the WCW title from him in a cage in April 2000, lost the Slamboree triple "
                      "cage to him, and lost to him for the NWA title in TNA in 2005."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Books",
        lead="Films, books and the yoga program that outlived his ring career.",
        rows=[
            dict(when="1999", title="First Daughter", kind="Film", desc="His acting debut, as Dirk Lindman."),
            dict(when="2000", title="Ready to Rumble", kind="Film",
                 desc="Plays himself as the villain. It earned $12.5 million on a $24 million budget."),
            dict(when="2000", title="Positively Page", kind="Book", desc="His first autobiography."),
            dict(when="2005", title="The Devil's Rejects", kind="Film", desc="Plays Billy Ray Snapper."),
            dict(when="2005", title="Yoga for Regular Guys", kind="Book",
                 desc="With Dr. Craig Aaron. The program that became DDP Yoga."),
            dict(when="2014", title="Shark Tank", kind="TV",
                 desc="Asked $200,000 for 5% of DDP Yoga and turned down Kevin O'Leary's offer."),
            dict(when="2015", title="The Resurrection of Jake the Snake", kind="Film",
                 desc="The documentary of Jake Roberts' recovery at his house, which he helped produce."),
            dict(when="2019", title="Positively Unstoppable", kind="Book",
                 desc="Released January 15, 2019, with a foreword by Mick Foley."),
            dict(when="2022&ndash;", title="DDP Snakepit", kind="Podcast",
                 desc="With Jake Roberts and Conrad Thompson."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What he did that holds up, with the counting rules.",
        stats=[
            ("43",   "Age at first world title"),
            ("1997", "PWI Feud of the Year"),
            ("4",    "PWI 500 rank, 1997 and 1998"),
        ],
        rows=[
            dict(name="Three-time WCW World Heavyweight Champion after debuting at 35",
                 sub="First reign April 11, 1999, six days after his 43rd birthday."),
            dict(name="Oldest WCW World Tag Team Champion",
                 sub="44 years and 256 days, per Wikipedia's title article, which does not name the reign."),
            dict(name="Oldest WWF European Champion",
                 sub="Age 45 when he beat Christian in January 2002. Wikipedia's infobox gives a different age."),
            dict(name="Wrestling Observer Best Wrestling Maneuver, 1997",
                 sub="The Diamond Cutter. Randy Orton's RKO is a variation of the same move."),
            dict(name="PWI Feud of the Year 1997 and Most Improved 1995",
                 sub="Plus PWI Most Hated 1999 and the Observer's Most Improved 1996."),
            dict(name="Helped Jake Roberts and Scott Hall get sober",
                 sub="Roberts moved in in October 2012 and Hall in February 2013."),
            dict(name="WWE Hall of Fame 2017, inducted by Eric Bischoff",
                 sub="He has also inducted Jake Roberts (2014) and Lex Luger (2025)."),
        ],
        footnote=("No career win-loss total appears on this page; none could be verified. The Observer "
                  "also named his 2001 stalker character the Worst Gimmick of the year."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Diamond_Dallas_Page"),
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/ddp"),
        dict(k="WWE.com", v="Classic rivalry: Page vs. Savage",
             href="https://www.wwe.com/classics/classic-rivalries-macho-man"),
        dict(k="Wikipedia", v="WCW World title history",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Heavyweight_Champions"),
        dict(k="Wrestling Inc", v="The Diamond Cutter's origin",
             href="https://www.wrestlinginc.com/1059045/this-john-laurinaitis-move-was-a-precursor-to-diamond-dallas-pages-diamond-cutter"),
        dict(k="Fightful", v="WWE TV discussion, June 2026",
             href="https://www.fightful.com/wrestling/diamond-dallas-page-wwe-tv-310304/"),
        dict(k="Official site", v="DDP and DDP Yoga", href="https://www.diamonddallaspage.com/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/diamond-dallas-page.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How old was Diamond Dallas Page when he started wrestling?",
            a="He was 35 when he lost his first WCW match to Tom Zenk on August 22, 1991. Before that he "
              "was a manager. Wikipedia also mentions three matches in 1979, before a knee injury, but he "
              "did not wrestle regularly until WCW.",
            q_ld="How old was Diamond Dallas Page when he started wrestling?",
            a_ld="Diamond Dallas Page made his WCW in-ring debut at age 35 on August 22, 1991, losing to "
                 "Tom Zenk at a house show in Jacksonville, Florida. He had worked as a manager before "
                 "that. Wikipedia also notes three matches in 1979 cut short by a knee injury."),
        dict(
            q="How many times was DDP WCW World Heavyweight Champion?",
            a="Three. He won it at Spring Stampede on April 11, 1999, won it back on Nitro on April 26, "
              "1999 after Sting took it that night, and beat Jeff Jarrett in a cage on Nitro on April 24, "
              "2000. He was 43 the first time.",
            q_ld="How many times was Diamond Dallas Page WCW World Heavyweight Champion?",
            a_ld="Diamond Dallas Page was WCW World Heavyweight Champion three times: from April 11, 1999 "
                 "(Spring Stampede), from April 26, 1999 (Nitro), and from April 24, 2000 (Nitro, steel "
                 "cage against Jeff Jarrett). He was 43 when he first won it."),
        dict(
            q="Did DDP invent the Diamond Cutter?",
            a="No. He learned it from John Laurinaitis, who called it the Ace Crusher, and renamed it. He "
              "made it famous by hitting it from almost any position. Randy Orton's RKO is a variation.",
            q_ld="Who invented the Diamond Cutter?",
            a_ld="The Diamond Cutter began as John Laurinaitis's Ace Crusher, a move he developed in Japan in "
                 "the early 1990s. Diamond Dallas Page learned it from Laurinaitis, renamed it, and made it "
                 "his finisher. Randy Orton's RKO is a variation of it."),
        dict(
            q="Why did DDP turn down the nWo?",
            a="Hall and Nash had worked under him in the Diamond Mine, and in the storyline he felt passed "
              "over when they recruited others first. On Nitro on January 13, 1997, he put on their shirt, "
              "shook Hall's hand and hit him with a Diamond Cutter.",
            q_ld="Why did Diamond Dallas Page refuse to join the nWo?",
            a_ld="In the 1996 to 1997 storyline, Scott Hall and Kevin Nash, his former Diamond Mine clients, "
                 "courted Diamond Dallas Page to join the nWo. On WCW Nitro on January 13, 1997, he accepted "
                 "an nWo shirt, then hit Hall with a Diamond Cutter, which made him the group's top target."),
        dict(
            q="What happened between DDP and Randy Savage?",
            a="Savage joined the nWo and went after Page in 1997, exposing his marriage to Kimberly at "
              "Uncensored. Page won a No DQ match at Spring Stampede, then lost at The Great American Bash "
              "and in a last man standing match at Halloween Havoc. PWI named it the 1997 Feud of the Year.",
            q_ld="What was the Diamond Dallas Page vs. Randy Savage feud?",
            a_ld="Randy Savage targeted Diamond Dallas Page and his wife Kimberly in 1997 as part of the nWo. "
                 "Page beat Savage at Spring Stampede on April 6, 1997, then lost to him at The Great American "
                 "Bash on June 15 and at Halloween Havoc on October 26, 1997. Pro Wrestling Illustrated named "
                 "it the 1997 Feud of the Year."),
        dict(
            q="How did David Arquette win the title from DDP?",
            a="Page won his third WCW title on April 24, 2000. Two days later on Thunder, he and Arquette, "
              "who starred in Ready to Rumble, faced Jeff Jarrett and Eric Bischoff with the title going to "
              "whoever scored the pin. Arquette pinned Bischoff.",
            q_ld="How did David Arquette win the WCW title from Diamond Dallas Page?",
            a_ld="On WCW Thunder on April 26, 2000, Diamond Dallas Page and David Arquette faced Jeff Jarrett "
                 "and Eric Bischoff in a tag match where whoever scored the pin would become champion. "
                 "Arquette pinned Bischoff and took the title Page had won two days earlier. Page also "
                 "appeared in Arquette's film Ready to Rumble (2000)."),
        dict(
            q="What was DDP's stalker storyline in the WWF?",
            a="He debuted on Raw on June 18, 2001, as the man who had been stalking Sara, The Undertaker's "
              "wife. It led to a brawl at King of the Ring and a steel cage loss with Kanyon to The "
              "Undertaker and Kane at SummerSlam.",
            q_ld="What was Diamond Dallas Page's WWF stalker storyline?",
            a_ld="Diamond Dallas Page debuted in the WWF on Raw on June 18, 2001, revealed as the stalker of "
                 "Sara, The Undertaker's wife. The angle led to a brawl at King of the Ring 2001 and a steel "
                 "cage match at SummerSlam 2001, where The Undertaker and Kane beat Page and Kanyon."),
        dict(
            q="How did DDP Yoga help Jake Roberts and Scott Hall?",
            a="Roberts moved into Page's Atlanta house in October 2012 and Hall followed in February 2013. "
              "Page put both on DDP Yoga and strict house rules. Roberts credits him with saving his life, "
              "and Page said in March 2026 that Roberts is nearly 14 years sober.",
            q_ld="How did Diamond Dallas Page help Jake Roberts and Scott Hall?",
            a_ld="Jake Roberts moved into Diamond Dallas Page's Atlanta home in October 2012 and Scott Hall "
                 "followed in February 2013. Page used DDP Yoga and house rules to support their recovery "
                 "from addiction. The documentary The Resurrection of Jake the Snake (2015) covers the period."),
        dict(
            q="When was DDP inducted into the WWE Hall of Fame?",
            a="March 31, 2017, at the Amway Center in Orlando. Eric Bischoff, his old WCW boss, inducted him.",
            q_ld="When was Diamond Dallas Page inducted into the WWE Hall of Fame?",
            a_ld="Diamond Dallas Page was inducted into the WWE Hall of Fame on March 31, 2017, at the Amway "
                 "Center in Orlando, Florida, by Eric Bischoff."),
        dict(
            q="Did DDP wrestle in AEW?",
            a="Once. After appearing with Cody Rhodes from 2018, he teamed with Dustin Rhodes and QT Marshall "
              "on Dynamite on January 15, 2020, and lost to MJF, The Butcher and The Blade. It is his last "
              "match.",
            q_ld="Did Diamond Dallas Page wrestle in AEW?",
            a_ld="Diamond Dallas Page wrestled one AEW match, on Dynamite's Bash at the Beach episode on January "
                 "15, 2020, teaming with Dustin Rhodes and QT Marshall in a loss to MJF, The Butcher and The "
                 "Blade. It is his last match."),
        dict(
            q="What is DDP doing in 2026?",
            a="He is retired from the ring and runs DDP Yoga. He has a WWE Legends deal from October 2024. "
              "In June 2026 he was reported as discussed for a one-off WWE TV appearance and said he told "
              "Triple H he wants to do more. He had an AFib episode and a cardioversion in August 2025.",
            q_ld="What is Diamond Dallas Page doing in 2026?",
            a_ld="As of November 9, 2026, Diamond Dallas Page is retired from wrestling, runs DDP Yoga, and is "
                 "under a WWE Legends contract signed in October 2024. In June 2026 he was reported as "
                 "discussed internally for a one-off WWE TV appearance. He was treated for atrial "
                 "fibrillation in August 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Page Joseph Falkinburg Jr.", sub="legally Dallas Page since 2003"),
        dict(label="Born", value="April 5, 1956", sub="Point Pleasant, New Jersey &middot; age 70"),
        dict(label="Billed from", value="The Jersey Shore"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm (billed)"),
        dict(label="Weight", value="248 lb", sub="112 kg (billed)"),
        dict(label="Debut", value="August 22, 1991",
             sub="age 35 &middot; Wikipedia also notes three matches in 1979"),
        dict(label="Trained by", value="Jake Roberts &middot; WCW Power Plant"),
        dict(label="Finisher", value="Diamond Cutter", sub="John Laurinaitis's Ace Crusher, renamed"),
        dict(label="WCW theme", value="Self High-Five"),
        dict(label="Last match", value="January 15, 2020", sub="AEW Dynamite, six-man tag loss"),
        dict(label="Hall of Fame", value="WWE Class of 2017", sub="inducted by Eric Bischoff, Orlando"),
        dict(label="Also known as", value="DDP &middot; Dallas Page"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1956-04-05",
    bornplace="Point Pleasant, New Jersey",
    nationality="United States",
    height_cm=196,
    weight_kg=112,
    ld=dict(
        alternateName=["DDP", "Dallas Page", "Page Joseph Falkinburg Jr.", "Page Falkinburg"],
        award=["WWE Hall of Fame (Class of 2017)",
               "WCW World Heavyweight Champion (3 times)",
               "WCW United States Heavyweight Championship (2 reigns)",
               "WCW World Tag Team Championship (4 reigns)",
               "WCW World Television Championship (1 reign)",
               "WWF European Championship (1 reign)",
               "WWF Tag Team Championship (1 reign)",
               "PWI Feud of the Year (1997)",
               "Wrestling Observer Best Wrestling Maneuver (1997)"],
        knowsAbout=["Professional wrestling", "Diamond Cutter", "WCW", "WWF", "DDP Yoga", "AEW"],
        description="Diamond Dallas Page, born Page Joseph Falkinburg Jr., is an American retired "
                    "professional wrestler who made his WCW in-ring debut at 35 after years as a manager. "
                    "He won the WCW World Heavyweight Championship three times, the first at age 43 in 1999, "
                    "feuded with Randy Savage in 1997, created DDP Yoga, helped Jake Roberts and Scott Hall "
                    "recover from addiction, and was inducted into the WWE Hall of Fame in 2017.",
        sameAs=["https://en.wikipedia.org/wiki/Diamond_Dallas_Page",
                "https://www.wwe.com/superstars/ddp"],
    ),
)
