# -*- coding: utf-8 -*-
"""Victoria (Lisa Marie Varon; Tara in TNA) - dossier data.

Compiled November 9, 2026, from data/victoria.md (every fact there carries a
URL). New page; there was no old Wrestle Lore page to harvest. She is retired:
she first announced it in January 2019, came back for the 2021 Royal Rumble and
one January 2023 Impact tag title match, and said again on July 10, 2026 that
she is retired. The "now" fields describe that standing.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and none was verified.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Wikipedia confirms she used t.A.T.u.'s "All the Things She
    Said" from Armageddon 2002, but how long she used it, and her later WWE and
    TNA themes, were not confirmed in an opened source. The fact is in the tape.
  * No weight. WWE.com lists 5 ft 8 in and no weight.
  * No social links. No official account was verified.
  * No Total Divas entry. Searches on 2026-11-09 found no appearance; the FAQ
    says so plainly instead of inventing a cameo.
  * Undated bouts (Judgment Day 2003, Vengeance 2004, WWE Homecoming 2005, the
    WrestleMania XXV battle royal, Bound for Glory 2009, Final Resolution 2010,
    Hardcore Justice 2011) are in the prose, not the record table.
"""

ROWS = [
    # ---- development
    dict(result="L", date="2001-08-04", promo="IND",
         event="Brian Pillman Memorial Show (HWA)", opponent="Lita",
         stip="Singles, during her Heartland Wrestling Association run", title=""),
    # ---- WWE, first run
    dict(result="L", date="2002-10-20", promo="WWE",
         event="No Mercy", opponent="Trish Stratus",
         stip="Her first pay-per-view match", title=""),
    dict(result="W", date="2002-11-17", promo="WWE", landmark=True,
         event="Survivor Series, Madison Square Garden", opponent="Trish Stratus",
         stip="Hardcore match, snap suplex; first title win", title="WWE Women's Championship"),
    dict(result="W", date="2002-12-15", promo="WWE",
         event="Armageddon", opponent="Trish Stratus & Jacqueline",
         stip="Triple threat; title retained; first night with the t.A.T.u. theme",
         title="WWE Women's Championship"),
    dict(result="L", date="2003-03-30", promo="WWE", landmark=True,
         event="WrestleMania XIX", opponent="Trish Stratus & Jazz",
         stip="Triple threat; Stratus wins the title", title="WWE Women's Championship"),
    dict(result="L", date="2003-09-15", promo="WWE",
         event="WWE TV", opponent="The Fabulous Moolah",
         stip="Singles", title=""),
    dict(result="W", date="2003-11-24", promo="WWE", landmark=True,
         event="Raw", opponent="Lita",
         stip="The first women's steel cage match in WWE history", title=""),
    dict(result="W", date="2003-12-21", promo="WWE",
         event="Sunday Night Heat", opponent="Ivory",
         stip="No. 1 contender match", title=""),
    dict(result="W", date="2004-02-23", promo="WWE", landmark=True,
         event="Raw", opponent="Molly Holly, Lita & Jazz",
         stip="Fatal four-way; second title win", title="WWE Women's Championship"),
    dict(result="W", date="2004-03-14", promo="WWE", landmark=True,
         event="WrestleMania XX, Madison Square Garden", opponent="Molly Holly",
         stip="Hair vs title; she shaved Holly's head", title="WWE Women's Championship"),
    dict(result="L", date="2004-06-13", promo="WWE", landmark=True,
         event="Bad Blood", opponent="Trish Stratus, Lita & Gail Kim",
         stip="Fatal four-way; Stratus wins the title", title="WWE Women's Championship"),
    dict(result="L", date="2004-09-12", promo="WWE",
         event="Unforgiven", opponent="Trish Stratus",
         stip="Title match; the Steven Richards disguise storyline is revealed",
         title="WWE Women's Championship"),
    dict(result="W", date="2005-06-26", promo="WWE",
         event="Vengeance", opponent="Christy Hemme",
         stip="Singles, after her heel turn", title=""),
    dict(result="L", date="2005-09-18", promo="WWE", type="tag",
         event="Unforgiven", opponent="Trish Stratus & Ashley Massaro",
         stip="Tag, with Torrie Wilson, as Vince's Devils", title=""),
    dict(result="L", date="2005-12-26", promo="WWE",
         event="Raw", opponent="Carlito",
         stip="Intergender singles", title=""),
    dict(result="L", date="2006-03-27", promo="WWE", type="tag",
         event="Raw", opponent="Torrie Wilson & Trish Stratus",
         stip="Tag, with Candice Michelle, after they turned on Wilson", title=""),
    dict(result="W", date="2006-11-27", promo="WWE",
         event="Raw", opponent="Women's battle royal",
         stip="No. 1 contender battle royal", title=""),
    dict(result="L", date="2007-01-07", promo="WWE",
         event="New Year's Revolution", opponent="Mickie James",
         stip="Title match", title="WWE Women's Championship"),
    dict(result="L", date="2007-01-15", promo="WWE",
         event="Raw", opponent="Mickie James",
         stip="Title rematch", title="WWE Women's Championship"),
    dict(result="L", date="2007-04-24", promo="WWE",
         event="House show, Paris", opponent="Mickie James & Melina",
         stip="Triple threat; James wins the title", title="WWE Women's Championship"),
    dict(result="L", date="2007-11-18", promo="WWE", type="tag",
         event="Survivor Series", opponent="Mickie James, Maria, Michelle McCool, Kelly Kelly & Torrie Wilson",
         stip="5-on-5, with Beth Phoenix, Melina, Jillian Hall and Layla", title=""),
    dict(result="L", date="2007-11-23", promo="WWE",
         event="SmackDown", opponent="Torrie Wilson",
         stip="Wilson's last match of her full-time run", title=""),
    dict(result="W", date="2008-04-27", promo="WWE", type="tag",
         event="Backlash", opponent="Divas tag",
         stip="Team win, in her alliance with Natalya", title=""),
    dict(result="L", date="2008-11-07", promo="WWE",
         event="SmackDown", opponent="Brie Bella",
         stip="The Bella twin-switch angle", title=""),
    dict(result="L", date="2009-01-16", promo="WWE", landmark=True,
         event="SmackDown", opponent="Michelle McCool",
         stip="Her last WWE match before she asked for her release", title=""),
    # ---- TNA, as Tara
    dict(result="W", date="2009-06-11", promo="TNA",
         event="Impact", opponent="Madison Rayne",
         stip="Her TNA debut match", title=""),
    dict(result="W", date="2009-06-25", promo="TNA", landmark=True,
         event="Impact taping, Orlando", opponent="Angelina Love",
         stip="First Knockouts title; aired July 9", title="TNA Knockouts Championship"),
    dict(result="L", date="2009-07-19", promo="TNA",
         event="Victory Road", opponent="Angelina Love",
         stip="Title change after 24 days", title="TNA Knockouts Championship"),
    dict(result="W", date="2009-11-15", promo="TNA", landmark=True,
         event="Turning Point", opponent="Awesome Kong",
         stip="Six Sides of Steel cage", title=""),
    dict(result="W", date="2009-12-20", promo="TNA",
         event="Final Resolution", opponent="ODB",
         stip="Second Knockouts title", title="TNA Knockouts Championship"),
    dict(result="L", date="2010-01-04", promo="TNA",
         event="Impact", opponent="ODB",
         stip="Title change after 15 days", title="TNA Knockouts Championship"),
    dict(result="W", date="2010-01-17", promo="TNA",
         event="Genesis", opponent="ODB",
         stip="Two out of three falls; third Knockouts title", title="TNA Knockouts Championship"),
    dict(result="W", date="2010-03-29", promo="TNA",
         event="Impact", opponent="Daffney",
         stip="TNA's first women's First Blood match; title retained",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2010-04-05", promo="TNA", type="tag",
         event="Impact", opponent="Angelina Love",
         stip="Lockbox eight-Knockout elimination tag; Love takes the title after 78 days",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2010-05-16", promo="TNA", landmark=True,
         event="Sacrifice", opponent="Madison Rayne",
         stip="Career vs title; ends her first TNA run", title="TNA Knockouts Championship"),
    dict(result="W", date="2010-10-10", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Madison Rayne, Velvet Sky & Angelina Love",
         stip="Four Corners, Mickie James refereeing; fourth Knockouts title",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2010-10-11", promo="TNA",
         event="Impact taping", opponent="Madison Rayne",
         stip="The shortest reign in the title's history, one day; aired October 14",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2010-12-09", promo="TNA", type="tag",
         event="Impact", opponent="Angelina Love & Winter",
         stip="Tournament final for the vacant titles, with Madison Rayne",
         title="TNA Knockouts Tag Team Championship"),
    dict(result="W", date="2011-07-12", promo="TNA", type="tag", landmark=True,
         event="Impact taping, Orlando", opponent="Mexican America",
         stip="As TnT, with Brooke Tessmacher; aired July 21",
         title="TNA Knockouts Tag Team Championship"),
    dict(result="L", date="2011-10-26", promo="TNA", type="tag",
         event="Impact taping, Macon", opponent="Gail Kim & Madison Rayne",
         stip="TnT lose the titles after 106 days; aired November 3",
         title="TNA Knockouts Tag Team Championship"),
    dict(result="W", date="2011-11-15", promo="IND",
         event="FWE Fallout", opponent="Madison Rayne",
         stip="Family Wrestling Entertainment", title=""),
    dict(result="L", date="2012-02-12", promo="TNA",
         event="Against All Odds", opponent="Gail Kim",
         stip="Title match", title="TNA Knockouts Championship"),
    dict(result="L", date="2012-09-09", promo="TNA",
         event="No Surrender", opponent="Brooke Tessmacher",
         stip="Singles", title=""),
    dict(result="W", date="2012-10-14", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Brooke Tessmacher",
         stip="Fifth Knockouts title, a record-tying total at the time",
         title="TNA Knockouts Championship"),
    dict(result="W", date="2012-12-09", promo="TNA",
         event="Final Resolution", opponent="Mickie James",
         stip="Title retained with Jesse's help", title="TNA Knockouts Championship"),
    dict(result="W", date="2013-01-25", promo="TNA",
         event="Impact", opponent="Velvet Sky",
         stip="Title retained", title="TNA Knockouts Championship"),
    dict(result="L", date="2013-01-26", promo="TNA",
         event="Impact taping, London", opponent="Velvet Sky, Brooke & Gail Kim",
         stip="Four-way elimination; Sky wins the title after a 104-day reign; aired February 21",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2013-07-14", promo="TNA",
         event="Xplosion", opponent="ODB",
         stip="Her last TNA match before her July 16 release", title=""),
    # ---- later
    dict(result="L", date="2017-12-02", promo="IND",
         event="House of Hardcore 36", opponent="Candice Michelle",
         stip="Singles", title=""),
    dict(result="W", date="2019-09-21", promo="IND", landmark=True,
         event="Master of Ring Entertainment", opponent="Melina",
         stip="Becomes the inaugural MORE Women's Champion", title="MORE Women's Championship"),
    dict(result="L", date="2021-01-31", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="The 2021 women's Rumble field",
         stip="Entered No. 10, eliminated by Shayna Baszler; first WWE appearance since 2009",
         title=""),
    dict(result="L", date="2023-01-14", promo="TNA", type="tag", landmark=True,
         event="Impact taping", opponent="The Death Dollz (Jessicka & Taya Valkyrie)",
         stip="With Gisele Shaw; aired January 26; her last match, per Fightful",
         title="TNA Knockouts Tag Team Championship"),
]

DATA = dict(
    slug="victoria",
    name="Victoria",
    realname="Lisa Marie Varon",
    epithet="Victoria / Tara",
    hook="Record, Titles & the Widow's Peak",
    art="victoria",

    meta_desc=("Victoria (Lisa Marie Varon, Tara in TNA): fitness competitor turned two-time WWE "
               "Women's Champion, Survivor Series 2002 hardcore winner over Trish Stratus, the first "
               "women's steel cage match, Vince's Devils, five TNA Knockouts titles. Sourced record "
               "and career."),
    og_desc=("Victoria and Tara: the Trish Stratus feud, two WWE Women's titles, the Lita cage "
             "match, Vince's Devils, five Knockouts titles and TnT, all sourced."),
    tw_desc="Victoria: a fitness pro who learned to wrestle, beat Trish Stratus in a hardcore match at MSG, and became Tara.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="5&#8242;8&#8243;",
    vitals_tagline="Widow's Peak",
    support_note="Merch &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/victoria"),
        dict(ic="$", title="Legends Gear", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="W", title="Biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Lisa_Marie_Varon"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; WWE Women&rsquo;s title &middot; 5&times; TNA Knockouts title &middot; the first women&rsquo;s steel cage match",
    hero_tag="San Bernardino, California &middot; <em>WWE as Victoria &middot; TNA as Tara &middot; 2000&ndash;2023 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, WWE Legends signee",
    now_tail=(" &middot; said again on July 10, 2026 that she will not wrestle; signed a WWE Legends "
              "deal in August 2024; Women&rsquo;s Wrestling Hall of Fame, Class of 2024"),
    hstats=[
        dict(value="2",    x=True,  label="WWE Women's Titles"),
        dict(value="5",    x=True,  label="TNA Knockouts Titles"),
        dict(value="1",    x=True,  label="Knockouts Tag Title"),
        dict(value="2004", x=False, label="PWI Woman of the Year"),
    ],
    ghost_link="From fitness stages to the Widow's Peak",
    vlabel="Est. 2000 &middot; San Bernardino, California",
    mono="V",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Victoria</b> came to wrestling from fitness competition and became one of the "
        "workhorses of the WWE women's division. On November 17, 2002 at Madison Square Garden "
        "she beat Trish Stratus in a hardcore match at Survivor Series to win the "
        '<a href="/titles/wwe-womens-championship/">WWE Women\'s Championship</a>. '
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWE Women&rsquo;s Championship reigns, November 2002 and February 2004</span></span>'
        "She held it until WrestleMania XIX on March 30, 2003. She won it again on February 23, "
        "2004 in a fatal four-way and kept it at WrestleMania XX by beating Molly Holly in a hair "
        "vs title match and shaving her head. On November 24, 2003 she beat Lita in the first "
        "women's steel cage match in WWE history.",

        "She was born Lisa Marie Sole in San Bernardino, California on February 10, 1971. Her "
        "three older brothers were amateur wrestlers. She studied biology at UCLA, worked as a "
        "tissue coordinator and a personal trainer, and won the ESPN2 Fitness America Series in "
        "1997. In 1999 she placed second at the NPC Team Universe and earned her IFBB professional "
        "fitness card. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">IFBB pro</span>'
        '<span class="pull-cap">fitness card earned in 1999 with second place at the NPC Team Universe</span></span>'
        "Chyna, whom she met at Crunch Fitness in Los Angeles, told her to try wrestling. She "
        "started training at Ultimate Pro Wrestling in June 2000, debuted as one of The "
        "Godfather's escorts at WrestleMania 2000, and spent two years in Memphis, Ohio Valley "
        "and Heartland before WWE brought her back on July 7, 2002. Her character claimed Stratus "
        "had double-crossed her when they were fitness models.",

        "In 2005 she joined Torrie Wilson and Candice Michelle as the enforcer of Vince's Devils. "
        "She left WWE in January 2009 after asking for her release, and four months later she "
        'debuted in <a href="/promotions/tna/">TNA</a> as <b>Tara</b>, short for Tarantula, with '
        "a pet tarantula named Poison. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">TNA Knockouts Championship reigns, 2009&ndash;2013, a record-tying total at the time</span></span>'
        "Between 2009 and 2013 she won the TNA Knockouts Championship five times, a record-tying "
        "total at the time, and the Knockouts Tag Team Championship once, with Brooke Tessmacher "
        "as TnT. Her fourth Knockouts reign lasted one day, the shortest in the title's history. "
        "PWI named her Woman of the Year for 2004.",

        "Her 2019 retirement was not her last match. She announced in January 2019 that it would "
        "be her final active year, and she won the inaugural MORE Women's Championship from "
        "Melina on September 21, 2019. Then she entered the 2021 Royal Rumble at No. 10, her "
        "first WWE appearance since 2009. On an Impact episode taped January 14, 2023 and aired "
        "January 26, she and Gisele Shaw lost a Knockouts Tag Team title match to the Death "
        "Dollz. Fightful lists that as her last match. On July 10, 2026 she said, &ldquo;I "
        "retired. My body hurts.&rdquo;",

        "As of November 9, 2026 she is retired from the ring. She signed a WWE Legends deal in "
        "August 2024 that covers her likeness in merchandise and video games, and she entered the "
        "Women's Wrestling Hall of Fame in 2024. She works conventions and sells on WhatNot, "
        "which she calls her new favorite thing. She is not in the WWE Hall of Fame. Her finisher "
        "was the Widow's Peak, a gory neckbreaker, first used in a title defense against Stacy "
        "Keibler.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWE", "TNA"],
        promo_labels={"IND": "Indies", "WWE": "WWE", "TNA": "TNA"},
        stats=[
            ("2&times;", "WWE Women's titles"),
            ("5&times;", "Knockouts titles"),
            ("1&times;", "Knockouts Tag title"),
            ("2002",     "Survivor Series win"),
            ("2003",     "First women's cage"),
            ("2023",     "Last match"),
        ],
        lead=("Fifty-two documented bouts and title changes from 2001 to 2023, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. TNA title changes taped before they aired carry the taping date, "
              "with the air date in the notes. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWE Women's"),
            ("5&times;", "TNA Knockouts"),
            ("1&times;", "Knockouts Tag"),
            ("2024",     "Women's Wrestling HOF"),
        ],
        lead=("Nine reigns across three promotions. The WWE day counts are computed from the "
              "dates; the TNA counts come from the title lists."),
        rows=[
            dict(ic="W", name="WWE Women's Championship", count="2",
                 sub="November 17, 2002, Survivor Series, hardcore match over Trish Stratus; lost "
                     "March 30, 2003 at WrestleMania XIX (133 days, computed) &middot; February 23, "
                     "2004, fatal four-way over Molly Holly, Lita and Jazz; lost June 13, 2004 at "
                     "Bad Blood (111 days, computed)"),
            dict(ic="KO", name="TNA Knockouts Championship", count="5",
                 sub="June 25, 2009 from Angelina Love, 24 days &middot; December 20, 2009, Final "
                     "Resolution, over ODB, 15 days &middot; January 17, 2010, Genesis, over ODB, 78 "
                     "days &middot; October 10, 2010, Bound for Glory, 1 day, the shortest reign in "
                     "the title's history &middot; October 14, 2012, Bound for Glory, over Brooke "
                     "Tessmacher, 104 days"),
            dict(ic="TT", name="TNA Knockouts Tag Team Championship", count="1",
                 sub="With Brooke Tessmacher as TnT &middot; won July 12, 2011 from Mexican America "
                     "(aired July 21) &middot; lost October 26, 2011 to Gail Kim and Madison Rayne "
                     "(aired November 3) &middot; 106 days"),
            dict(ic="M", name="MORE Women's Championship", count="1",
                 sub="Inaugural champion, September 21, 2019, over Melina"),
            dict(ic="P", name="PWI Woman of the Year", count="1",
                 sub="2004 &middot; No. 5 in the PWI Female 50 in 2009"),
            dict(ic="CA", name="Cauliflower Alley Club Women's Wrestling Award", count="1",
                 sub="2015"),
            dict(ic="HOF", name="Women's Wrestling Hall of Fame", count="1",
                 sub="Class of 2024"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Usually the enforcer, sometimes the one holding the leash.",
        cards=[
            dict(era="OVW &middot; 2001",
                 name="Queen Victoria and the Basham Brothers",
                 members="Victoria; Doug and Danny Basham",
                 desc="She managed the Bashams in Ohio Valley Wrestling and helped Doug Basham win "
                      "the OVW Heavyweight Championship on July 25, 2001."),
            dict(era="WWE &middot; 2002&ndash;2004",
                 name="Victoria and Steven Richards",
                 members="Victoria, Steven Richards",
                 desc="Her on-screen partner from her first title reign. The storyline in which he "
                      "wore a disguise to help her was revealed at Unforgiven 2004."),
            dict(era="WWE &middot; 2005&ndash;2006",
                 name="Vince's Devils",
                 members="Torrie Wilson, Candice Michelle, Victoria",
                 desc="First called the Ladies in Pink, with Victoria as the enforcer. She and "
                      "Candice turned on Wilson on March 6, 2006, and the alliance was over by July."),
            dict(era="TNA &middot; 2011",
                 name="TnT",
                 members="Tara, Brooke Tessmacher",
                 desc="Knockouts Tag Team Champions for 106 days, from July 12 to October 26, 2011. "
                      "A year later Tara beat Tessmacher for her fifth Knockouts title."),
            dict(era="TNA &middot; 2012&ndash;2013",
                 name="Tara and Jesse",
                 members="Tara, Jessie Godderz",
                 desc="Her &ldquo;Hollywood boyfriend,&rdquo; introduced at Bound for Glory 2012. He "
                      "helped her keep the title against Mickie James at Final Resolution."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two main names, a crown in Kentucky, and a spider.",
        cards=[
            dict(mono="HB", era="UPW &middot; 2000", name="HBIC",
                 desc="Her first ring name at Ultimate Pro Wrestling, where Bruce Prichard saw her "
                      "first show."),
            dict(mono="GH", era="WWF &middot; 2000", name="The Godfather's escort",
                 desc="Her first television role, at WrestleMania 2000. On August 7, 2000 The "
                      "Goodfather powerbombed her through a table and she was named Victoria."),
            dict(mono="QV", era="OVW &middot; 2001", name="Queen Victoria",
                 desc="Manager of the Basham Brothers in Ohio Valley Wrestling."),
            dict(mono="V", era="WWE &middot; 2002&ndash;2009", name="Victoria",
                 desc="The unhinged heel who hunted Trish Stratus, then a face in hippie shorts with "
                      "a gyrating moonsault, then the enforcer of Vince's Devils."),
            dict(mono="T", era="TNA &middot; 2009&ndash;2013, 2023", name="Tara",
                 desc="Short for Tarantula, with a live tarantula named Poison. Five Knockouts titles "
                      "and one tag title."),
            dict(mono="LV", era="2013&ndash;2019", name="Lisa Marie Varon",
                 desc="Her real name, used in Ring of Honor from October 26, 2013 and on the "
                      "independents."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Fitness stages, four development territories, then two promotions' top women's titles.",
        rows=[
            dict(year="1997", title="Fitness America winner",
                 desc="Wins the ESPN2 Fitness America Series; in 1999 her second place at the NPC "
                      "Team Universe earns an IFBB professional card."),
            dict(year="2000", title="Trains at UPW, debuts on TV",
                 desc="Starts at Ultimate Pro Wrestling in June after Chyna encourages her. Appears "
                      "as one of The Godfather's escorts at WrestleMania 2000 and gets the name "
                      "Victoria on August 7."),
            dict(year="2001", title="Memphis, OVW, Heartland",
                 desc="Power Pro Wrestling until it folds in March, then MCW, then OVW as Queen "
                      "Victoria. Loses to Lita at the Brian Pillman Memorial Show on August 4."),
            dict(year="2002", title="Champion at Survivor Series",
                 desc="Returns on Heat on July 7 targeting Trish Stratus. Loses at No Mercy, then "
                      "beats Stratus in a hardcore match at Madison Square Garden on November 17."),
            dict(year="2003", title="WrestleMania XIX and the cage",
                 desc="Loses the title to Stratus on March 30 and beats Lita in the first women's "
                      "steel cage match in WWE on November 24."),
            dict(year="2004", title="Second reign",
                 desc="Wins a fatal four-way on February 23, shaves Molly Holly's head at "
                      "WrestleMania XX on March 14, and loses the title at Bad Blood on June 13. PWI "
                      "Woman of the Year."),
            dict(year="2005", title="Vince's Devils",
                 desc="Turns heel on Christy Hemme, beats her at Vengeance on June 26, and joins "
                      "Torrie Wilson and Candice Michelle in late August."),
            dict(year="2007", title="Mickie James, then SmackDown",
                 desc="Loses to Women's Champion Mickie James at New Year's Revolution on January 7 "
                      "and moves to SmackDown in the June supplemental draft."),
            dict(year="2009", title="WWE exit, TNA debut",
                 desc="Last WWE match January 16 against Michelle McCool. Debuts in TNA as Tara on "
                      "May 28 and wins her first Knockouts title from Angelina Love."),
            dict(year="2010", title="Three more Knockouts reigns",
                 desc="Trades the title with ODB, loses a career vs title match to Madison Rayne at "
                      "Sacrifice on May 16, returns masked in July, and holds the title one day "
                      "after Bound for Glory."),
            dict(year="2011", title="TnT",
                 desc="Wins the Knockouts Tag Team Championship with Brooke Tessmacher in July; "
                      "they lose it in October."),
            dict(year="2012", title="Fifth Knockouts title",
                 desc="Beats Tessmacher at Bound for Glory on October 14 for a fifth reign, a "
                      "record-tying total at the time."),
            dict(year="2013", title="Released by TNA, debuts in ROH",
                 desc="Loses the title in London in January, loses to ODB on July 14, is released "
                      "July 16, and debuts in Ring of Honor on October 26."),
            dict(year="2019", title="The first retirement",
                 desc="Announces in January that 2019 is her final year and wins the inaugural MORE "
                      "Women's Championship from Melina on September 21."),
            dict(year="2021", title="Royal Rumble",
                 desc="Enters the women's Royal Rumble at No. 10 on January 31, her first WWE "
                      "appearance since 2009."),
            dict(year="2023", title="One more Impact match",
                 desc="Teams with Gisele Shaw against the Death Dollz for the Knockouts Tag Team "
                      "Championship, taped January 14 and aired January 26."),
            dict(year="2024", title="Hall of Fame and Legends deal",
                 desc="Women's Wrestling Hall of Fame in January; WWE Legends contract revealed "
                      "August 31."),
            dict(year="2026", title="Retired",
                 desc="Says on July 10 that she is retired and will not wrestle again."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women she fought for the two biggest women's belts of the decade.",
        cards=[
            dict(name="Trish Stratus", slug="trish-stratus",
                 desc="The feud that made her. Victoria debuted in July 2002 claiming Stratus had "
                      "wronged her when they were fitness models, lost to her at No Mercy, and took "
                      "the title from her in a hardcore match at Survivor Series 2002. Stratus won it "
                      "back at WrestleMania XIX and took it again at Bad Blood 2004."),
            dict(name="Lita", slug="lita",
                 desc="Beat Victoria at the 2001 Brian Pillman Memorial Show. Victoria beat her in "
                      "the first women's steel cage match in WWE on November 24, 2003, and both were "
                      "in the 2004 fatal four-ways at either end of her second reign."),
            dict(name="Molly Holly",
                 desc="Hit her with the title belt in December 2003, then lost the WrestleMania XX "
                      "hair vs title match on March 14, 2004 and had her head shaved."),
            dict(name="Mickie James", slug="mickie-james",
                 desc="Beat her at New Year's Revolution 2007 and in the rematch. In TNA they traded "
                      "a Falls Count Anywhere match and a cage match in 2010, and Tara kept her title "
                      "against James at Final Resolution 2012."),
            dict(name="Madison Rayne",
                 desc="Tara's first TNA opponent, the woman who ended her first TNA run in a career "
                      "vs title match, and the one who took the title a day into her fourth reign."),
            dict(name="Angelina Love",
                 desc="Tara debuted by attacking The Beautiful People, took the Knockouts title from "
                      "Love in 2009, lost it back to her twice, and returned masked to attack her in "
                      "2010."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Business",
        lead="Television, a restaurant built around a ring, and a garage.",
        rows=[
            dict(when="Pre-2000", title="Fitness television", kind="TV",
                 desc="ESPN2 Fitness America Series and two fitness competitions on Univision's "
                      "S&aacute;bado Gigante."),
            dict(when="TV", title="V.I.P. and Nikki", kind="TV",
                 desc="Guest appearances on both series."),
            dict(when="2010", title="Family Feud", kind="TV",
                 desc="Contestant in an all-TNA week in November."),
            dict(when="2012", title="MTV's Made", kind="TV",
                 desc="Featured on the November 10 episode."),
            dict(when="2013&ndash;17", title="The Squared Circle", kind="Business",
                 desc="Her wrestling-themed restaurant in Chicago, opened March 2013, closed April 10, "
                      "2017. Earlier she ran Fat Tony's Pizzeria and Black Widow Customs in "
                      "Louisville."),
            dict(when="2019&ndash;22", title="Ring The Belle", kind="TV",
                 desc="Three episodes, as herself."),
            dict(when="2024&ndash;", title="WWE Legends deal", kind="Games",
                 desc="Covers her likeness in WWE merchandise and video games."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2003", "First women's cage match"),
            ("5",    "Knockouts reigns"),
            ("1",    "Day, shortest Knockouts reign"),
        ],
        rows=[
            dict(name="Won the WWE Women's title in a hardcore match at MSG",
                 sub="Survivor Series, November 17, 2002, over Trish Stratus."),
            dict(name="Won the first women's steel cage match in WWE",
                 sub="Raw, November 24, 2003, over Lita. WWE.com calls it the only Divas steel cage "
                     "match in its history."),
            dict(name="Won a hair vs title match at WrestleMania XX",
                 sub="March 14, 2004, over Molly Holly."),
            dict(name="Five TNA Knockouts Championship reigns",
                 sub="2009 to 2013, a record-tying total at the time. Gail Kim now holds the record "
                     "with seven."),
            dict(name="Won TNA's first women's First Blood match",
                 sub="March 29, 2010, over Daffney, as champion."),
            dict(name="The shortest Knockouts reign on record",
                 sub="One day, October 10 to 11, 2010."),
            dict(name="PWI Woman of the Year",
                 sub="2004."),
            dict(name="IFBB professional fitness card",
                 sub="Earned in 1999 with second place at the NPC Team Universe."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/victoria"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Lisa_Marie_Varon"),
        dict(k="Wikipedia", v="TNA Knockouts title history",
             href="https://en.wikipedia.org/wiki/List_of_TNA_Knockouts_World_Champions"),
        dict(k="Wikipedia", v="Knockouts Tag Team title history",
             href="https://en.wikipedia.org/wiki/List_of_TNA_Knockouts_World_Tag_Team_Champions"),
        dict(k="Fightful", v="Victoria says she is retired, July 10, 2026",
             href="https://www.fightful.com/wrestling-news/victoria-says-she-is-retired/"),
        dict(k="Fightful", v="WWE Legends deal, August 31, 2024", href="https://www.fightful.com/?p=191936"),
        dict(k="WWE.com", v="2021 women's Royal Rumble results",
             href="https://www.wwe.com/shows/royalrumble/01-31-2021/womens-royal-rumble-match-results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/victoria.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times did Victoria win the WWE Women's Championship?",
            a="Twice. She beat Trish Stratus in a hardcore match at Survivor Series on November 17, "
              "2002 and lost the title to Stratus at WrestleMania XIX. She won it again in a fatal "
              "four-way on February 23, 2004 and lost it at Bad Blood on June 13, 2004.",
            q_ld="How many times did Victoria win the WWE Women's Championship?",
            a_ld="Victoria (Lisa Marie Varon) won the WWE Women's Championship twice: at Survivor "
                 "Series on November 17, 2002, beating Trish Stratus in a hardcore match, and on "
                 "February 23, 2004 in a fatal four-way. She lost the titles at WrestleMania XIX in "
                 "2003 and at Bad Blood in 2004."),
        dict(
            q="Why did Victoria feud with Trish Stratus?",
            a="The 2002 storyline had Victoria claim that Stratus double-crossed her when they were "
              "both fitness models. It ran from her July 2002 return through the Survivor Series "
              "hardcore match, Armageddon and WrestleMania XIX. Both did compete in fitness before "
              "wrestling.",
            q_ld="Why did Victoria feud with Trish Stratus in WWE?",
            a_ld="In the 2002 WWE storyline, Victoria claimed Trish Stratus had double-crossed her "
                 "during their fitness model days. The feud led to Victoria winning the WWE Women's "
                 "Championship from Stratus in a hardcore match at Survivor Series 2002."),
        dict(
            q="Is Victoria the same person as Tara in TNA?",
            a="Yes. Lisa Marie Varon wrestled as Victoria in WWE and as Tara, short for Tarantula, "
              "in TNA from May 2009 to July 2013 and once more in 2023. As Tara she won the "
              "Knockouts Championship five times and the Knockouts Tag Team Championship once.",
            q_ld="Is Victoria from WWE the same wrestler as Tara from TNA?",
            a_ld="Yes. Lisa Marie Varon wrestled as Victoria in WWE (2000 to 2009) and as Tara in "
                 "TNA (2009 to 2013, plus a 2023 match). As Tara she won the TNA Knockouts "
                 "Championship five times and the Knockouts Tag Team Championship once with Brooke "
                 "Tessmacher."),
        dict(
            q="How many Knockouts titles did Tara win?",
            a="Five Knockouts Championships, in 2009, December 2009, January 2010, October 2010 and "
              "October 2012, which tied the record at the time. Her fourth reign lasted one day, "
              "the shortest in the title's history. She also won the Knockouts Tag Team "
              "Championship with Brooke Tessmacher as TnT in July 2011.",
            q_ld="How many TNA Knockouts Championships did Tara win?",
            a_ld="Tara (Lisa Marie Varon) won the TNA Knockouts Championship five times between "
                 "2009 and 2012, a record-tying total at the time, and the Knockouts Tag Team "
                 "Championship once, with Brooke Tessmacher in 2011."),
        dict(
            q="What was Victoria's role in Vince's Devils?",
            a="The enforcer. She joined Torrie Wilson and Candice Michelle in late August 2005, when "
              "the group was still called the Ladies in Pink. She and Candice turned on Wilson on "
              "March 6, 2006, and the pairing with Candice ended that July.",
            q_ld="Who was in Vince's Devils in WWE?",
            a_ld="Vince's Devils was a 2005 to 2006 WWE women's group of Torrie Wilson, Candice "
                 "Michelle and Victoria, who served as its enforcer. Victoria and Candice Michelle "
                 "turned on Wilson in March 2006."),
        dict(
            q="Who won the first women's steel cage match in WWE?",
            a="Victoria. She beat Lita in a steel cage on Raw on November 24, 2003.",
            q_ld="Who won the first women's steel cage match in WWE history?",
            a_ld="Victoria won the first women's steel cage match in WWE history, beating Lita on "
                 "Raw on November 24, 2003."),
        dict(
            q="Was Victoria a fitness competitor?",
            a="Yes. She won the ESPN2 Fitness America Series in 1997, competed at Miss Galaxy in 1998, and "
              "placed second at the 1999 NPC Team Universe, which earned her an IFBB professional "
              "fitness card. She was a personal trainer at Crunch Fitness when Chyna encouraged her "
              "to wrestle.",
            q_ld="What was Victoria's fitness background before wrestling?",
            a_ld="Before wrestling, Lisa Marie Varon won the ESPN2 Fitness America Series in 1997 and "
                 "placed second at the 1999 NPC Team Universe, earning an IFBB professional fitness "
                 "card. She worked as a personal trainer at Crunch Fitness in Los Angeles."),
        dict(
            q="Was Victoria on Total Divas?",
            a="No appearance was found. Searches run on November 9, 2026 turned up no Total Divas "
              "episode with her. Her WWE run ended in January 2009.",
            q_ld="Did Victoria appear on Total Divas?",
            a_ld="No Total Divas appearance by Victoria (Lisa Marie Varon) was found as of November "
                 "9, 2026. She left WWE in January 2009."),
        dict(
            q="Is Victoria retired?",
            a="Yes. She announced in January 2019 that it would be her last year, then came back for "
              "the 2021 Royal Rumble and a January 2023 Impact tag title match. On July 10, 2026 she "
              "said, &ldquo;I retired. My body hurts.&rdquo; She signed a WWE Legends deal in August "
              "2024 and still works conventions.",
            q_ld="Is Victoria (Lisa Marie Varon) retired from wrestling?",
            a_ld="Yes. As of November 9, 2026, Lisa Marie Varon is retired. Her last match was a "
                 "Knockouts Tag Team Championship match with Gisele Shaw on Impact, aired January "
                 "26, 2023, and in July 2026 she confirmed she will not wrestle again. She signed a "
                 "WWE Legends deal in August 2024."),
        dict(
            q="What was Victoria's finishing move?",
            a="The Widow's Peak, a gory neckbreaker. She credits Roderick Strong, with Molly Holly "
              "suggesting it, and first used it in a title defense against Stacy Keibler.",
            q_ld="What was Victoria's finishing move?",
            a_ld="Victoria's finishing move was the Widow's Peak, a gory neckbreaker."),
        dict(
            q="Is Victoria in the WWE Hall of Fame?",
            a="Not as of November 9, 2026. She was inducted into the Women's Wrestling Hall of Fame "
              "in 2024 and received the Cauliflower Alley Club's women's award in 2015.",
            q_ld="Is Victoria in the WWE Hall of Fame?",
            a_ld="No. As of November 9, 2026, Victoria is not in the WWE Hall of Fame. She was "
                 "inducted into the Women's Wrestling Hall of Fame in 2024."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Lisa Marie Varon", sub="born Lisa Marie Sole"),
        dict(label="Born", value="February 10, 1971", sub="San Bernardino, California &middot; age 55"),
        dict(label="Hometown", value="San Bernardino, California", sub="per WWE.com"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm, per WWE.com, which lists no weight"),
        dict(label="Trained at", value="Ultimate Pro Wrestling", sub="from June 2000"),
        dict(label="Debut", value="WrestleMania 2000", sub="as one of The Godfather's escorts"),
        dict(label="WWE return", value="July 7, 2002", sub="return on Sunday Night Heat"),
        dict(label="Last match", value="January 2023",
             sub="taped January 14, aired January 26, Impact, with Gisele Shaw, per Fightful"),
        dict(label="Finisher", value="Widow's Peak", sub="gory neckbreaker"),
        dict(label="Theme", value="All the Things She Said",
             sub="t.A.T.u., from Armageddon 2002; later themes not verified"),
        dict(label="Hall of Fame", value="Women's Wrestling HOF 2024", sub="not in the WWE Hall of Fame"),
        dict(label="Also known as", value="Tara &middot; Queen Victoria &middot; HBIC"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1971-02-10",
    bornplace="San Bernardino, California, United States",
    nationality="United States",
    alumni="University of California, Los Angeles",
    height_cm=173,
    ld=dict(
        alternateName=["Lisa Marie Varon", "Tara", "Lisa Marie Sole", "Queen Victoria"],
        award=["WWE Women's Championship (2 reigns, 2002-2003 and 2004)",
               "TNA Knockouts Championship (5 reigns, 2009-2013)",
               "TNA Knockouts Tag Team Championship (1 reign, with Brooke Tessmacher, 2011)",
               "MORE Women's Championship (1 reign, 2019)",
               "PWI Woman of the Year (2004)",
               "Cauliflower Alley Club Women's Wrestling Award (2015)",
               "Women's Wrestling Hall of Fame (Class of 2024)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA Wrestling", "Fitness competition"],
        description="Victoria (Lisa Marie Varon) is an American retired professional wrestler and "
                    "former fitness competitor. In WWE she won the WWE Women's Championship twice, "
                    "first by beating Trish Stratus in a hardcore match at Survivor Series 2002, and "
                    "won the first women's steel cage match in WWE against Lita in 2003. As Tara in "
                    "TNA she won the Knockouts Championship five times and the Knockouts Tag Team "
                    "Championship once. She signed a WWE Legends deal in 2024.",
        sameAs=["https://en.wikipedia.org/wiki/Lisa_Marie_Varon",
                "https://www.wwe.com/superstars/victoria"],
    ),
)
