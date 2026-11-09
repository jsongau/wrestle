# -*- coding: utf-8 -*-
"""Rick Steiner - dossier data.

Compiled November 9, 2026, from data/rick-steiner.md (every fact there carries a
URL or a source key). New page; nothing to harvest. He is retired from the ring
(last confirmed match September 19, 2019). The "now" fields describe his actual
standing: Cherokee County, Georgia school board member for District 4 since 2006,
re-elected on November 3, 2026 per Ballotpedia (no vote totals published there),
real estate agent, and 2022 WWE Hall of Famer with Scott.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any Rick Steiner match was opened
    in a source. The 1991 match awards (Observer and PWI) are in Feats instead.
  * No walk-out band. The Steiners used Michigan's "The Victors" in the WWF, but
    no recording, credit or streaming link was confirmed.
  * No social links. No official account was verified.
  * Rows with no confirmed opponent or no confirmed date (the February 1991 and
    May 1992 tag title wins, the 2007 TNA wins over Team 3D at Hard Justice and
    Bound for Glory, the May 2002 Chyna-refereed NJPW tag) are in the prose and
    titles, not the record table.
  * Chris Benoit: the two 1999 TV title changes are listed as plain-text title
    facts only (site rule: never linked, no feature card).
  * The February 29, 2020 six-man listed by Wikipedia's team article is marked
    "citation needed" and conflicts with the 2019 last match; it is mentioned in
    prose as unconfirmed, not tabled.
"""

ROWS = [
    # ---- NWA / Jim Crockett / WCW, the Varsity Club years
    dict(result="L", date="1988-06-08", promo="WCW", type="tag",
         event="Clash of the Champions II, Miami", opponent="Jimmy & Ronnie Garvin",
         stip="Tag, with Mike Rotunda as the Varsity Club", title=""),
    dict(result="W", date="1988-12-26", promo="WCW", landmark=True,
         event="Starrcade '88, Norfolk", opponent="Mike Rotunda",
         stip="Kevin Sullivan caged at ringside; first singles title", title="NWA World Television Championship"),
    dict(result="L", date="1989-02-20", promo="WCW",
         event="NWA", opponent="Mike Rotunda",
         stip="Title change after 56 days", title="NWA World Television Championship"),
    # ---- The Steiner Brothers, NWA/WCW and New Japan
    dict(result="L", date="1989-09-12", promo="WCW", type="tag",
         event="Clash of the Champions VIII", opponent="The Fabulous Freebirds",
         stip="Hayes pinned Scott after a DDT", title="NWA World Tag Team Championship"),
    dict(result="W", date="1989-11-01", promo="WCW", type="tag", landmark=True,
         event="WCW TV taping, Atlanta", opponent="The Fabulous Freebirds",
         stip="First tag title reign with Scott, 199 days; aired November 18", title="NWA World Tag Team Championship"),
    dict(result="L", date="1990-05-19", promo="WCW", type="tag",
         event="Capital Combat, Washington", opponent="Doom",
         stip="Titles change hands", title="NWA World Tag Team Championship"),
    dict(result="W", date="1990-08-24", promo="WCW", type="tag",
         event="East Rutherford, New Jersey", opponent="The Midnight Express",
         stip="Title change; vacated February 20, 1991", title="NWA United States Tag Team Championship"),
    dict(result="W", date="1991-03-21", promo="NJPW", type="tag", landmark=True,
         event="WCW/New Japan Supershow, Tokyo", opponent="Hiroshi Hase & Kensuke Sasaki",
         stip="Title change; Wrestling Observer Match of the Year 1991", title="IWGP Tag Team Championship"),
    dict(result="W", date="1991-05-19", promo="WCW", type="tag", landmark=True,
         event="SuperBrawl I, St. Petersburg", opponent="Sting & Lex Luger",
         stip="Retained, 11:09; PWI Match of the Year 1991", title="WCW World Tag Team Championship"),
    dict(result="L", date="1991-09-05", promo="WCW", type="tag",
         event="Clash of the Champions XVI, Augusta", opponent="The Enforcers (Arn Anderson & Larry Zbyszko)",
         stip="Tournament final, with Bill Kazmaier, for the vacant titles", title="WCW World Tag Team Championship"),
    dict(result="L", date="1991-11-05", promo="NJPW", type="tag",
         event="New Japan", opponent="Hiroshi Hase & Keiji Muto",
         stip="Title change", title="IWGP Tag Team Championship"),
    dict(result="W", date="1992-06-26", promo="NJPW", type="tag",
         event="New Japan", opponent="Vader & Bam Bam Bigelow",
         stip="Second IWGP reign", title="IWGP Tag Team Championship"),
    dict(result="L", date="1992-11-22", promo="NJPW", type="tag",
         event="New Japan", opponent="Scott Norton & Tony Halme",
         stip="Title change", title="IWGP Tag Team Championship"),
    # ---- WWF
    dict(result="W", date="1993-01-11", promo="WWF", type="tag",
         event="Monday Night Raw, first episode", opponent="The Executioners",
         stip="Tag", title=""),
    dict(result="W", date="1993-01-24", promo="WWF", type="tag",
         event="Royal Rumble 1993", opponent="The Beverly Brothers",
         stip="WWF pay-per-view debut", title=""),
    dict(result="W", date="1993-04-04", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IX", opponent="The Headshrinkers",
         stip="Tag", title=""),
    dict(result="W", date="1993-06-13", promo="WWF", type="tag",
         event="King of the Ring 1993", opponent="The Headshrinkers & Money Inc.",
         stip="Eight-man tag, with the Smoking Gunns", title=""),
    dict(result="W", date="1993-06-14", promo="WWF", type="tag", landmark=True,
         event="TV taping, Columbus", opponent="Money Inc.",
         stip="Title change", title="WWF Tag Team Championship"),
    dict(result="L", date="1993-06-16", promo="WWF", type="tag",
         event="House show, Rockford", opponent="Money Inc.",
         stip="Title change two days later", title="WWF Tag Team Championship"),
    dict(result="W", date="1993-06-19", promo="WWF", type="tag",
         event="House show, St. Louis", opponent="Money Inc.",
         stip="Second WWF reign", title="WWF Tag Team Championship"),
    dict(result="W", date="1993-08-30", promo="WWF", type="tag",
         event="SummerSlam 1993", opponent="The Heavenly Bodies",
         stip="Retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1993-09-13", promo="WWF", type="tag",
         event="Raw, New York", opponent="The Quebecers",
         stip="Province of Quebec rules; titles change on a disqualification", title="WWF Tag Team Championship"),
    dict(result="W", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series 1993", opponent="The Foreign Fanatics",
         stip="The All-Americans, with Lex Luger and The Undertaker; Luger sole survivor", title=""),
    dict(result="L", date="1994-01-22", promo="WWF", type="tag",
         event="Royal Rumble 1994", opponent="The 1994 Rumble field",
         stip="Both Steiners eliminated by Owen Hart and Diesel", title=""),
    # ---- ECW
    dict(result="W", date="1995-07-28", promo="ECW", type="tag",
         event="ECW, Middletown", opponent="Dudley Dudley & Vampire Warrior",
         stip="The Steiners' ECW reunion", title=""),
    dict(result="L", date="1995-08-05", promo="ECW", type="tag",
         event="WrestlePalooza 1995", opponent="2 Cold Scorpio, Dean Malenko & Cactus Jack",
         stip="Six-man, with Scott and Eddie Guerrero", title=""),
    dict(result="W", date="1995-09-23", promo="ECW", type="tag",
         event="ECW, Middletown", opponent="Raven & Stevie Richards",
         stip="Tag", title=""),
    dict(result="L", date="1995-10-28", promo="ECW", type="tag",
         event="ECW", opponent="The Eliminators",
         stip="Tag, with Taz; his last ECW appearance", title=""),
    # ---- WCW, 1996-2001
    dict(result="L", date="1996-03-11", promo="WCW", type="tag",
         event="Nitro", opponent="The Road Warriors",
         stip="WCW return", title=""),
    dict(result="W", date="1996-07-24", promo="WCW", type="tag",
         event="House show, Cincinnati", opponent="Harlem Heat",
         stip="Title change never mentioned on TV", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-07-27", promo="WCW", type="tag",
         event="WCW", opponent="Harlem Heat",
         stip="Reign ends after three days", title="WCW World Tag Team Championship"),
    dict(result="W", date="1997-01-25", promo="WCW", type="tag",
         event="Souled Out, Cedar Rapids", opponent="The Outsiders",
         stip="Stripped two days later by Eric Bischoff over the referee", title="WCW World Tag Team Championship"),
    dict(result="W", date="1997-10-13", promo="WCW", type="tag", landmark=True,
         event="Nitro, Tampa", opponent="Scott Hall & Syxx",
         stip="Title change with Ted DiBiase as manager; 91 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1998-01-12", promo="WCW", type="tag",
         event="Nitro", opponent="The Outsiders",
         stip="Title change", title="WCW World Tag Team Championship"),
    dict(result="W", date="1998-02-09", promo="WCW", type="tag",
         event="Nitro, El Paso", opponent="The Outsiders",
         stip="Seventh and last reign with Scott", title="WCW World Tag Team Championship"),
    dict(result="L", date="1998-02-22", promo="WCW", type="tag", landmark=True,
         event="SuperBrawl VIII", opponent="The Outsiders",
         stip="Scott turns on Rick and hands over the belts; the team ends", title="WCW World Tag Team Championship"),
    dict(result="NC", date="1998-09-13", promo="WCW",
         event="Fall Brawl 1998", opponent="Scott Steiner",
         stip="No contest", title=""),
    dict(result="W", date="1998-10-25", promo="WCW", type="tag", landmark=True,
         event="Halloween Havoc 1998", opponent="Scott Steiner & The Giant",
         stip="With Buff Bagwell, who turned on him, 8:24", title="WCW World Tag Team Championship"),
    dict(result="W", date="1998-10-25", promo="WCW", landmark=True,
         event="Halloween Havoc 1998", opponent="Scott Steiner",
         stip="No disqualification, 5:10, same night", title=""),
    dict(result="NC", date="1998-11-22", promo="WCW",
         event="World War 3 1998", opponent="Scott Steiner",
         stip="No contest after Rick was hurt backstage", title=""),
    dict(result="W", date="1999-05-09", promo="WCW", landmark=True,
         event="Slamboree 1999, St. Louis", opponent="Booker T",
         stip="Title change, second reign, 127 days", title="WCW World Television Championship"),
    dict(result="W", date="1999-06-13", promo="WCW",
         event="The Great American Bash 1999", opponent="Sting",
         stip="Retained", title="WCW World Television Championship"),
    dict(result="L", date="1999-09-13", promo="WCW",
         event="Nitro", opponent="Chris Benoit",
         stip="Title change", title="WCW World Television Championship"),
    dict(result="W", date="1999-10-24", promo="WCW",
         event="Halloween Havoc 1999, Las Vegas", opponent="Chris Benoit",
         stip="Third reign, 28 days; later vacated through injury", title="WCW World Television Championship"),
    dict(result="W", date="2000-01-04", promo="WCW",
         event="WCW", opponent="Randy Savage",
         stip="Wikipedia calls it Savage's last singles match (single source)", title=""),
    dict(result="L", date="2000-07-19", promo="WCW", type="tag",
         event="Thunder", opponent="Harlem Heat",
         stip="With Jeff Jarrett; Harlem Heat's last WCW match together", title=""),
    dict(result="W", date="2001-02-05", promo="WCW", landmark=True,
         event="Nitro", opponent="Shane Douglas",
         stip="Title change", title="WCW United States Heavyweight Championship"),
    dict(result="W", date="2001-02-18", promo="WCW",
         event="SuperBrawl Revenge", opponent="Dustin Rhodes",
         stip="Retained", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="2001-03-05", promo="WCW", type="tag",
         event="Nitro", opponent="Booker T & Diamond Dallas Page",
         stip="With Scott; the brothers' last WCW tag match", title=""),
    dict(result="L", date="2001-03-18", promo="WCW", landmark=True,
         event="Greed 2001, Jacksonville", opponent="Booker T",
         stip="7:31; Shane Douglas hit him with his cast, then the Book End", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="2001-03-21", promo="WCW",
         event="Thunder, final episode", opponent="Hugh Morrus",
         stip="His last WCW match", title=""),
    # ---- Japan, TNA and the indies
    dict(result="L", date="2002-07-19", promo="NJPW", type="tag",
         event="New Japan", opponent="Hiroyoshi Tenzan & Masahiro Chono",
         stip="Tag, with Scott", title=""),
    dict(result="W", date="2002-07-20", promo="NJPW", type="tag",
         event="New Japan", opponent="Hiroshi Tanahashi & Kenzo Suzuki",
         stip="Tag, with Scott", title=""),
    dict(result="W", date="2007-02-03", promo="IND", type="tag",
         event="Wilmington, North Carolina", opponent="Team 3D",
         stip="Tag, with Scott, months before their TNA feud", title=""),
    dict(result="L", date="2008-01-04", promo="NJPW", type="tag",
         event="Tokyo Dome", opponent="Giant Bernard & Travis Tomko",
         stip="Tag, with Scott, against the IWGP champions", title=""),
    dict(result="L", date="2012-01-28", promo="IND", type="tag",
         event="WrestleReunion IV, Los Angeles", opponent="The New Age Outlaws",
         stip="Tag, with Scott; Mick Foley refereed", title=""),
    dict(result="W", date="2013-06-23", promo="IND", type="tag",
         event="House of Hardcore", opponent="Homicide & Eddie Kingston",
         stip="Tag, with Scott", title=""),
    dict(result="W", date="2014-11-29", promo="IND", type="tag",
         event="WrestleCade", opponent="The Rock 'n' Roll Express, The Faces of Fear, George South & Tom Prichard",
         stip="Four-team match, with Scott", title=""),
    dict(result="L", date="2016-11-05", promo="IND",
         event="Great North Wrestling", opponent="Devon Nicholson",
         stip="Singles", title=""),
    dict(result="W", date="2019-09-19", promo="IND", type="tag", landmark=True,
         event="Tokyo Championship Wrestling", opponent="Elliot Russell & Sigmon",
         stip="With Kazushi Miyamoto; his last confirmed match", title=""),
]

DATA = dict(
    slug="rick-steiner",
    name="Rick Steiner",
    realname="Robert Rechsteiner",
    epithet="The Dog-Faced Gremlin",
    hook="Record, Titles & the Split",
    art="rick-steiner",

    meta_desc=("Rick Steiner: Michigan heavyweight, Varsity Club, three-time WCW Television "
               "champion, eight WCW tag title reigns, WWF and IWGP tag champion with Scott, 2001 "
               "US champion, Cherokee County school board member, Bron Breakker's father, 2022 "
               "Hall of Famer. Full sourced record."),
    og_desc=("The older Steiner: Starrcade '88, the Steiner Brothers in WCW, New Japan, the WWF "
             "and ECW, the 1998 split from Scott, the US title, and twenty years on a Georgia "
             "school board, all sourced."),
    tw_desc="Rick Steiner: the Michigan heavyweight who won tag gold on three continents, then won twenty years of school board elections.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1983",
    height_imp="5&#8242;11&#8243;",
    weight_lb="280",
    vitals_tagline="Michigan mat man",
    support_note="Merch &middot; Hall of Fame &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame 2022", sub="WWE.com ceremony recap", tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/class-of-2022/article/wwe-hall-of-fame-class-of-2022-induction-ceremony"),
        dict(ic="SB", title="The Steiner Brothers", sub="Team page on Wrestle Lore",
             tag="Read", href="/tag-teams/the-steiner-brothers/"),
        dict(ic="M", title="Michigan Athletics", sub="The Steiners at Michigan", tag="Read", charity=True,
             href="https://mgoblue.com/news/2022/3/28/u-m-alums-pro-wrestling-legends-steiner-brothers-to-be-inducted-to-wwe-hof"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2022 &middot; 3&times; TV champion &middot; the first Steiner",
    hero_tag="Bay City, Michigan &middot; billed from Detroit &middot; <em>NWA &middot; WCW &middot; "
             "New Japan &middot; WWF &middot; ECW &middot; TNA &middot; 1983&ndash;2019 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, school board member, Hall of Famer",
    now_tail=(" &middot; Cherokee County, Georgia Board of Education, District 4, since 2006; "
              "re-elected November 3, 2026 per Ballotpedia; father of Bron Breakker"),
    hstats=[
        dict(value="8",    x=True,  label="WCW World Tag Reigns"),
        dict(value="3",    x=True,  label="WCW TV Titles"),
        dict(value="2022", x=False, label="Hall of Fame Class"),
        dict(value="2006", x=False, label="On the School Board Since"),
    ],
    ghost_link="From Ann Arbor to Starrcade to a Georgia school board",
    vlabel="Est. 1983 &middot; Bay City, Michigan",
    mono="RS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Rick Steiner</b> was the first Rechsteiner brother in the business and the anchor of "
        "one of the most decorated tag teams of the 1990s. Born Robert Rechsteiner in Bay City, "
        "Michigan on March 9, 1961, he wrestled heavyweight for the University of Michigan, "
        "finished second at the 1983 Big Ten Championships, and still holds the program's "
        "fastest fall at 15 seconds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">0:15</span>'
        '<span class="pull-cap">the fastest fall in Michigan wrestling history, held by Rob Rechsteiner</span></span>'
        "George Steele brought him into wrestling, Brad Rheingans and Eddie Sharkey trained him, "
        "and he debuted in 1983. He worked the AWA, Montreal and Bill Watts' UWF, where he won "
        "the UWF tag titles with Sting in 1987.",

        "Jim Crockett bought the UWF in 1988 and Steiner came with it. He joined Mike Rotunda and "
        "Kevin Sullivan in the Varsity Club as the dim, good-hearted muscle, and the crowd took "
        "his side. At Starrcade '88 in Norfolk on December 26, 1988 he beat Rotunda for the "
        "Television title with Sullivan locked in a cage at ringside. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8&times;</span>'
        '<span class="pull-cap">WCW World Tag Team Championship reigns, seven with Scott and one with Buff Bagwell</span></span>'
        "His brother Scott joined him in 1989, and the Steiner Brothers took the NWA World Tag "
        "Team titles from the Fabulous Freebirds that November. Over the next nine years they "
        "held tag gold in WCW, New Japan and the WWF. Rick won eight WCW World Tag Team reigns "
        "in all, two IWGP tag titles and two WWF tag titles. Their March 21, 1991 match against "
        "Hiroshi Hase and Kensuke Sasaki in Tokyo was the Wrestling Observer's Match of the Year. "
        "Their win over Sting and Lex Luger at SuperBrawl I was PWI's.",

        "The WWF run started in December 1992. They wrestled on the first Raw, beat the "
        "Headshrinkers at WrestleMania IX, and traded the tag titles with Money Inc. three times "
        "in six days in June 1993. Rick left in 1994, saying Vince McMahon had not kept his "
        "promises. In 1995 he worked ECW, first as Sabu's replacement in the Three Way Dance "
        "main event in April, then with Scott from July to October. He spent the rest of that "
        "year with New Japan and went back to WCW in March 1996. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Feb 22, 1998</span>'
        '<span class="pull-cap">SuperBrawl VIII, the night Scott turned on Rick and joined the nWo</span></span>'
        "With Ted DiBiase as manager they won the WCW tag titles twice more, until Scott turned "
        "on him at SuperBrawl VIII on February 22, 1998.",

        "The split is usually told as Scott's story, and it was Rick who kept winning belts "
        "after it. He won the WCW tag titles at Halloween Havoc 1998 even after his partner Buff "
        "Bagwell turned on him, then beat Scott in a No DQ match the same night. He won the "
        "Television title twice more in 1999. On February 5, 2001 he took the United States "
        "title from Shane Douglas. He lost it to "
        "Booker T at Greed, WCW's last pay-per-view, on March 18, 2001, and wrestled his last "
        "WCW match on the final Thunder three days later.",

        "He kept wrestling for New Japan, Noah, TNA and the independents. In TNA in 2007 the "
        "Steiners feuded with Team 3D and beat them in a two-out-of-three-falls tables match at "
        "Bound for Glory. His last confirmed match was in Tokyo on September 19, 2019. Since "
        "2006 he has sat on the Cherokee County School District board in Georgia, representing "
        "District 4. He won the seat as a write-in after election officials ruled he could not "
        "run under his ring name. He has also sold real estate in the north Atlanta suburbs "
        "since 2004. His son Bronson wrestles in WWE as Bron Breakker. Rick appeared at NXT "
        "New Year's Evil on January 4, 2022 to celebrate Bron's first NXT Championship, and Bron "
        "inducted Rick and Scott into the WWE Hall of Fame on April 1, 2022. Ballotpedia lists "
        "him as re-elected to the school board on November 3, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "NJPW", "WWF", "ECW", "IND"],
        promo_labels={"WCW": "NWA / WCW", "NJPW": "New Japan", "WWF": "WWF", "ECW": "ECW",
                      "IND": "Indies"},
        stats=[
            ("3&times;", "WCW TV titles"),
            ("8&times;", "WCW Tag reigns"),
            ("2&times;", "WWF Tag titles"),
            ("2&times;", "IWGP Tag titles"),
            ("1&times;", "WCW US title"),
            ("2019",     "Last match"),
        ],
        lead=("Sixty documented bouts and title changes from 1988 to 2019, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Most of the record is tag team work with Scott; the singles rows "
              "are the Television and United States title runs and the 1998 brother feud. "
              "Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "WCW Television"),
            ("8&times;", "WCW World Tag"),
            ("1&times;", "WCW United States"),
            ("2022",     "Hall of Fame"),
        ],
        lead=("He never held a world singles title. His titles are a midcard champion's and a tag "
              "specialist's, won in the NWA, WCW, New Japan, the WWF and the indies."),
        rows=[
            dict(ic="TV", name="NWA / WCW World Television Championship", count="3",
                 sub="December 26, 1988, Starrcade, Norfolk, from Mike Rotunda; lost back to Rotunda "
                     "February 20, 1989 (56 days) &middot; May 9, 1999, Slamboree, St. Louis, from "
                     "Booker T; lost September 13, 1999 (127 days) &middot; October 24, 1999, "
                     "Halloween Havoc, Las Vegas; vacated through injury, Scott Hall won it at "
                     "Mayhem November 21 (28 days)"),
            dict(ic="T", name="NWA / WCW World Tag Team Championship", count="8",
                 sub="Seven with Scott: November 1, 1989 from the Freebirds (199 days) &middot; "
                     "February 18, 1991 (152 days, vacated after Scott&rsquo;s biceps injury) &middot; "
                     "May 3, 1992 (63 days) &middot; July 24, 1996 from Harlem Heat (3 days) &middot; "
                     "January 25, 1997 at Souled Out (2 days, stripped) &middot; October 13, 1997 from "
                     "Scott Hall and Syxx (91 days) &middot; February 9, 1998 (13 days, ended by Scott&rsquo;s "
                     "turn) &middot; one with Buff Bagwell: October 25, 1998 at Halloween Havoc over "
                     "Scott and The Giant, later defended with Kenny Kaos and Judy Bagwell, vacated "
                     "January 7, 1999 (74 days)"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="1",
                 sub="February 5, 2001, Nitro, from Shane Douglas &middot; retained over Dustin Rhodes "
                     "at SuperBrawl Revenge &middot; lost to Booker T at Greed, March 18, 2001"),
            dict(ic="W", name="WWF Tag Team Championship", count="2",
                 sub="With Scott &middot; June 14, 1993, Columbus, from Money Inc.; lost June 16 &middot; "
                     "regained June 19 in St. Louis; lost to the Quebecers on Raw, September 13, 1993"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="2",
                 sub="With Scott &middot; March 21, 1991, Tokyo, from Hiroshi Hase and Kensuke Sasaki; "
                     "lost November 5, 1991 &middot; June 26, 1992 from Vader and Bam Bam Bigelow; lost "
                     "November 22, 1992"),
            dict(ic="UT", name="NWA / WCW United States Tag Team Championship", count="2",
                 sub="With Eddie Gilbert &middot; with Scott, August 24, 1990, from the Midnight Express, "
                     "vacated February 20, 1991"),
            dict(ic="UW", name="UWF World Tag Team Championship", count="1",
                 sub="With Sting, 1987"),
            dict(ic="FL", name="NWA Florida Heavyweight Championship", count="1",
                 sub="Listed by Wikipedia; dates not confirmed"),
            dict(ic="MA", name="NWA Mid-Atlantic Tag Team Championship", count="2",
                 sub="With Terry Taylor &middot; with Scott, December 9, 2006"),
            dict(ic="IN", name="Independent titles", count="5",
                 sub="PCW, PWA and PACW Tag Team titles with Scott &middot; SCW Championship &middot; "
                     "WPW Heavyweight Championship"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2022 with Scott &middot; April 1, 2022, Dallas &middot; inducted by his "
                     "son Bron Breakker, the first induction of the night"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Two teams defined him, and one of them has its own page: '
              '<a href="/tag-teams/the-steiner-brothers/">The Steiner Brothers</a>.'),
        cards=[
            dict(era="UWF &middot; 1987",
                 name="Rick Steiner and Sting",
                 members="Rick Steiner, Sting",
                 desc="UWF World Tag Team champions in 1987, before Jim Crockett bought the "
                      "promotion and both men moved to the NWA."),
            dict(era="NWA &middot; 1988&ndash;1989; WCW &middot; 1999&ndash;2000",
                 name="The Varsity Club",
                 members="Rick Steiner, Mike Rotunda; managed by Kevin Sullivan",
                 desc="A charter member, cast as the slow-witted muscle. The fans turned him into "
                      "a hero and he beat Rotunda for the TV title at Starrcade '88. The three "
                      "re-formed the group at Starrcade 1999 and turned on Jim Duggan."),
            dict(era="NWA / WCW &middot; New Japan &middot; WWF &middot; ECW &middot; 1989&ndash;1998",
                 name="The Steiner Brothers",
                 members="Rick Steiner, Scott Steiner; managers included Missy Hyatt, Robin Green and Ted DiBiase",
                 desc="Seven WCW World Tag Team reigns, two IWGP, two WWF and one US Tag. Ended "
                      "when Scott turned at SuperBrawl VIII. They reunited in New Japan in 2002, "
                      "in TNA in 2007, and on the indies through the 2010s."),
            dict(era="WCW &middot; 2001",
                 name="The Magnificent Seven",
                 members="Led by Scott Steiner; Rick joined as United States champion",
                 desc="Rick came back in January 2001 as a fan favorite helping Kevin Nash, then "
                      "turned on Nash and joined his brother's stable in WCW's final weeks."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same name since the late 1980s. The man underneath barely changed.",
        cards=[
            dict(mono="RR", era="Michigan &middot; to 1984", name="Rob Rechsteiner",
                 desc="Michigan heavyweight, Big Ten runner-up in 1983, NCAA qualifier, and the "
                      "15-second pin that still stands as the program record. He wrestled his "
                      "first pro matches under his own name."),
            dict(mono="VC", era="NWA &middot; 1988&ndash;1989", name="The Varsity Club's muscle",
                 desc="The dim but good-hearted underling who outgrew his handlers. The "
                      "Wrestling Observer named it the Best Gimmick of 1988."),
            dict(mono="DG", era="1989&ndash;1998", name="The Dog-Faced Gremlin",
                 desc="The older half of the Steiner Brothers, a Michigan heavyweight whose "
                      "calling card was the diving bulldog."),
            dict(mono="RS", era="WCW &middot; 1998&ndash;2001", name="The wronged brother",
                 desc="After Scott's turn he fought the nWo version of his brother, won tag and "
                      "TV gold on his own, and finally joined Scott's Magnificent Seven."),
            dict(mono="BOE", era="Georgia &middot; 2006&ndash;present", name="Robert Rechsteiner, board member",
                 desc="On the ballot under his legal name since 2006, after officials ruled he "
                      "could not run as Rick Steiner. Re-elected in 2010, 2014, 2018, 2022 and "
                      "2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Ann Arbor to the Tokyo Dome to a Georgia school board.",
        rows=[
            dict(year="1983", title="Big Ten runner-up, then pro debut",
                 desc="Second at the 1983 Big Ten Championships and an NCAA qualifier. George "
                      "Steele brings him into wrestling; Brad Rheingans and Eddie Sharkey train him."),
            dict(year="1987", title="UWF tag champion with Sting",
                 desc="Works the AWA, Montreal and Bill Watts' UWF, and tours New Japan."),
            dict(year="1988", title="The Varsity Club and Starrcade",
                 desc="Moves to Jim Crockett Promotions, joins the Varsity Club, and beats Mike "
                      "Rotunda for the TV title on December 26."),
            dict(year="1989", title="The Steiner Brothers",
                 desc="Teams with Scott and wins the NWA World Tag titles from the Freebirds on "
                      "November 1."),
            dict(year="1991", title="Match of the Year, twice over",
                 desc="IWGP tag titles over Hase and Sasaki in Tokyo on March 21, the Observer's "
                      "Match of the Year. Beats Sting and Lex Luger at SuperBrawl I on May 19, "
                      "PWI's Match of the Year."),
            dict(year="1992", title="To the WWF",
                 desc="Second IWGP reign in June. Leaves WCW after a contract dispute with Bill "
                      "Watts and joins the WWF in December."),
            dict(year="1993", title="Raw, WrestleMania, tag gold",
                 desc="The first Raw on January 11, WrestleMania IX over the Headshrinkers, and two "
                      "WWF tag title reigns in June."),
            dict(year="1995", title="ECW and New Japan",
                 desc="Substitutes for Sabu at Three Way Dance in April, works ECW with Scott from "
                      "July to October, and wrestles full-time for New Japan."),
            dict(year="1996", title="Back in WCW",
                 desc="Returns on the March 11 Nitro. A three-day tag reign in July."),
            dict(year="1997", title="DiBiase's team",
                 desc="Ted DiBiase becomes their manager on August 4. Tag titles from Scott Hall "
                      "and Syxx on October 13."),
            dict(year="1998", title="Scott turns",
                 desc="SuperBrawl VIII, February 22. A May ambush costs him shoulder surgery. At "
                      "Halloween Havoc he wins the tag titles and then beats Scott."),
            dict(year="1999", title="Television champion again",
                 desc="Beats Booker T at Slamboree on May 9, wins the belt back on October 24, and "
                      "re-forms the Varsity Club at Starrcade."),
            dict(year="2001", title="United States champion, then WCW closes",
                 desc="Wins the US title on February 5, loses it at Greed on March 18, and wrestles "
                      "his last WCW match on the final Thunder."),
            dict(year="2004", title="Real estate",
                 desc="Starts selling real estate in mid-2004 while working Pro Wrestling Noah."),
            dict(year="2006", title="Elected to the school board",
                 desc="Wins Cherokee County's District 4 seat as a write-in after being barred "
                      "from the primary ballot under his ring name."),
            dict(year="2007", title="TNA with Scott",
                 desc="Feuds with Team 3D and beats them at Hard Justice and in a tables match at "
                      "Bound for Glory. Released in TNA budget cuts in January 2008."),
            dict(year="2019", title="Last match",
                 desc="Teams with Kazushi Miyamoto in Tokyo on September 19. Wikipedia's team "
                      "article lists a 2020 six-man, unconfirmed."),
            dict(year="2022", title="Hall of Fame",
                 desc="Celebrates Bron Breakker's NXT title win on January 4, his first WWE "
                      "appearance since 1994. Bron inducts Rick and Scott on April 1."),
            dict(year="2026", title="Re-elected",
                 desc="Unopposed in the May 19 Republican primary with 4,751 votes. Ballotpedia "
                      "lists him as the November 3 winner."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners who became problems, and one brother.",
        cards=[
            dict(name="Scott Steiner",
                 desc="His partner for nine years, until SuperBrawl VIII. Scott and Brian Adams "
                      "put him out in May 1998; their Fall Brawl and World War 3 matches ended in "
                      "no contests, and Rick won the No DQ match at Halloween Havoc 1998."),
            dict(name="Mike Rotunda",
                 desc="The Varsity Club leader he beat for the TV title at Starrcade '88. Rotunda "
                      "took it back 56 days later. They reunited in 1999."),
            dict(name="Booker T", slug="booker-t",
                 desc="Took the TV title from him at Slamboree 1999 and lost the US title to him at "
                      "Greed 2001, WCW's last pay-per-view."),
            dict(name="The Outsiders",
                 desc="Kevin Nash and Scott Hall. Four tag title changes between them from January "
                      "1997 to February 1998, ending with Scott's turn."),
            dict(name="Buff Bagwell",
                 desc="Teamed with him at Halloween Havoc 1998 and turned on him in the middle of "
                      "the title win. Rick won anyway."),
            dict(name="Team 3D",
                 desc="Bully Ray and D-Von. The Steiners beat them in North Carolina in February "
                      "2007, then feuded with them in TNA through Bound for Glory."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Family &amp; Public Life",
        lead="Off camera he has been a realtor and an elected official longer than he was a WCW star.",
        rows=[
            dict(when="2004&ndash;", title="Rick Steiner and Associates", kind="Real estate",
                 desc="Selling real estate since mid-2004, in the north Atlanta suburbs."),
            dict(when="2006&ndash;", title="Cherokee County Board of Education", kind="Office",
                 desc="District 4. Won as a write-in in 2006, then re-elected in 2010, 2014, 2018, "
                      "2022 and 2026, per Ballotpedia."),
            dict(when="2022", title="NXT New Year's Evil", kind="TV",
                 desc="Celebrated in the ring after Bron Breakker beat Tommaso Ciampa for the NXT "
                      "Championship on January 4, 2022."),
            dict(when="2022", title="WWE Hall of Fame ceremony", kind="TV",
                 desc="Opened the April 1, 2022 ceremony with Scott, inducted by Bron."),
            dict(when="2022", title="NXT, April 5", kind="TV",
                 desc="Kidnapped and caged by Joe Gacy and Harland in an angle tied to Bron's "
                      "NXT title feud."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("0:15", "Michigan fastest fall"),
            ("2",    "1991 Match of the Year awards"),
            ("12",   "Major tag title reigns"),
        ],
        rows=[
            dict(name="Fastest fall in Michigan wrestling history",
                 sub="15 seconds, per Michigan Athletics; 90 career wins at heavyweight."),
            dict(name="Two Match of the Year awards for 1991",
                 sub="Wrestling Observer: with Scott vs Hiroshi Hase and Kensuke Sasaki, Tokyo, "
                     "March 21. PWI: with Scott vs Sting and Lex Luger, SuperBrawl I, May 19."),
            dict(name="Twelve major tag title reigns",
                 sub="Eight WCW World, two WWF and two IWGP. Eleven were with Scott, the figure "
                     "Michigan Athletics cites for the team."),
            dict(name="Tag gold in WCW, New Japan and the WWF",
                 sub="With Scott, the first team to hold all three, per Wikipedia's team article."),
            dict(name="Wrestling Observer Best Gimmick, 1988",
                 sub="For the Varsity Club role. Also the Observer's Most Improved in 1986."),
            dict(name="PWI Tag Team of the Year, 1990 and 1993",
                 sub="With Scott. PWI ranked the team second of its 100 best of all time in 2003."),
            dict(name="Beat Randy Savage on January 4, 2000",
                 sub="Wikipedia calls it Savage's last singles match. Single source."),
            dict(name="Five school board elections won",
                 sub="2010, 2014, 2018, 2022 and 2026 per Ballotpedia, after the 2006 write-in win."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 12 tag "
                  "reigns count WCW World, WWF and IWGP titles; the US Tag reigns are listed in "
                  "Championships."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rick_Steiner"),
        dict(k="Wikipedia", v="The Steiner Brothers", href="https://en.wikipedia.org/wiki/Steiner_Brothers"),
        dict(k="WWE.com", v="Hall of Fame 2022 ceremony",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/class-of-2022/article/wwe-hall-of-fame-class-of-2022-induction-ceremony"),
        dict(k="Michigan Athletics", v="The Steiners at Michigan",
             href="https://mgoblue.com/news/2022/3/28/u-m-alums-pro-wrestling-legends-steiner-brothers-to-be-inducted-to-wwe-hof"),
        dict(k="Ballotpedia", v="Robert Rechsteiner, election history", href="https://ballotpedia.org/Robert_Rechsteiner"),
        dict(k="Wikipedia", v="WCW TV title history", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Television_Champions"),
        dict(k="Wikipedia", v="WCW tag title history", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/rick-steiner.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Rick Steiner Bron Breakker's father?",
            a="Yes. Bron Breakker was born Bronson Rechsteiner and is Rick's son, one of three. He "
              "inducted Rick and his uncle Scott into the WWE Hall of Fame on April 1, 2022.",
            q_ld="Is Rick Steiner Bron Breakker's father?",
            a_ld="Yes. Bron Breakker, born Bronson Rechsteiner, is the son of Rick Steiner and the "
                 "nephew of Scott Steiner. He inducted the Steiner Brothers into the WWE Hall of "
                 "Fame on April 1, 2022."),
        dict(
            q="Is Rick Steiner on a school board?",
            a="Yes. As Robert Rechsteiner he has represented District 4 on the Cherokee County "
              "School District board in Georgia since 2006. He won the 2026 Republican primary "
              "with 4,751 votes and no opponent, and Ballotpedia lists him as the November 3, "
              "2026 winner.",
            q_ld="Is Rick Steiner on a school board?",
            a_ld="Yes. Rick Steiner, under his legal name Robert Rechsteiner, has served on the "
                 "Cherokee County School District Board of Education in Georgia for District 4 "
                 "since 2006. Ballotpedia lists him as re-elected on November 3, 2026."),
        dict(
            q="Why did Rick Steiner run for office as a write-in?",
            a="In 2006 he was ruled ineligible for the Republican primary because he filed under "
              "the Steiner name instead of his legal name. He ran as a write-in and won the seat.",
            q_ld="Why was Rick Steiner a write-in candidate in 2006?",
            a_ld="Rick Steiner was ruled ineligible for the 2006 Republican primary for the "
                 "Cherokee County school board because he filed under his ring name instead of his "
                 "legal name, Robert Rechsteiner. He ran as a write-in candidate and won."),
        dict(
            q="Did Rick Steiner hold the WCW United States title?",
            a="Yes, once. He beat Shane Douglas for it on Nitro on February 5, 2001, retained "
              "against Dustin Rhodes at SuperBrawl Revenge, and lost it to Booker T at Greed on "
              "March 18, 2001.",
            q_ld="Was Rick Steiner a WCW United States Champion?",
            a_ld="Yes. Rick Steiner won the WCW United States Heavyweight Championship from Shane "
                 "Douglas on February 5, 2001 and lost it to Booker T at WCW Greed on March 18, "
                 "2001."),
        dict(
            q="How many times was Rick Steiner Television champion?",
            a="Three. He beat Mike Rotunda at Starrcade '88 on December 26, 1988, beat Booker T at "
              "Slamboree on May 9, 1999, and won it a third time at Halloween Havoc on October 24, "
              "1999 before giving it up through injury.",
            q_ld="How many times did Rick Steiner win the WCW World Television Championship?",
            a_ld="Rick Steiner won the WCW (originally NWA) World Television Championship three "
                 "times: December 26, 1988 at Starrcade, May 9, 1999 at Slamboree, and October 24, "
                 "1999 at Halloween Havoc."),
        dict(
            q="When did Scott Steiner turn on Rick?",
            a="At SuperBrawl VIII on February 22, 1998. During a tag title match with the "
              "Outsiders, Scott attacked Rick and handed the belts to Scott Hall and Kevin Nash, "
              "then joined the nWo.",
            q_ld="When did Scott Steiner turn on Rick Steiner?",
            a_ld="Scott Steiner turned on Rick Steiner at WCW SuperBrawl VIII on February 22, 1998, "
                 "costing the Steiner Brothers the WCW World Tag Team Championship and joining the "
                 "nWo."),
        dict(
            q="Did Rick Steiner wrestle in college?",
            a="Yes, at heavyweight for the University of Michigan. He was second at the 1983 Big "
              "Ten Championships, qualified for the NCAA tournament, won 90 matches, and set the "
              "program's fastest fall at 15 seconds. He earned a degree in education.",
            q_ld="Did Rick Steiner wrestle at the University of Michigan?",
            a_ld="Yes. Rick Steiner, as Rob Rechsteiner, wrestled heavyweight for the University of "
                 "Michigan, placed second at the 1983 Big Ten Championships, qualified for the NCAA "
                 "tournament, and holds the program record for fastest fall at 15 seconds."),
        dict(
            q="What was the Varsity Club?",
            a="A late-1980s NWA stable of former amateur athletes: Mike Rotunda and Rick Steiner, "
              "managed by Kevin Sullivan. Rick played the slow-witted muscle until the fans "
              "adopted him. The three revived the group at Starrcade 1999.",
            q_ld="What was the Varsity Club in wrestling?",
            a_ld="The Varsity Club was an NWA stable formed in 1988 with Mike Rotunda, Rick Steiner "
                 "and manager Kevin Sullivan. It was revived in WCW at Starrcade 1999."),
        dict(
            q="Did the Steiner Brothers wrestle in ECW?",
            a="Yes. Rick first appeared in April 1995 as Sabu's replacement at Three Way Dance. "
              "The brothers worked ECW from July 28 to October 28, 1995, against the Dudleys, the "
              "Eliminators, and Raven and Stevie Richards.",
            q_ld="Did Rick Steiner wrestle in ECW?",
            a_ld="Yes. Rick Steiner appeared in ECW in April 1995 and wrestled there with Scott "
                 "Steiner from July 28 to October 28, 1995."),
        dict(
            q="When was Rick Steiner inducted into the WWE Hall of Fame?",
            a="April 1, 2022, with Scott as the Steiner Brothers. Bron Breakker inducted them, and "
              "they were the first induction of the night.",
            q_ld="When was Rick Steiner inducted into the WWE Hall of Fame?",
            a_ld="Rick Steiner was inducted into the WWE Hall of Fame on April 1, 2022 as part of "
                 "the Steiner Brothers with his brother Scott. His son Bron Breakker inducted them."),
        dict(
            q="What is Rick Steiner doing in 2026?",
            a="He is retired from the ring, with no confirmed match since September 19, 2019. He "
              "serves on the Cherokee County school board, which Ballotpedia says re-elected him "
              "on November 3, 2026, and he works in real estate.",
            q_ld="What is Rick Steiner doing in 2026?",
            a_ld="As of November 9, 2026, Rick Steiner is retired from wrestling. He serves on the "
                 "Cherokee County School District Board of Education in Georgia, to which "
                 "Ballotpedia lists him as re-elected on November 3, 2026, and works in real "
                 "estate."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Robert Rechsteiner", sub="wrestled first as Rob Rechsteiner"),
        dict(label="Born", value="March 9, 1961", sub="Bay City, Michigan &middot; age 65"),
        dict(label="Billed from", value="Detroit, Michigan", sub="per Wikipedia"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm &middot; as billed"),
        dict(label="Weight", value="280 lb", sub="127 kg &middot; as billed"),
        dict(label="College", value="University of Michigan", sub="heavyweight; education degree"),
        dict(label="Trained by", value="Brad Rheingans &middot; Eddie Sharkey"),
        dict(label="Debut", value="1983", sub="introduced by George Steele"),
        dict(label="Last match", value="September 19, 2019",
             sub="W with Kazushi Miyamoto, Tokyo Championship Wrestling"),
        dict(label="Signature", value="Diving bulldog"),
        dict(label="Family", value="Brother Scott &middot; son Bron Breakker",
             sub="sons Hudson, Maveric and Bronson"),
        dict(label="Hall of Fame", value="Class of 2022", sub="with Scott, inducted by Bron"),
        dict(label="Office", value="Cherokee County BOE, District 4", sub="since 2006"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1961-03-09",
    bornplace="Bay City, Michigan, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=127,
    ld=dict(
        alternateName=["Robert Rechsteiner", "Rob Rechsteiner", "The Dog-Faced Gremlin"],
        award=["WCW World Television Championship (3 reigns)",
               "NWA/WCW World Tag Team Championship (8 reigns, 7 with Scott Steiner)",
               "WCW United States Heavyweight Championship (1 reign, 2001)",
               "WWF Tag Team Championship (2 reigns, with Scott Steiner)",
               "IWGP Tag Team Championship (2 reigns, with Scott Steiner)",
               "NWA/WCW United States Tag Team Championship (2 reigns)",
               "UWF World Tag Team Championship (1 reign, with Sting)",
               "PWI Match of the Year (1991)",
               "Wrestling Observer Newsletter Match of the Year (1991)",
               "George Tragos/Lou Thesz Professional Wrestling Hall of Fame (2014)",
               "WWE Hall of Fame (Class of 2022, The Steiner Brothers)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "WCW", "New Japan Pro-Wrestling",
                    "Tag team wrestling", "Real estate", "Public education governance"],
        description="Rick Steiner, born Robert Rechsteiner, is an American retired professional "
                    "wrestler and former University of Michigan heavyweight. He won the WCW World "
                    "Television Championship three times and the WCW United States Championship "
                    "once, and with his brother Scott as the Steiner Brothers won tag team titles "
                    "in WCW, New Japan and the WWF. He has served on the Cherokee County School "
                    "District board in Georgia since 2006. He is the father of WWE wrestler Bron "
                    "Breakker and was inducted into the WWE Hall of Fame in 2022.",
        sameAs=["https://en.wikipedia.org/wiki/Rick_Steiner",
                "https://ballotpedia.org/Robert_Rechsteiner"],
    ),
)
