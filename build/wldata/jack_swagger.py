# -*- coding: utf-8 -*-
"""Jack Swagger (Jake Hager) - dossier data.

Compiled November 9, 2026, FROM data/jack-swagger.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 he is retired from pro
wrestling (announced August 7, 2025) apart from a one-night WWC return on June
27, 2026, is 1-2 in Power Slap, and is recovering from two eye surgeries after a
left-eye injury at Power Slap 23 on September 17, 2026 (Wrestling Inc, October
27, 2026). No update after October 27 was found.

Sections and deliberate omissions:
  * Slot 10 is "mma" with h2 "MMA Record": four Bellator bouts, 3-0 with one no
    contest. He never fought in the UFC. Power Slap is slap fighting, not MMA,
    so it sits in the lead, the career timeline and the FAQ, not the table.
  * No Signature section: no sourced star ratings found.
  * No walk-out theme band: entrance theme not verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Rows without a verified day (Blood & Guts 2021, Full Gear 2021, Ultima Lucha
    Cuatro) are left out of the ledger and kept in prose.
  * World-title count "2" counts WWE's ECW Championship (ECW brand, 2006-2010)
    as a world title, matching the Bobby Lashley page. Without it, 1.
  * The Real Americans and The Inner Circle have no tag-team or faction page on
    disk, so the factions slot links Cesaro and Chris Jericho by name.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- WWE developmental and ECW (2008-2009)
    dict(result="W", date="2008-02-15", promo="WWE", landmark=True,
         event="FCW, Florida State Fair, Tampa", opponent="Ted DiBiase Jr.",
         stip="Won a 23-man battle royal, then the final. First pro title",
         title="FCW Florida Heavyweight Championship"),
    dict(result="W", date="2008-03-22", promo="WWE",
         event="FCW, New Port Richey", opponent="Heath Miller",
         stip="Title unification. Undisputed FCW Heavyweight Champion",
         title="FCW Southern Heavyweight Championship"),
    dict(result="W", date="2008-09-09", promo="WWE", landmark=True,
         event="ECW", opponent="Local competitor",
         stip="Singles. Televised debut as Jack Swagger", title=""),
    dict(result="L", date="2008-09-18", promo="WWE",
         event="FCW", opponent="Sheamus",
         stip="Singles", title="FCW Florida Heavyweight Championship"),
    dict(result="W", date="2009-01-13", promo="WWE", landmark=True,
         event="ECW", opponent="Matt Hardy",
         stip="Singles. First WWE championship", title="ECW Championship"),
    dict(result="W", date="2009-01-25", promo="WWE",
         event="Royal Rumble", opponent="Matt Hardy",
         stip="Singles rematch", title="ECW Championship"),
    dict(result="W", date="2009-02-15", promo="WWE",
         event="No Way Out", opponent="Finlay",
         stip="Singles", title="ECW Championship"),
    dict(result="L", date="2009-04-26", promo="WWE", landmark=True,
         event="Backlash", opponent="Christian",
         stip="Singles. Ended a 104-day reign", title="ECW Championship"),
    dict(result="L", date="2009-05-17", promo="WWE",
         event="Judgment Day", opponent="Christian",
         stip="Singles rematch", title="ECW Championship"),
    dict(result="L", date="2009-06-07", promo="WWE", type="tag",
         event="Extreme Rules", opponent="Tommy Dreamer & Christian",
         stip="Hardcore triple threat. Dreamer pinned Swagger", title="ECW Championship"),
    dict(result="L", date="2009-08-23", promo="WWE",
         event="SummerSlam", opponent="MVP",
         stip="Singles", title=""),
    dict(result="L", date="2009-10-04", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="Kofi Kingston & The Miz",
         stip="Triple threat", title="WWE United States Championship"),
    # ---- World champion (2010)
    dict(result="W", date="2010-03-28", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XXVI", opponent="The ladder field",
         stip="Money in the Bank ladder match", title="Money in the Bank contract"),
    dict(result="W", date="2010-04-02", promo="WWE", landmark=True,
         event="SmackDown, Las Vegas", opponent="Chris Jericho",
         stip="Money in the Bank cash-in after Edge speared Jericho. Taped March 30, aired April 2",
         title="World Heavyweight Championship"),
    dict(result="W", date="2010-04-16", promo="WWE", type="tag",
         event="SmackDown", opponent="Edge & Chris Jericho",
         stip="Triple threat", title="World Heavyweight Championship"),
    dict(result="W", date="2010-04-25", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Randy Orton",
         stip="Extreme Rules match", title="World Heavyweight Championship"),
    dict(result="W", date="2010-05-23", promo="WWE",
         event="Over the Limit", opponent="Big Show",
         stip="Singles. Retained when he got himself disqualified", title="World Heavyweight Championship"),
    dict(result="L", date="2010-06-20", promo="WWE", type="tag", landmark=True,
         event="Fatal 4-Way", opponent="Rey Mysterio, CM Punk & Big Show",
         stip="Fatal four-way. Mysterio won the title", title="World Heavyweight Championship"),
    dict(result="L", date="2010-07-18", promo="WWE",
         event="Money in the Bank", opponent="Rey Mysterio",
         stip="Singles rematch", title="World Heavyweight Championship"),
    dict(result="L", date="2010-12-19", promo="WWE", type="tag",
         event="TLC", opponent="Kofi Kingston & Dolph Ziggler",
         stip="Triple threat ladder match", title="WWE Intercontinental Championship"),
    # ---- 2011-2012
    dict(result="W", date="2011-05-01", promo="WWE", type="tag",
         event="Extreme Rules", opponent="Jerry Lawler & Jim Ross",
         stip="Country Whipping match, with Michael Cole", title=""),
    dict(result="L", date="2011-10-02", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="Air Boom",
         stip="Tag, with Dolph Ziggler", title="WWE Tag Team Championship"),
    dict(result="W", date="2012-01-16", promo="WWE", landmark=True,
         event="Raw SuperShow", opponent="Zack Ryder",
         stip="Singles", title="WWE United States Championship"),
    dict(result="W", date="2012-02-19", promo="WWE",
         event="Elimination Chamber", opponent="Justin Gabriel",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2012-03-05", promo="WWE",
         event="Raw SuperShow", opponent="Santino Marella",
         stip="Singles. Ended a 49-day reign", title="WWE United States Championship"),
    dict(result="W", date="2012-04-01", promo="WWE", type="tag",
         event="WrestleMania XXVIII", opponent="Team Teddy",
         stip="12-man tag, Team Johnny", title=""),
    # ---- Zeb Colter and The Real Americans (2013-2014)
    dict(result="W", date="2013-02-17", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber", opponent="Randy Orton, Chris Jericho, Mark Henry, Kane & Daniel Bryan",
         stip="Elimination Chamber. Earned a WrestleMania title match",
         title="World Heavyweight Championship No. 1 contendership"),
    dict(result="L", date="2013-04-07", promo="WWE", landmark=True,
         event="WrestleMania 29", opponent="Alberto Del Rio",
         stip="Singles", title="World Heavyweight Championship"),
    dict(result="L", date="2013-05-19", promo="WWE",
         event="Extreme Rules", opponent="Alberto Del Rio",
         stip="I Quit match", title=""),
    dict(result="W", date="2013-11-24", promo="WWE", type="tag", landmark=True,
         event="Survivor Series", opponent="Cody Rhodes, Goldust, Rey Mysterio & The Usos",
         stip="5-on-5 elimination tag, with Cesaro and The Shield", title=""),
    dict(result="L", date="2013-12-15", promo="WWE", type="tag",
         event="TLC", opponent="Big Show & Rey Mysterio, RybAxel, Cody Rhodes & Goldust",
         stip="Fatal four-way tag, with Cesaro", title="WWE Tag Team Championship"),
    dict(result="W", date="2014-03-17", promo="WWE", type="tag",
         event="Raw", opponent="The Usos",
         stip="Tag, with Cesaro", title=""),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XXX pre-show", opponent="The Usos, RybAxel & Los Matadores",
         stip="Fatal four-way tag, with Cesaro. The team split after the match",
         title="WWE Tag Team Championship"),
    dict(result="L", date="2014-05-04", promo="WWE", type="tag",
         event="Extreme Rules", opponent="Cesaro & Rob Van Dam",
         stip="Triple threat elimination. Cesaro won", title=""),
    dict(result="L", date="2014-08-17", promo="WWE",
         event="SummerSlam", opponent="Rusev",
         stip="Singles", title=""),
    dict(result="L", date="2014-12-14", promo="WWE",
         event="TLC", opponent="Rusev",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2015-12-13", promo="WWE",
         event="TLC", opponent="Alberto Del Rio",
         stip="Chairs match", title="WWE United States Championship"),
    dict(result="L", date="2016-10-18", promo="WWE",
         event="SmackDown", opponent="Baron Corbin",
         stip="Singles. Last televised WWE match; released March 13, 2017", title=""),
    # ---- Independents and NWA (2018)
    dict(result="W", date="2018-04-20", promo="IND",
         event="Imperial Wrestling Revolution", opponent="MVP",
         stip="Singles", title="IWR Heavyweight Championship"),
    dict(result="L", date="2018-11-24", promo="NWA",
         event="WrestleCade", opponent="Nick Aldis",
         stip="Singles", title="NWA World Heavyweight Championship"),
    # ---- AEW (2019-2024)
    dict(result="W", date="2020-02-29", promo="AEW", landmark=True,
         event="Revolution", opponent="Dustin Rhodes",
         stip="Singles. AEW in-ring debut", title=""),
    dict(result="L", date="2020-04-15", promo="AEW", landmark=True,
         event="Dynamite", opponent="Jon Moxley",
         stip="Empty Arena No Holds Barred. First AEW loss", title="AEW World Championship"),
    dict(result="L", date="2020-05-23", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Matt Hardy & The Elite",
         stip="Stadium Stampede, Inner Circle", title=""),
    dict(result="L", date="2020-07-01", promo="AEW",
         event="Fyter Fest", opponent="Cody",
         stip="Singles", title="AEW TNT Championship"),
    dict(result="W", date="2020-09-09", promo="AEW", type="tag",
         event="Dynamite", opponent="Sonny Kiss & Joey Janela",
         stip="No disqualification, with Chris Jericho", title=""),
    dict(result="W", date="2021-05-30", promo="AEW", type="tag", landmark=True,
         event="Double or Nothing", opponent="The Pinnacle",
         stip="Stadium Stampede, Inner Circle", title=""),
    dict(result="W", date="2021-06-18", promo="AEW", landmark=True,
         event="Dynamite", opponent="Wardlow",
         stip="MMA-rules cage match", title=""),
    dict(result="L", date="2022-11-23", promo="AEW",
         event="Dynamite (Thanksgiving Eve)", opponent="Orange Cassidy",
         stip="Singles", title="AEW All-Atlantic Championship"),
    dict(result="L", date="2023-06-17", promo="AEW",
         event="AEW TV", opponent="Wardlow",
         stip="Singles", title="AEW TNT Championship"),
    dict(result="L", date="2024-02-21", promo="AEW",
         event="Rampage (taping)", opponent="Roderick Strong",
         stip="Singles. Last AEW match; contract expired in May 2024", title=""),
    # ---- Retirement and one return
    dict(result="L", date="2024-11-02", promo="IND",
         event="Banger Zone Wrestling", opponent="Connor Mills",
         stip="Singles. Last match before he retired in August 2025", title=""),
    dict(result="L", date="2026-06-27", promo="IND", landmark=True,
         event="WWC Aniversario 53", opponent="John Hawking",
         stip="Singles. One-night return. Wrestling Inc names Alberto El Patron as his June WWC opponent; unresolved",
         title="WWC Caribbean Heavyweight Championship"),
]

DATA = dict(
    slug="jack-swagger",
    name="Jack Swagger",
    realname="Donald Jacob Hager Jr.",
    epithet="The Real American",
    hook="Record, Titles & MMA",
    art="jack-swagger",

    meta_desc=("Jack Swagger (Jake Hager): Oklahoma All-American, 2009 ECW Champion, Money in the "
               "Bank winner and 2010 World Heavyweight Champion, The Real Americans, AEW's Inner "
               "Circle and an unbeaten Bellator record. Sourced record and 2026 status."),
    og_desc=("From 30 pins in one Oklahoma season to the World Heavyweight title, We the People, "
             "the Inner Circle and 3-0 in Bellator."),
    tw_desc="Jack Swagger / Jake Hager: ECW and World champion, Real American, Inner Circle, 3-0 in Bellator.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2006",
    height_imp="6&#8242;7&#8243;",
    weight_lb="275",
    world_titles="2",
    vitals_tagline="We the People",
    support_note="Games &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/jack-swagger"),
        dict(ic="W", title="Wikipedia", sub="Jake Hager biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Jake_Hager"),
        dict(ic="2K", title="WWE 2K16 roster", sub="Playable in WWE 2K15 and 2K16", tag="Play",
             href="https://www.thesmackdownhotel.com/wwe2k16/roster/jack-swagger"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Oklahoma All-American &middot; ECW Champion &middot; World Heavyweight Champion &middot; 3&ndash;0 in Bellator",
    hero_tag="Fargo, North Dakota &middot; <em>billed from Perry, Oklahoma &middot; WWE "
             "2006&ndash;2017, Lucha Underground 2018, AEW 2019&ndash;2024</em>",
    now_label="NOW",
    now_bold="Retired from wrestling, recovering",
    now_tail=(" &middot; announced his retirement in August 2025, made one WWC return in June 2026, "
              "and had two eye surgeries after a Power Slap injury on September 17, 2026"),
    hstats=[
        dict(value="2",   x=True,  label="World Titles"),
        dict(value="104", x=False, label="Day ECW Title Reign"),
        dict(value="30",  x=False, label="Pins in One OU Season"),
        dict(value="3",   x=False, label="Bellator Wins"),
    ],
    ghost_link="From the Oklahoma wrestling room to World Heavyweight Champion",
    vlabel="Est. 2006 &middot; Perry, Oklahoma",
    mono="JS",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Jack Swagger</b> came to WWE with a real amateur résumé. Born Donald Jacob Hager Jr. "
        "in Fargo, North Dakota, he grew up in Perry, Oklahoma and won an Oklahoma state title in "
        "2000. At the University of Oklahoma he started as a second-string defensive tackle "
        "behind Tommie Harris and Dusty Dvoracek, then quit football as a sophomore to wrestle "
        "full time. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">30</span>'
        '<span class="pull-cap">pins in one season, the University of Oklahoma record</span></span>'
        "He set the school's single-season record with 30 pins, placed seventh at the 2006 NCAA "
        "Championships to become an All-American, and finished a finance degree the same year.",

        "WWE signed him in 2006 after a Deep South Wrestling tryout. He moved through Ohio Valley "
        "Wrestling and Florida Championship Wrestling, where he won and unified both FCW "
        "heavyweight titles in 2008. He debuted on ECW on September 9, 2008 and beat Matt Hardy "
        "for the ECW Championship on January 13, 2009. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">104</span>'
        '<span class="pull-cap">days as ECW Champion, January 13 to April 26, 2009</span></span>'
        "He held it 104 days, until Christian beat him at Backlash.",

        "One point needs care. That ECW Championship was the title of WWE's ECW brand, which ran "
        "from 2006 to 2010. It was not the championship of the original Extreme Championship "
        "Wrestling, the Philadelphia promotion that closed in 2001, and Swagger never worked "
        "there. WWE billed it as a top title on its own show, which is why this page counts two "
        "world titles. Leave the ECW reign out and the count is one.",

        "His biggest night came in 2010. He won the Money in the Bank ladder match at WrestleMania "
        "XXVI on March 28. The next night he passed on cashing in against John Cena. On the "
        "April 2 SmackDown, taped in Las Vegas, Edge speared Chris Jericho and Swagger cashed in "
        "to win the World Heavyweight Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">WM XXVI</span>'
        '<span class="pull-cap">Money in the Bank winner, then World Heavyweight Champion five days later</span></span>'
        "He beat Randy Orton at Extreme Rules and kept the belt against Big Show at Over the "
        "Limit, then lost it at Fatal 4-Way on June 20 when Rey Mysterio won the four-way. He won "
        "the United States title from Zack Ryder in January 2012 and lost it to Santino Marella "
        "49 days later.",

        "In February 2013 Zeb Colter became his manager and rebuilt him as a nationalist Real "
        "American. Swagger won the Elimination Chamber that month and lost to Alberto Del Rio at "
        "WrestleMania 29. That summer Colter added Cesaro, and The Real Americans were born, with "
        "the \"We the People!\" chant that Colter and Swagger built. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">We the People</span>'
        '<span class="pull-cap">the Real Americans catchphrase, built by Zeb Colter and Swagger</span></span>'
        "The team broke up at WrestleMania XXX on April 6, 2014, when Cesaro answered Colter's "
        "handshake order with a Cesaro Swing. A babyface feud with Rusev followed. WWE released "
        "him on March 13, 2017.",

        "As Jake Hager he won titles on the independents, became the final Lucha Underground "
        "Champion as \"The Savage\" Jake Strong, and challenged Nick Aldis for the NWA title in "
        "2018. On October 2, 2019 he stood beside Chris Jericho on the first AEW Dynamite as the "
        "muscle of The Inner Circle. He stayed with Jericho through the Jericho Appreciation "
        "Society, and wrestled his last AEW match on February 21, 2024. In Bellator he went "
        "3&ndash;0 with one no contest between 2019 and 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&ndash;0</span>'
        '<span class="pull-cap">pro MMA record in Bellator, plus one no contest</span></span>'
        "He announced his retirement from wrestling on August 7, 2025 and now runs a trucking "
        "company in Florida.",

        "2026 brought a second act in combat sports. He signed with Power Slap in March and "
        "knocked out Devin Jenkins in April. He was knocked out by Amanpreet Singh in July. On "
        "September 17, a slap from Johnny Magna left his left eye bleeding and the bout was "
        "stopped. He had emergency surgery, then a second operation to reattach a detached "
        "retina, reported on October 27. As of November 9, 2026 no return has been announced.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "NWA", "AEW", "IND"],
        promo_labels={"WWE": "WWE", "NWA": "NWA", "AEW": "AEW", "IND": "Independents"},
        stats=[
            ("1&times;", "World Heavyweight title"),
            ("1&times;", "ECW title"),
            ("1&times;", "US title"),
            ("79",       "Day world title reign"),
            ("2010",     "Money in the Bank"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from his first FCW title in 2008 "
              "to a one-night WWC return in June 2026. It is a documented subset, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. "
              "FCW and ECW-brand matches are filed under WWE, because WWE ran both. His MMA "
              "fights have their own table further down. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "World titles (ECW counted)"),
            ("104", "Longest WWE title reign (days)"),
            ("4",   "Promotions with gold"),
            ("2006", "NCAA All-American"),
        ],
        lead=("Three WWE titles, two FCW belts, the last Lucha Underground Championship and a "
              "string of independent heavyweight titles. The world-title count rests on one "
              "counting rule, stated in the ECW row."),
        rows=[
            dict(ic="W", name="World Heavyweight Championship", count="1",
                 sub="April 2, 2010, Money in the Bank cash-in on Chris Jericho on SmackDown "
                     "(taped March 30 in Las Vegas) &middot; beat Randy Orton at Extreme Rules "
                     "&middot; lost the Fatal 4-Way on June 20, 2010. <b>79 days</b> from the "
                     "airing, 78 from the taping. See the "
                     '<a href="/titles/world-heavyweight-championship/">World Heavyweight '
                     "Championship</a> lineage, 2002&ndash;2013"),
            dict(ic="E", name="ECW Championship (WWE's ECW brand)", count="1",
                 sub="January 13, 2009, beat Matt Hardy on ECW &middot; retained against Hardy at "
                     "the Royal Rumble and Finlay at No Way Out &middot; lost to Christian at "
                     "Backlash on April 26, 2009 after <b>104 days</b>. This was WWE's "
                     "2006&ndash;2010 brand title, not the original promotion's belt. Count it as "
                     "a world title and he has two; leave it out and he has one"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="January 16, 2012, beat Zack Ryder on Raw &middot; retained against Justin "
                     "Gabriel at Elimination Chamber &middot; lost to Santino Marella on March 5, "
                     "2012 after 49 days"),
            dict(ic="$", name="Money in the Bank", count="1",
                 sub="Won the ladder match at WrestleMania XXVI, March 28, 2010. Cashed in five "
                     "days later"),
            dict(ic="EC", name="Elimination Chamber winner", count="1",
                 sub="February 17, 2013, over Randy Orton, Chris Jericho, Mark Henry, Kane and "
                     "Daniel Bryan, for a World Heavyweight title match at WrestleMania 29"),
            dict(ic="F", name="FCW Florida and FCW Southern Heavyweight Championships", count="2",
                 sub="Florida title February 15, 2008 &middot; unified with the Southern title by "
                     "beating Heath Miller on March 22, 2008 &middot; lost to Sheamus on "
                     "September 18, 2008"),
            dict(ic="LU", name="Lucha Underground Championship", count="1",
                 sub="As Jake Strong. Won the Gift of the Gods Championship in October 2018, then "
                     "cashed it in to beat Pentagon Dark at Ultima Lucha Cuatro. He was the "
                     "promotion's final champion"),
            dict(ic="I", name="Independent heavyweight titles", count="6",
                 sub="5 Star Wrestling (February 2018, beat John Morrison), PPW (February 11, "
                     "2018), IWR (April 20, 2018, beat MVP), plus WCR, NEW and All Star Wrestling"),
            dict(ic="&#9733;", name="Honors", count="3",
                 sub="NCAA All-American, 2006 &middot; PWI Faction of the Year 2021 with The "
                     "Inner Circle &middot; George Tragos/Lou Thesz Hall of Fame, Class of 2025"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Two mouthpieces, one tag partner and one boss.",
        cards=[
            dict(era="WWE &middot; 2013&ndash;2014",
                 name="The Real Americans",
                 members="Jack Swagger, Cesaro; managed by Zeb Colter",
                 desc="Colter's nationalist act, built around the \"We the People!\" chant. "
                      "They beat The Usos on Raw and won with The Shield at Survivor Series 2013. "
                      "Cesaro ended it with a Cesaro Swing at WrestleMania XXX."),
            dict(era="AEW &middot; 2019&ndash;2022",
                 name="The Inner Circle",
                 members="Chris Jericho, Jake Hager, Sammy Guevara, Santana, Ortiz",
                 desc="Formed on the first Dynamite, October 2, 2019, with Hager as the enforcer. "
                      "PWI named it Faction of the Year for 2021. It disbanded on March 9, 2022."),
            dict(era="AEW &middot; 2022&ndash;2023",
                 name="Jericho Appreciation Society",
                 members="Chris Jericho, Jake Hager and others",
                 desc="Hager followed Jericho into the new group the night the Inner Circle ended. "
                      "He challenged Orange Cassidy for the All-Atlantic title in this period."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three ring names and four presentations.",
        cards=[
            dict(mono="OU", era="2000&ndash;2006", name="The Sooner",
                 desc="State champion at Perry High, then an Oklahoma football player who switched "
                      "to wrestling and left as an All-American with the school pin record."),
            dict(mono="AA", era="WWE &middot; 2008&ndash;2012", name="Jack Swagger",
                 desc="The arrogant amateur with the push-up entrance. ECW Champion, World "
                      "Heavyweight Champion and US Champion inside four years."),
            dict(mono="RA", era="WWE &middot; 2013&ndash;2017", name="The Real American",
                 desc="Zeb Colter's flag-waver, first as a heel with Cesaro, then a babyface "
                      "against Rusev. The Patriot Lock ankle lock was the finish."),
            dict(mono="JH", era="2017&ndash;2026", name="Jake Hager",
                 desc="His own name for the independents, AEW's Inner Circle, Bellator and Power "
                      "Slap. In Lucha Underground he was \"The Savage\" Jake Strong."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Wrestling room, football field, WWE, the cage, AEW and the slap table.",
        rows=[
            dict(year="2000", title="Oklahoma state champion",
                 desc="Wins the Class 2A state title at 215 pounds for Perry High School."),
            dict(year="2001&ndash;06", title="University of Oklahoma",
                 desc="Backs up Tommie Harris and Dusty Dvoracek on the defensive line, then "
                      "wrestles full time. Places seventh at the 2006 NCAAs and sets the school "
                      "record with 30 pins in a season."),
            dict(year="2006&ndash;07", title="WWE developmental",
                 desc="Signs after a Deep South Wrestling tryout, then moves to OVW in January 2007 "
                      "and FCW in August."),
            dict(year="2008", title="FCW champion, ECW debut",
                 desc="Wins and unifies the FCW heavyweight titles, then debuts on ECW on "
                      "September 9."),
            dict(year="2009", title="ECW Champion",
                 desc="Beats Matt Hardy on January 13 and holds the title 104 days, until "
                      "Christian wins it at Backlash on April 26. Moves to Raw in June."),
            dict(year="2010", title="Money in the Bank and the world title",
                 desc="Wins the ladder match at WrestleMania XXVI, cashes in on Chris Jericho on "
                      "the April 2 SmackDown, and loses the belt at Fatal 4-Way on June 20."),
            dict(year="2011", title="Michael Cole's trainer",
                 desc="Coaches Cole for WrestleMania XXVII and teams with him to beat Jerry "
                      "Lawler and Jim Ross at Extreme Rules."),
            dict(year="2012", title="United States Champion",
                 desc="Beats Zack Ryder on January 16 and loses to Santino Marella on March 5."),
            dict(year="2013", title="Zeb Colter and The Real Americans",
                 desc="Is arrested in Gulfport, Mississippi on February 19 on DUI and marijuana "
                      "possession charges, and later receives probation. Wins the Elimination "
                      "Chamber, loses to Alberto Del Rio at WrestleMania 29, and teams with Cesaro "
                      "under Colter."),
            dict(year="2014", title="Split and Rusev",
                 desc="The Real Americans end at WrestleMania XXX on April 6. Loses to Rusev at "
                      "Battleground, SummerSlam and TLC."),
            dict(year="2016&ndash;17", title="Leaves WWE",
                 desc="Moves to SmackDown, loses to Baron Corbin on October 18, 2016, and is "
                      "released on March 13, 2017."),
            dict(year="2018", title="Lucha Underground and the NWA",
                 desc="Wins independent titles, becomes the last Lucha Underground Champion, and "
                      "loses to Nick Aldis for the NWA title on November 24."),
            dict(year="2019", title="Bellator and AEW",
                 desc="Wins his first two Bellator fights by arm-triangle choke and joins Chris "
                      "Jericho on the first Dynamite on October 2."),
            dict(year="2020", title="AEW in-ring debut",
                 desc="Beats Dustin Rhodes at Revolution, challenges Jon Moxley and Cody, and wins "
                      "a split decision at Bellator 250 on October 29."),
            dict(year="2021&ndash;22", title="Inner Circle to JAS",
                 desc="Wins the 2021 Stadium Stampede and an MMA-rules cage match with Wardlow. "
                      "The Inner Circle ends on March 9, 2022."),
            dict(year="2024", title="Last AEW match",
                 desc="Loses to Roderick Strong on February 21. His contract expires in May."),
            dict(year="2025", title="Retires",
                 desc="Announces his retirement from pro wrestling on August 7 and reveals his "
                      "trucking company."),
            dict(year="2026", title="WWC and Power Slap",
                 desc="Signs with Power Slap on March 2 and goes 1&ndash;2, wrestles one WWC "
                      "match on June 27, and has two eye surgeries after a September 17 injury."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Christian",
                 desc="Christian took the ECW Championship from him at Backlash 2009, beat him "
                      "again at Judgment Day, and was in the Extreme Rules triple threat Tommy "
                      "Dreamer won. Swagger lost to him twice more in early 2014."),
            dict(name="Rey Mysterio",
                 desc="Mysterio won the World Heavyweight title from the Fatal 4-Way in June 2010 "
                      "and beat Swagger in the rematch at Money in the Bank."),
            dict(name="Alberto Del Rio",
                 desc="Del Rio beat him for the World Heavyweight title at WrestleMania 29, in an "
                      "I Quit match at Extreme Rules 2013, and in a US title chairs match at TLC 2015."),
            dict(name="Cesaro",
                 desc="Partner first, then foe. The Real Americans split at WrestleMania XXX, and "
                      "Cesaro won the Extreme Rules triple threat that ended the feud."),
            dict(name="Chris Jericho",
                 desc="Swagger cashed in on Jericho in 2010 and lost to him at Roadblock 2016. In "
                      "AEW he spent four years as Jericho's enforcer."),
            dict(name="Matt Hardy",
                 desc="Swagger took the ECW title from Hardy and kept it in the Royal Rumble "
                      "rematch. In 2020 Hardy was on the team that beat the Inner Circle in the "
                      "Stadium Stampede."),
            dict(name="Wardlow",
                 desc="Hager beat him in an MMA-rules cage match in June 2021. Wardlow beat him "
                      "for the TNT title in June 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Games, a TV season and a life story in print.",
        rows=[
            dict(when="2012", title="The rise and fall of Jack Swagger", kind="Web",
                 desc="A WWE.com feature on his 2012 losing streak."),
            dict(when="2014&ndash;15", title="WWE 2K15 and WWE 2K16", kind="Game",
                 desc="Playable on both rosters."),
            dict(when="2018", title="Lucha Underground", kind="TV",
                 desc="Season 4 as \"The Savage\" Jake Strong, ending as the final champion."),
            dict(when="2019", title="You Don't Know Jack: The Jake Hager Story", kind="Print",
                 desc="His life story; the first issue came out in March 2019."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record",
        lead=("Four professional fights in Bellator, 2019&ndash;2020: three wins and one no "
              "contest. None were in the UFC. He signed with Bellator on November 13, 2017 and "
              "retired from MMA in September 2023. Power Slap, where he went 1&ndash;2 in 2026, "
              "is slap fighting, not MMA, so it is not in this table."),
        stats=[
            ("3&ndash;0", "Pro record"),
            ("1", "No contest"),
            ("2", "Submission wins"),
            ("0", "UFC fights"),
        ],
        rows=[
            dict(result="W", date="2019-01-26", event="Bellator 214", opponent="J.W. Kiser",
                 method="Submission (arm-triangle choke), R1 2:09", notes="Debut"),
            dict(result="W", date="2019-05-11", event="Bellator 221", opponent="T.J. Jones",
                 method="Submission (arm-triangle choke), R1 2:36", notes=""),
            dict(result="NC", date="2019-10-25", event="Bellator 231", opponent="Anthony Garrett",
                 method="No contest, R1 1:56", notes="Hager's accidental knees to the groin"),
            dict(result="W", date="2020-10-29", event="Bellator 250", opponent="Brandon Calton",
                 method="Decision (split), R3", notes="Last fight"),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jake_Hager"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/jack-swagger"),
        dict(k="WWE.com", v="SmackDown, April 2, 2010: the cash-in",
             href="https://www.wwe.com/shows/smackdown/archive/04022010/mainarticle"),
        dict(k="WWE.com", v="Royal Rumble 2009: Swagger def. Hardy",
             href="https://www.wwe.com/shows/royalrumble/history/2009/matches/9143224"),
        dict(k="Wikipedia", v="The Real Americans", href="https://en.wikipedia.org/wiki/The_Real_Americans"),
        dict(k="Wrestling Inc", v="Second eye surgery, October 27, 2026",
             href="https://www.wrestlinginc.com/2298916/wwe-aew-jake-hager-second-eye-surgery-power-slap/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jack-swagger.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Jack Swagger doing in 2026?",
            a="He is retired from pro wrestling, which he announced on August 7, 2025, though he "
              "wrestled one WWC match on June 27, 2026. He signed with Power Slap in March 2026 "
              "and is 1&ndash;2. A slap at Power Slap 23 on September 17 injured his left eye, "
              "and he had emergency surgery and then a second operation to reattach the retina, "
              "reported on <b>October 27, 2026</b>. As of November 9, 2026 no return is announced.",
            q_ld="What is Jack Swagger doing in 2026?",
            a_ld="As of November 9, 2026, Jake Hager, formerly WWE's Jack Swagger, is retired from "
                 "professional wrestling apart from a one-night WWC return on June 27, 2026. He "
                 "went 1-2 in Power Slap in 2026 and had two eye surgeries after a left-eye injury "
                 "at Power Slap 23 on September 17, 2026, the second to reattach a detached retina."),
        dict(
            q="How did Jack Swagger win the World Heavyweight Championship?",
            a="By cashing in Money in the Bank. He won the ladder match at WrestleMania XXVI on "
              "March 28, 2010. On the April 2 SmackDown, taped March 30 in Las Vegas, Edge speared "
              "Chris Jericho and Swagger cashed in to pin him. He held the title until Fatal 4-Way "
              "on June 20, 2010.",
            q_ld="How did Jack Swagger win the World Heavyweight Championship?",
            a_ld="Jack Swagger won the Money in the Bank ladder match at WrestleMania XXVI on "
                 "March 28, 2010, then cashed in the contract on Chris Jericho after Edge speared "
                 "Jericho on the April 2, 2010 episode of SmackDown. He lost the title at Fatal "
                 "4-Way on June 20, 2010, when Rey Mysterio won a four-way match."),
        dict(
            q="Was Jack Swagger's ECW title the original ECW championship?",
            a="No. He won WWE's ECW Championship from Matt Hardy on January 13, 2009, on <b>WWE's "
              "ECW brand</b>, which ran from 2006 to 2010. The original Extreme Championship "
              "Wrestling promotion had closed in 2001, and Swagger never worked there. He held the "
              "belt 104 days and lost it to Christian at Backlash.",
            q_ld="Was Jack Swagger's ECW title the original ECW championship?",
            a_ld="No. Jack Swagger won the ECW Championship on WWE's ECW brand, which WWE ran from "
                 "2006 to 2010. He beat Matt Hardy on January 13, 2009 and lost to Christian at "
                 "Backlash on April 26, 2009. The original ECW promotion closed in 2001."),
        dict(
            q="Did Jack Swagger play football at Oklahoma?",
            a="Yes, briefly. He was a second-string defensive tackle at the University of "
              "Oklahoma behind Tommie Harris and Dusty Dvoracek, then stopped playing football as "
              "a sophomore to wrestle full time. WWE.com says he had a Division I scholarship in "
              "both sports.",
            q_ld="Did Jack Swagger play football at the University of Oklahoma?",
            a_ld="Yes. Jake Hager was a second-string defensive tackle at the University of "
                 "Oklahoma behind Tommie Harris and Dusty Dvoracek before switching to wrestling "
                 "full time as a sophomore."),
        dict(
            q="Was Jack Swagger an All-American wrestler?",
            a="Yes. He placed seventh at the 2006 NCAA Championships for Oklahoma, which made him "
              "an All-American. He also set the school's single-season record with <b>30 pins</b>. "
              "In 2005 he lost in the second round and did not place.",
            q_ld="Was Jack Swagger an All-American wrestler?",
            a_ld="Yes. Jake Hager placed seventh at the 2006 NCAA Wrestling Championships for the "
                 "University of Oklahoma, earning All-American honors, and set Oklahoma's "
                 "single-season record with 30 pins."),
        dict(
            q="Who were The Real Americans?",
            a="Jack Swagger and Cesaro, managed by Zeb Colter, in 2013 and 2014. Their chant was "
              "\"We the People!\" They won with The Shield at Survivor Series 2013 and broke up at "
              "WrestleMania XXX, when Cesaro gave Swagger a Cesaro Swing. Cesaro won the André the "
              "Giant Memorial Battle Royal later that night.",
            q_ld="Who were The Real Americans?",
            a_ld="The Real Americans were Jack Swagger and Antonio Cesaro, managed by Zeb Colter, "
                 "in WWE in 2013 and 2014. Their catchphrase was We the People. The team split at "
                 "WrestleMania XXX on April 6, 2014."),
        dict(
            q="What was Jake Hager's MMA record?",
            a="<b>3&ndash;0 with one no contest</b>, all in Bellator from 2019 to 2020. He won two "
              "fights by arm-triangle choke and one by split decision. The Anthony Garrett bout "
              "was a no contest after Hager's knees to the groin. He never fought in the UFC and "
              "retired from MMA in September 2023.",
            q_ld="What was Jake Hager's MMA record?",
            a_ld="Jake Hager finished his professional MMA career 3-0 with one no contest, all in "
                 "Bellator between 2019 and 2020. He beat J.W. Kiser and T.J. Jones by arm-triangle "
                 "choke and Brandon Calton by split decision. He never fought in the UFC."),
        dict(
            q="Was Jake Hager in the Inner Circle?",
            a="Yes. He debuted with Chris Jericho on the first AEW Dynamite on October 2, 2019 as "
              "part of The Inner Circle with Sammy Guevara, Santana and Ortiz. The group disbanded "
              "on March 9, 2022, and Hager moved with Jericho to the Jericho Appreciation Society.",
            q_ld="Was Jake Hager in the Inner Circle?",
            a_ld="Yes. Jake Hager was a founding member of Chris Jericho's Inner Circle in AEW, "
                 "debuting on the first Dynamite on October 2, 2019. The group disbanded on March "
                 "9, 2022, and Hager joined the Jericho Appreciation Society."),
        dict(
            q="When did Jack Swagger leave WWE?",
            a="WWE released him on March 13, 2017, after he asked for his release that month. His "
              "last televised WWE match was a loss to Baron Corbin on SmackDown on October 18, 2016.",
            q_ld="When did Jack Swagger leave WWE?",
            a_ld="Jack Swagger requested his release in March 2017 and WWE granted it on March 13, "
                 "2017. His last televised WWE match was on SmackDown on October 18, 2016."),
        dict(
            q="Did Jack Swagger ever wrestle in the NWA?",
            a="He challenged Nick Aldis for the NWA World Heavyweight Championship at WrestleCade "
              "on November 24, 2018 and lost.",
            q_ld="Did Jack Swagger wrestle for the NWA World Heavyweight Championship?",
            a_ld="Yes. Jake Hager challenged Nick Aldis for the NWA World Heavyweight Championship "
                 "at WrestleCade on November 24, 2018 and lost."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Donald Jacob Hager Jr."),
        dict(label="Born", value="March 24, 1982", sub="Fargo, North Dakota &middot; age 44"),
        dict(label="Hometown", value="Perry, Oklahoma", sub="WWE.com billing"),
        dict(label="Height", value="6&#8242;7&#8243;", sub="201 cm &middot; WWE.com billing; 6&#8242;4&#8243; in MMA listings"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; WWE.com billing"),
        dict(label="College", value="University of Oklahoma",
             sub="Football, then wrestling &middot; 2006 All-American &middot; finance degree 2006"),
        dict(label="Debut", value="September 9, 2008", sub="ECW television debut; WWE signing 2006"),
        dict(label="MMA", value="3&ndash;0, 1 NC", sub="Bellator &middot; 2019&ndash;2020 &middot; never in the UFC"),
        dict(label="Power Slap", value="1&ndash;2", sub="2026"),
        dict(label="Last match", value="June 27, 2026", sub="L, WWC Aniversario 53"),
        dict(label="Finishers", value="Patriot Lock &middot; Gutwrench Powerbomb",
             sub="WWE.com signature moves"),
        dict(label="World titles", value="2",
             sub="1 World Heavyweight + 1 ECW (WWE brand) &middot; 1 without ECW"),
        dict(label="Also known as", value="Jake Hager &middot; Jake Strong &middot; The Real American"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1982-03-24",
    bornplace="Fargo, North Dakota, USA",
    nationality="United States",
    alumni="University of Oklahoma",
    height_cm=201,
    weight_kg=125,
    ld=dict(
        alternateName=["Jake Hager", "Donald Jacob Hager Jr.", "Jake Strong", "The Real American"],
        award=["World Heavyweight Championship (1 reign, 2010)",
               "ECW Championship on WWE's ECW brand (1 reign, 2009)",
               "WWE United States Championship (1 reign, 2012)",
               "Money in the Bank (2010)",
               "Lucha Underground Championship (final champion)",
               "FCW Florida Heavyweight Championship",
               "FCW Southern Heavyweight Championship",
               "NCAA Division I All-American (2006)",
               "George Tragos/Lou Thesz Professional Wrestling Hall of Fame (2025)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "Mixed martial arts",
                    "WWE", "All Elite Wrestling", "Bellator MMA"],
        description="Jake Hager, known in WWE as Jack Swagger, is an American former professional "
                    "wrestler and mixed martial artist. A 2006 NCAA All-American at the University "
                    "of Oklahoma, he was WWE's ECW Champion in 2009, World Heavyweight Champion in "
                    "2010 and United States Champion in 2012, teamed with Cesaro as The Real "
                    "Americans, and was a member of Chris Jericho's Inner Circle in AEW. He went "
                    "3-0 with one no contest in Bellator MMA. He announced his retirement from "
                    "wrestling in August 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Jake_Hager",
                "https://www.wwe.com/superstars/jack-swagger"],
    ),
)
