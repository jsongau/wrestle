# -*- coding: utf-8 -*-
"""The Ultimate Warrior - dossier data.

Compiled November 9, 2026, from data/ultimate-warrior.md (every fact there carries
a URL). He died on April 8, 2014, in Scottsdale, Arizona, at 54. The cause is the
one the Maricopa County Medical Examiner's Office reported on April 15, 2014:
cardiovascular disease. The "now" fields describe legacy only.

Deliberate omissions:
  * No Signature section. No positive star rating for any Warrior match was
    opened; the only rating found is Meltzer's minus five for Halloween Havoc
    1998, which is in the prose and feats, not a feature card.
  * No walk-out band. "Unstable" by Jim Johnston is confirmed only by search
    headlines in this build, with no credits page opened.
  * No billed height or weight. The WWE.com profile fetch failed and no
    opened source carried the figures.
  * No career win-loss total.
  * Undated or day-unconfirmed bouts (Survivor Series 1988-1990, Fall Brawl
    1998 WarGames, SummerSlam 1992, WrestleMania XII length) live in the prose,
    not the record table.
  * Chris Benoit does not appear (site rule); no Warrior bout with him is
    career-defining.
"""

ROWS = [
    # ---- Territories
    dict(result="L", date="1986-06-14", promo="IND", type="tag",
         event="UWF", opponent="The Fabulous Freebirds",
         stip="As Blade Runner Rock, with Sting; the Blade Runners split after this", title=""),
    dict(result="W", date="1986-11-17", promo="IND", type="tag",
         event="World Class", opponent="Master Gee & Matt Borne",
         stip="As Dingo Warrior, with Lance Von Erich", title="WCWA World Tag Team Championship"),
    dict(result="L", date="1986-12-01", promo="IND", type="tag",
         event="World Class", opponent="Al Madril & Brian Adias",
         stip="Tag titles change hands after two weeks", title="WCWA World Tag Team Championship"),
    dict(result="W", date="1987-02-02", promo="IND",
         event="World Class", opponent="Bob Bradley",
         stip="Title change; vacated when he left for the WWF", title="WCWA Texas Heavyweight Championship"),
    # ---- WWF 1987-1992
    dict(result="W", date="1987-10-25", promo="WWF",
         event="Wrestling Challenge", opponent="Terry Gibbs",
         stip="TV debut as the Ultimate Warrior", title=""),
    dict(result="L", date="1987-12-28", promo="WWF",
         event="WWF", opponent="Rick Rude",
         stip="His first WWF pinfall loss, per Wikipedia", title=""),
    dict(result="W", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Hercules",
         stip="Pay-per-view debut", title=""),
    dict(result="W", date="1988-08-29", promo="WWF", landmark=True,
         event="SummerSlam", opponent="The Honky Tonk Man",
         stip="27 seconds; ends a 454-day reign", title="Intercontinental Championship"),
    dict(result="W", date="1988-11-16", promo="WWF",
         event="Saturday Night's Main Event XVIII", opponent="Super Ninja",
         stip="Title defense", title="Intercontinental Championship"),
    dict(result="W", date="1988-12-07", promo="WWF",
         event="Saturday Night's Main Event XIX", opponent="The Honky Tonk Man",
         stip="Rematch, title defense", title="Intercontinental Championship"),
    dict(result="L", date="1989-04-02", promo="WWF", landmark=True,
         event="WrestleMania V", opponent="Rick Rude",
         stip="9:36; Bobby Heenan held his foot", title="Intercontinental Championship"),
    dict(result="W", date="1989-08-28", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Rick Rude",
         stip="16:02; second reign", title="Intercontinental Championship"),
    dict(result="W", date="1990-04-01", promo="WWF", landmark=True,
         event="WrestleMania VI", opponent="Hulk Hogan",
         stip="Winner takes all, 22:51, splash; 67,678 at SkyDome",
         title="WWF Championship &amp; Intercontinental Championship"),
    dict(result="W", date="1990-04-13", promo="WWF",
         event="Tokyo Dome", opponent="Ted DiBiase",
         stip="Title defense in Japan", title="WWF Championship"),
    dict(result="W", date="1990-08-27", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Rick Rude",
         stip="Steel cage, title retained", title="WWF Championship"),
    dict(result="L", date="1991-01-19", promo="WWF", landmark=True,
         event="Royal Rumble", opponent="Sgt. Slaughter",
         stip="Savage's scepter shot; ends a 293-day reign", title="WWF Championship"),
    dict(result="L", date="1991-01-21", promo="WWF",
         event="WWF on MSG", opponent="Randy Savage",
         stip="Steel cage; Savage escaped after Sherri interfered", title=""),
    dict(result="W", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="Randy Savage",
         stip="Career-ending match, 20:47; Savage forced to retire", title=""),
    dict(result="W", date="1991-03-30", promo="WWF",
         event="Wrestlefest, Tokyo Dome", opponent="Sgt. Slaughter",
         stip="Singles win over the man who took his title", title=""),
    dict(result="W", date="1992-11-08", promo="WWF",
         event="House show, Orlando", opponent="Kamala",
         stip="His last WWF match of the 1992 run", title=""),
    # ---- WWF 1996
    dict(result="W", date="1996-03-31", promo="WWF", landmark=True,
         event="WrestleMania XII", opponent="Triple H",
         stip="Return after more than three years, as Hunter Hearst Helmsley", title=""),
    dict(result="W", date="1996-06-23", promo="WWF",
         event="King of the Ring", opponent="Jerry Lawler",
         stip="Pay-per-view win", title=""),
    dict(result="W", date="1996-06-25", promo="WWF",
         event="Dark match", opponent="Vader",
         stip="Described as his final WWF match", title=""),
    dict(result="W", date="1996-07-08", promo="WWF",
         event="Raw (airdate)", opponent="Owen Hart",
         stip="Disqualification", title=""),
    # ---- WCW 1998
    dict(result="W", date="1998-10-12", promo="WCW", type="tag",
         event="Nitro", opponent="Hulk Hogan & Bret Hart",
         stip="With Sting, by disqualification", title=""),
    dict(result="L", date="1998-10-25", promo="WCW", landmark=True,
         event="Halloween Havoc", opponent="Hulk Hogan",
         stip="14:18; Horace Hogan's chair shot; Meltzer gave it minus five stars", title=""),
    # ---- 2008
    dict(result="W", date="2008-06-25", promo="IND", landmark=True,
         event="Nu-Wrestling Evolution, Barcelona", opponent="Orlando Jordan",
         stip="Title win, vacated at once; his last match", title="NWE World Heavyweight Championship"),
]

DATA = dict(
    slug="ultimate-warrior",
    name="The Ultimate Warrior",
    realname="Warrior (born James Brian Hellwig)",
    epithet="The Ultimate Warrior",
    hook="Record, Titles & the Sprint",
    art="ultimate-warrior",

    meta_desc=("The Ultimate Warrior: Dingo Warrior in World Class, Sting's Blade Runners partner, "
               "two-time Intercontinental champion, the WrestleMania VI winner over Hulk Hogan, "
               "the WrestleMania VII career match with Randy Savage, 2014 Hall of Famer. Full "
               "sourced record and career."),
    og_desc=("Honky Tonk Man in 27 seconds, Hogan at SkyDome, Savage's career on the line, the "
             "1998 WCW return, the 2005 DVD and the 2014 Hall of Fame speech, all sourced."),
    tw_desc="The Ultimate Warrior: the first man to hold the WWF and Intercontinental titles at once. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    world_titles="1",
    vitals_tagline="The sprint to the ring",
    support_note="Merch &middot; Hall of Fame &middot; Watch",
    sp_items=[
        dict(ic="UW", title="Ultimate Warrior Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame announcement", sub="WWE.com, January 13, 2014",
             tag="Read", href="https://wwe.com/classics/wwe-hall-of-fame/ultimate-warrior-wwe-hall-of-fame-2014"),
        dict(ic="WA", title="The Warrior Award", sub="2015&ndash;2023 recipients",
             tag="Read", charity=True, href="https://en.wikipedia.org/wiki/Warrior_Award"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2014 &middot; WrestleMania VI main event winner &middot; two-time Intercontinental champion",
    hero_tag="Crawfordsville, Indiana &middot; <em>World Class &middot; WWF &middot; WCW &middot; 1985&ndash;1998 in the ring</em>",
    now_label="1959&ndash;2014",
    now_bold="Died April 8, 2014, at 54",
    now_tail=(" &middot; in Scottsdale, Arizona, three days after his Hall of Fame induction and one "
              "day after his farewell speech on Raw. The medical examiner reported cardiovascular "
              "disease. WWE named the Warrior Award for him in 2015"),
    hstats=[
        dict(value="2",    x=True,  label="Intercontinental Titles"),
        dict(value="293",  x=False, label="Day WWF Title Reign"),
        dict(value="27",   x=False, label="Second Title Win, 1988"),
        dict(value="2014", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Georgia bodybuilding stage to the SkyDome main event",
    vlabel="Est. 1985 &middot; Crawfordsville, Indiana",
    mono="UW",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>The Ultimate Warrior</b> ran to the ring, shook the ropes and won the biggest match "
        "of 1990. On April 1, 1990, at the SkyDome in Toronto, he pinned Hulk Hogan with a "
        "splash after 22 minutes and 51 seconds in front of an announced 67,678. Both belts "
        "were on the line. He left as the first man to hold the WWF Championship and the "
        "Intercontinental Championship at the same time, and Hogan took his first clean "
        "pinfall loss since 1981. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">67,678</span>'
        '<span class="pull-cap">announced crowd at WrestleMania VI, a SkyDome record at the time</span></span>'
        "Pro Wrestling Illustrated readers named it the Match of the Year. He held the WWF "
        "title for 293 days, until Sgt. Slaughter beat him at the Royal Rumble on January 19, "
        "1991, after Randy Savage hit him with a scepter.",

        "He was born James Brian Hellwig in Crawfordsville, Indiana, on June 16, 1959, and "
        "came to wrestling from bodybuilding. He won the 1984 NPC Mr. Georgia. Rick Bassman "
        "recruited him for Powerteam USA, and Red Bastien and Bassman trained him alongside "
        "Steve Borden, the future Sting. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1985</span>'
        '<span class="pull-cap">debut in Memphis as &ldquo;Justice,&rdquo; one half of the Freedom Fighters with Sting</span></span>'
        "The two debuted in Memphis in November 1985 as the Freedom Fighters, then became the "
        "Blade Runners in Bill Watts' UWF in 1986. After the team split he went to World "
        "Class as the Dingo Warrior, won the WCWA tag titles with Lance Von Erich on November "
        "17, 1986, and won the Texas Heavyweight title on February 2, 1987.",

        "The WWF signed him in June 1987 and put him on TV as the Ultimate Warrior on October "
        "25. At the first SummerSlam, on August 29, 1988, he beat The Honky Tonk Man in 27 "
        "seconds and ended a 454-day Intercontinental reign. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">straight Survivor Series as his team&rsquo;s sole survivor, 1988&ndash;1990</span></span>'
        "Rick Rude took the belt at WrestleMania V with Bobby Heenan holding Warrior's foot. "
        "Warrior won it back at SummerSlam 1989 and gave it up after WrestleMania VI. He beat "
        "Savage in a career-ending match at WrestleMania VII on March 24, 1991, the night "
        "Savage reunited with Miss Elizabeth. He left after SummerSlam 1991 in a pay dispute, "
        "came back at WrestleMania VIII in April 1992, and was gone again by November 21, "
        "1992. He legally changed his name to Warrior in 1993.",

        "His later career is harder to cheer. He beat Triple H at WrestleMania XII on March "
        "31, 1996, and the WWF let him go that July after he missed house shows. WCW signed "
        "him in 1998 for a Hogan rematch. Their Halloween Havoc match on October 25, 1998 drew "
        "minus five stars from Dave Meltzer and worst-match-of-the-year votes. Hogan later "
        "said, &ldquo;It was my fault.&rdquo; In 2005 WWE released The Self-Destruction of the "
        "Ultimate Warrior, a DVD in which former colleagues criticized his work and conduct. "
        "He sued over it, and an Arizona court dismissed the case in 2009. As a speaker and "
        "conservative commentator he made remarks that drew wide criticism, including a "
        "comment about Bobby Heenan's cancer.",

        "WWE and Warrior made peace in 2014. He was announced on January 13 as the first "
        "member of the Hall of Fame class, inducted by Linda McMahon in New Orleans on April 5, "
        "and appeared at WrestleMania XXX the next night. On Raw on April 7 he gave a farewell "
        "speech. He died the following evening, April 8, 2014, in Scottsdale, at 54. The "
        "Maricopa County Medical Examiner's Office reported cardiovascular disease as the "
        "cause. In his Hall of Fame speech he had asked for an award for backstage staff. WWE "
        "created the Warrior Award in 2015 and gave it each year through 2023. He is survived "
        "by his wife, Dana, and their two daughters.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WCW"],
        promo_labels={"IND": "Territories &amp; indies", "WWF": "WWF", "WCW": "WCW"},
        stats=[
            ("1&times;", "WWF Champion"),
            ("2&times;", "Intercontinental"),
            ("293",      "Day WWF reign"),
            ("27s",      "Honky Tonk squash"),
            ("1990",     "PWI Match of the Year"),
            ("2008",     "Last match"),
        ],
        lead=("Twenty-seven documented bouts and title changes from 1986 to 2008, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. Survivor Series matches and the 1998 WarGames are in the prose "
              "because their dates were not confirmed in an opened source. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Championship"),
            ("2&times;", "Intercontinental"),
            ("2&times;", "World Class titles"),
            ("2014",     "Hall of Fame"),
        ],
        lead=("One world title, held for 293 days. He won it while holding the Intercontinental "
              "belt, which no one had done before."),
        rows=[
            dict(ic="W", name="WWF Championship", count="1",
                 sub="Won April 1, 1990 at WrestleMania VI from Hulk Hogan, title for title &middot; "
                     "lost January 19, 1991 at the Royal Rumble to Sgt. Slaughter &middot; "
                     "<b>293 days</b> (computed)"),
            dict(ic="IC", name="Intercontinental Championship", count="2",
                 sub="August 29, 1988, SummerSlam, from The Honky Tonk Man, 216 days (WWE: 215) "
                     "&middot; lost to Rick Rude April 2, 1989 &middot; August 28, 1989, SummerSlam, "
                     "from Rude, 218 days (WWE: 215) &middot; relinquished after WrestleMania VI"),
            dict(ic="TX", name="WCWA Texas Heavyweight Championship", count="1",
                 sub="As Dingo Warrior &middot; won February 2, 1987 from Bob Bradley &middot; "
                     "vacated when he left World Class"),
            dict(ic="T", name="WCWA World Tag Team Championship", count="1",
                 sub="With Lance Von Erich &middot; November 17, 1986 to December 1, 1986"),
            dict(ic="NW", name="NWE World Heavyweight Championship", count="1",
                 sub="June 25, 2008, Barcelona, over Orlando Jordan &middot; vacated at once"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2014 &middot; April 5, 2014, Smoothie King Center, New Orleans "
                     "&middot; inducted by Linda McMahon"),
            dict(ic="PWI", name="Pro Wrestling Illustrated awards", count="3",
                 sub="Match of the Year 1990 (vs Hogan) &middot; Feud of the Year 1991 (vs The "
                     "Undertaker) &middot; Comeback of the Year 1992 &middot; No. 9 in the 1992 PWI 500"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="The teams before the solo act, and the army he raised in WCW.",
        cards=[
            dict(era="Memphis &middot; 1985&ndash;1986",
                 name="The Freedom Fighters",
                 members="&ldquo;Justice&rdquo; Hellwig, &ldquo;Flash&rdquo; Steve Borden",
                 desc="The Powerteam USA bodybuilders' first act, in the Continental Wrestling "
                      "Association from November 1985 to March 1986."),
            dict(era="UWF &middot; 1986",
                 name="The Blade Runners",
                 members='Blade Runner Rock, Blade Runner <a href="/wrestlers/sting/">Sting</a>',
                 desc="The same pair under new names in Bill Watts' UWF. They lost to the "
                      "Fabulous Freebirds on June 14, 1986 and split."),
            dict(era="World Class &middot; 1986",
                 name="Dingo Warrior &amp; Lance Von Erich",
                 members="Dingo Warrior, Lance Von Erich",
                 desc="WCWA World Tag Team champions for two weeks, from November 17 to December "
                      "1, 1986."),
            dict(era="WCW &middot; 1998",
                 name="One Warrior Nation",
                 members="Warrior; The Disciple",
                 desc="His answer to the nWo. It led to the Halloween Havoc match with Hogan, and "
                      "his last WCW appearance on November 9, 1998 was a save for The Disciple."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four ring names, then one legal name.",
        cards=[
            dict(mono="JH", era="Memphis &middot; 1985&ndash;1986", name="Justice",
                 desc="&ldquo;Justice&rdquo; Hellwig of the Freedom Fighters, teamed with Steve "
                      "Borden as &ldquo;Flash.&rdquo;"),
            dict(mono="BR", era="UWF &middot; 1986", name="Blade Runner Rock",
                 desc="Face paint and leather beside Blade Runner Sting in Bill Watts' UWF."),
            dict(mono="DW", era="World Class &middot; 1986&ndash;1987", name="The Dingo Warrior",
                 desc="The first Warrior. Tag champion with Lance Von Erich and Texas champion."),
            dict(mono="UW", era="WWF &middot; 1987&ndash;1996", name="The Ultimate Warrior",
                 desc="The sprint, the rope shake, the tassels and the splash. Two Intercontinental "
                      "titles and the WrestleMania VI win."),
            dict(mono="W", era="1993&ndash;2014", name="Warrior",
                 desc="His legal name from 1993. WCW billed him as The Warrior in 1998, and he used "
                      "it as a speaker, comic author and businessman."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bodybuilder to WWF champion in five years, then a long fight over the name.",
        rows=[
            dict(year="1984", title="Mr. Georgia",
                 desc="Wins the NPC Mr. Georgia. His last bodybuilding contest is the 1985 Junior USAs."),
            dict(year="1985", title="Powerteam USA",
                 desc="Debuts in Memphis in November as Justice, one of the Freedom Fighters with "
                      "Steve Borden."),
            dict(year="1986", title="Blade Runners, then Dingo",
                 desc="The Blade Runners split after a June 14 loss to the Freebirds. As Dingo "
                      "Warrior he wins the WCWA tag titles on November 17."),
            dict(year="1987", title="Texas champion, then the WWF",
                 desc="Wins the WCWA Texas title on February 2, joins the WWF in June and debuts "
                      "on TV as the Ultimate Warrior on October 25."),
            dict(year="1988", title="27 seconds",
                 desc="Beats The Honky Tonk Man for the Intercontinental title at the first "
                      "SummerSlam on August 29. Sole survivor at Survivor Series."),
            dict(year="1989", title="Rude",
                 desc="Loses the belt to Rick Rude at WrestleMania V on April 2 and takes it back "
                      "at SummerSlam on August 28."),
            dict(year="1990", title="WrestleMania VI",
                 desc="Beats Hulk Hogan on April 1 to hold both singles titles, then gives up the "
                      "Intercontinental belt. Keeps the WWF title in a SummerSlam cage with Rude."),
            dict(year="1991", title="Savage, then the exit",
                 desc="Loses the title to Sgt. Slaughter on January 19, retires Savage at "
                      "WrestleMania VII on March 24, and is suspended after SummerSlam in August."),
            dict(year="1992", title="First return",
                 desc="Saves Hogan at WrestleMania VIII in April, beats Savage by countout at "
                      "SummerSlam, and leaves the WWF on November 21."),
            dict(year="1993", title="Legally Warrior",
                 desc="Changes his name to Warrior and plays The Swordsman in the film Firepower."),
            dict(year="1996", title="Second return",
                 desc="Beats Triple H at WrestleMania XII on March 31. The WWF ends his contract in "
                      "July after missed house shows. Publishes the Warrior comic."),
            dict(year="1998", title="WCW",
                 desc="Leads One Warrior Nation against the nWo and loses to Hogan at Halloween "
                      "Havoc on October 25. Last WCW appearance November 9."),
            dict(year="2005", title="The Self-Destruction DVD",
                 desc="WWE releases the documentary on September 27. He sues in January 2006, and "
                      "the case is dismissed in 2009."),
            dict(year="2008", title="Last match",
                 desc="Beats Orlando Jordan in Barcelona on June 25 for the NWE title and vacates it."),
            dict(year="2014", title="Hall of Fame and death",
                 desc="Inducted April 5, appears at WrestleMania XXX April 6, speaks on Raw April 7, "
                      "and dies April 8 in Scottsdale."),
            dict(year="2015", title="The Warrior Award",
                 desc="WWE gives the first Warrior Award to Connor Michalek and unveils a bronze "
                      "statue of Warrior at WrestleMania Axxess on March 27."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who stood across from the sprint.",
        cards=[
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The 1990 Ultimate Challenge: title for title at WrestleMania VI, won by "
                      "Warrior with a splash. Eight years later in WCW, Hogan won the rematch at "
                      "Halloween Havoc after Horace Hogan's chair shot."),
            dict(name="Randy Savage", slug="randy-savage",
                 desc="Savage's scepter cost Warrior the title at the 1991 Royal Rumble. Savage "
                      "won an MSG cage match two days later. Warrior won the career match at "
                      "WrestleMania VII and a countout at SummerSlam 1992."),
            dict(name="Rick Rude", slug="rick-rude",
                 desc="The 1989 Royal Rumble posedown became two Intercontinental title changes and "
                      "a WWF title cage match at SummerSlam 1990. Rude also handed him his first "
                      "WWF pinfall loss in December 1987."),
            dict(name="The Honky Tonk Man",
                 desc="Lost his 454-day Intercontinental reign to Warrior in 27 seconds at the first "
                      "SummerSlam, then lost the rematch on Saturday Night's Main Event."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="The 1991 coffin angle, with Paul Bearer and later Jake Roberts. The feud never "
                      "reached a big match, but PWI named it Feud of the Year."),
            dict(name="Sgt. Slaughter",
                 desc="Took the WWF title from Warrior at the 1991 Royal Rumble. Warrior beat him at "
                      "the Tokyo Dome on March 30, 1991."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="The fight over his story kept going after he left the ring.",
        rows=[
            dict(when="1993", title="Firepower", kind="Film",
                 desc="He played The Swordsman."),
            dict(when="1996", title="Warrior", kind="Comic",
                 desc="His own comic, co-written with Jim Callahan."),
            dict(when="2005", title="The Self-Destruction of the Ultimate Warrior", kind="DVD",
                 desc="WWE Home Video, 90 minutes, directed by Kevin Dunn. He declined to take part, "
                      "sued in 2006, and called it &ldquo;hurtful&rdquo; in his 2014 speech."),
            dict(when="2014", title="WWE 2K14", kind="Game",
                 desc="Downloadable character, announced with his Hall of Fame return."),
            dict(when="2014", title="Hall of Fame and Raw speeches", kind="TV",
                 desc="His April 5 induction speech and his April 7 farewell on Raw, the day "
                      "before he died."),
            dict(when="2015&ndash;23", title="The Warrior Award", kind="Award",
                 desc="Given yearly at the Hall of Fame, usually by Dana Warrior. Recipients include "
                      "Connor Michalek, Joan Lunden, Eric LeGrand, Sue Aitchison, Titus O'Neil, "
                      "Shad Gaspard and Tim White."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("67,678", "WrestleMania VI crowd"),
            ("27s",    "Intercontinental title win"),
            ("3",      "Straight sole-survivor finishes"),
        ],
        rows=[
            dict(name="First to hold the WWF and Intercontinental titles at once",
                 sub="WrestleMania VI, April 1, 1990, over Hulk Hogan."),
            dict(name="Ended the longest Intercontinental reign in 27 seconds",
                 sub="The Honky Tonk Man's 454-day reign, SummerSlam, August 29, 1988."),
            dict(name="Hogan's first clean pinfall loss since 1981",
                 sub="WrestleMania VI, 22:51, per Wikipedia's event article."),
            dict(name="PWI Match of the Year, 1990",
                 sub="The WrestleMania VI main event, voted by readers."),
            dict(name="Retired Randy Savage, for a while",
                 sub="WrestleMania VII career match, March 24, 1991. Savage was back by the end of the year."),
            dict(name="Sole survivor three years running",
                 sub="Survivor Series 1988, 1989 and 1990."),
            dict(name="WWE Hall of Fame and a bronze statue",
                 sub="Class of 2014; statue revealed at WrestleMania Axxess, March 27, 2015."),
            dict(name="An award in his name",
                 sub="The Warrior Award, nine recipients from 2015 to 2023."),
        ],
        footnote=("The critics had their own list. Wrestling Observer readers voted him Worst "
                  "Wrestler in 1988 and 1998, and the 1998 Halloween Havoc match drew minus five "
                  "stars from Dave Meltzer. No career win-loss total appears on this page."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Hall of Fame announcement, January 13, 2014",
             href="https://wwe.com/classics/wwe-hall-of-fame/ultimate-warrior-wwe-hall-of-fame-2014"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/The_Ultimate_Warrior"),
        dict(k="Wikipedia", v="WrestleMania VI", href="https://en.wikipedia.org/wiki/WrestleMania_VI"),
        dict(k="Wikipedia", v="WrestleMania VII", href="https://en.wikipedia.org/wiki/WrestleMania_VII"),
        dict(k="Wikipedia", v="Intercontinental Champions list",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Wikipedia", v="Halloween Havoc (1998)", href="https://en.wikipedia.org/wiki/Halloween_Havoc_(1998)"),
        dict(k="Wikipedia", v="The Self-Destruction of the Ultimate Warrior",
             href="https://en.wikipedia.org/wiki/The_Self-Destruction_of_the_Ultimate_Warrior"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2014)", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2014)"),
        dict(k="Wikipedia", v="Warrior Award", href="https://en.wikipedia.org/wiki/Warrior_Award"),
        dict(k="ABC7", v="Autopsy: cardiovascular disease, April 15, 2014",
             href="https://abc7.com/sports/ultimate-warrior-cause-of-death-revealed/28514"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ultimate-warrior.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did the Ultimate Warrior die?",
            a="He collapsed outside a Scottsdale, Arizona hotel on April 8, 2014, while walking to "
              "his car with his wife, and was pronounced dead at a hospital. He was 54. The "
              "Maricopa County Medical Examiner's Office reported on April 15 that he died of "
              "cardiovascular disease.",
            q_ld="How did the Ultimate Warrior die?",
            a_ld="The Ultimate Warrior died on April 8, 2014, in Scottsdale, Arizona, at age 54, "
                 "after collapsing outside his hotel. The Maricopa County Medical Examiner's Office "
                 "reported that he died of cardiovascular disease."),
        dict(
            q="Did the Ultimate Warrior beat Hulk Hogan?",
            a="Yes. At WrestleMania VI on April 1, 1990, at the SkyDome in Toronto, he pinned Hogan "
              "after a splash in 22:51 to win the WWF Championship while holding the "
              "Intercontinental title. Hogan won their WCW rematch at Halloween Havoc on October "
              "25, 1998.",
            q_ld="Did the Ultimate Warrior beat Hulk Hogan at WrestleMania VI?",
            a_ld="Yes. The Ultimate Warrior pinned Hulk Hogan at WrestleMania VI on April 1, 1990, in "
                 "Toronto, winning the WWF Championship in a match where his Intercontinental "
                 "Championship was also on the line. Hogan won their 1998 WCW rematch at Halloween "
                 "Havoc."),
        dict(
            q="How long was the Ultimate Warrior WWF Champion?",
            a="293 days, from WrestleMania VI on April 1, 1990 to the Royal Rumble on January 19, "
              "1991, when Sgt. Slaughter beat him after Randy Savage hit him with a scepter.",
            q_ld="How long did the Ultimate Warrior hold the WWF Championship?",
            a_ld="The Ultimate Warrior held the WWF Championship once, for 293 days, from April 1, "
                 "1990 to January 19, 1991, when he lost it to Sgt. Slaughter at the Royal Rumble."),
        dict(
            q="How did the Ultimate Warrior win the Intercontinental title?",
            a="Twice. He beat The Honky Tonk Man in 27 seconds at the first SummerSlam on August 29, "
              "1988, ending a 454-day reign. He lost it to Rick Rude at WrestleMania V and won it "
              "back from Rude at SummerSlam on August 28, 1989.",
            q_ld="How many times was the Ultimate Warrior Intercontinental Champion?",
            a_ld="Two times. He beat The Honky Tonk Man at SummerSlam on August 29, 1988, and Rick "
                 "Rude at SummerSlam on August 28, 1989."),
        dict(
            q="Did the Ultimate Warrior and Sting team together?",
            a="Yes. Trained together in Powerteam USA, Jim Hellwig and Steve Borden debuted in "
              "Memphis in November 1985 as the Freedom Fighters, then became the Blade Runners in "
              "the UWF in 1986. They teamed again on WCW Nitro on October 12, 1998.",
            q_ld="Were the Ultimate Warrior and Sting a tag team?",
            a_ld="Yes. Jim Hellwig, later the Ultimate Warrior, and Steve Borden, later Sting, teamed "
                 "as the Freedom Fighters in Memphis from 1985 and as the Blade Runners in the UWF "
                 "in 1986."),
        dict(
            q="Who won the Warrior versus Savage match at WrestleMania VII?",
            a="Warrior, in 20:47 on March 24, 1991, in Los Angeles. It was a career-ending match, "
              "so Savage had to retire. Miss Elizabeth then came to the ring to reunite with him. "
              "Savage's retirement was reversed later in 1991.",
            q_ld="Who won Ultimate Warrior vs Randy Savage at WrestleMania VII?",
            a_ld="The Ultimate Warrior beat Randy Savage in a career-ending match at WrestleMania VII "
                 "on March 24, 1991, forcing Savage to retire. Savage later returned to the ring."),
        dict(
            q="Why did the Ultimate Warrior change his name?",
            a="He legally changed his name to the single name Warrior in 1993. Court cases with the "
              "WWF in 1996 and 1998 ruled that he could use the Warrior gimmick.",
            q_ld="Did the Ultimate Warrior legally change his name?",
            a_ld="Yes. Born James Brian Hellwig, he legally changed his name to Warrior in 1993."),
        dict(
            q="What is The Self-Destruction of the Ultimate Warrior?",
            a="A WWE Home Video documentary released September 27, 2005, in which wrestlers and "
              "staff criticized his ring work, promos and conduct. He declined to take part, sued "
              "WWE in 2006, and lost when the Arizona case was dismissed on September 18, 2009. "
              "In his 2014 Hall of Fame speech he called it &ldquo;hurtful.&rdquo;",
            q_ld="What is The Self-Destruction of the Ultimate Warrior?",
            a_ld="The Self-Destruction of the Ultimate Warrior is a 2005 WWE DVD documentary critical "
                 "of the wrestler's career and behavior. He sued WWE over it in 2006; the case was "
                 "dismissed in 2009."),
        dict(
            q="Who inducted the Ultimate Warrior into the WWE Hall of Fame?",
            a="Linda McMahon, on April 5, 2014, at the Smoothie King Center in New Orleans. He was "
              "the first name announced for the Class of 2014, on January 13.",
            q_ld="Who inducted the Ultimate Warrior into the WWE Hall of Fame?",
            a_ld="Linda McMahon inducted the Ultimate Warrior into the WWE Hall of Fame on April 5, "
                 "2014, in New Orleans."),
        dict(
            q="What is the Warrior Award?",
            a="An honor WWE created in 2015 for people who show strength and perseverance, given at "
              "the Hall of Fame ceremony and usually presented by Dana Warrior. Connor Michalek was "
              "the first recipient. Tim White, in 2023, was the last; none was given from 2024 to "
              "2026.",
            q_ld="What is the WWE Warrior Award?",
            a_ld="The Warrior Award is a WWE honor named for the Ultimate Warrior and given from 2015 "
                 "to 2023 to people who show unwavering strength and perseverance. Connor Michalek "
                 "was the first recipient and Tim White the last."),
        dict(
            q="What was the Ultimate Warrior's last match?",
            a="June 25, 2008, in Barcelona, where he beat Orlando Jordan for the Nu-Wrestling "
              "Evolution heavyweight title and vacated it at once. Before that he had "
              "not wrestled since WCW in 1998.",
            q_ld="When was the Ultimate Warrior's last match?",
            a_ld="The Ultimate Warrior's last match was on June 25, 2008, in Barcelona, Spain, where "
                 "he beat Orlando Jordan."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Legal name", value="Warrior", sub="from 1993"),
        dict(label="Born", value="June 16, 1959",
             sub="James Brian Hellwig &middot; Crawfordsville, Indiana"),
        dict(label="Died", value="April 8, 2014",
             sub="Scottsdale, Arizona &middot; age 54 &middot; cardiovascular disease"),
        dict(label="Trained by", value="Red Bastien &middot; Rick Bassman"),
        dict(label="Debut", value="November 1985", sub="Memphis, as Justice"),
        dict(label="WWF TV debut", value="October 25, 1987", sub="Wrestling Challenge, over Terry Gibbs"),
        dict(label="Last match", value="June 25, 2008", sub="W over Orlando Jordan, Barcelona"),
        dict(label="Finisher", value="Warrior Splash", sub="big splash"),
        dict(label="Hall of Fame", value="Class of 2014", sub="inducted by Linda McMahon"),
        dict(label="Also known as", value="Justice &middot; Blade Runner Rock &middot; Dingo Warrior"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-06-16",
    bornplace="Crawfordsville, Indiana, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Warrior", "James Brian Hellwig", "Jim Hellwig", "Dingo Warrior",
                       "Blade Runner Rock", "Justice"],
        award=["WWF Championship (1 reign, 1990-1991)",
               "WWF Intercontinental Championship (2 reigns)",
               "WCWA Texas Heavyweight Championship (1 reign)",
               "WCWA World Tag Team Championship (1 reign, with Lance Von Erich)",
               "NWE World Heavyweight Championship (1 reign, 2008)",
               "WWE Hall of Fame (Class of 2014)",
               "PWI Match of the Year (1990)"],
        knowsAbout=["Professional wrestling", "WWE", "World Class Championship Wrestling", "WCW",
                    "Bodybuilding"],
        description="The Ultimate Warrior (born James Brian Hellwig, legally Warrior from 1993) was "
                    "an American professional wrestler. A former bodybuilder who teamed with Sting "
                    "as the Blade Runners and wrestled as Dingo Warrior in World Class, he won the "
                    "WWF Intercontinental Championship twice and beat Hulk Hogan for the WWF "
                    "Championship at WrestleMania VI in 1990. He was inducted into the WWE Hall of "
                    "Fame on April 5, 2014 and died on April 8, 2014.",
        sameAs=["https://en.wikipedia.org/wiki/The_Ultimate_Warrior"],
    ),
)
