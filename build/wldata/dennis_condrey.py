# -*- coding: utf-8 -*-
"""Dennis Condrey - dossier data.

Compiled November 30, 2026, FROM data/dennis-condrey.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: Condrey died on March 20, 2026, at his home
in Huntsville, Alabama (Wikipedia; POST Wrestling and ProWrestling.net place it
on that Friday). First reports gave his age as 74; Wikipedia and POST Wrestling
give 76, which matches his February 1, 1950 birth date. The page says 76 and
notes the early reports. No official cause was announced (ProWrestling.net).
Jim Cornette's secondhand account of a fall is in the .md only, not on the page.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Condrey match was confirmed.
  * No walk-out band: no entrance theme verified.
  * No finisher line, no x_url / ig_url: not verified.
  * Not rows (no exact date or no result): the 1977 Gibson cage match, the
    1979 Harley Race title match, the first Eaton match (November 23, 1983),
    the first Rock 'n' Roll Express match (February 24, 1984), the April 7, 1984
    Superdome show, the WCCW American Tag win (January 1985), the Texas Stadium
    match (May 5, 1985) and his last match (October 15, 2011, vs Bill Mulkey).
  * Tony Richards' account of why he left in 1987 (paternity suit, divorce)
    and the cancer history are secondhand or private and stay off the page.
  * Factions slot links /tag-teams/the-midnight-express/ and Bobby Eaton.
    There is no Jim Cornette, Randy Rose or Fantastics page on disk.
"""

ROWS = [
    # ---- Memphis and the first Midnight Express
    dict(result="L", date="1979-01-08", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Koko Ware & Bill Dundee",
         stip="With Phil Hickerson, their last match together", title="Southern Tag Team Championship"),
    dict(result="W", date="1982-05-31", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Stan Lane & Steve Keirn",
         stip="With Norvell Austin, over the Fabulous Ones by disqualification", title=""),
    dict(result="L", date="1982-06-14", promo="CWA", type="tag",
         event="CWA, Mid-South Coliseum", opponent="Stan Lane & Steve Keirn",
         stip="With Austin; three falls against the Fabulous Ones", title=""),
    dict(result="L", date="1982-07-26", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="The Fabulous Ones and partners",
         stip="Eight-man tag", title=""),
    # ---- the Midnight Express with Eaton
    dict(result="L", date="1985-11-28", promo="NWA", type="tag",
         event="Starrcade '85, Atlanta", opponent="Jimmy Valiant & Miss Atlanta Lively",
         stip="Atlanta street fight, with Bobby Eaton", title=""),
    dict(result="W", date="1986-02-02", promo="NWA", type="tag", landmark=True,
         event="Superstars on the Superstation, Atlanta", opponent="Rock 'n' Roll Express",
         stip="With Eaton; a reign of 195 days", title="NWA World Tag Team Championship"),
    dict(result="L", date="1986-08-16", promo="NWA", type="tag",
         event="Jim Crockett Promotions, Philadelphia", opponent="Rock 'n' Roll Express",
         stip="With Eaton; title change", title="NWA World Tag Team Championship"),
    dict(result="L", date="1986-11-27", promo="NWA", type="tag", landmark=True,
         event="Starrcade '86, Night of the Skywalkers", opponent="The Road Warriors",
         stip="Scaffold match, with Eaton", title=""),
    # ---- AWA
    dict(result="W", date="1987-10-30", promo="AWA", type="tag", landmark=True,
         event="AWA, Whitewater, WI", opponent="Jerry Lawler & Bill Dundee",
         stip="With Randy Rose, managed by Paul E. Dangerously", title="AWA World Tag Team Championship"),
    dict(result="L", date="1987-12-27", promo="AWA", type="tag",
         event="AWA, Las Vegas", opponent="Shawn Michaels & Marty Jannetty",
         stip="With Rose, to the Midnight Rockers", title="AWA World Tag Team Championship"),
    # ---- the Original Midnight Express
    dict(result="L", date="1988-12-26", promo="NWA", type="tag", landmark=True,
         event="Starrcade '88, Norfolk Scope", opponent="Bobby Eaton & Stan Lane",
         stip="Original Midnight Express vs Midnight Express, with Rose; Lane pinned Rose", title=""),
    # ---- Continental and ICW
    dict(result="W", date="1989-07-22", promo="CON",
         event="Continental Wrestling", opponent="Tom Prichard",
         stip="Title change", title="CWF Heavyweight Championship"),
    dict(result="L", date="1989-12-06", promo="CON",
         event="Continental Wrestling", opponent="Tom Prichard",
         stip="Prichard regains it", title="CWF Heavyweight Championship"),
    dict(result="W", date="1989-12-30", promo="ICW", type="tag",
         event="ICW, New England", opponent="Phil Apollo & Vic Steamboat",
         stip="The Lethal Weapons, with Doug Gilbert", title="ICW Tag Team Championship"),
]

DATA = dict(
    slug="dennis-condrey",
    name="Dennis Condrey",
    realname="Dennis Noel Condrey",
    epithet="Loverboy",
    hook="The man who started the Midnight Express",
    art="dennis-condrey",

    meta_desc=("\"Loverboy\" Dennis Condrey founded the Midnight Express, then teamed with Bobby Eaton "
               "under Jim Cornette: NWA World Tag champions in 1986, the Rock 'n' Roll Express feud, "
               "the Starrcade scaffold, an AWA World Tag title with Randy Rose and the Original "
               "Midnight Express. He died March 20, 2026. Every reign dated and sourced."),
    og_desc=("He named the Midnight Express and built it twice. Dennis Condrey's career, reign by "
             "reign, sourced."),
    tw_desc="Dennis Condrey: founder of the Midnight Express, NWA and AWA World Tag champion, 1950–2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1973",
    height_imp="6&#8242;0&#8243;",
    weight_lb="255",
    vitals_tagline="Loverboy",
    support_note="Read",
    sp_items=[
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Dennis_Condrey"),
        dict(ic="PW", title="Life and career", sub="POST Wrestling, March 2026", tag="Read",
             href="https://www.postwrestling.com/?p=131955"),
        dict(ic="ME", title="The Midnight Express", sub="Team history", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/The_Midnight_Express_(professional_wrestling)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NWA World Tag Team Champion 1986 &middot; AWA World Tag Team Champion 1987 &middot; Observer Hall of Fame 2009",
    hero_tag="Florence, Alabama &middot; billed from Muscle Shoals, Alabama &middot; <em>Mid-America "
             "&middot; CWA &middot; Mid-South &middot; WCCW &middot; NWA / WCW &middot; AWA &middot; 1973&ndash;2011</em>",
    now_label="1950&ndash;2026",
    now_bold="Died March 20, 2026, at 76",
    now_tail=(" &middot; at home in Huntsville, Alabama &middot; NWA, Observer, Memphis and "
              "Professional Wrestling halls of fame"),
    hstats=[
        dict(value="1",    x=True,  label="NWA World Tag Reign"),
        dict(value="1",    x=True,  label="AWA World Tag Reign"),
        dict(value="1980", x=False, label="Founded the Midnight Express"),
        dict(value="4",    x=False, label="Halls of Fame"),
    ],
    ghost_link="He named the Midnight Express, left it, and came back to fight it",
    vlabel="Est. 1973 &middot; Florence, Alabama",
    mono="DC",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Dennis Condrey</b> was born in Florence, Alabama, on February 1, 1950. His brother-in-law "
        "Joe Turner brought him into wrestling, and he debuted in 1973. He worked Nick Gulas&rsquo;s "
        "Mid-America territory first. In 1975 he and Phil Hickerson formed the Bicentennial Kings and "
        "won tag titles in Memphis and Knoxville.",

        "In 1980 Condrey and Randy Rose formed the Midnight Express in Southeast Championship "
        "Wrestling. Norvell Austin joined in 1981. In late 1983 Condrey went to Mid-South, where Jim "
        "Cornette paired him with Bobby Eaton. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">25,000</span>'
        '<span class="pull-cap">fans at the Louisiana Superdome for a Mid-South show, April 7, 1984, per POST Wrestling</span></span>'
        "Their feud with the Rock 'n' Roll Express began on February 24, 1984. They won the WCCW "
        "American Tag title in January 1985 and joined Jim Crockett Promotions that June.",

        "On February 2, 1986, Condrey and Eaton took the NWA World Tag Team Championship from the "
        "Rock 'n' Roll Express and held it 195 days. At Starrcade '86 they lost to the Road Warriors "
        "on a scaffold above the ring. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">$377,000</span>'
        '<span class="pull-cap">Starrcade &rsquo;86 gate in Greensboro, before the Omni&rsquo;s $300,000, per POST Wrestling</span></span>'
        "In March 1987 he left the company overnight, and Stan Lane took his place. He resurfaced in "
        "the AWA with Rose and Paul E. Dangerously, and they won the AWA World Tag title on October "
        "30, 1987. In late 1988 the Original Midnight Express came to WCW to fight Eaton, Lane and "
        "Cornette, and lost to them at Starrcade &rsquo;88.",

        "He left WCW again before a loser-leaves match in February 1989. He won the Continental "
        "heavyweight title from Tom Prichard that July and retired in 1990. He came back in 2004 for "
        "Midnight Express reunions with Eaton and Lane, worked as a WWE developmental trainer from "
        "March 2010, and had his last match on October 15, 2011. FTR and CM Punk paid tribute to him "
        "on AEW Collision in 2023. He died at home in Huntsville, Alabama on March 20, 2026. No "
        "official cause was announced. Dax Harwood shared the news and raised funds for his widow, "
        "Theresa.",

        "Some figures differ. Early reports of his death gave his age as 74; Wikipedia and POST "
        "Wrestling give 76, which fits his 1950 birth date. The first Condrey and Eaton NWA World Tag "
        "win is dated February 2, 1986 by the title list and February 7 by the Rock 'n' Roll Express "
        "article. Wikipedia credits him with 15 Southeastern Tag reigns, but its own text describes "
        "fewer.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["CWA", "NWA", "AWA", "CON", "ICW"],
        promo_labels={"CWA": "Memphis (CWA)", "NWA": "NWA / Crockett", "AWA": "AWA",
                      "CON": "Continental", "ICW": "ICW"},
        stats=[
            ("1&times;", "NWA World Tag"),
            ("1&times;", "AWA World Tag"),
            ("2&times;", "Mid-South Tag"),
            ("9&times;", "Southern Tag"),
            ("1980",     "Midnight Express"),
            ("2011",     "Last match"),
        ],
        lead=("Fourteen dated bouts and title changes from 1979 to 1989, a highlight set and not a "
              "career count. Many of his title wins are known only by month or year, so they appear "
              "in the titles and career sections instead. No career win&ndash;loss total is "
              "published. Filter by promotion or match type and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",  "NWA World Tag reign"),
            ("1",  "AWA World Tag reign"),
            ("9",  "Southern Tag reigns"),
            ("4",  "Halls of Fame"),
        ],
        lead="Almost every belt he held, he held with a partner.",
        rows=[
            dict(ic="NW", name="NWA World Tag Team Championship (Mid-Atlantic)", count="1",
                 sub="With Bobby Eaton &middot; February 2, 1986, Superstars on the Superstation, from the "
                     "Rock 'n' Roll Express &middot; lost to them August 16, 1986, Philadelphia &middot; 195 days"),
            dict(ic="AW", name="AWA World Tag Team Championship", count="1",
                 sub="With Randy Rose &middot; October 30, 1987, Whitewater, WI, from Jerry Lawler and Bill "
                     "Dundee &middot; lost to the Midnight Rockers December 27, 1987, Las Vegas"),
            dict(ic="MS", name="Mid-South Tag Team Championship", count="2",
                 sub="With Eaton &middot; the first after Mr. Wrestling II turned on Magnum T.A."),
            dict(ic="AM", name="NWA American Tag Team Championship (WCCW)", count="1",
                 sub="With Eaton &middot; January 1985, Dallas Sportatorium, from the Fantastics &middot; "
                     "vacated March 1985"),
            dict(ic="ST", name="Southern Tag Team Championship (CWA)", count="9",
                 sub="Five with Phil Hickerson, two with Randy Rose, one each with Don Carson and David Schultz"),
            dict(ic="SE", name="NWA Southeastern Tag Team Championship", count="15",
                 sub="Ten with Randy Rose, per Wikipedia&rsquo;s title list, which its own text does not fully support"),
            dict(ic="H", name="Singles titles", count="10",
                 sub="NWA Mid-America Heavyweight (2), from Gorgeous George Jr. in June 1979 &middot; NWA "
                     "Georgia Heavyweight, September 1980, from Steve Keirn &middot; NWA Alabama Heavyweight (2) "
                     "&middot; CWF Heavyweight, July 22, 1989, from Tom Prichard &middot; others"),
            dict(ic="+", name="Other tag titles", count="12",
                 sub="NWA US Tag (Mid-America) (5) and Mid-America Tag with Hickerson &middot; NWA World "
                     "Six-Man Tag (2) &middot; ICW Tag with Doug Gilbert &middot; IWC and Bluegrass Tag with "
                     "Eaton &middot; WCPW Tag with Rose"),
            dict(ic="HOF", name="Halls of Fame", count="4",
                 sub="NWA, 2008 &middot; Wrestling Observer, 2009 &middot; Memphis Wrestling, 2017 &middot; "
                     "Professional Wrestling Hall of Fame, 2019 &middot; not WWE"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His best-known team has its own page: '
              '<a class="opp-link" href="/tag-teams/the-midnight-express/">The Midnight Express</a>. '
              'His partner there was <a class="opp-link" href="/wrestlers/bobby-eaton/">Bobby Eaton</a>.'),
        cards=[
            dict(era="1975&ndash;1979",
                 name="The Bicentennial Kings",
                 members="Dennis Condrey, Phil Hickerson; managed by Al Costello",
                 desc="His first successful team. Tag titles in Memphis and Knoxville, including five "
                      "Southern Tag reigns."),
            dict(era="1980&ndash;1983",
                 name="The Midnight Express (original)",
                 members="Dennis Condrey, Randy Rose, Norvell Austin",
                 desc="Formed in Southeast Championship Wrestling and named after the 1978 film. Fought "
                      "the Fabulous Ones in Memphis in 1982."),
            dict(era="1983&ndash;1987",
                 name="The Midnight Express",
                 members="Dennis Condrey, Bobby Eaton; managed by Jim Cornette",
                 desc="Mid-South, WCCW and Crockett. The NWA World Tag title in 1986 and the Observer "
                      "Tag Team of the Year."),
            dict(era="AWA and WCW &middot; 1987&ndash;1989",
                 name="The Original Midnight Express",
                 members="Dennis Condrey, Randy Rose; managed by Paul E. Dangerously",
                 desc="AWA World Tag Team Champions in 1987, then the 1988 war with Eaton and Lane in WCW."),
            dict(era="1989&ndash;1990",
                 name="The Lethal Weapons",
                 members="Dennis Condrey, Doug Gilbert",
                 desc="Won the ICW Tag Team title on December 30, 1989."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A masked hand, a tag team founder, then Loverboy.",
        cards=[
            dict(mono="DA", era="1970s", name="Mephisto and Dante",
                 desc="Names he worked under with Joe Turner for Leroy McGuirk in Louisiana."),
            dict(mono="DS", era="1980&ndash;1987", name="From the Dark Side",
                 desc="The Midnight Express billing, in black, under Jim Cornette."),
            dict(mono="LB", era="AWA &middot; 1987", name="&ldquo;Loverboy&rdquo; Dennis Condrey",
                 desc="The nickname from his AWA run with Randy Rose and Paul E. Dangerously."),
            dict(mono="TR", era="WWE &middot; 2010", name="Trainer",
                 desc="A developmental coach at Florida Championship Wrestling, working with NXT rookies."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Mid-America, Memphis, Southeast, Mid-South, World Class, Crockett, the AWA and Continental.",
        rows=[
            dict(year="1973", title="Debut",
                 desc="Brought in by Joe Turner; Nick Gulas&rsquo;s Mid-America territory."),
            dict(year="1975", title="The Bicentennial Kings",
                 desc="Teams with Phil Hickerson; NWA World Six-Man Tag title."),
            dict(year="1979", title="Singles champion",
                 desc="Loses the Southern Tag title January 8; wins the Mid-America heavyweight title in June."),
            dict(year="1980", title="The Midnight Express",
                 desc="Georgia heavyweight title in September; forms the team with Randy Rose."),
            dict(year="1983", title="Eaton and Cornette",
                 desc="First match with Bobby Eaton November 23 in Mid-South."),
            dict(year="1984", title="Rock 'n' Roll Express",
                 desc="The feud starts February 24; Superdome show April 7."),
            dict(year="1985", title="WCCW, then Crockett",
                 desc="American Tag title in January; joins Jim Crockett Promotions in June; Starrcade "
                      "street fight November 28."),
            dict(year="1986", title="World Tag champion",
                 desc="Wins the title February 2; loses it August 16; Starrcade scaffold November 27."),
            dict(year="1987", title="Gone, then the AWA",
                 desc="Leaves JCP in March; AWA World Tag title with Rose October 30; loses it December 27."),
            dict(year="1988", title="The Original Midnight Express",
                 desc="Returns to WCW in November; loses to Eaton and Lane at Starrcade December 26."),
            dict(year="1989", title="Continental",
                 desc="Leaves WCW in February; CWF title July 22; ICW tag title December 30."),
            dict(year="2004", title="Reunions",
                 desc="Back in the ring with Eaton, and sometimes Lane."),
            dict(year="2010", title="WWE trainer",
                 desc="Signs as a developmental coach at Florida Championship Wrestling in March."),
            dict(year="2011", title="Last match",
                 desc="October 15, against Bill Mulkey at AWE Night of Legends."),
            dict(year="2026", title="Death",
                 desc="Dies at home in Huntsville, Alabama on March 20."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Two teams defined him: the one across the ring and the one he left.",
        cards=[
            dict(name="Rock 'n' Roll Express",
                 desc="Ricky Morton and Robert Gibson. Mid-South from 1984, then Crockett, where the NWA "
                      "World Tag title changed hands between them in 1986."),
            dict(name="The Road Warriors",
                 desc="The Starrcade &rsquo;86 scaffold match, November 27, 1986."),
            dict(name="Bobby Eaton",
                 desc="His partner from 1983 to 1987, then his opponent as the Original Midnight Express "
                      "in 1988. They reunited in 2004."),
            dict(name="Stan Lane",
                 desc="Fought him in Memphis in 1982, replaced him in 1987, and pinned Randy Rose at "
                      "Starrcade &rsquo;88."),
            dict(name="The Fantastics",
                 desc="Bobby Fulton and Tommy Rogers. The WCCW feud over the American Tag title in 1985."),
            dict(name="Shawn Michaels",
                 desc="With Marty Jannetty, the Midnight Rockers took the AWA World Tag title from Condrey "
                      "and Rose on December 27, 1987."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books &amp; Tributes",
        lead="Most of what is known about him, he never said on camera.",
        rows=[
            dict(when="2009", title="Midnight Express 25th Anniversary Scrapbook", kind="Book",
                 desc="Released by Jim Cornette and Tim Ash."),
            dict(when="Undated", title="The Pro Wrestling Hall of Fame: The Tag Teams", kind="Book",
                 desc="Greg Oliver and Steven Johnson&rsquo;s book quotes him on turning down the WWF in "
                      "1986: &ldquo;We were making plenty of money where we were.&rdquo;"),
            dict(when="2023", title="AEW Collision tribute", kind="TV",
                 desc="Dax Harwood, Cash Wheeler and CM Punk paid tribute to him on August 5, 2023."),
            dict(when="2026", title="Obituaries", kind="Press",
                 desc="ProWrestling.net, Sports Illustrated, TMZ and POST Wrestling reported his death in "
                      "March 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1980", "Midnight Express founded"),
            ("1986", "Observer Tag Team of the Year"),
            ("53",   "Tag titles with Eaton, as credited"),
        ],
        rows=[
            dict(name="Founder of the Midnight Express",
                 sub="With Randy Rose in 1980. Bobby Eaton and Stan Lane came later."),
            dict(name="World tag champion in two promotions",
                 sub="NWA in 1986 with Eaton; AWA in 1987 with Rose."),
            dict(name="Wrestling Observer Tag Team of the Year, 1986",
                 sub="With Eaton."),
            dict(name="53 tag titles with Eaton",
                 sub="The Midnight Express article credits them with that many; it is a single-source count."),
            dict(name="Starrcade &rsquo;86 scaffold match",
                 sub="A $377,000 gate in Greensboro, per POST Wrestling."),
            dict(name="Four halls of fame",
                 sub="NWA 2008, Wrestling Observer 2009, Memphis 2017, Professional Wrestling Hall of Fame 2019."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 53-title "
                  "count and the Southeastern Tag count come from Wikipedia and are marked as reported."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Dennis Condrey", href="https://en.wikipedia.org/wiki/Dennis_Condrey"),
        dict(k="POST Wrestling", v="The life and career of Dennis Condrey, March 25, 2026",
             href="https://www.postwrestling.com/?p=131955"),
        dict(k="ProWrestling.net", v="Condrey's death reported, March 21, 2026",
             href="https://prowrestling.net/site/2026/03/21/dennis-condrey-of-the-midnight-express-died-at-age-74/"),
        dict(k="Sports Illustrated", v="Midnight Express founder dies",
             href="https://www.si.com/fannation/wrestling/wrestling-news/midnight-express-founder-dennis-condrey-dies-at-the-age-of-74"),
        dict(k="Wikipedia", v="The Midnight Express",
             href="https://en.wikipedia.org/wiki/The_Midnight_Express_(professional_wrestling)"),
        dict(k="Wikipedia", v="List of WCW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/dennis-condrey.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Dennis Condrey start the Midnight Express?",
            a="Yes. He formed it with Randy Rose in Southeast Championship Wrestling in 1980, and Norvell "
              "Austin joined in 1981. Bobby Eaton became his partner in Mid-South in 1983.",
            q_ld="Who founded the Midnight Express tag team?",
            a_ld="Dennis Condrey founded the Midnight Express with Randy Rose in Southeast Championship "
                 "Wrestling in 1980. Bobby Eaton joined Condrey in 1983."),
        dict(
            q="When did Dennis Condrey die?",
            a="On March 20, 2026, at his home in Huntsville, Alabama. He was 76. No official cause was "
              "announced. Dax Harwood of FTR shared the news.",
            q_ld="When did Dennis Condrey die?",
            a_ld="Dennis Condrey died on March 20, 2026, at his home in Huntsville, Alabama, at the age of "
                 "76. No official cause of death was announced."),
        dict(
            q="How old was Dennis Condrey when he died?",
            a="76, per Wikipedia and POST Wrestling, which matches his February 1, 1950 birth date. The "
              "first reports in March 2026 said 74.",
            q_ld="How old was Dennis Condrey?",
            a_ld="Dennis Condrey, born February 1, 1950, was 76 when he died on March 20, 2026. Early news "
                 "reports gave his age as 74."),
        dict(
            q="Did Condrey and Eaton win the NWA World Tag Team title?",
            a="Once. They beat the Rock 'n' Roll Express on Superstars on the Superstation on February 2, "
              "1986, and lost the belts back to them in Philadelphia on August 16, 1986.",
            q_ld="When did Dennis Condrey and Bobby Eaton win the NWA World Tag Team Championship?",
            a_ld="Dennis Condrey and Bobby Eaton won the NWA World Tag Team Championship on February 2, "
                 "1986, and held it until August 16, 1986."),
        dict(
            q="Why did Dennis Condrey leave the Midnight Express?",
            a="He left Jim Crockett Promotions overnight in March 1987 without telling Cornette, Eaton or "
              "the NWA. Wikipedia gives no reason. Stan Lane replaced him.",
            q_ld="When did Dennis Condrey leave the Midnight Express?",
            a_ld="Dennis Condrey left Jim Crockett Promotions and the Midnight Express in March 1987, and "
                 "Stan Lane replaced him."),
        dict(
            q="What was the Original Midnight Express?",
            a="Condrey and Randy Rose, managed by Paul E. Dangerously. They won the AWA World Tag title in "
              "1987, then came to WCW in late 1988 to fight Eaton, Lane and Cornette.",
            q_ld="Who were the Original Midnight Express?",
            a_ld="The Original Midnight Express were Dennis Condrey and Randy Rose, managed by Paul E. "
                 "Dangerously, in the AWA in 1987 and WCW in 1988 and 1989."),
        dict(
            q="Who won at Starrcade '88, the Midnight Express or the Original Midnight Express?",
            a="The Midnight Express. Bobby Eaton and Stan Lane beat Condrey and Rose on December 26, 1988 "
              "at the Norfolk Scope, and Lane pinned Rose.",
            q_ld="Who won the Midnight Express match at Starrcade 1988?",
            a_ld="Bobby Eaton and Stan Lane beat Dennis Condrey and Randy Rose at Starrcade on December 26, "
                 "1988."),
        dict(
            q="Did Dennis Condrey win the AWA World Tag Team title?",
            a="Yes, with Randy Rose, from Jerry Lawler and Bill Dundee on October 30, 1987, in Whitewater, "
              "Wisconsin. The Midnight Rockers beat them for it on December 27, 1987.",
            q_ld="When did Dennis Condrey win the AWA World Tag Team Championship?",
            a_ld="Dennis Condrey and Randy Rose won the AWA World Tag Team Championship on October 30, 1987, "
                 "and lost it to the Midnight Rockers on December 27, 1987."),
        dict(
            q="Is Dennis Condrey in the WWE Hall of Fame?",
            a="No. He is in the NWA, Wrestling Observer, Memphis and Professional Wrestling halls of fame. "
              "The Midnight Express has never been inducted by WWE.",
            q_ld="Is Dennis Condrey in the WWE Hall of Fame?",
            a_ld="No. Dennis Condrey is in the NWA Hall of Fame, the Wrestling Observer Newsletter Hall of "
                 "Fame, the Memphis Wrestling Hall of Fame and the Professional Wrestling Hall of Fame, but "
                 "not the WWE Hall of Fame."),
        dict(
            q="When was Dennis Condrey's last match?",
            a="October 15, 2011, against Bill Mulkey at AWE Night of Legends.",
            q_ld="When did Dennis Condrey wrestle his final match?",
            a_ld="Dennis Condrey's final match was on October 15, 2011, against Bill Mulkey at AWE Night of "
                 "Legends."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Dennis Noel Condrey"),
        dict(label="Born", value="February 1, 1950", sub="Florence, Alabama"),
        dict(label="Died", value="March 20, 2026",
             sub="Huntsville, Alabama &middot; age 76 &middot; no official cause announced"),
        dict(label="Billed from", value="Muscle Shoals, Alabama"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="255 lb", sub="116 kg &middot; as billed"),
        dict(label="Trained by", value="Joe Turner"),
        dict(label="Debut", value="1973"),
        dict(label="Teams", value="Bicentennial Kings &middot; Midnight Express &middot; Lethal Weapons"),
        dict(label="Managers", value="Jim Cornette &middot; Paul E. Dangerously"),
        dict(label="Also known as", value="Loverboy &middot; Danny Condrey &middot; Dante &middot; Mr. Pro"),
        dict(label="Last match", value="October 15, 2011", sub="vs Bill Mulkey, AWE Night of Legends"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1950-02-01",
    bornplace="Florence, Alabama, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=116,
    ld=dict(
        alternateName=["Dennis Noel Condrey", "Loverboy Dennis Condrey", "Danny Condrey", "Dante", "Mr. Pro"],
        deathDate="2026-03-20",
        award=["NWA World Tag Team Championship (1 reign, with Bobby Eaton)",
               "AWA World Tag Team Championship (1 reign, with Randy Rose)",
               "Mid-South Tag Team Championship (2 reigns, with Bobby Eaton)",
               "NWA American Tag Team Championship (1 reign, with Bobby Eaton)",
               "Wrestling Observer Newsletter Tag Team of the Year (1986)",
               "NWA Hall of Fame (2008)",
               "Wrestling Observer Newsletter Hall of Fame (2009)",
               "Memphis Wrestling Hall of Fame (2017)",
               "Professional Wrestling Hall of Fame (2019)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Jim Crockett Promotions",
                    "Mid-South Wrestling", "American Wrestling Association"],
        description="Dennis Condrey (1950-2026) was an American professional wrestler who founded the "
                    "Midnight Express tag team with Randy Rose in 1980. With Bobby Eaton and manager Jim "
                    "Cornette he won the NWA World Tag Team Championship in 1986, and with Rose he won "
                    "the AWA World Tag Team Championship in 1987. He died on March 20, 2026, in "
                    "Huntsville, Alabama.",
        sameAs=["https://en.wikipedia.org/wiki/Dennis_Condrey"],
    ),
)
