# -*- coding: utf-8 -*-
""""The Magnificent" Don Muraco - dossier data.

Compiled November 16, 2026, from data/don-muraco.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. He is living and
retired in Hawaii. The latest dated profile is the ILWU feature of April 5, 2023;
searches on 2026-11-16 found no later news. The "now" fields describe that
standing, never invented activity.

Deliberate omissions:
  * No Signature section. No star rating for any Muraco match was verified,
    including the 1983 Snuka cage match.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No career win-loss total. Cagematch was not used and none was verified.
  * No social links. No official account was verified.
  * Surfing is not on the page. Neither Wikipedia nor the ILWU profile mentions it.
  * Bouts with no exact day (the May 1995 win over Greg Valentine, the October
    1988 last WWF match with Barry Horowitz) and bouts with no result in an opened
    source (Survivor Series 1987, Royal Rumble 1988, the 1985 MSG Hogan matches
    before the cage) are in the prose, not the record table.
"""

ROWS = [
    # ---- territories before the WWF
    dict(result="L", date="1974-05-28", promo="TERR",
         event="Championship Wrestling from Florida", opponent="Jack Brisco",
         stip="Disqualification after Muraco reverses Brisco's figure-four", title=""),
    # ---- WWF 1981-1984
    dict(result="W", date="1981-02-24", promo="WWF", landmark=True,
         event="WWF, Allentown, PA", opponent="Steve King",
         stip="WWF debut, with The Grand Wizard", title=""),
    dict(result="W", date="1981-06-20", promo="WWF", landmark=True,
         event="WWF on PRISM, Philadelphia", opponent="Pedro Morales",
         stip="Title change; first reign, 156 days", title="WWF Intercontinental"),
    dict(result="D", date="1981-10-24", promo="WWF",
         event="WWF", opponent="Bob Backlund",
         stip="60-minute draw with the WWF Champion", title=""),
    dict(result="L", date="1981-11-23", promo="WWF",
         event="Madison Square Garden", opponent="Pedro Morales",
         stip="Texas Death match; title change", title="WWF Intercontinental"),
    dict(result="W", date="1983-01-22", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Pedro Morales",
         stip="Title change with Lou Albano; second reign, 385 days", title="WWF Intercontinental"),
    dict(result="W", date="1983-10-17", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Jimmy Snuka",
         stip="Steel cage; Snuka dives off the cage onto him afterward", title=""),
    dict(result="L", date="1984-02-11", promo="WWF", landmark=True,
         event="Boston Garden", opponent="Tito Santana",
         stip="Sunset flip; ends a 385-day reign", title="WWF Intercontinental"),
    # ---- WWF 1985-1988
    dict(result="L", date="1985-06-21", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Hulk Hogan",
         stip="Steel cage, the end of three straight MSG main events", title=""),
    dict(result="W", date="1985-07-08", promo="WWF",
         event="King of the Ring 1985, Foxborough", opponent="Junkyard Dog",
         stip="Tournament first round", title=""),
    dict(result="W", date="1985-07-08", promo="WWF",
         event="King of the Ring 1985, Foxborough", opponent="Les Thornton",
         stip="Tournament quarterfinal", title=""),
    dict(result="W", date="1985-07-08", promo="WWF",
         event="King of the Ring 1985, Foxborough", opponent="Pedro Morales",
         stip="Tournament semifinal", title=""),
    dict(result="W", date="1985-07-08", promo="WWF", landmark=True,
         event="King of the Ring 1985, Foxborough", opponent="The Iron Sheik",
         stip="Final; the first King of the Ring, before 23,000", title="King of the Ring"),
    dict(result="D", date="1986-04-07", promo="WWF", landmark=True,
         event="WrestleMania 2, Uniondale", opponent="Paul Orndorff",
         stip="Double countout, 4:10; opening match, Mr. Fuji in his corner", title=""),
    dict(result="L", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III, Pontiac", opponent="The Can-Am Connection",
         stip="With Bob Orton, 5:37; opening match, Martel pins Muraco", title=""),
    dict(result="W", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Dino Bravo",
         stip="Tournament first round, disqualification, 4:53; Billy Graham in his corner",
         title="WWF Championship (vacant)"),
    dict(result="L", date="1988-03-27", promo="WWF", landmark=True,
         event="WrestleMania IV", opponent="Ted DiBiase",
         stip="Tournament quarterfinal, pinfall, 5:44", title="WWF Championship (vacant)"),
    dict(result="L", date="1988-08-29", promo="WWF",
         event="SummerSlam 1988", opponent="Dino Bravo", stip="Singles", title=""),
    # ---- territories 1988-1991
    dict(result="W", date="1988-12-03", promo="TERR",
         event="Stampede Wrestling, Calgary", opponent="Vokhan Singh",
         stip="Stampede debut", title=""),
    dict(result="W", date="1988-12-09", promo="TERR", landmark=True,
         event="Stampede Wrestling", opponent="Makhan Singh",
         stip="Title change", title="Stampede North American Heavyweight"),
    dict(result="W", date="1988-12-26", promo="TERR",
         event="AWA, Manitoba", opponent="Colonel DeBeers", stip="Singles", title=""),
    dict(result="D", date="1989-01-20", promo="TERR",
         event="AWA", opponent="Larry Zbyszko", stip="Double disqualification", title=""),
    dict(result="L", date="1989-03-24", promo="TERR",
         event="Stampede Wrestling", opponent="Davey Boy Smith",
         stip="Title change", title="Stampede North American Heavyweight"),
    dict(result="W", date="1990-04-07", promo="TERR",
         event="New Zealand", opponent="Haku", stip="Singles", title=""),
    dict(result="L", date="1991-01-12", promo="TERR",
         event="UWF", opponent="Steve Williams", stip="Herb Abrams's UWF", title=""),
    # ---- ECW and 1990s
    dict(result="W", date="1992-06-28", promo="IND",
         event="Independent", opponent="The Honky Tonk Man", stip="Singles", title=""),
    dict(result="W", date="1992-09-30", promo="ECW", landmark=True,
         event="ECW live event, Philadelphia", opponent="Jimmy Snuka",
         stip="Title change; first reign, 47 days", title="ECW Heavyweight"),
    dict(result="L", date="1992-11-16", promo="ECW",
         event="ECW live event, Philadelphia", opponent="The Sandman",
         stip="Title change", title="ECW Heavyweight"),
    dict(result="L", date="1993-03-04", promo="IND",
         event="Wrestling in Australia", opponent="Jake Roberts",
         stip="For the vacant title", title="AWF Heavyweight"),
    dict(result="W", date="1993-04-03", promo="ECW", landmark=True,
         event="Hardcore TV, Radnor, PA", opponent="The Sandman",
         stip="Title change; second reign, 127 days", title="ECW Heavyweight"),
    dict(result="L", date="1993-08-08", promo="ECW", landmark=True,
         event="Hardcore TV, Philadelphia", opponent="Tito Santana",
         stip="Title change; aired August 24, 1993", title="ECW Heavyweight"),
    dict(result="L", date="1998-05-22", promo="IND",
         event="Independent", opponent="The Honky Tonk Man", stip="Comeback match", title=""),
    dict(result="W", date="1999-01-09", promo="IND",
         event="Independent", opponent="The Kodiak Bear", stip="Singles", title=""),
    dict(result="W", date="2005-08-27", promo="IND", type="tag", landmark=True,
         event="WrestleReunion 2", opponent="Bob Armstrong & Brad Armstrong",
         stip="With his son Joe; his final match", title=""),
]

DATA = dict(
    slug="don-muraco",
    name="Don Muraco",
    realname="Don Muraco",
    epithet="The Magnificent",
    hook="Record, Titles & the Cage at the Garden",
    art="don-muraco",

    meta_desc=("\"The Magnificent\" Don Muraco: Sunset Beach heel, two-time WWF Intercontinental "
               "champion for 541 days, the 1983 Jimmy Snuka cage match at Madison Square Garden, "
               "the first King of the Ring, two-time ECW champion, the original \"Rock,\" 2004 Hall "
               "of Famer. Full sourced record."),
    og_desc=("The Magnificent Muraco: Pedro Morales, the Snuka cage dive, the first King of the Ring, "
             "Fuji Vice and two ECW title reigns, all sourced."),
    tw_desc="Don Muraco: 541 days with the Intercontinental belt, the first crown, and the man under Snuka's dive.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1970",
    height_imp="6&#8242;3&#8243;",
    weight_lb="275",
    vitals_tagline="The Magnificent",
    support_note="Merch &middot; Profile &middot; Interview",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/donmuraco"),
        dict(ic="ILWU", title="The Original Rock", sub="ILWU profile, 2023", tag="Read", charity=True,
             href="https://ilwu.org/the-original-rock-wrestling-hall-of-famer-ilwu-pensioner-don-the-rock-muraco-on-life-in-the-ring-and-on-the-docks"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; Intercontinental Champion twice &middot; the first King of the Ring",
    hero_tag="Sunset Beach, Hawaii &middot; <em>AWA &middot; WWF &middot; Stampede &middot; ECW &middot; "
             "1970&ndash;2005 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer, home in Hawaii",
    now_tail=(" &middot; a longshoreman and clerk with ILWU Local 142 from 1991 to 2016; the ILWU "
              "profiled him in April 2023"),
    hstats=[
        dict(value="541",  x=False, label="Days as IC Champion"),
        dict(value="2",    x=True,  label="ECW Title Reigns"),
        dict(value="1985", x=False, label="First King of the Ring"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Sunset Beach to the bottom of Snuka's dive",
    vlabel="Est. 1970 &middot; Sunset Beach, Hawaii",
    mono="DM",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Don Muraco</b> was the beach-bum heel from Oahu who held the Intercontinental "
        "Championship longer than almost anyone. He was born in Sunset Beach on September 10, "
        "1949, and won the 1967 Hawaii state amateur title for Punahou School. He picked "
        "wrestling over football and debuted in 1970. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">541</span>'
        '<span class="pull-cap">combined days as WWF Intercontinental Champion over two reigns, 1981 and 1983&ndash;84</span></span>'
        "His first break came in Verne Gagne's AWA, often in tag matches with Jimmy Snuka. He "
        "learned to work as a heel in California in 1975, where he won the NWA Americas title, and "
        "wrestled in Florida, San Francisco and Hawaii for the rest of the decade.",

        "He debuted in the WWF on February 24, 1981 and beat Pedro Morales for the "
        "Intercontinental title that June. Morales took it back in a Texas Death match in "
        "November. Muraco took it again on January 22, 1983 with Captain Lou Albano and held it "
        "for 385 days. He ate submarine sandwiches in the ring, dedicated his piledriver to "
        "commentators, and crowds chanted &ldquo;beach bum&rdquo; at him. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10.17.83</span>'
        '<span class="pull-cap">The Madison Square Garden cage match, and the Superfly Splash off the top of the cage</span></span>'
        "On October 17, 1983 he beat Jimmy Snuka in a steel cage at Madison Square Garden. Snuka "
        "climbed to the top of the cage afterward and came down on him with the Superfly Splash. "
        "Mick Foley, The Sandman, Tommy Dreamer and Bubba Ray Dudley were in the crowd. Tito "
        "Santana ended the reign in Boston on February 11, 1984.",

        "He came back in 1985 with Mr. Fuji and headlined three straight Garden cards against Hulk "
        "Hogan, ending in a cage loss on June 21. On July 8, 1985 he won the first King of the "
        "Ring at Sullivan Stadium, beating Junkyard Dog, Les Thornton, Pedro Morales and The Iron "
        "Sheik. He and Fuji filmed Fuji Vice and Fuji General for Tuesday Night Titans. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">WrestleMania openers: a double countout with Paul Orndorff at WrestleMania 2, a tag loss at WrestleMania III</span></span>'
        "He opened WrestleMania 2 and WrestleMania III. In November 1987 he saved Superstar "
        "Billy Graham from a three-on-one beating, Graham became his manager, and the fans "
        "cheered him as &ldquo;The&nbsp;Rock.&rdquo; WWE calls him the first WWE Superstar to carry "
        "that name. Graham was in his corner when he beat Dino Bravo and lost to Ted DiBiase in "
        "the WrestleMania IV tournament.",

        "A few details get crossed. Muraco was not on the WrestleMania I card. Wikipedia's "
        "biography dates his ECW title loss to Tito Santana as October 1, 1993, but the title "
        "list gives August 8, 1993, and Santana had already forfeited the belt to Shane Douglas "
        "by September 9. This page uses August 8. The ILWU profile says he joined the WWF in "
        "1980; his debut match was in February 1981.",

        "The WWF let him go in late 1988, and he later called it &ldquo;the best thing that ever "
        "happened to me.&rdquo; He won the Stampede North American title, worked the AWA, All "
        "Japan and the UWF. In 1992 and 1993 he held the ECW World Heavyweight Championship "
        "twice, back when it was the Eastern Championship Wrestling title. In 1991 he joined ILWU "
        "Local 142 on the Hawaii docks and worked there until 2016. Mick Foley inducted him into "
        "the WWE Hall of Fame on March 13, 2004. His last match was a 2005 tag win with his son "
        "Joe. As of November 16, 2026 he is retired and living in Hawaii.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["TERR", "WWF", "ECW", "IND"],
        promo_labels={"TERR": "Territories", "WWF": "WWF", "ECW": "ECW", "IND": "Independents"},
        stats=[
            ("541",      "IC days"),
            ("2&times;", "IC titles"),
            ("2&times;", "ECW titles"),
            ("1985",     "King of the Ring"),
            ("1970",     "Debut"),
            ("2005",     "Last match"),
        ],
        lead=("Thirty-four documented bouts and title changes from 1974 to 2005, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches with no exact day in the sources, and matches whose result the "
              "sources do not state, are in the prose instead. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Intercontinental"),
            ("2&times;", "ECW Heavyweight"),
            ("1985",     "King of the Ring"),
            ("2004",     "Hall of Fame"),
        ],
        lead=("Two Intercontinental reigns, two ECW reigns and the first crown. Counts follow "
              "Wikipedia&rsquo;s title lists. Where WWE&rsquo;s day count differs, both are given."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Heavyweight Championship", count="2",
                 sub="June 20, 1981, Philadelphia, from Pedro Morales, 156 days &middot; January 22, "
                     "1983, Madison Square Garden, from Morales, <b>385 days</b>, lost to Tito "
                     "Santana February 11, 1984 &middot; 541 combined (WWE: 539)"),
            dict(ic="KR", name="King of the Ring", count="1",
                 sub="The first tournament, July 8, 1985, Sullivan Stadium &middot; beat The Iron "
                     "Sheik in the final"),
            dict(ic="ECW", name="ECW Heavyweight Championship", count="2",
                 sub="September 30, 1992 from Jimmy Snuka, 47 days &middot; April 3, 1993 from The "
                     "Sandman, 127 days, lost to Tito Santana August 8, 1993 &middot; Eastern "
                     "Championship Wrestling era; WWE counts reigns only from 1994"),
            dict(ic="NA", name="Stampede North American Heavyweight Championship", count="1",
                 sub="December 9, 1988 from Makhan Singh &middot; lost to Davey Boy Smith, March 24, 1989"),
            dict(ic="AM", name="NWA Americas Heavyweight Championship", count="1", sub="1975, Los Angeles territory"),
            dict(ic="SF", name="NWA World Tag Team Championship (San Francisco)", count="1",
                 sub="With Masked Invader #1, 1975"),
            dict(ic="HI", name="ACCW and PCCW Heavyweight Championships", count="2",
                 sub="One reign each, per Wikipedia&rsquo;s list, undated"),
            dict(ic="WON", name="Wrestling Observer awards", count="2",
                 sub="Best Heel and Most Impressive Wrestler, 1981"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; March 13, 2004, inducted by Mick Foley"),
            dict(ic="PH", name="Professional Wrestling Hall of Fame", count="1", sub="Class of 2014"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four managers and one regular partner across seven WWF years.",
        cards=[
            dict(era="WWF &middot; 1981",
                 name="With The Grand Wizard",
                 members="Don Muraco; managed by The Grand Wizard",
                 desc="His first WWF manager, through the first Intercontinental title win over "
                      "Pedro Morales."),
            dict(era="WWF &middot; 1983&ndash;1984",
                 name="With Captain Lou Albano",
                 members="Don Muraco; managed by Lou Albano",
                 desc="The 385-day Intercontinental reign and the Snuka cage match."),
            dict(era="WWF &middot; 1985&ndash;1987",
                 name="With Mr. Fuji",
                 members="Don Muraco; managed by Mr. Fuji",
                 desc="The Hogan cage match, the first King of the Ring, Fuji Vice and Fuji General, "
                      "and both WrestleMania openers. Fuji was also one of his trainers, and "
                      "Muraco inducted him into the Hall of Fame in 2007."),
            dict(era="WWF &middot; 1986&ndash;1987",
                 name="With Bob Orton",
                 members="Don Muraco, Bob Orton Jr.",
                 desc="Allied with Adrian Adonis against Roddy Piper, then a regular team that lost "
                      "to the Can-Am Connection at WrestleMania III. They split in July 1987."),
            dict(era="WWF &middot; 1987&ndash;1988",
                 name="With Superstar Billy Graham",
                 members="Don Muraco; managed by Superstar Billy Graham",
                 desc="Muraco saved Graham from Butch Reed, One Man Gang and Slick in November "
                      "1987. Graham managed him through WrestleMania IV."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of it, and a few masks and costumes along the way.",
        cards=[
            dict(mono="MM", era="1979", name="The Magnificent M",
                 desc="A masked run that ended when he unmasked in 1979."),
            dict(mono="X", era="Georgia &middot; 1982", name="Dr. X",
                 desc="His Georgia name in 1982."),
            dict(mono="M", era="WWF &middot; 1981&ndash;1987", name="Magnificent Muraco",
                 desc="The sandwich-eating heel. Crowds chanted &ldquo;beach bum,&rdquo; and he "
                      "dedicated his piledriver to whoever annoyed him."),
            dict(mono="R", era="WWF &middot; 1987&ndash;1988", name="The Rock",
                 desc="The tie-dyed babyface with Superstar Billy Graham. Gorilla Monsoon kept "
                      "calling him Magnificent Muraco anyway."),
            dict(mono="AO", era="Other names", name="Aka Oni &middot; Don Morrow",
                 desc="Other ring names Wikipedia lists for him."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Punahou to the Garden to the Honolulu docks.",
        rows=[
            dict(year="1967", title="State champion",
                 desc="Wins the Hawaii state amateur title for Punahou School."),
            dict(year="1970", title="Debut",
                 desc="Starts in the Pacific Northwest, Florida and Los Angeles, then the AWA with "
                      "Jimmy Snuka."),
            dict(year="1975", title="Heel lessons in California",
                 desc="Wins the NWA Americas title and the San Francisco tag title."),
            dict(year="1981", title="WWF and the first IC title",
                 desc="Debuts February 24 and beats Pedro Morales June 20. Draws Bob Backlund for an "
                      "hour on October 24."),
            dict(year="1983", title="385 days",
                 desc="Takes the title back from Morales January 22, then the Snuka cage match on "
                      "October 17."),
            dict(year="1984", title="Santana takes it",
                 desc="Loses the title February 11 and leaves the WWF in August."),
            dict(year="1985", title="The first King",
                 desc="Back with Mr. Fuji. Loses a cage match to Hulk Hogan on June 21 and wins the "
                      "first King of the Ring on July 8."),
            dict(year="1986", title="WrestleMania 2",
                 desc="Opens the show with a double countout against Paul Orndorff."),
            dict(year="1987", title="The Rock",
                 desc="Opens WrestleMania III with Bob Orton, splits with him in July, and takes "
                      "Superstar Billy Graham as manager in November."),
            dict(year="1988", title="WrestleMania IV and out",
                 desc="Beats Dino Bravo, loses to Ted DiBiase, and is let go after an October match "
                      "in Italy. Wins the Stampede North American title in December."),
            dict(year="1990", title="UWF",
                 desc="Joins Herb Abrams's UWF in December and feuds with Cactus Jack."),
            dict(year="1991", title="The docks",
                 desc="Hired as a longshoreman, ILWU Local 142."),
            dict(year="1992", title="ECW Champion",
                 desc="Beats Jimmy Snuka September 30 and loses to The Sandman November 16."),
            dict(year="1993", title="ECW Champion again",
                 desc="Beats The Sandman April 3 and loses to Tito Santana August 8."),
            dict(year="1995", title="Retires",
                 desc="Beats Greg Valentine in May and steps away from the ring."),
            dict(year="2003", title="Hawai'i Championship Wrestling",
                 desc="Co-founds the promotion with Linda Bade. It runs until 2008."),
            dict(year="2004", title="Hall of Fame",
                 desc="Inducted by Mick Foley on March 13."),
            dict(year="2005", title="Last match",
                 desc="Teams with his son Joe to beat Bob and Brad Armstrong at WrestleReunion 2."),
            dict(year="2014", title="Professional Wrestling Hall of Fame",
                 desc="A second hall of fame."),
            dict(year="2016", title="Retires from the docks",
                 desc="Leaves the ILWU job after 25 years, ending as a clerk."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who took his belts, and the one who jumped off a cage onto him.",
        cards=[
            dict(name="Jimmy Snuka", slug="jimmy-snuka",
                 desc="AWA tag partners early on. Muraco beat him in the October 17, 1983 Garden "
                      "cage match and took the dive afterward, then took the ECW title from him on "
                      "September 30, 1992."),
            dict(name="Pedro Morales",
                 desc="They traded the Intercontinental title in 1981 and 1983, and Muraco beat him "
                      "again in the 1985 King of the Ring semifinal."),
            dict(name="Tito Santana", slug="tito-santana",
                 desc="Ended his second IC reign on February 11, 1984 and took the ECW title from him "
                      "on August 8, 1993."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Three straight Madison Square Garden main events in 1985, ending in Hogan's "
                      "cage win on June 21."),
            dict(name="The Sandman", slug="the-sandman",
                 desc="They traded the ECW title, in November 1992 and April 1993."),
            dict(name="Bob Backlund", slug="bob-backlund",
                 desc="A 60-minute draw on October 24, 1981, and a feud again in 1983."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life",
        lead="TV skits in the 1980s, a union card after.",
        rows=[
            dict(when="1985&ndash;86", title="Fuji Vice", kind="TV",
                 desc="A Miami Vice parody with Mr. Fuji on Tuesday Night Titans."),
            dict(when="1985&ndash;86", title="Fuji General", kind="TV",
                 desc="A General Hospital parody with Fuji, also on Tuesday Night Titans."),
            dict(when="1991&ndash;2016", title="ILWU Local 142", kind="Work",
                 desc="Longshoreman for McCabe, Hamilton and Renny, then a clerk."),
            dict(when="2003&ndash;2008", title="Hawai'i Championship Wrestling", kind="Promotion",
                 desc="Co-founder with Linda Bade and storyline commissioner until 2006."),
            dict(when="2023", title="The Original Rock", kind="Profile",
                 desc="The ILWU's feature on his ring and dock careers, April 5, 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("541", "Combined IC days"),
            ("174", "Combined ECW days"),
            ("1st", "King of the Ring"),
        ],
        rows=[
            dict(name="541 days as Intercontinental Champion",
                 sub="156 days in 1981 and 385 days in 1983&ndash;84. WWE counts 539."),
            dict(name="The first King of the Ring",
                 sub="July 8, 1985, Sullivan Stadium, four wins in one night."),
            dict(name="The other half of the cage dive",
                 sub="October 17, 1983, Madison Square Garden. Mick Foley inducted him into the Hall "
                     "of Fame and credits that night with his decision to wrestle."),
            dict(name="Opened two straight WrestleManias",
                 sub="WrestleMania 2 against Paul Orndorff, WrestleMania III with Bob Orton."),
            dict(name="The first WWE Superstar called The Rock",
                 sub="WWE.com&rsquo;s description. He also wrestled Rocky Johnson, Dwayne Johnson's "
                     "father."),
            dict(name="Two-time ECW Heavyweight Champion",
                 sub="174 combined days, 1992&ndash;93."),
            dict(name="Wrestling Observer Best Heel, 1981",
                 sub="Plus Most Impressive Wrestler the same year."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. WWE.com says he "
                  "inducted Jimmy Snuka into the Hall of Fame in 1996; no second source confirms it."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/donmuraco"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Don_Muraco"),
        dict(k="Wikipedia", v="Intercontinental Champions list", href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Wikipedia", v="ECW Champions list", href="https://en.wikipedia.org/wiki/List_of_ECW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="King of the Ring 1985", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1985)"),
        dict(k="ILWU", v="The Original Rock, April 5, 2023",
             href="https://ilwu.org/the-original-rock-wrestling-hall-of-famer-ilwu-pensioner-don-the-rock-muraco-on-life-in-the-ring-and-on-the-docks"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/don-muraco.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who won the Jimmy Snuka and Don Muraco cage match?",
            a="Muraco. On October 17, 1983 at Madison Square Garden, Snuka lost the steel cage match, "
              "then climbed to the top of the cage and hit the Superfly Splash on Muraco anyway.",
            q_ld="Who won the 1983 steel cage match between Don Muraco and Jimmy Snuka?",
            a_ld="Don Muraco won the steel cage match at Madison Square Garden on October 17, 1983. "
                 "Jimmy Snuka then climbed to the top of the cage and dove onto Muraco with the "
                 "Superfly Splash."),
        dict(
            q="How many times was Don Muraco Intercontinental Champion?",
            a="Twice. He beat Pedro Morales on June 20, 1981 and again on January 22, 1983. The two "
              "reigns add up to 541 days, or 539 by WWE's count.",
            q_ld="How many times did Don Muraco hold the WWF Intercontinental Championship?",
            a_ld="Don Muraco held the WWF Intercontinental Championship twice, in 1981 and from "
                 "January 22, 1983 to February 11, 1984, for 541 combined days."),
        dict(
            q="Who won the first King of the Ring?",
            a="Don Muraco, on July 8, 1985 at Sullivan Stadium in Foxborough, Massachusetts. He beat "
              "Junkyard Dog, Les Thornton, Pedro Morales and The Iron Sheik.",
            q_ld="Who won the first WWF King of the Ring tournament in 1985?",
            a_ld="Don Muraco won the first King of the Ring tournament on July 8, 1985, beating The "
                 "Iron Sheik in the final at Sullivan Stadium."),
        dict(
            q="Was Don Muraco the original Rock?",
            a="WWE calls him the first WWE Superstar to be called &ldquo;The&nbsp;Rock.&rdquo; He used the "
              "name as a babyface with Superstar Billy Graham in 1987 and 1988. He also wrestled "
              "Rocky Johnson, Dwayne Johnson's father.",
            q_ld="Was Don Muraco called The Rock before Dwayne Johnson?",
            a_ld="Yes. WWE describes Don Muraco as the first WWE Superstar to be called The Rock, a "
                 "name he used in 1987 and 1988 with Superstar Billy Graham as his manager."),
        dict(
            q="Did Don Muraco wrestle at WrestleMania?",
            a="Yes, three times. He drew with Paul Orndorff by double countout at WrestleMania 2, lost "
              "with Bob Orton to the Can-Am Connection at WrestleMania III, and went 1&ndash;1 in the "
              "WrestleMania IV tournament. He was not on the WrestleMania I card.",
            q_ld="Which WrestleManias did Don Muraco wrestle at?",
            a_ld="Don Muraco wrestled at WrestleMania 2, WrestleMania III and WrestleMania IV. He did "
                 "not appear on the WrestleMania I card."),
        dict(
            q="Was Superstar Billy Graham Don Muraco's manager?",
            a="Yes. In November 1987 Muraco saved Graham from a beating by Butch Reed, One Man Gang "
              "and Slick, and Graham became his manager. Graham was in his corner at WrestleMania IV.",
            q_ld="Did Superstar Billy Graham manage Don Muraco?",
            a_ld="Yes. Superstar Billy Graham managed Don Muraco from November 1987, including at "
                 "WrestleMania IV in March 1988."),
        dict(
            q="Was Don Muraco ECW Champion?",
            a="Twice. He beat Jimmy Snuka on September 30, 1992 and lost to The Sandman on November "
              "16. He beat The Sandman on April 3, 1993 and lost to Tito Santana on August 8, 1993.",
            q_ld="How many times was Don Muraco ECW Heavyweight Champion?",
            a_ld="Don Muraco was ECW Heavyweight Champion twice, in 1992 and 1993, for 174 combined "
                 "days. Tito Santana ended his second reign on August 8, 1993."),
        dict(
            q="Who managed Don Muraco in the WWF?",
            a="The Grand Wizard in 1981, Captain Lou Albano in 1983, Mr. Fuji from 1985, and "
              "Superstar Billy Graham from November 1987.",
            q_ld="Who were Don Muraco's managers in the WWF?",
            a_ld="Don Muraco was managed in the WWF by The Grand Wizard, Captain Lou Albano, Mr. Fuji "
                 "and Superstar Billy Graham."),
        dict(
            q="When was Don Muraco inducted into the WWE Hall of Fame?",
            a="March 13, 2004 in New York City, as part of the Class of 2004. Mick Foley inducted him.",
            q_ld="When was Don Muraco inducted into the WWE Hall of Fame?",
            a_ld="Don Muraco was inducted into the WWE Hall of Fame on March 13, 2004 by Mick Foley."),
        dict(
            q="What was Don Muraco's finishing move?",
            a="The piledriver. He liked to dedicate it to his opponent or to a commentator.",
            q_ld="What was Don Muraco's finishing move?",
            a_ld="Don Muraco's finishing move was the piledriver."),
        dict(
            q="Where is Don Muraco now?",
            a="He is retired and lives in Hawaii. He worked on the docks with ILWU Local 142 from "
              "1991 to 2016, and the union profiled him in April 2023. Searches in November 2026 "
              "found no newer news about him.",
            q_ld="What is Don Muraco doing now?",
            a_ld="As of November 16, 2026, Don Muraco is retired and lives in Hawaii. He worked as a "
                 "longshoreman and clerk with ILWU Local 142 from 1991 until 2016."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Ring name", value="Don Muraco"),
        dict(label="Born", value="September 10, 1949", sub="Sunset Beach, Oahu &middot; age 77"),
        dict(label="Billed from", value="Sunset Beach, Hawaii", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm, as billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; as billed"),
        dict(label="Amateur", value="1967 Hawaii state champion", sub="Punahou School"),
        dict(label="Trained by", value="Mr. Fuji &middot; Lonnie Mayne &middot; Dean Ho", sub="among others"),
        dict(label="Debut", value="1970"),
        dict(label="Last match", value="August 27, 2005", sub="W with his son Joe, WrestleReunion 2"),
        dict(label="Finisher", value="Piledriver"),
        dict(label="Hall of Fame", value="Class of 2004", sub="inducted by Mick Foley"),
        dict(label="Also known as", value="The Rock &middot; Dr. X &middot; The Magnificent M"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1949-09-10",
    bornplace="Sunset Beach, Hawaii, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=125,
    ld=dict(
        alternateName=["The Magnificent Muraco", "The Rock", "Dr. X", "The Magnificent M",
                       "Aka Oni", "Don Morrow"],
        award=["WWF Intercontinental Heavyweight Championship (2 reigns, 1981 and 1983-1984)",
               "King of the Ring (1985)",
               "ECW Heavyweight Championship (2 reigns, 1992-1993)",
               "Stampede North American Heavyweight Championship (1 reign)",
               "NWA Americas Heavyweight Championship (1 reign)",
               "WWE Hall of Fame (Class of 2004)",
               "Professional Wrestling Hall of Fame (Class of 2014)",
               "Wrestling Observer Newsletter Best Heel (1981)"],
        knowsAbout=["Professional wrestling", "WWE", "ECW", "Piledriver"],
        description="Don Muraco is an American retired professional wrestler from Sunset Beach, "
                    "Hawaii, known as The Magnificent Muraco. He was a two-time WWF "
                    "Intercontinental Champion, beat Jimmy Snuka in the 1983 Madison Square "
                    "Garden cage match that ended with Snuka's dive from the cage, won the first King of "
                    "the Ring in 1985, wrestled at WrestleMania 2, III and IV, and was a two-time "
                    "ECW Heavyweight Champion. He was inducted into the WWE Hall of Fame in 2004.",
        sameAs=["https://en.wikipedia.org/wiki/Don_Muraco",
                "https://www.wwe.com/superstars/donmuraco"],
    ),
)
