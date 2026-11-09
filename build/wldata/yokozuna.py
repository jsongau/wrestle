# -*- coding: utf-8 -*-
"""Yokozuna - dossier data.

Built from data/yokozuna.md (web-verified November 9, 2026). Sources: Wikipedia (Yokozuna; List of
WWE Champions; the 1971-2010 World Tag Team title list; Anoa'i family; WWE Hall of Fame 2012; the
event pages for SuperClash IV, Royal Rumble 1993 and 1994, WrestleMania IX, X and XII, King of the
Ring 1993, SummerSlam 1993 and 1996, Survivor Series 1993, 1994 and 1996, In Your House 1 and 2;
WWF WrestleMania: The Arcade Game), WWE.com (superstar profile, WWE Icons article), Slam Wrestling
(2000 obituary), the Wrestling Observer Newsletter of October 30, 2000, Bleacher Report and Game
Rant. Every record row carries a day-precision date from those sources.

Memorial page. Rodney Anoa'i died October 23, 2000, in Liverpool, England, at 34. The status line
describes legacy only. Cause is stated as the coroner's finding (pulmonary edema), with the
initial heart-failure report noted in the .md. No sensational detail about his weight.

Harvest audit: the old page carried a fabricated "421-198, 67%" record and a fake finish-method
breakdown, called SummerSlam 1993 a flag match he survived (it was a count-out loss with the title
retained), dated the first tag title win to In Your House on May 14, 1995 (won at WrestleMania XI
on April 2; May 14 was a defense), and put Kokina Maximus in All Japan (it was his AWA name; his
Japan work was New Japan as Great Kokina). All corrected. Its /wrestlers/smokin-gunns/ link
pointed at no page; the Smoking Gunns are plain text.

Deliberate omissions:
  * No Signature section. No Wrestling Observer or other published star rating for any Yokozuna
    match was verified, and the section is a rated grid (Randy Orton precedent).
  * No walk-out theme band. No entrance-theme title with a verifiable streaming link was found.
  * No social links or pulse. He died in 2000.
  * No AAA coverage. The brief asked for it, but no source records an AAA appearance; his Mexico
    work was the UWA (1990-1992), which is covered.
  * In Your House 8 (1996, vs Vader) has no record row: only the month is sourced.
  * The 1996 Survivor Series opponents include the replacement Razor Ramon and Diesel. They are
    not named, so the autolinker cannot send readers to the Scott Hall and Kevin Nash pages.
"""

ROWS = [
    dict(result="L", date="1990-04-08", promo="AWA",
         event="SuperClash IV, St. Paul", opponent="Yukon John Nord",
         stip="Lumberjack match, as Kokina Maximus", title=""),
    dict(result="W", date="1992-09-01", promo="WWF",
         event="Superstars taping, Hershey (untelevised)", opponent="Ron Neal",
         stip="Singles, as Kokina. First WWF match", title=""),
    dict(result="W", date="1992-10-31", promo="WWF", landmark=True,
         event="Superstars, Saskatoon", opponent="Bill Jordan",
         stip="TV debut as Yokozuna, with Mr. Fuji", title=""),
    dict(result="W", date="1992-11-25", promo="WWF",
         event="Survivor Series", opponent="Virgil",
         stip="Singles. Pay-per-view debut", title=""),
    dict(result="W", date="1993-01-11", promo="WWF", landmark=True,
         event="Monday Night Raw, first episode", opponent="Koko B. Ware",
         stip="The first match in Raw history. Banzai Drop", title=""),
    dict(result="W", date="1993-01-24", promo="WWF", landmark=True, type="tag",
         event="Royal Rumble, Sacramento", opponent="Royal Rumble field",
         stip="Entered 27th, seven eliminations, last out Randy Savage", title="WrestleMania title match"),
    dict(result="W", date="1993-04-04", promo="WWF", landmark=True,
         event="WrestleMania IX, Caesars Palace", opponent="Bret Hart",
         stip="8:55. Mr. Fuji throws salt in Hart's eyes", title="WWF Championship"),
    dict(result="L", date="1993-04-04", promo="WWF", landmark=True,
         event="WrestleMania IX, Caesars Palace", opponent="Hulk Hogan",
         stip="Impromptu challenge, 0:22. Fuji's salt hits Yokozuna", title="WWF Championship"),
    dict(result="W", date="1993-06-13", promo="WWF", landmark=True,
         event="King of the Ring, Fairborn, Ohio", opponent="Hulk Hogan",
         stip="13:08. A planted photographer's camera goes off in Hogan's face", title="WWF Championship"),
    dict(result="L", date="1993-08-30", promo="WWF", landmark=True,
         event="SummerSlam, Auburn Hills", opponent="Lex Luger",
         stip="17:58. Count-out loss, title retained", title="WWF Championship"),
    dict(result="L", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series, Boston Garden", opponent="Lex Luger, The Undertaker & the Steiner Brothers",
         stip="Foreign Fanatics vs All-Americans. Double count-out with the Undertaker", title=""),
    dict(result="W", date="1994-01-22", promo="WWF", landmark=True,
         event="Royal Rumble, Providence", opponent="The Undertaker",
         stip="Casket match, 14:20, with a crowd of heels helping", title="WWF Championship"),
    dict(result="W", date="1994-03-20", promo="WWF",
         event="WrestleMania X, Madison Square Garden", opponent="Lex Luger",
         stip="14:40. Luger disqualified for shoving referee Mr. Perfect", title="WWF Championship"),
    dict(result="L", date="1994-03-20", promo="WWF", landmark=True,
         event="WrestleMania X, Madison Square Garden", opponent="Bret Hart",
         stip="10:38, Roddy Piper refereeing. Ends a 280-day reign", title="WWF Championship"),
    dict(result="L", date="1994-05-16", promo="WWF",
         event="Raw", opponent="Earthquake",
         stip="Sumo match", title=""),
    dict(result="L", date="1994-06-19", promo="WWF", type="tag",
         event="King of the Ring, Baltimore", opponent="The Headshrinkers",
         stip="With Crush", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-11-23", promo="WWF", landmark=True,
         event="Survivor Series, San Antonio", opponent="The Undertaker",
         stip="Casket match, 15:24. Chuck Norris as special enforcer", title=""),
    dict(result="W", date="1995-04-02", promo="WWF", landmark=True, type="tag",
         event="WrestleMania XI, Hartford", opponent="The Smoking Gunns",
         stip="With Owen Hart. Revealed as Owen's mystery partner", title="WWF Tag Team Championship"),
    dict(result="W", date="1995-05-14", promo="WWF", type="tag",
         event="In Your House 1, Syracuse", opponent="The Smoking Gunns",
         stip="With Owen Hart, 5:44. Title retained", title="WWF Tag Team Championship"),
    dict(result="W", date="1995-07-23", promo="WWF", type="tag",
         event="In Your House 2, Nashville", opponent="Lex Luger & British Bulldog",
         stip="With Owen Hart. Yokozuna pins Luger. Title retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1995-09-24", promo="WWF", type="tag",
         event="In Your House: Triple Header, Saginaw", opponent="Diesel & Shawn Michaels",
         stip="Owen no-shows; the Bulldog substitutes. Owen runs in and is pinned", title="WWF Tag Team Championship"),
    dict(result="L", date="1995-09-25", promo="WWF", type="tag",
         event="Raw, Grand Rapids", opponent="The Smoking Gunns",
         stip="With Owen Hart. Titles returned to them, then lost the same night", title="WWF Tag Team Championship"),
    dict(result="L", date="1996-01-21", promo="WWF", type="tag",
         event="Royal Rumble", opponent="Royal Rumble field",
         stip="Three eliminations; thrown out by the winner, Shawn Michaels", title=""),
    dict(result="L", date="1996-03-31", promo="WWF", type="tag",
         event="WrestleMania XII, Anaheim", opponent="Vader, Owen Hart & British Bulldog",
         stip="With Ahmed Johnson and Jake Roberts, 13:08. Vader pins Roberts", title=""),
    dict(result="L", date="1996-08-18", promo="WWF",
         event="SummerSlam Free for All, Cleveland", opponent="Stone Cold Steve Austin",
         stip="1:52. The top rope breaks on a Banzai Drop", title=""),
    dict(result="L", date="1996-08-19", promo="WWF",
         event="Raw", opponent="Shawn Michaels",
         stip="Singles, against the champion", title="WWF Championship"),
    dict(result="NC", date="1996-11-17", promo="WWF", type="tag",
         event="Survivor Series, Madison Square Garden", opponent="Vader, Faarooq & two partners",
         stip="With Flash Funk, Jimmy Snuka and Savio Vega. No contest, 9:48. Last WWF TV", title=""),
    dict(result="L", date="1996-11-20", promo="WWF", landmark=True, type="tag",
         event="House show, White Plains, New York", opponent="Battle royal field",
         stip="Won by Rocky Maivia. His final WWF match", title=""),
    dict(result="L", date="1999-10-10", promo="IND", type="tag",
         event="Heroes of Wrestling", opponent="King Kong Bundy & Jim Neidhart",
         stip="With Jake Roberts", title=""),
    dict(result="W", date="2000-10-17", promo="IND", landmark=True, type="tag",
         event="All Star Wrestling, London", opponent="Spinner McKenzie & Drew McDonald",
         stip="With Greg Valentine. His final match, six days before his death", title=""),
]

DATA = dict(
    slug="yokozuna",
    name="Yokozuna",
    realname="Rodney Agatupu Anoa'i",
    epithet="Two-Time WWF Champion",
    hook="Record & Legacy",
    art="yokozuna",

    meta_desc=("Yokozuna (Rodney Anoa'i), 1966-2000: 1993 Royal Rumble winner, two-time WWF "
               "Champion, tag champion with Owen Hart, Anoa'i family member and 2012 WWE Hall of "
               "Famer. Every date sourced."),
    og_desc=("The Anoa'i family's first WWF Champion: the 1993 Royal Rumble, WrestleMania IX, King of "
             "the Ring 1993, the Lex Luger bodyslam, WrestleMania X and tag gold with Owen Hart. He "
             "died October 23, 2000, at 34."),
    tw_desc="Yokozuna, 1966-2000: Royal Rumble 1993, two WWF title reigns, WWE Hall of Fame 2012.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="6&#8242;4&#8243;",
    weight_lb="589",
    world_titles="2",
    vitals_tagline="Banzai",
    support_note="Hall of Fame &middot; Watch &middot; Play",
    sp_items=[
        dict(ic="HOF", title="WWE Hall of Fame", sub="Class of 2012 profile on WWE.com",
             tag="Read", href="https://www.wwe.com/superstars/yokozuna"),
        dict(ic="ICN", title="WWE Icons: Yokozuna", sub="Series premiere, January 31, 2021",
             tag="Watch", href="https://www.wwe.com/article/wwe-icons-premiere-wwe-network-yokozuna-2021-01-31"),
        dict(ic="2K", title="WWE 2K22 Banzai Pack", sub="Playable DLC, April 26, 2022",
             tag="Play", href="https://gamerant.com/wwe-2k22-banzai-pack/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Kokina &middot; Kokina Maximus &middot; Yokozuna",
    hero_tag="San Francisco, California &middot; <em>New Japan &middot; AWA &middot; UWA &middot; WWF &middot; 1985&ndash;2000</em>",
    now_label="1966&ndash;2000",
    now_bold="Died October 23, 2000, at 34",
    now_tail=(" &middot; in Liverpool, England, during a UK tour &middot; inducted into the WWE "
              "Hall of Fame in 2012"),
    hstats=[
        dict(value="2",    x=True,  label="WWF Championship reigns"),
        dict(value="2",    x=True,  label="Tag Team reigns with Owen Hart"),
        dict(value="1993", x=False, label="Royal Rumble winner"),
        dict(value="2012", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Anoa&rsquo;i family to WrestleMania IX",
    vlabel="Est. 1985 &middot; Trained by Afa and Sika",
    mono="YK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Yokozuna</b> was Rodney Agatupu Anoa&rsquo;i, born October 2, 1966 in San Francisco. "
        "His uncles Afa and Sika, the Wild Samoans, trained him, and he debuted in 1985. He came "
        "from the Anoa&rsquo;i family, the wrestling clan WWE now calls a dynasty. Wikipedia lists "
        "Roman Reigns, Rikishi and Umaga among his cousins and The Usos and Solo Sikoa as his "
        "nephews. The Rock belongs to the family through a bond rather than blood: his "
        "grandfather Peter Maivia and Afa and Sika&rsquo;s father were blood brothers. "
        "Before the WWF he worked as Kokina. He toured New Japan as Great Kokina from 1988 to "
        "1992, wrestled in the AWA as Kokina Maximus under Sheik Adnan Al-Kaissie, and won the "
        "UWA World Trios title in Mexico in 1991 as one of the Hawaiian Beasts.",

        "The WWF debuted him as Yokozuna on October 31, 1992, with Mr. Fuji at his side and a "
        "bucket of salt at ringside. The name is the top rank in sumo. He was billed from the "
        "Land of the Rising Sun at 589 pounds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">27</span>'
        '<span class="pull-cap">his entry number in the 1993 Royal Rumble, the first Rumble '
        'whose winner was promised a WrestleMania title match</span></span>'
        "On January 11, 1993 he won the first match in Raw history, over Koko B. Ware. On January "
        "24 he won the Royal Rumble in Sacramento, last throwing out Randy Savage. At WrestleMania "
        "IX on April 4 he beat Bret Hart for the WWF Championship after Fuji threw salt in "
        "Hart&rsquo;s eyes. Minutes later Hulk Hogan took the title from him in 22 seconds. He "
        "got it back at King of the Ring on June 13, 1993, and kept it for 280 days.",

        "The reign was built as a test of strength. On July 4, 1993, on the deck of the USS "
        "Intrepid, wrestlers and athletes lined up to try to slam him. Lex Luger arrived by "
        "helicopter and did it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">280</span>'
        '<span class="pull-cap">days in his second WWF Championship reign, June 13, 1993 to '
        'March 20, 1994</span></span>'
        "Luger beat him by count-out at SummerSlam, which did not move the title. Jim Cornette "
        "joined Fuji in his corner, and Yokozuna beat the Undertaker in a casket match at the 1994 "
        "Royal Rumble. At WrestleMania X on March 20, 1994 he survived Luger and then lost the "
        "title to Bret Hart, with Roddy Piper refereeing. In 1995 he and Owen Hart won the WWF Tag "
        "Team Championship at WrestleMania XI. His last WWF match was a battle royal on November "
        "20, 1996, and the company released him in May 1998 after he failed a New York State "
        "Athletic Commission physical.",

        "One correction. The old version of this page credited him with a 421&ndash;198 record "
        "and a 67 percent win rate. No source supports those numbers, and they are gone. It also "
        "called SummerSlam 1993 a flag match he survived. It was a title match he lost by "
        "count-out. It dated his first tag title win to May 14, 1995. He and Owen won the titles "
        "at WrestleMania XI on April 2, and May 14 was a defense. And it put Kokina Maximus in All "
        "Japan. That was his AWA name. His Japan work was for New Japan.",

        "Rodney Anoa&rsquo;i died on October 23, 2000, in his sleep at a hotel in Liverpool, "
        "England, while touring for All Star Wrestling. He was 34. Early reports said heart "
        "failure. The coroner found pulmonary edema, fluid in the lungs. His last match had been "
        "six days earlier in London, a tag win with Greg Valentine. WWE inducted him into its Hall "
        "of Fame on March 31, 2012 in Miami, with Rikishi and The Usos representing the family. "
        "He was the first wrestler of Samoan descent to hold the WWF Championship.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWF", "AWA", "IND"],
        promo_labels={"WWF": "WWF", "AWA": "AWA", "IND": "Independent"},
        stats=[
            ("2&times;",  "WWF Champion"),
            ("2&times;",  "WWF Tag Team Champion"),
            ("1993",      "Royal Rumble"),
            ("280",       "Days, second reign"),
            ("0:22",      "WrestleMania IX loss to Hogan"),
            ("2012",      "WWE Hall of Fame"),
        ],
        lead=("Thirty documented bouts, from a 1990 AWA loss as Kokina Maximus to his last match in "
              "London six days before he died. Every WWF title change he was part of is here, with "
              "the pay-per-view nights that defined him. This is a selected ledger, not a career "
              "count. No verified win&ndash;loss total exists, and none is published. Filter by "
              "promotion or match type, tap any column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWF Championship"),
            ("2&times;", "WWF Tag Team"),
            ("1&times;", "UWA World Trios"),
            ("1993",     "Royal Rumble"),
        ],
        lead=("Two world title reigns, one of them a few minutes long, and two tag reigns with Owen "
              "Hart, one of them shorter still. Dates and day counts come from the published title "
              "histories."),
        rows=[
            dict(ic="W", name="WWF Championship", count="2",
                 sub="April 4, 1993, def. Bret Hart at WrestleMania IX in Paradise, Nevada; lost to "
                     "Hulk Hogan the same night, a reign of less than one day &middot; June 13, "
                     "1993, def. Hogan at King of the Ring in Fairborn, Ohio; lost to Bret Hart at "
                     "WrestleMania X, March 20, 1994, after 280 days"),
            dict(ic="T", name="WWF World Tag Team Championship", count="2",
                 sub="With Owen Hart: April 2, 1995, def. the Smoking Gunns at WrestleMania XI in "
                     "Hartford, 175 days, ended at In Your House on September 24 with the British "
                     "Bulldog standing in for Owen &middot; September 25, 1995, titles returned on "
                     "Raw in Grand Rapids and lost to the Gunns the same night"),
            dict(ic="U", name="UWA World Trios Championship", count="1",
                 sub="April 1991, with Fatu and Samoan Savage as the Hawaiian Beasts, in Mexico. "
                     "Exact day not verified"),
            dict(ic="R", name="Royal Rumble", count="1",
                 sub="January 24, 1993, Sacramento: entered 27th, seven eliminations, last out "
                     "Randy Savage"),
            dict(ic="H", name="WWE Hall of Fame", count="1",
                 sub="Class of 2012, inducted posthumously on March 31, 2012 in Miami"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Yokozuna came from the Anoa&rsquo;i family. Two decades after his death, '
              'his cousin Roman Reigns, his nephews '
              '<a class="opp-link" href="/tag-teams/the-usos/">The Usos</a> and Solo Sikoa '
              'formed <a class="opp-link" href="/factions/the-bloodline/">The Bloodline</a> on '
              'WWE TV. He was never part of it. The tie is family.'),
        cards=[
            dict(era="UWA &middot; 1991",
                 name="The Hawaiian Beasts",
                 members="Great Kokina, Fatu, Samoan Savage",
                 desc=("A trio in Mexico&rsquo;s UWA. They won the UWA World Trios Championship in "
                       "April 1991, his first title.")),
            dict(era="New Japan &middot; 1992",
                 name="With the Samoan SWAT Team",
                 members="Great Kokina with the Samoan SWAT Team",
                 desc=("His last New Japan appearance came on the Battle Autumn tour in September "
                       "1992, a loss alongside the Samoan SWAT Team to Raging Staff. The WWF had "
                       "already started using him.")),
            dict(era="WWF &middot; 1992&ndash;1996",
                 name="Mr. Fuji and Jim Cornette",
                 members="Yokozuna, Mr. Fuji, Jim Cornette",
                 desc=("Fuji managed him from the 1992 debut and threw the salt at WrestleMania IX. "
                       "Cornette joined as spokesman before SummerSlam 1993. Yokozuna split from "
                       "Cornette in 1996 and briefly turned fan favorite.")),
            dict(era="WWF &middot; 1993",
                 name="The Foreign Fanatics",
                 members="Yokozuna, Ludvig Borga, Crush, Quebecer Jacques",
                 desc=("The heel team in the Survivor Series main event in Boston on November 24, "
                       "1993. Yokozuna and the Undertaker were counted out together, and Lex Luger "
                       "was the sole survivor for the All-Americans.")),
            dict(era="WWF &middot; 1995",
                 name="Owen Hart and Yokozuna",
                 members="Owen Hart, Yokozuna",
                 desc=("Owen revealed him as his mystery partner at WrestleMania XI on April 2, 1995, "
                       "and they beat the Smoking Gunns for the tag titles. They held them 175 days, "
                       "then got them back for one night after the disputed September 24 change.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four looks: the Samoan heavyweight, the AWA monster, the sumo champion, and the late turn.",
        cards=[
            dict(mono="KK", era="1985&ndash;1992", name="Kokina",
                 desc=("Giant Kokina, Great Kokina and Kokina the Samoan across Texas, the "
                       "Continental Wrestling Association, New Japan and Mexico&rsquo;s UWA. In "
                       "Germany in December 1988 he challenged Otto Wanz for the CWA title.")),
            dict(mono="KM", era="AWA &middot; 1989&ndash;1990", name="Kokina Maximus",
                 desc=("Managed by Sheik Adnan Al-Kaissie. His last AWA match was a lumberjack loss "
                       "to Yukon John Nord at SuperClash IV in St. Paul on April 8, 1990.")),
            dict(mono="YK", era="WWF &middot; 1992&ndash;1995", name="Yokozuna",
                 desc=("A sumo champion billed from the Land of the Rising Sun, with Mr. Fuji and "
                       "his salt. The ring name is the highest rank in professional sumo. He was "
                       "Samoan American, billed as representing Japan.")),
            dict(mono="YF", era="WWF &middot; 1996", name="Yokozuna, fan favorite",
                 desc=("He left Cornette and turned babyface during the Vader feud. Vader&rsquo;s "
                       "splash on his leg on Raw on April 8, 1996 was written as a broken leg.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From his uncles&rsquo; training to the Raw debut, the Intrepid, and the Hall of Fame.",
        rows=[
            dict(year="1966", title="Born in San Francisco",
                 desc="Born Rodney Agatupu Anoa&rsquo;i on October 2."),
            dict(year="1985", title="Debut",
                 desc="Trained by his uncles Afa and Sika, the Wild Samoans. Works as Kokina."),
            dict(year="1988", title="New Japan and Germany",
                 desc=("First New Japan tour as Great Kokina in August. Challenges Otto Wanz for the "
                       "CWA World Heavyweight title in December.")),
            dict(year="1989", title="Kokina Maximus",
                 desc="Debuts in the AWA, managed by Sheik Adnan Al-Kaissie."),
            dict(year="1990", title="SuperClash IV and Mexico",
                 desc=("Loses to Yukon John Nord at SuperClash IV on April 8. Starts in the UWA as "
                       "Great Kokina in February.")),
            dict(year="1991", title="First title",
                 desc=("Wins the UWA World Trios title in April as one of the Hawaiian Beasts. Plays "
                       "L&rsquo;Hawa&iuml;en in the French film L&rsquo;homme au masque d&rsquo;or.")),
            dict(year="1992", title="Yokozuna",
                 desc=("First WWF match as Kokina on September 1. TV debut as Yokozuna with Mr. Fuji "
                       "on October 31. Beats Virgil at Survivor Series on November 25.")),
            dict(year="1993", title="Champion",
                 desc=("Wins the first match in Raw history on January 11 and the Royal Rumble on "
                       "January 24. Wins and loses the WWF title at WrestleMania IX on April 4 and "
                       "regains it at King of the Ring on June 13. Luger slams him on the USS "
                       "Intrepid on July 4. PWI names him Most Improved Wrestler.")),
            dict(year="1994", title="Casket matches and WrestleMania X",
                 desc=("Beats the Undertaker in a casket match on January 22. Loses the title to "
                       "Bret Hart at WrestleMania X on March 20. Loses the casket rematch at "
                       "Survivor Series on November 23.")),
            dict(year="1995", title="Tag champion with Owen Hart",
                 desc="Wins the WWF Tag Team titles at WrestleMania XI on April 2 and holds them 175 days."),
            dict(year="1996", title="Vader, and the last WWF match",
                 desc=("Feuds with Vader and turns fan favorite. Loses to Austin on the Free for All "
                       "on August 18. Last WWF TV at Survivor Series on November 17, last WWF match "
                       "on November 20.")),
            dict(year="1998", title="Released",
                 desc="The WWF releases him in May after he fails a New York State Athletic Commission physical."),
            dict(year="2000", title="Final match, and October 23",
                 desc=("Wins a tag match with Greg Valentine in London on October 17. Dies in his "
                       "sleep in Liverpool on October 23, at 34.")),
            dict(year="2012", title="WWE Hall of Fame",
                 desc="Inducted posthumously on March 31 in Miami. Rikishi and The Usos represent the family."),
            dict(year="2021", title="WWE Icons",
                 desc="The first episode of WWE Icons, about his life, premieres on WWE Network on January 31."),
            dict(year="2022", title="WWE 2K22",
                 desc="Released as playable DLC in the Banzai Pack on April 26, alongside Umaga and Rikishi."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who stood across from him in the two years he held the top of the WWF.",
        cards=[
            dict(name="Bret Hart",
                 desc=("Yokozuna took the WWF title from Hart at WrestleMania IX with Fuji&rsquo;s "
                       "salt, and lost it back to him at WrestleMania X, a 10:38 match refereed by "
                       "Roddy Piper.")),
            dict(name="Hulk Hogan",
                 desc=("Hogan beat him in 22 seconds at WrestleMania IX. Yokozuna regained the title "
                       "at King of the Ring 1993, and Hogan left the WWF afterward.")),
            dict(name="Lex Luger",
                 desc=("Luger slammed him on the USS Intrepid on July 4, 1993, beat him by count-out "
                       "at SummerSlam without winning the title, and was disqualified against him at "
                       "WrestleMania X.")),
            dict(name="The Undertaker",
                 desc=("A double count-out at Survivor Series 1993, a casket match win at the 1994 "
                       "Royal Rumble, and a casket match loss at Survivor Series 1994 with Chuck "
                       "Norris as enforcer.")),
            dict(name="Vader",
                 desc=("Cornette&rsquo;s new monster in 1996. Vader&rsquo;s team beat his at "
                       "WrestleMania XII, and their Survivor Series match that November ended in a "
                       "no contest.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Memory",
        lead="Films, games and the WWE documentary series that opened with him. Verified entries only.",
        rows=[
            dict(when="1991", title="L&rsquo;homme au masque d&rsquo;or", kind="Film",
                 desc="French film. He plays L&rsquo;Hawa&iuml;en."),
            dict(when="1995", title="WWF WrestleMania: The Arcade Game", kind="Game",
                 desc="One of eight playable wrestlers in the arcade original. The Super NES port left him out."),
            dict(when="1996", title="The Mirror Has Two Faces", kind="Film",
                 desc="Appears as a sumo wrestler on a television screen."),
            dict(when="2013", title="WWE 2K14", kind="Game",
                 desc="Playable on the roster of the 30 Years of WrestleMania edition."),
            dict(when="2021", title="WWE Icons: Yokozuna", kind="TV",
                 desc="The series premiere on WWE Network, January 31, 2021."),
            dict(when="2022", title="WWE 2K22 Banzai Pack", kind="Game",
                 desc="DLC released April 26, 2022, with Umaga, Rikishi, Omos and Kacy Catanzaro."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The firsts and honors the sources support.",
        stats=[
            ("280", "Days, second WWF title reign"),
            ("27",  "Royal Rumble entry, 1993"),
            ("5",   "PWI 500 rank, 1993"),
        ],
        rows=[
            dict(name="The first match in Raw history",
                 sub="Beat Koko B. Ware with the Banzai Drop on the first Monday Night Raw, January 11, 1993."),
            dict(name="First Rumble winner with a WrestleMania title shot",
                 sub=("1993 was the first year the Royal Rumble winner was promised a WWF title "
                      "match at WrestleMania. He won it, and the title.")),
            dict(name="First WWF Champion of Samoan descent",
                 sub="As recorded by Wikipedia. Won April 4, 1993 at WrestleMania IX."),
            dict(name="Two world titles in 1993",
                 sub="WrestleMania IX on April 4 and King of the Ring on June 13."),
            dict(name="PWI Most Improved Wrestler, 1993",
                 sub="The same year PWI ranked him No. 5 in the PWI 500."),
            dict(name="WWE Hall of Fame, 2012",
                 sub="Inducted posthumously on March 31, 2012 at the American Airlines Arena, Miami."),
        ],
        footnote=("No career win&ndash;loss total is published because none can be verified. His "
                  "billed weight was 589 lb. Reported real weights changed by the year and are not "
                  "used as a stat here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Yokozuna_(wrestler)"),
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/yokozuna"),
        dict(k="Wikipedia", v="WrestleMania IX", href="https://en.wikipedia.org/wiki/WrestleMania_IX"),
        dict(k="Wikipedia", v="WrestleMania X", href="https://en.wikipedia.org/wiki/WrestleMania_X"),
        dict(k="Wikipedia", v="WWF Champions list", href="https://en.wikipedia.org/wiki/List_of_WWE_Champions"),
        dict(k="Slam Wrestling", v="Obituary, October 2000",
             href="https://slamwrestling.net/index.php/2000/10/23/yokozuna-dead-at-34"),
        dict(k="WWE.com", v="WWE Icons premiere",
             href="https://www.wwe.com/article/wwe-icons-premiere-wwe-network-yokozuna-2021-01-31"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Yokozuna die?",
            a=("He died in his sleep on <b>October 23, 2000</b>, at a hotel in Liverpool, England, "
               "during a UK tour for All Star Wrestling. He was 34. Early reports said heart "
               "failure. The coroner attributed his death to pulmonary edema, fluid in the lungs. "
               "Police said foul play was not suspected."),
            q_ld="How did Yokozuna die?",
            a_ld=("Yokozuna, Rodney Anoa'i, died in his sleep on October 23, 2000, at a hotel in "
                  "Liverpool, England, during a UK tour. He was 34. The coroner attributed his death "
                  "to pulmonary edema.")),
        dict(
            q="Was Yokozuna a real sumo wrestler?",
            a=("No. He was Rodney Anoa&rsquo;i, a Samoan American from the Anoa&rsquo;i wrestling "
               "family, trained by his uncles Afa and Sika. The WWF presented him as a sumo champion "
               "from Japan. The ring name is the highest rank in professional sumo."),
            q_ld="Was Yokozuna a real sumo wrestler?",
            a_ld=("No. Yokozuna was Rodney Anoa'i, a Samoan American professional wrestler trained by "
                  "his uncles Afa and Sika. The WWF presented him as a sumo champion; yokozuna is the "
                  "highest rank in professional sumo.")),
        dict(
            q="How is Yokozuna related to Roman Reigns and The Rock?",
            a=("Roman Reigns is the son of Sika, one of Yokozuna&rsquo;s uncles, and Wikipedia "
               "lists him as a cousin. Rikishi and Umaga are cousins too, and The Usos and Solo "
               "Sikoa are listed as nephews. The Rock is family by a bond, not blood: his "
               "grandfather Peter Maivia and Afa and Sika&rsquo;s father were blood brothers."),
            q_ld="How is Yokozuna related to Roman Reigns and The Rock?",
            a_ld=("Yokozuna was a nephew of Afa and Sika Anoa'i. Roman Reigns, Sika's son, is listed as "
                  "his cousin, along with Rikishi and Umaga. The Usos and Solo Sikoa are listed as "
                  "his nephews. The Rock is connected through a blood-brother bond between his "
                  "grandfather Peter Maivia and the Anoa'i family, not by blood.")),
        dict(
            q="How many times was Yokozuna WWF Champion?",
            a=("Twice. He beat Bret Hart at WrestleMania IX on April 4, 1993 and lost the title to "
               "Hulk Hogan minutes later. He beat Hogan at King of the Ring on June 13, 1993 and held "
               "it 280 days, until Bret Hart beat him at WrestleMania X on March 20, 1994."),
            q_ld="How many times was Yokozuna WWF Champion?",
            a_ld=("Yokozuna was a two-time WWF Champion. He won it from Bret Hart at WrestleMania IX on "
                  "April 4, 1993, lost it to Hulk Hogan the same night, regained it from Hogan at King "
                  "of the Ring on June 13, 1993, and lost it to Bret Hart at WrestleMania X on March "
                  "20, 1994.")),
        dict(
            q="Who bodyslammed Yokozuna on July 4, 1993?",
            a=("Lex Luger. The WWF staged a bodyslam challenge on the deck of the USS Intrepid, and "
               "after several wrestlers and other athletes failed, Luger arrived by helicopter and "
               "slammed him. It earned Luger a title match at SummerSlam, where he won by count-out "
               "and the title stayed with Yokozuna."),
            q_ld="Who bodyslammed Yokozuna on July 4, 1993?",
            a_ld=("Lex Luger bodyslammed Yokozuna on July 4, 1993, aboard the USS Intrepid. It earned "
                  "Luger a WWF Championship match at SummerSlam 1993, which Luger won by count-out, so "
                  "the title stayed with Yokozuna.")),
        dict(
            q="Did Yokozuna win the Royal Rumble?",
            a=("Yes, in 1993 in Sacramento. He entered 27th, eliminated seven men and threw out Randy "
               "Savage last. It was the first Rumble whose winner was promised a WWF title match at "
               "WrestleMania, and he won the title there."),
            q_ld="Did Yokozuna win the Royal Rumble?",
            a_ld=("Yes. Yokozuna won the 1993 Royal Rumble on January 24, 1993 in Sacramento, entering "
                  "27th and last eliminating Randy Savage. It was the first Royal Rumble that earned "
                  "the winner a WWF Championship match at WrestleMania.")),
        dict(
            q="Who was Yokozuna&rsquo;s tag team partner?",
            a=("Owen Hart. Owen revealed him as his mystery partner at WrestleMania XI on April 2, "
               "1995, and they beat the Smoking Gunns for the WWF Tag Team Championship. That reign "
               "lasted 175 days. They were given the titles back on September 25, 1995, and lost "
               "them to the Gunns the same night."),
            q_ld="Who was Yokozuna's tag team partner?",
            a_ld=("Yokozuna won the WWF Tag Team Championship twice with Owen Hart in 1995, first at "
                  "WrestleMania XI on April 2, 1995, for a 175-day reign, then for less than a day on "
                  "September 25, 1995.")),
        dict(
            q="Is Yokozuna in the WWE Hall of Fame?",
            a=("Yes, the class of 2012. He was inducted posthumously on March 31, 2012 at the "
               "American Airlines Arena in Miami. His cousin Rikishi and Rikishi&rsquo;s sons, The "
               "Usos, represented the family."),
            q_ld="Is Yokozuna in the WWE Hall of Fame?",
            a_ld=("Yes. Yokozuna was inducted into the WWE Hall of Fame posthumously on March 31, 2012 "
                  "in Miami, represented by his cousin Rikishi and The Usos.")),
        dict(
            q="Who managed Yokozuna?",
            a=("Mr. Fuji, from his WWF debut in 1992, with a bucket of salt at ringside. Jim "
               "Cornette joined as his spokesman before SummerSlam 1993. Yokozuna split from "
               "Cornette in 1996. In the AWA as Kokina Maximus he was managed by Sheik Adnan "
               "Al-Kaissie."),
            q_ld="Who managed Yokozuna?",
            a_ld=("Mr. Fuji managed Yokozuna from his 1992 WWF debut, and Jim Cornette joined as his "
                  "spokesman in 1993. Earlier, in the AWA as Kokina Maximus, he was managed by Sheik "
                  "Adnan Al-Kaissie.")),
        dict(
            q="What was Yokozuna&rsquo;s finishing move?",
            a=("The Banzai Drop, a seated senton. He also used a leg drop. The "
               "Banzai Drop ended his 1996 Free for All match with Stone Cold Steve Austin the wrong "
               "way: the top rope broke and Austin won."),
            q_ld="What was Yokozuna's finishing move?",
            a_ld=("Yokozuna's finishing move was the Banzai Drop, a seated senton. He also used a leg "
                  "drop.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Rodney Agatupu Anoa&rsquo;i"),
        dict(label="Born", value="October 2, 1966", sub="San Francisco, California"),
        dict(label="Died", value="October 23, 2000",
             sub="Liverpool, England &middot; age 34 &middot; pulmonary edema, per the coroner"),
        dict(label="Billed from", value="The Land of the Rising Sun"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="193 cm, billed"),
        dict(label="Weight", value="589 lb",
             sub="267 kg, billed &middot; reported real weights ran from 505 lb in 1993 to 660 lb or more in 1996"),
        dict(label="Debut", value="1985", sub="as Kokina"),
        dict(label="Trained by", value="Afa and Sika Anoa&rsquo;i", sub="the Wild Samoans, his uncles"),
        dict(label="Family", value="Anoa&rsquo;i family",
             sub="cousin of Roman Reigns, Rikishi and Umaga &middot; The Usos and Solo Sikoa are nephews"),
        dict(label="Managers", value="Mr. Fuji &middot; Jim Cornette", sub="Fuji from 1992, Cornette from 1993"),
        dict(label="Finisher", value="Banzai Drop", sub="seated senton"),
        dict(label="Hall of Fame", value="WWE, 2012", sub="inducted posthumously, March 31, 2012, Miami"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1966-10-02",
    bornplace="San Francisco, California, U.S.",
    nationality="United States",
    height_cm=193,
    weight_kg=267,
    ld=dict(
        alternateName=["Rodney Anoa'i", "Rodney Agatupu Anoa'i", "Kokina", "Great Kokina",
                       "Kokina Maximus"],
        award=["WWF Championship (2 reigns)",
               "WWF World Tag Team Championship (2 reigns, with Owen Hart)",
               "UWA World Trios Championship (1 reign)",
               "Royal Rumble (1993)",
               "PWI Most Improved Wrestler of the Year (1993)",
               "WWE Hall of Fame (2012)"],
        knowsAbout=["Professional wrestling", "Anoa'i family", "WWF", "New Japan Pro-Wrestling",
                    "American Wrestling Association", "Universal Wrestling Association"],
        description=("Yokozuna, born Rodney Agatupu Anoa'i in San Francisco, was an American "
                     "professional wrestler of the Anoa'i family, trained by his uncles Afa and Sika. "
                     "He won the 1993 Royal Rumble, the WWF Championship twice in 1993, and the WWF "
                     "Tag Team Championship twice with Owen Hart in 1995. He died on October 23, "
                     "2000, in Liverpool, England, and was inducted into the WWE Hall of Fame in "
                     "2012."),
        sameAs=["https://en.wikipedia.org/wiki/Yokozuna_(wrestler)",
                "https://www.wwe.com/superstars/yokozuna"],
    ),
)
