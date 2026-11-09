# -*- coding: utf-8 -*-
"""Kerry Von Erich - dossier data.

Compiled November 9, 2026, from data/kerry-von-erich.md (every fact there carries a
URL). New page; no old page existed to harvest.

Memorial page. Kerry Von Erich died on February 18, 1993, at 33, on his father's
ranch in Denton County, Texas. The cause is stated once, as reported (suicide),
with no further detail. The status line describes legacy only. His arrests and the
indictment reported the day before his death are in the .md and kept off the page.

Deliberate omissions:
  * No career win-loss total. None is verifiable.
  * No Signature section. No star rating was opened in a source. PWI's 1984 Match
    of the Year (the Flair title win) is listed under feats instead.
  * No walk-out band. His entrance theme was not verified.
  * No social links. None existed in his lifetime.
  * Undated or result-unknown bouts stay in prose: his May 7, 1978 debut against
    Paul Perschmann, the October 13, 1990 IC defense against Haku, and the July 4,
    1984 six-man against the Freebirds (Observer Match of the Year, result not
    confirmed).
  * The family has no tag-team page on disk, so the factions slot links none.
"""

ROWS = [
    # ---- World Class, NWA and the territories
    dict(result="W", date="1980-03-24", promo="WWF",
         event="Madison Square Garden", opponent="Jose Estrada",
         stip="His Madison Square Garden debut", title=""),
    dict(result="W", date="1982-06-04", promo="NWA",
         event="World Class", opponent="Harley Race",
         stip="The win that moved him into main events", title=""),
    dict(result="L", date="1982-08-15", promo="NWA",
         event="World Class", opponent="Ric Flair",
         stip="Two out of three falls", title=""),
    dict(result="L", date="1982-12-25", promo="NWA", landmark=True,
         event="Christmas Star Wars", opponent="Ric Flair",
         stip="No-DQ cage, 18:43; Michael Hayes refereed, Terry Gordy slammed the cage door on him",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="1983-11-24", promo="NWA",
         event="World Class", opponent="Michael Hayes",
         stip="Loser-leaves-Texas cage match", title=""),
    dict(result="W", date="1984-05-06", promo="NWA", landmark=True,
         event="Parade of Champions, Texas Stadium", opponent="Ric Flair",
         stip="Backslide, 18:35, at the memorial show for his brother David",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1984-05-24", promo="NWA", landmark=True,
         event="Yokosuka, Japan", opponent="Ric Flair",
         stip="Flair regains the title after 18 days", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1984-10-29", promo="NWA",
         event="World Class", opponent="Gino Hernandez",
         stip="Title change, his fifth reign", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1985-09-28", promo="IND",
         event="AWA SuperClash", opponent="Jimmy Garvin",
         stip="Retains the title", title="NWA Texas Heavyweight Championship"),
    dict(result="L", date="1988-12-13", promo="IND", landmark=True,
         event="SuperClash III, Chicago", opponent="Jerry Lawler",
         stip="AWA vs WCWA unification, 18:53, stopped for blood",
         title="WCWA World Heavyweight Championship"),
    # ---- WWF, as the Texas Tornado
    dict(result="W", date="1990-07-28", promo="WWF", landmark=True,
         event="Saturday Night's Main Event XXVII", opponent="Buddy Rose",
         stip="Texas Tornado debut", title=""),
    dict(result="W", date="1990-08-27", promo="WWF", landmark=True,
         event="SummerSlam 1990", opponent="Mr. Perfect",
         stip="Discus punch, 5:15, replacing the injured Brutus Beefcake",
         title="Intercontinental Championship"),
    dict(result="L", date="1990-11-19", promo="WWF",
         event="Superstars taping", opponent="Mr. Perfect",
         stip="Ted DiBiase interfered; aired December 15, 1990",
         title="Intercontinental Championship"),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series 1990", opponent="Mr. Perfect's team",
         stip="With Ultimate Warrior and the Legion of Doom; Perfect eliminated him, his team won",
         title=""),
    dict(result="L", date="1991-01-19", promo="WWF", type="tag",
         event="Royal Rumble 1991", opponent="The 1991 Rumble field",
         stip="Entered fifth, eliminated by The Undertaker after nearly half an hour", title=""),
    dict(result="W", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="Dino Bravo",
         stip="Tornado Punch; his only WrestleMania", title=""),
    dict(result="W", date="1991-08-26", promo="WWF", type="tag",
         event="SummerSlam 1991", opponent="The Warlord & Power and Glory",
         stip="Six-man, with the British Bulldog and Ricky Steamboat", title=""),
    dict(result="L", date="1991-11-10", promo="WWF",
         event="Wrestling Challenge", opponent="The Undertaker",
         stip="Under four minutes", title=""),
    dict(result="W", date="1991-11-27", promo="WWF", type="tag",
         event="Survivor Series 1991", opponent="The opposing team",
         stip="With Sgt. Slaughter, Jim Duggan and Tito Santana; his team survived", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", type="tag",
         event="Royal Rumble 1992", opponent="The 1992 Rumble field",
         stip="Eliminated by Ric Flair in the match for the vacant WWF title; his last pay-per-view",
         title="WWF Championship (vacant)"),
    dict(result="L", date="1992-07-26", promo="WWF",
         event="Prime Time Wrestling", opponent="Shawn Michaels",
         stip="His last WWF TV match", title=""),
    # ---- Last year
    dict(result="NC", date="1993-01-23", promo="ECW",
         event="ECW Battle of the Belts", opponent="Sal Bellomo",
         stip="Double disqualification", title=""),
    dict(result="L", date="1993-02-12", promo="IND", type="tag", landmark=True,
         event="GWF, Dallas Sportatorium", opponent="Johnny Mantell & Black Bart",
         stip="With Chris Adams, lost by disqualification; his last match", title=""),
]

DATA = dict(
    slug="kerry-von-erich",
    name="Kerry Von Erich",
    realname="Kerry Gene Adkisson",
    epithet="The Texas Tornado",
    hook="Record & Legacy",
    art="kerry-von-erich",

    meta_desc=("Kerry Von Erich, 1960-1993: World Class star, NWA World Heavyweight Champion after "
               "beating Ric Flair at Texas Stadium in 1984, the Texas Tornado who took the "
               "Intercontinental title from Mr. Perfect at SummerSlam 1990, and a 2009 WWE Hall of "
               "Famer with his family. Sourced record and career."),
    og_desc=("The Freebirds and the cage door, the Parade of Champions title win, the 1986 "
             "motorcycle crash, the Texas Tornado and the Intercontinental title. He died February "
             "18, 1993, at 33."),
    tw_desc="Kerry Von Erich, 1960-1993: NWA World champion in 1984, Intercontinental champion in 1990.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1978",
    height_imp="6&#8242;3&#8243;",
    weight_lb="254",
    vitals_tagline="The Texas Tornado",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="IC", title="The Iron Claw", sub="A24 film, 2023 &middot; Jeremy Allen White as Kerry",
             tag="Read", href="https://en.wikipedia.org/wiki/The_Iron_Claw_(film)"),
        dict(ic="5&#9733;", title="Kerry vs. Flair, 1984", sub="WWE Classics feature",
             tag="Watch", href="https://www.wwe.com/classics/five-star-kerry-flair-parade-of-champions"),
        dict(ic="NWA", title="This Month in NWA History", sub="The 1984 title win, from the NWA",
             tag="Read", href="https://nationalwrestlingalliance.com/may-2024-magazine-this-month-in-history-kerry-von-erich"),
        dict(ic="WWE", title="The Von Erichs", sub="Hall of Fame profile &middot; WWE.com", tag="Visit",
             charity=True, href="https://www.wwe.com/superstars/vonerichs"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NWA World Champion 1984 &middot; Intercontinental Champion 1990 &middot; Hall of Fame 2009",
    hero_tag="Niagara Falls, New York &middot; billed from Denton, Texas &middot; <em>World Class &middot; "
             "NWA &middot; WWF &middot; 1978&ndash;1993</em>",
    now_label="1960&ndash;1993",
    now_bold="Died February 18, 1993, at 33",
    now_tail=(" &middot; inducted into the WWE Hall of Fame with the Von Erich family in 2009 "
              "&middot; played by Jeremy Allen White in The Iron Claw (2023)"),
    hstats=[
        dict(value="1",    x=True,  label="NWA World title reign"),
        dict(value="1",    x=True,  label="Intercontinental reign"),
        dict(value="18",   x=False, label="Days as NWA World champion"),
        dict(value="2009", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Texas Stadium to SummerSlam",
    vlabel="Est. 1978 &middot; Dallas, Texas",
    mono="KV",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Kerry Von Erich</b> was born Kerry Gene Adkisson in Niagara Falls, New York, on "
        "February 3, 1960, a son of the wrestler Fritz Von Erich. He was a record-setting high "
        "school discus thrower who trained for the 1980 Olympics, which the United States "
        "boycotted. His father trained him, and he debuted on May 7, 1978 in the Dallas "
        "promotion that Fritz renamed World Class Championship Wrestling in 1982. Kevin and "
        "David were already there. Mike and Chris followed. WWE calls Kerry the most successful "
        "wrestler of the family.",

        "World Class built its biggest story around the brothers and their friends the Fabulous "
        "Freebirds. On Christmas night 1982 Kerry challenged Ric Flair for the NWA World title "
        "in a cage. Fans had voted Freebird Michael Hayes in as special referee, and Terry Gordy "
        "held the cage key. Gordy slammed the door on Kerry's head, Hayes made a fast count, and "
        "Kerry lost when the match was stopped with him bleeding. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5+</span>'
        '<span class="pull-cap">years the Von Erich and Freebirds feud ran in World Class, starting on Christmas night 1982</span></span>'
        "The feud ran for more than five years. Kerry beat Hayes in a loser-leaves-Texas cage "
        "match on November 24, 1983. On July 4, 1984 Kerry, Kevin and Mike faced the Freebirds "
        "in the Wrestling Observer's Match of the Year.",

        "David died while touring Japan in February 1984. That May the family ran the David Von "
        "Erich Memorial Parade of Champions at Texas Stadium, and Kerry took the title shot that "
        "had been planned for David. On May 6, 1984 he reversed Flair's hip toss into a backslide "
        "and won the NWA World Heavyweight Championship in 18:35. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">18</span>'
        '<span class="pull-cap">days as NWA World Heavyweight Champion, May 6 to May 24, 1984</span></span>'
        "The crowd figure is disputed: the event record lists 32,123, while the NWA says more than "
        "45,000. Flair took the title back 18 days later in Yokosuka, Japan, on May 24. The NWA "
        "notes that Kerry's feet were reportedly on the ropes during the pin.",

        "On June 4, 1986 he crashed his motorcycle. He dislocated his hip and badly injured his "
        "right leg, and his right foot was later amputated. Accounts of how the foot was "
        "reinjured differ. He kept wrestling on a prosthesis and kept the amputation private. "
        "It became public after his death. He also became addicted to painkillers after the "
        "injury. He held the WCWA World title four times and lost it to Jerry Lawler at "
        "SuperClash III on December 13, 1988, when the referee stopped the unification match "
        "because Kerry was bleeding.",

        "The WWF signed him in June 1990 as the Texas Tornado. He debuted on Saturday Night's "
        "Main Event on July 28. At SummerSlam on August 27, 1990, he replaced the injured Brutus "
        "Beefcake and beat Mr. Perfect for the Intercontinental Championship in 5:15. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5:15</span>'
        '<span class="pull-cap">to beat Mr. Perfect for the Intercontinental title, SummerSlam, August 27, 1990</span></span>'
        "Perfect won it back at a November 19 taping with help from Ted DiBiase. Kerry beat Dino "
        "Bravo at WrestleMania VII, his only WrestleMania, and left the WWF in August 1992. He "
        "wrestled his last match at the Dallas Sportatorium on February 12, 1993.",

        "Kerry Von Erich died by suicide on February 18, 1993, on his father's ranch in Denton "
        "County, Texas. He was 33. His brothers David, Mike and Chris had died before him, and "
        "Fritz died in 1997. WWE inducted the family, Fritz, Kevin, David, Kerry, Mike and Chris, "
        "into its Hall of Fame on April 4, 2009 in Houston. Michael Hayes inducted them, and Kevin "
        "accepted. In 2023 the A24 film The Iron Claw told the family's story, with Jeremy Allen "
        "White as Kerry. His daughter Lacey wrestled as Lacey Von Erich.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "IND", "WWF", "ECW"],
        promo_labels={"NWA": "World Class &amp; NWA", "IND": "AWA &amp; indies", "WWF": "WWF",
                      "ECW": "ECW"},
        stats=[
            ("1&times;", "NWA World title"),
            ("1&times;", "Intercontinental"),
            ("4&times;", "WCWA World title"),
            ("1984",     "Parade of Champions"),
            ("1990",     "SummerSlam win"),
            ("1993",     "Last match"),
        ],
        lead=("Twenty-three documented bouts and title changes from 1980 to 1993, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. His 1978 debut and the 1984 Observer Match of the Year are in the "
              "prose because their results were not confirmed. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",        "NWA World reign"),
            ("1",        "Intercontinental reign"),
            ("4&times;", "WCWA World"),
            ("2009",     "Hall of Fame"),
        ],
        lead=("One reign on top of the NWA, one with the Intercontinental belt, and a long run of "
              "World Class gold, much of it with his brothers. Wikipedia counts about 40 titles; "
              "this page lists them by belt and does not adopt a total."),
        rows=[
            dict(ic="W", name="NWA World Heavyweight Championship", count="1",
                 sub="May 6, 1984, from Ric Flair at Texas Stadium &middot; lost to Flair May 24, "
                     "1984, Yokosuka, Japan &middot; <b>18 days</b>"),
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="August 27, 1990, from Mr. Perfect at SummerSlam &middot; lost to Perfect at a "
                     "November 19, 1990 taping, aired December 15"),
            dict(ic="WC", name="WCWA World Heavyweight Championship", count="4",
                 sub="World Class's own world title &middot; the last reign ended against Jerry "
                     "Lawler at SuperClash III, December 13, 1988"),
            dict(ic="AH", name="NWA American Heavyweight Championship", count="5",
                 sub="First won vacant from Gino Hernandez in 1980 &middot; fifth reign October 29, "
                     "1984, from Hernandez"),
            dict(ic="AT", name="NWA American Tag Team Championship", count="6",
                 sub="Partners include Terry Orndorff (October 25, 1981) and Bruiser Brody (June "
                     "17, 1983)"),
            dict(ic="6M", name="NWA World Six-Man Tag Team Championship (Texas)", count="6",
                 sub="With his brothers &middot; first July 4, 1983 with David and Kevin &middot; "
                     "regained December 31, 1984"),
            dict(ic="TX", name="NWA Texas Heavyweight Championship", count="3",
                 sub="Retained against Jimmy Garvin at AWA SuperClash, September 28, 1985"),
            dict(ic="TT", name="NWA World Tag Team Championship (Texas)", count="3",
                 sub="World Class's version of the tag title"),
            dict(ic="TG", name="NWA Texas Tag Team Championship", count="3", sub="World Class"),
            dict(ic="WT", name="WCWA World Tag Team &amp; Six-Man Championships", count="6",
                 sub="Four tag reigns and two six-man reigns"),
            dict(ic="MO", name="NWA Missouri Heavyweight Championship", count="1",
                 sub="1983, St. Louis Wrestling Club"),
            dict(ic="TX", name="USWF Texas Heavyweight Championship", count="1",
                 sub="Late 1992 &middot; lost to Dynamite Dixon in November 1992, his last title"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2009 with the Von Erich family &middot; April 4, 2009, Toyota Center, "
                     "Houston &middot; inducted by Michael Hayes"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Most of his gold came with family.",
        cards=[
            dict(era="World Class &middot; 1978&ndash;1990",
                 name="The Von Erichs",
                 members="Kerry, Kevin, David, Mike and Chris Von Erich; Fritz Von Erich",
                 desc="The sons of the promoter and the heroes of World Class. Kerry held the "
                      "Texas six-man title six times, the first on July 4, 1983 with David and "
                      "Kevin. WWE inducted the family into its Hall of Fame in 2009."),
            dict(era="World Class &middot; 1984",
                 name="Kerry, Kevin &amp; Mike",
                 members="Kerry, Kevin and Mike Von Erich",
                 desc="After David's death Mike took his place against the Freebirds. Their July 4, "
                      "1984 six-man was the Wrestling Observer's Match of the Year."),
            dict(era="WWF &middot; 1990&ndash;1991",
                 name="Survivor Series teams",
                 members="With Ultimate Warrior and the Legion of Doom (1990); with Sgt. Slaughter, "
                         "Jim Duggan and Tito Santana (1991)",
                 desc="His team won in 1990 even though Mr. Perfect eliminated him. In 1991 his "
                      "team survived."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One family name, one WWF name.",
        cards=[
            dict(mono="KV", era="World Class &middot; 1978&ndash;1990", name="Kerry Von Erich",
                 desc="The promoter's son and World Class's biggest star. He beat Flair for the "
                      "NWA World title in 1984 and held the WCWA World title four times."),
            dict(mono="C2", era="Undated", name="Cosmic Cowboy No. 2",
                 desc="Listed among his ring names. No source used here dates it."),
            dict(mono="TT", era="WWF &middot; 1990&ndash;1992", name="The Texas Tornado",
                 desc="Debuted July 28, 1990. Won the Intercontinental title from Mr. Perfect at "
                      "SummerSlam and finished opponents with the discus punch."),
            dict(mono="KV", era="Independents &middot; 1992&ndash;1993", name="Kerry Von Erich, again",
                 desc="Back in Texas after the WWF. He won the USWF Texas title, worked ECW's "
                      "Battle of the Belts, and wrestled his last match in the Sportatorium."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a discus ring in Texas to SummerSlam.",
        rows=[
            dict(year="1978", title="Debut",
                 desc="Trained by his father, he debuts on May 7, 1978 against Paul Perschmann in "
                      "Big Time Wrestling, the promotion that became World Class."),
            dict(year="1980", title="Olympic boycott, MSG debut",
                 desc="Trains for the 1980 Olympics in the discus; the U.S. boycott ends that. He "
                      "beats Jose Estrada at Madison Square Garden on March 24 and wins the vacant "
                      "NWA American title from Gino Hernandez."),
            dict(year="1982", title="Christmas in the cage",
                 desc="Beats Harley Race on June 4. On December 25 Terry Gordy slams the cage door "
                      "on him in his title match with Ric Flair, and the Freebirds feud begins."),
            dict(year="1983", title="Married; Hayes leaves Texas",
                 desc="Marries Cathy Murray on June 18. Wins the Texas six-man title with David and "
                      "Kevin on July 4 and beats Michael Hayes in a loser-leaves-Texas cage match on "
                      "November 24."),
            dict(year="1984", title="World champion",
                 desc="David dies in Japan in February. Kerry beats Ric Flair for the NWA World "
                      "title at Texas Stadium on May 6 and loses it back in Yokosuka on May 24."),
            dict(year="1986", title="The motorcycle crash",
                 desc="On June 4 he dislocates his hip and badly injures his right leg. The right "
                      "foot is later amputated, and he wrestles on a prosthesis."),
            dict(year="1988", title="SuperClash III",
                 desc="Feuds with Jerry Lawler in Memphis and loses the WCWA World title to him in "
                      "Chicago on December 13."),
            dict(year="1990", title="The Texas Tornado",
                 desc="Signs with the WWF in June, debuts July 28, and beats Mr. Perfect for the "
                      "Intercontinental title at SummerSlam on August 27. Perfect wins it back at a "
                      "November 19 taping."),
            dict(year="1991", title="WrestleMania VII",
                 desc="Beats Dino Bravo on March 24. His brother Chris dies on September 12."),
            dict(year="1992", title="Leaves the WWF",
                 desc="Eliminated by Ric Flair in the Royal Rumble on January 19. Loses to Shawn "
                      "Michaels on his last WWF TV match on July 26 and leaves in August."),
            dict(year="1993", title="Last match, and his death",
                 desc="Wrestles his last match at the Dallas Sportatorium on February 12. Dies on "
                      "February 18, at 33."),
            dict(year="2009", title="Hall of Fame",
                 desc="Inducted with the Von Erich family on April 4 in Houston by Michael Hayes."),
            dict(year="2023", title="The Iron Claw",
                 desc="A24 releases Sean Durkin's film about the family on December 22, with "
                      "Jeremy Allen White as Kerry."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of the biggest nights.",
        cards=[
            dict(name="Ric Flair", slug="ric-flair",
                 desc="Beat Kerry in two out of three falls in August 1982 and in the Christmas "
                      "cage match that December. Kerry beat him for the NWA World title on May 6, "
                      "1984, and Flair took it back 18 days later in Japan. Flair also eliminated "
                      "him from the 1992 Royal Rumble."),
            dict(name="The Fabulous Freebirds",
                 desc="Michael Hayes refereed the 1982 cage match and Terry Gordy slammed the door "
                      "on Kerry. Kerry ran Hayes out of Texas in a cage on November 24, 1983. In "
                      "2009 Hayes was the man who inducted the Von Erichs into the Hall of Fame."),
            dict(name="Mr. Perfect", slug="mr-perfect",
                 desc="Lost the Intercontinental title to Kerry at SummerSlam 1990, won it back at "
                      "a November 19 taping with Ted DiBiase's help, and eliminated him at Survivor "
                      "Series three days later."),
            dict(name="Jerry Lawler", slug="jerry-lawler",
                 desc="Feuded with him in Memphis in 1988 and won the SuperClash III unification "
                      "match in Chicago on December 13, 1988, when the referee stopped it for "
                      "Kerry's bleeding."),
            dict(name="Gino Hernandez",
                 desc="Kerry won the vacant NWA American Heavyweight title from him in 1980 and "
                      "took the same belt from him for his fifth reign on October 29, 1984."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film &amp; Legacy",
        lead="His story is told now mostly by others.",
        rows=[
            dict(when="2009", title="WWE Hall of Fame", kind="Honor",
                 desc="Inducted with Fritz, Kevin, David, Mike and Chris on April 4, 2009 at the "
                      "Toyota Center in Houston. Kevin accepted as the only living inductee."),
            dict(when="2016&ndash;22", title="Regional halls of fame", kind="Honor",
                 desc="St. Louis Wrestling Hall of Fame in 2016 and Memphis Wrestling Hall of Fame "
                      "in 2022."),
            dict(when="2023", title="The Iron Claw", kind="Film",
                 desc="Written and directed by Sean Durkin for A24. Premiered November 8, 2023 in "
                      "Dallas, released December 22. Jeremy Allen White plays Kerry, Zac Efron "
                      "plays Kevin. Chris is left out of the film; Durkin said his death was "
                      "&ldquo;one more tragedy that the film couldn&rsquo;t really withstand.&rdquo; "
                      "Dave Meltzer noted changes to the history and its order. It grossed $45.2 "
                      "million worldwide."),
            dict(when="TV", title="Dark Side of the Ring", kind="TV",
                 desc="Features him posthumously, per Wikipedia."),
            dict(when="Games", title="Wrestling video games", kind="Game",
                 desc="Appears posthumously in several titles, per Wikipedia."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("18:35", "To beat Flair in 1984"),
            ("5:15",  "To beat Mr. Perfect in 1990"),
            ("1984",  "PWI Match of the Year"),
        ],
        rows=[
            dict(name="NWA World Heavyweight Champion",
                 sub="May 6, 1984, at the David Von Erich Memorial Parade of Champions, Texas "
                     "Stadium. Crowd listed at 32,123 by the event record and at more than 45,000 "
                     "by the NWA."),
            dict(name="PWI Match of the Year, 1984",
                 sub="The title win over Ric Flair. PWI also named him its Most Popular Wrestler "
                     "of 1984."),
            dict(name="Wrestling Observer Match of the Year, 1984",
                 sub="With Kevin and Mike against the Fabulous Freebirds, July 4, 1984."),
            dict(name="Intercontinental Champion a month after his WWF debut",
                 sub="Debuted July 28, 1990; beat Mr. Perfect at SummerSlam on August 27, 1990."),
            dict(name="Wrestled after an amputation",
                 sub="His right foot was amputated after the 1986 crash. He wrestled on a "
                     "prosthesis and kept the amputation private."),
            dict(name="PWI rankings",
                 sub="No. 40 in the PWI 500 in 1991 and No. 24 in the PWI Years in 2003."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia "
                  "credits him with about 40 titles, which this page does not adopt as a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="The Von Erichs, Hall of Fame profile", href="https://www.wwe.com/superstars/vonerichs"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Kerry_Von_Erich"),
        dict(k="Wikipedia", v="Von Erich family", href="https://en.wikipedia.org/wiki/Von_Erich_family"),
        dict(k="NWA", v="This Month in NWA History: Kerry Von Erich",
             href="https://nationalwrestlingalliance.com/may-2024-magazine-this-month-in-history-kerry-von-erich"),
        dict(k="Wikipedia", v="Parade of Champions, May 6, 1984",
             href="https://en.wikipedia.org/wiki/1st_Von_Erich_Memorial_Parade_of_Champions"),
        dict(k="Wikipedia", v="Christmas Star Wars, 1982", href="https://en.wikipedia.org/wiki/WCCW_Star_Wars_(1982)"),
        dict(k="Wikipedia", v="SummerSlam 1990", href="https://en.wikipedia.org/wiki/SummerSlam_(1990)"),
        dict(k="Wikipedia", v="SuperClash III", href="https://en.wikipedia.org/wiki/SuperClash_III"),
        dict(k="Wikipedia", v="WWE Hall of Fame 2009", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2009)"),
        dict(k="Wikipedia", v="The Iron Claw (film)", href="https://en.wikipedia.org/wiki/The_Iron_Claw_(film)"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/kerry-von-erich.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Kerry Von Erich beat Ric Flair for the NWA World title?",
            a="On May 6, 1984, at the David Von Erich Memorial Parade of Champions at Texas Stadium. "
              "He reversed a hip toss into a backslide and won in 18:35. Flair won the title back "
              "18 days later, on May 24, 1984, in Yokosuka, Japan.",
            q_ld="When did Kerry Von Erich win the NWA World Heavyweight Championship?",
            a_ld="Kerry Von Erich beat Ric Flair for the NWA World Heavyweight Championship on May "
                 "6, 1984, at the David Von Erich Memorial Parade of Champions at Texas Stadium in "
                 "Irving, Texas. Flair regained the title on May 24, 1984, in Yokosuka, Japan."),
        dict(
            q="How many people saw the 1984 Parade of Champions?",
            a="Sources disagree. The event record lists 32,123 and a $402,000 gate. The NWA says "
              "more than 45,000.",
            q_ld="What was the attendance at the 1984 Parade of Champions?",
            a_ld="Figures differ. The 1st Von Erich Memorial Parade of Champions on May 6, 1984 is "
                 "listed at 32,123 with a $402,000 gate, while the NWA describes the crowd as more "
                 "than 45,000."),
        dict(
            q="How did the Von Erich and Freebirds feud start?",
            a="At Christmas Star Wars on December 25, 1982. Michael Hayes was special referee for "
              "Kerry's cage match with Ric Flair, and Terry Gordy slammed the cage door on Kerry. "
              "The feud ran for more than five years.",
            q_ld="How did the Von Erichs vs Fabulous Freebirds feud start?",
            a_ld="It began on December 25, 1982, when Terry Gordy slammed a cage door on Kerry Von "
                 "Erich during his NWA title match with Ric Flair, refereed by Freebird Michael "
                 "Hayes. The feud ran in World Class for more than five years."),
        dict(
            q="When did the Texas Tornado win the Intercontinental title?",
            a="At SummerSlam on August 27, 1990, in Philadelphia. He replaced the injured Brutus "
              "Beefcake and beat Mr. Perfect in 5:15 with the discus punch. Perfect won it back at "
              "a November 19, 1990 taping that aired December 15.",
            q_ld="When did Kerry Von Erich win the Intercontinental Championship?",
            a_ld="Kerry Von Erich, as the Texas Tornado, beat Mr. Perfect for the WWF "
                 "Intercontinental Championship at SummerSlam on August 27, 1990. He lost it back "
                 "to Mr. Perfect in a match taped November 19, 1990."),
        dict(
            q="What happened in Kerry Von Erich's motorcycle accident?",
            a="On June 4, 1986 he dislocated his hip and badly injured his right leg. His right foot "
              "was later amputated. He wrestled on a prosthesis and kept it private until after his "
              "death.",
            q_ld="What happened to Kerry Von Erich's foot?",
            a_ld="Kerry Von Erich injured his right leg in a motorcycle accident on June 4, 1986, "
                 "and his right foot was later amputated. He wrestled on a prosthesis, and the "
                 "amputation was not public until after his death."),
        dict(
            q="When did Kerry Von Erich die?",
            a="On February 18, 1993, on his father's ranch in Denton County, Texas. He was 33. The "
              "cause was reported as suicide.",
            q_ld="When did Kerry Von Erich die?",
            a_ld="Kerry Von Erich died on February 18, 1993, at age 33, in Denton County, Texas. "
                 "His death was reported as a suicide."),
        dict(
            q="Is Kerry Von Erich in the WWE Hall of Fame?",
            a="Yes, with his family in the Class of 2009. Fritz, Kevin, David, Kerry, Mike and Chris "
              "were inducted on April 4, 2009 in Houston by Michael Hayes. Kevin accepted.",
            q_ld="Is Kerry Von Erich in the WWE Hall of Fame?",
            a_ld="Yes. Kerry Von Erich was inducted into the WWE Hall of Fame with the Von Erich "
                 "family on April 4, 2009, in Houston, Texas. Michael Hayes inducted the family."),
        dict(
            q="Who plays Kerry Von Erich in The Iron Claw?",
            a="Jeremy Allen White. The A24 film, written and directed by Sean Durkin, was released "
              "on December 22, 2023. Zac Efron plays Kevin.",
            q_ld="Who played Kerry Von Erich in The Iron Claw?",
            a_ld="Jeremy Allen White played Kerry Von Erich in The Iron Claw, the 2023 A24 film "
                 "written and directed by Sean Durkin."),
        dict(
            q="Why is Chris Von Erich not in The Iron Claw?",
            a="Director Sean Durkin said Chris's death was &ldquo;one more tragedy that the film "
              "couldn&rsquo;t really withstand.&rdquo; Parts of Chris's life were folded into the "
              "film's Mike.",
            q_ld="Why was Chris Von Erich left out of The Iron Claw?",
            a_ld="Director Sean Durkin said Chris Von Erich's death was one more tragedy the film "
                 "could not withstand, so elements of his life were combined into the character of "
                 "Mike Von Erich."),
        dict(
            q="Did Kerry Von Erich wrestle at WrestleMania?",
            a="Once. He beat Dino Bravo at WrestleMania VII on March 24, 1991, with the Tornado "
              "Punch.",
            q_ld="Did Kerry Von Erich wrestle at WrestleMania?",
            a_ld="Yes, once. As the Texas Tornado he beat Dino Bravo at WrestleMania VII on March "
                 "24, 1991."),
        dict(
            q="What was Kerry Von Erich's finishing move?",
            a="The discus punch, a spinning punch the WWF called the Tornado Punch. Like his father "
              "he also used the Iron Claw.",
            q_ld="What was Kerry Von Erich's finishing move?",
            a_ld="Kerry Von Erich's finishing move was the discus punch, also called the Tornado "
                 "Punch. He also used the Iron Claw."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kerry Gene Adkisson"),
        dict(label="Born", value="February 3, 1960", sub="Niagara Falls, New York"),
        dict(label="Died", value="February 18, 1993", sub="Denton County, Texas &middot; age 33"),
        dict(label="Billed from", value="Denton, Texas", sub="WWE.com lists Dallas"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; as billed"),
        dict(label="Weight", value="254 lb", sub="115 kg &middot; as billed"),
        dict(label="Trained by", value="Fritz Von Erich", sub="his father"),
        dict(label="Debut", value="May 7, 1978", sub="vs Paul Perschmann, Big Time Wrestling"),
        dict(label="WWF debut", value="July 28, 1990", sub="Saturday Night's Main Event XXVII"),
        dict(label="Last match", value="February 12, 1993",
             sub="with Chris Adams vs Johnny Mantell &amp; Black Bart, GWF"),
        dict(label="Finisher", value="Discus punch", sub="the Tornado Punch &middot; Iron Claw"),
        dict(label="Hall of Fame", value="Class of 2009", sub="with the Von Erich family"),
        dict(label="Also known as", value="The Texas Tornado &middot; Cosmic Cowboy No. 2"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1960-02-03",
    bornplace="Niagara Falls, New York, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=115,
    ld=dict(
        alternateName=["Kerry Gene Adkisson", "The Texas Tornado", "Texas Tornado",
                       "Cosmic Cowboy No. 2"],
        award=["NWA World Heavyweight Championship (1 reign, 1984)",
               "WWF Intercontinental Championship (1 reign, 1990)",
               "WCWA World Heavyweight Championship (4 reigns)",
               "NWA American Heavyweight Championship (5 reigns)",
               "NWA American Tag Team Championship (6 reigns)",
               "NWA World Six-Man Tag Team Championship, Texas version (6 reigns)",
               "NWA Texas Heavyweight Championship (3 reigns)",
               "WWE Hall of Fame (Class of 2009, as part of the Von Erich family)",
               "Pro Wrestling Illustrated Match of the Year (1984)",
               "Pro Wrestling Illustrated Most Popular Wrestler of the Year (1984)"],
        knowsAbout=["Professional wrestling", "World Class Championship Wrestling", "NWA", "WWF"],
        description="Kerry Von Erich (February 3, 1960 - February 18, 1993) was an American "
                    "professional wrestler, a son of Fritz Von Erich and a star of World Class "
                    "Championship Wrestling. He beat Ric Flair for the NWA World Heavyweight "
                    "Championship on May 6, 1984, at Texas Stadium, and as the Texas Tornado in the "
                    "WWF he beat Mr. Perfect for the Intercontinental Championship at SummerSlam "
                    "1990. He was inducted into the WWE Hall of Fame with his family in 2009 and "
                    "was portrayed by Jeremy Allen White in The Iron Claw (2023).",
        sameAs=["https://en.wikipedia.org/wiki/Kerry_Von_Erich",
                "https://www.wwe.com/superstars/vonerichs"],
    ),
)
