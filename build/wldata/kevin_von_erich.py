# -*- coding: utf-8 -*-
"""Kevin Von Erich - dossier data.

Compiled November 30, 2026, FROM data/kevin-von-erich.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status: living. The newest opened report is the July 10, 2025 AEW Legends deal
(Wikipedia). The shared search budget ran out before a 2026 status search could
run, so the hero says "as of July 2025" and the .md flags it.

Family deaths are stated once, plainly, in the correction paragraph: David died
while touring Japan in 1984; Mike, Chris and Kerry died by suicide (per the
family article). No further detail.

Sections and deliberate omissions:
  * No Signature section: no star rating opened in a source. The 1984 Observer
    Match of the Year sits in feats instead.
  * No walk-out band: entrance theme not verified.
  * No x_url / ig_url: not verified.
  * No career win-loss total. record.total is the honest row count.
  * Supercard matches with no listed result (July 4 and September 5, 1983;
    December 25, 1983; the 1987 Perez challenges) and the Flair title matches
    (no dates opened) stay in prose.
  * The October 3, 2005 Raw Homecoming spot with Rob Conway is prose only:
    WWE.com calls it a win, Wikipedia a segment.
  * The 2024 ROH Six-Man title is not counted: his sons and Dustin Rhodes won it.
  * The family has no tag-team page on disk; the factions lead links Kerry's
    dossier.
"""

ROWS = [
    # ---- World Class and the NWA territories
    dict(result="W", date="1978-12-25", promo="WCCW", landmark=True,
         event="House show, Fort Worth", opponent="Bruiser Brody",
         stip="His first singles title", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1980-01-12", promo="WCCW",
         event="House show, Dallas", opponent="Ox Baker",
         stip="Second reign, 99 days", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1980-01-21", promo="WWF",
         event="WWF appearance", opponent="Johnny Rodz",
         stip="One of a few WWF matches", title=""),
    dict(result="L", date="1980-04-20", promo="WCCW",
         event="Dallas", opponent="Toru Tanaka",
         stip="Title change", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1980-04-28", promo="WCCW",
         event="House show, Fort Worth", opponent="Toru Tanaka",
         stip="Wins it back eight days later", title="NWA American Heavyweight Championship"),
    dict(result="L", date="1980-05-19", promo="WCCW",
         event="World Class", opponent="Gino Hernandez",
         stip="Ends a 21-day reign", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1982-09-05", promo="WCCW",
         event="House show, Fort Worth", opponent="King Kong Bundy",
         stip="Fourth reign, 138 days", title="NWA American Heavyweight Championship"),
    dict(result="L", date="1983-01-21", promo="WCCW",
         event="World Class", opponent="Terry Gordy",
         stip="The Freebird takes his belt", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1983-03-04", promo="WCCW", landmark=True,
         event="House show, Dallas", opponent="Terry Gordy",
         stip="Fifth reign, won back from the Freebird", title="NWA American Heavyweight Championship"),
    dict(result="L", date="1983-07-25", promo="WCCW",
         event="House show, Fort Worth", opponent="Jimmy Garvin",
         stip="Rematch for the title held up on July 11", title="NWA American Heavyweight Championship"),
    dict(result="W", date="1984-05-06", promo="WCCW", type="tag", landmark=True,
         event="Parade of Champions, Texas Stadium", opponent="The Fabulous Freebirds",
         stip="With Fritz and Mike Von Erich, 7:37", title="NWA World Six-Man Tag Team Championship"),
    dict(result="W", date="1986-10-12", promo="WCCW", landmark=True,
         event="3rd Cotton Bowl Extravaganza, Dallas", opponent="Black Bart",
         stip="Holds it 313 days", title="WCWA World Heavyweight Championship"),
    dict(result="L", date="1987-08-21", promo="WCCW",
         event="World Class", opponent="Al Perez",
         stip="Loses the title by forfeit", title="WCWA World Heavyweight Championship"),
    dict(result="L", date="1988-08-12", promo="WCCW", type="tag",
         event="World Class", opponent="Samu & Fatu",
         stip="With Kerry Von Erich", title="WCWA World Tag Team Championship"),
    # ---- the later years
    dict(result="W", date="1991-12-02", promo="IND",
         event="Dark match, Corpus Christi", opponent="Brian Lee",
         stip="Promotion not named in the source", title=""),
    dict(result="W", date="1993-04-02", promo="GWF", type="tag",
         event="GWF benefit show", opponent="Michael Hayes & Buddy Roberts",
         stip="With Chris Adams", title=""),
    dict(result="W", date="1995-01-07", promo="IND", landmark=True,
         event="NWA Dallas", opponent="Greg Valentine",
         stip="His last title", title="NWA North American Heavyweight Championship"),
    dict(result="L", date="1995-01-14", promo="IND",
         event="NWA Dallas", opponent="JBL",
         stip="Loses to John Hawk, later John Layfield", title="NWA North American Heavyweight Championship"),
    dict(result="W", date="2017-07-09", promo="IND", type="tag", landmark=True,
         event="The Rage Wrestling Mega Show, Tel Aviv", opponent="Marty Jannetty, Jumping Lee & Gery Roif",
         stip="Six-man with his sons Marshall and Ross, at 60", title=""),
]

DATA = dict(
    slug="kevin-von-erich",
    name="Kevin Von Erich",
    realname="Kevin Ross Adkisson",
    epithet="The Barefoot Boy",
    hook="World Class, the Freebirds &amp; the Iron Claw",
    art="kevin-von-erich",

    meta_desc=("Kevin Von Erich: the barefoot star of World Class Championship Wrestling, five NWA "
               "American Heavyweight reigns, the WCWA World title, the Fabulous Freebirds feud, the "
               "1984 Match of the Year, the WWE Hall of Fame in 2009 and The Iron Claw. Full "
               "sourced record."),
    og_desc=("The last surviving Von Erich brother: World Class, the Freebirds war, the Iron Claw and "
             "the WWE Hall of Fame Class of 2009. Sourced."),
    tw_desc="Kevin Von Erich: the barefoot Von Erich who outlived the World Class era and carried the family into the Hall of Fame.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1976",
    height_imp="6&#8242;2&#8243;",
    weight_lb="235",
    vitals_tagline="The Golden Warrior",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Where Are They Now?", sub="WWE.com, 2007", tag="Read",
             href="https://wwe.com/classics/wherearetheynow/vonerich"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Kevin_Von_Erich"),
        dict(ic="VE", title="The Von Erich family", sub="Family history", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Von_Erich_family"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="5&times; NWA American Heavyweight Champion &middot; WCWA World Champion &middot; WWE Hall of Fame 2009",
    hero_tag="Belleville, Illinois &middot; billed from Denton, Texas &middot; <em>World Class "
             "&middot; NWA &middot; GWF &middot; 1976&ndash;1995</em>",
    now_label="NOW",
    now_bold="AEW legend and coach",
    now_tail=(" &middot; signed a Legends deal confirmed July 10, 2025, the latest opened report; "
              "the last living son of Fritz Von Erich"),
    hstats=[
        dict(value="5",    x=True,  label="American Heavyweight Reigns"),
        dict(value="7",    x=True,  label="Texas Six-Man Reigns"),
        dict(value="1984", x=False, label="Match of the Year"),
        dict(value="2009", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the barefoot babyface of World Class to the family's voice at the Hall of Fame",
    vlabel="Est. 1976 &middot; Belleville, Illinois",
    mono="KV",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Kevin Von Erich</b> is the second son of Fritz Von Erich and the brother of Kerry Von "
        "Erich. He played fullback at North Texas State until an injury ended his NFL hopes. His "
        "father trained him, and he debuted in 1976 against Paul Perschmann. Someone hid his boots "
        "as a joke, so he wrestled barefoot, and announcers called him the Barefoot Boy. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">22</span>'
        '<span class="pull-cap">Years in the ring, by his count: &ldquo;an amazing summer job&rdquo;</span></span>'
        "His moves were a top-rope body splash like Jimmy Snuka's and the family's Iron Claw. "
        "WWE.com calls him the Golden Warrior.",

        "He won the NWA American Heavyweight Championship from Bruiser Brody in Fort Worth on "
        "Christmas Day 1978. He held it five times by 1983. Terry Gordy took it from him on "
        "January 21, 1983, and Kevin won it back on March 4. That July the belt was held up after "
        "a match with Jimmy Garvin, and Garvin won the rematch on July 25. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">NWA American Heavyweight reigns, 1978 to 1983</span></span>'
        "On October 12, 1986 he beat Black Bart at the Cotton Bowl for the WCWA World "
        "Heavyweight Championship. He held it 313 days.",

        "The Freebirds feud began at Christmas Star Wars in 1982, when Gordy slammed the cage door "
        "on Kerry. Kevin fought Michael Hayes, Gordy and Buddy Roberts for years in six-man "
        "matches. On May 6, 1984 at Texas Stadium, Kevin, Mike and Fritz beat the Freebirds for "
        "the six-man titles in 7:37. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1984</span>'
        '<span class="pull-cap">Wrestling Observer Match of the Year: Kevin, Kerry and Mike vs the Freebirds, July 4</span></span>'
        "Kevin, Kerry and Mike faced the Freebirds in Fort Worth on July 4, 1984, the Observer's "
        "Match of the Year. He also fought Chris Adams for months, then became his friend and "
        "partner. Kevin challenged Ric Flair for the NWA World title several times and never won it.",

        "He helped a young Steve Austin learn the ring in the late World Class years. He beat Greg "
        "Valentine for the NWA North American title on January 7, 1995. A week later he lost it to "
        "John Hawk, later known as JBL. He retired by the end of 1995. In 2006 he sold the WCCW name "
        "and its pre-1988 tapes to WWE. On July 9, 2017, at 60, he teamed with his sons Marshall and "
        "Ross in Tel Aviv and won. In 2025 he signed an AEW Legends deal, and Tony Khan said he "
        "would coach.",

        "The family's losses are part of his story, so they are stated here once. His brother Jack "
        "Jr. died at six in 1959. David died while touring Japan on February 10, 1984. Mike in 1987, "
        "Chris in 1991 and Kerry in 1993 died by suicide, per the family's history. Fritz died in "
        "1997. Kevin told WWE.com he quit because wrestling &ldquo;wasn't fun anymore&rdquo; and "
        "everything reminded him of his brothers. On April 4, 2009 he accepted the family's WWE Hall "
        "of Fame induction as its only living member.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCCW", "WWF", "GWF", "IND"],
        promo_labels={"WCCW": "World Class", "WWF": "WWF", "GWF": "GWF",
                      "IND": "Independents"},
        stats=[
            ("5&times;", "American titles"),
            ("1&times;", "WCWA World title"),
            ("7&times;", "Texas Six-Man titles"),
            ("1&times;", "North American title"),
            ("1982",     "Freebirds war"),
            ("2017",     "One more match"),
        ],
        lead=("Nineteen documented bouts and title changes from 1978 to 2017, a highlight set and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5",    "American Heavyweight reigns"),
            ("1",    "WCWA World reign"),
            ("7",    "Texas Six-Man reigns"),
            ("2009", "WWE Hall of Fame"),
        ],
        lead="Almost all of it won in Texas, much of it beside his brothers.",
        rows=[
            dict(ic="AH", name="NWA American Heavyweight Championship", count="5",
                 sub="From Bruiser Brody, December 25, 1978 &middot; Ox Baker, January 12, 1980 "
                     "&middot; Toru Tanaka, April 28, 1980 &middot; King Kong Bundy, September 5, 1982 "
                     "&middot; Terry Gordy, March 4, 1983"),
            dict(ic="WC", name="WCWA World Heavyweight Championship", count="1",
                 sub="October 12, 1986, Cotton Bowl, from Black Bart &middot; lost by forfeit to Al "
                     "Perez August 21, 1987 &middot; 313 days"),
            dict(ic="NA", name="NWA North American Heavyweight Championship", count="1",
                 sub="January 7, 1995, from Greg Valentine &middot; lost to John Hawk about a week later"),
            dict(ic="6", name="NWA World Six-Man Tag Team Championship (Texas)", count="7",
                 sub="Includes May 6, 1984 with Fritz and Mike over the Freebirds"),
            dict(ic="W6", name="WCWA World Six-Man Tag Team Championship", count="4",
                 sub="Per Wikipedia"),
            dict(ic="WT", name="WCWA World Tag Team Championship", count="3",
                 sub="With Kerry"),
            dict(ic="AT", name="NWA American Tag Team Championship", count="4",
                 sub="With David, El Halcon and Kerry"),
            dict(ic="TX", name="WCWA Texas Heavyweight Championship", count="2",
                 sub="Per Wikipedia"),
            dict(ic="+", name="Other World Class titles", count="4",
                 sub="NWA Texas Tag Team &times;2 with David &middot; NWA World Tag Team (Texas) with "
                     "David &middot; WCCW Television"),
            dict(ic="HOF", name="Halls of Fame and honors", count="3",
                 sub="WWE, April 4, 2009, with the family &middot; St. Louis Wrestling Hall of Fame, "
                     "2016 &middot; Cauliflower Alley Club Lou Thesz Award, 2017"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('He wrestled most of his career beside his brothers. Kerry has his own dossier: '
              '<a class="opp-link" href="/wrestlers/kerry-von-erich/">Kerry Von Erich</a>.'),
        cards=[
            dict(era="1976&ndash;1995",
                 name="The Von Erichs",
                 members="Kevin, David, Kerry, Mike and Chris Von Erich, with Fritz",
                 desc="World Class was built around the brothers. Kevin teamed with David for the "
                      "Texas tag titles and with Kerry for the WCWA World Tag title, and won seven "
                      "Texas six-man reigns."),
            dict(era="World Class &middot; 1984",
                 name="Kevin, Mike and Fritz",
                 members="Kevin Von Erich, Mike Von Erich, Fritz Von Erich",
                 desc="Beat the Freebirds for the six-man titles at Texas Stadium on May 6, 1984, "
                      "three months after David's death."),
            dict(era="2012&ndash;present",
                 name="The next Von Erichs",
                 members="Ross and Marshall Von Erich",
                 desc="His sons. He walked them out at TNA Slammiversary in 2014 and for their ROH "
                      "Six-Man title win in 2024, and teamed with them in Tel Aviv in 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for his whole career. The nicknames came from the booth.",
        cards=[
            dict(mono="KV", era="1976&ndash;1995", name="Kevin Von Erich",
                 desc="The barefoot World Class babyface, billed from Denton, Texas."),
            dict(mono="BB", era="WCCW broadcasts", name="The Barefoot Boy",
                 desc="What World Class announcers called him."),
            dict(mono="GW", era="WWE.com", name="The Golden Warrior",
                 desc="The name WWE.com's 2007 profile uses for him."),
            dict(mono="LG", era="2005&ndash;present", name="Legend",
                 desc="Raw Homecoming in 2005, WWE Hall of Fame in 2009, AEW Legends deal in 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Denton, Dallas, the Cotton Bowl, Kauai and back to the ring at 60.",
        rows=[
            dict(year="1976", title="Debut",
                 desc="Trained by Fritz; first match against Paul Perschmann."),
            dict(year="1978", title="First singles title",
                 desc="Beats Bruiser Brody for the NWA American title on Christmas Day."),
            dict(year="1980", title="WWF and Tanaka",
                 desc="Beats Johnny Rodz in a WWF match January 21; trades the American title with "
                      "Toru Tanaka and loses it to Gino Hernandez."),
            dict(year="1982", title="Star Wars",
                 desc="Fourth American reign from King Kong Bundy; the Christmas cage door starts "
                      "the Freebirds war."),
            dict(year="1983", title="Gordy and Garvin",
                 desc="Trades the American title with Terry Gordy; loses it to Jimmy Garvin July 25."),
            dict(year="1984", title="Parade of Champions",
                 desc="Six-man titles with Fritz and Mike May 6; the July 4 Freebirds match is the "
                      "Observer's Match of the Year."),
            dict(year="1986", title="World champion",
                 desc="Beats Black Bart for the WCWA World title October 12."),
            dict(year="1987", title="Title lost",
                 desc="Defends against Nord the Barbarian May 3; loses to Al Perez by forfeit August 21."),
            dict(year="1990", title="End of World Class",
                 desc="Pulls WCCW out of the USWA; the promotion closes in November."),
            dict(year="1995", title="Last title, retirement",
                 desc="NWA North American title January 7; retires by year's end."),
            dict(year="2006", title="The tape library",
                 desc="Sells the WCCW name and pre-1988 tapes to WWE in October."),
            dict(year="2009", title="Hall of Fame",
                 desc="Accepts the family's induction in Houston on April 4."),
            dict(year="2017", title="One more match",
                 desc="Wins a six-man with Marshall and Ross in Tel Aviv July 9."),
            dict(year="2023", title="The Iron Claw",
                 desc="Zac Efron plays him; he attends the Dallas premiere November 8."),
            dict(year="2025", title="AEW",
                 desc="Legends deal confirmed July 10; Tony Khan says he will coach."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The Freebirds first, then everyone who came for the family's belts.",
        cards=[
            dict(name="Michael Hayes",
                 desc="The Freebirds' leader refereed the 1982 cage match that started the war. "
                      "Kevin and Chris Adams beat Hayes and Buddy Roberts on April 2, 1993. Hayes "
                      "inducted the family into the Hall of Fame in 2009."),
            dict(name="Terry Gordy",
                 desc="Slammed the cage door on Kerry in 1982 and took Kevin's American title on "
                      "January 21, 1983. Kevin won it back on March 4."),
            dict(name="Jimmy Garvin",
                 desc="Their July 1983 match left the American title held up. Garvin won the "
                      "rematch in Fort Worth on July 25."),
            dict(name="Chris Adams",
                 desc="A months-long feud with chair shots that put both men in the hospital. "
                      "They later became close friends and tag partners."),
            dict(name="Ric Flair",
                 desc="Kevin challenged him for the NWA World title several times, once in a Texas "
                      "Stadium main event, and never won it."),
            dict(name="Al Perez",
                 desc="Took the WCWA World title from Kevin by forfeit on August 21, 1987, and turned "
                      "back his challenges that fall."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, TV &amp; Legacy",
        lead="Hollywood told the family's story in 2023. He was there to watch it.",
        rows=[
            dict(when="2006", title="Heroes of World Class Wrestling", kind="Documentary",
                 desc="One of two World Class documentaries he appears in."),
            dict(when="2007", title="The Triumph and Tragedy of World Class", kind="Documentary",
                 desc="WWE's history of the promotion."),
            dict(when="WWE", title="WWE Classics On Demand", kind="TV",
                 desc="Co-host with Michael Hayes."),
            dict(when="2009", title="WWE Hall of Fame", kind="Honor",
                 desc="Accepted for Fritz, David, Kerry, Mike and Chris at the Toyota Center, Houston."),
            dict(when="2023", title="The Iron Claw", kind="Film",
                 desc="A24, directed by Sean Durkin. Zac Efron plays Kevin. He attended the "
                      "November 8, 2023 premiere at the Texas Theatre in Dallas."),
            dict(when="Games", title="Legends of Wrestling, WWE 2K17, WWE 2K18", kind="Game",
                 desc="Also Legends of Wrestling II and Showdown: Legends of Wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1984", "Observer Match of the Year"),
            ("313",  "Days as WCWA World Champion"),
            ("60",   "His age at the 2017 match"),
        ],
        rows=[
            dict(name="Observer Match of the Year 1984",
                 sub="Kevin, Kerry and Mike vs the Fabulous Freebirds, Anything Goes, July 4, Fort Worth."),
            dict(name="Five NWA American Heavyweight reigns",
                 sub="From Bruiser Brody, Ox Baker, Toru Tanaka, King Kong Bundy and Terry Gordy, 1978 to 1983."),
            dict(name="WCWA World Heavyweight Champion",
                 sub="313 days, October 12, 1986 to August 21, 1987."),
            dict(name="Wrestled barefoot",
                 sub="Started after someone hid his boots as a joke."),
            dict(name="Kept the World Class library",
                 sub="Sold the WCCW name and pre-1988 tapes to WWE in October 2006."),
            dict(name="Lou Thesz Award",
                 sub="Cauliflower Alley Club, 2017."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Title counts "
                  "follow Wikipedia and the WCWA World Heavyweight title history."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Kevin Von Erich", href="https://en.wikipedia.org/wiki/Kevin_Von_Erich"),
        dict(k="Wikipedia", v="Von Erich family", href="https://en.wikipedia.org/wiki/Von_Erich_family"),
        dict(k="WWE.com", v="Where Are They Now? Kevin Von Erich, 2007",
             href="https://wwe.com/classics/wherearetheynow/vonerich"),
        dict(k="Wikipedia", v="WCWA World Heavyweight title history",
             href="https://en.wikipedia.org/wiki/WCWA_World_Heavyweight_Championship"),
        dict(k="Wikipedia", v="World Class supercard events",
             href="https://en.wikipedia.org/wiki/List_of_World_Class_Championship_Wrestling_supercard_events"),
        dict(k="Wikipedia", v="Parade of Champions, May 6, 1984",
             href="https://en.wikipedia.org/wiki/1st_Von_Erich_Memorial_Parade_of_Champions"),
        dict(k="Wikipedia", v="The Fabulous Freebirds", href="https://en.wikipedia.org/wiki/Fabulous_Freebirds"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/kevin-von-erich.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Kevin Von Erich still alive?",
            a="Yes. He is the last surviving son of Fritz Von Erich. In July 2025 it was confirmed "
              "that he signed an AEW Legends deal, and Tony Khan said he would work as a coach.",
            q_ld="Is Kevin Von Erich still alive?",
            a_ld="Yes. Kevin Von Erich, born May 15, 1957, is the last surviving son of Fritz Von "
                 "Erich. In July 2025 he signed an AEW Legends deal to work as a coach."),
        dict(
            q="Why did Kevin Von Erich wrestle barefoot?",
            a="Someone hid his boots as a joke, and he went out without them. He wore boots early "
              "on, including in his debut, and World Class announcers later called him the "
              "Barefoot Boy.",
            q_ld="Why did Kevin Von Erich wrestle barefoot?",
            a_ld="Kevin Von Erich began wrestling barefoot after someone hid his boots as a joke. "
                 "World Class Championship Wrestling announcers called him the Barefoot Boy."),
        dict(
            q="Did Kevin Von Erich ever win the NWA World title?",
            a="No. He challenged Ric Flair several times, including a main event at Texas Stadium, "
              "and never won it. His brother Kerry won it from Flair on May 6, 1984.",
            q_ld="Was Kevin Von Erich ever NWA World Heavyweight Champion?",
            a_ld="No. Kevin Von Erich challenged Ric Flair for the NWA World Heavyweight "
                 "Championship several times but never won it. His brother Kerry Von Erich won it "
                 "from Flair on May 6, 1984."),
        dict(
            q="What titles did Kevin Von Erich hold?",
            a="Five NWA American Heavyweight reigns, the WCWA World Heavyweight title in 1986 and "
              "1987, seven Texas six-man reigns, the WCWA World Tag title with Kerry and the NWA "
              "North American title in 1995.",
            q_ld="What championships did Kevin Von Erich win?",
            a_ld="Kevin Von Erich held the NWA American Heavyweight Championship five times, the "
                 "WCWA World Heavyweight Championship once, the NWA World Six-Man Tag Team "
                 "Championship (Texas) seven times, the WCWA World Tag Team Championship three "
                 "times with Kerry and the NWA North American Heavyweight Championship in 1995."),
        dict(
            q="How did the Von Erichs and Freebirds feud start?",
            a="At Christmas Star Wars on December 25, 1982. Michael Hayes refereed Kerry's NWA "
              "title cage match with Ric Flair, and Terry Gordy slammed the cage door on Kerry. "
              "Kevin fought the Freebirds for years after.",
            q_ld="How did the Von Erich vs Fabulous Freebirds feud begin?",
            a_ld="The feud began at WCCW Christmas Star Wars on December 25, 1982, when Terry Gordy "
                 "slammed the cage door on Kerry Von Erich during his NWA title match with Ric "
                 "Flair, with Michael Hayes as special referee."),
        dict(
            q="Who played Kevin Von Erich in The Iron Claw?",
            a="Zac Efron. The A24 film, directed by Sean Durkin, premiered in Dallas on November 8, "
              "2023 with Kevin in attendance and opened December 22, 2023.",
            q_ld="Who plays Kevin Von Erich in The Iron Claw?",
            a_ld="Zac Efron plays Kevin Von Erich in The Iron Claw, the 2023 A24 film directed by "
                 "Sean Durkin. Kevin attended its premiere in Dallas on November 8, 2023."),
        dict(
            q="When was Kevin Von Erich inducted into the WWE Hall of Fame?",
            a="April 4, 2009, in Houston, with Fritz, David, Kerry, Mike and Chris. Michael Hayes "
              "inducted the family, and Kevin accepted as its only living member.",
            q_ld="When did the Von Erich family enter the WWE Hall of Fame?",
            a_ld="The Von Erich family (Fritz, Kevin, David, Kerry, Mike and Chris) was inducted "
                 "into the WWE Hall of Fame on April 4, 2009. Michael Hayes gave the induction and "
                 "Kevin Von Erich accepted."),
        dict(
            q="Are Ross and Marshall Von Erich Kevin's sons?",
            a="Yes. Ross was born in 1988 and Marshall in 1992. They have wrestled since 2012, and "
              "Kevin teamed with them in Tel Aviv on July 9, 2017.",
            q_ld="Who are Kevin Von Erich's sons?",
            a_ld="Kevin Von Erich's sons Ross (born 1988) and Marshall (born 1992) are professional "
                 "wrestlers who have competed since 2012, sometimes as The Von Erichs."),
        dict(
            q="When did Kevin Von Erich retire?",
            a="He retired by the end of 1995. He came back for one six-man match with his sons in "
              "Tel Aviv on July 9, 2017, at 60.",
            q_ld="When did Kevin Von Erich retire from wrestling?",
            a_ld="Kevin Von Erich retired by the end of 1995 and returned for one match with his "
                 "sons Marshall and Ross on July 9, 2017 in Tel Aviv, Israel."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kevin Ross Adkisson"),
        dict(label="Born", value="May 15, 1957", sub="Belleville, Illinois &middot; age 69"),
        dict(label="Billed from", value="Denton, Texas"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm, as billed"),
        dict(label="Weight", value="235 lb", sub="107 kg &middot; as billed"),
        dict(label="Trained by", value="Fritz Von Erich", sub="his father"),
        dict(label="Debut", value="1976", sub="vs Paul Perschmann"),
        dict(label="Moves", value="Iron Claw &middot; top-rope body splash"),
        dict(label="Also known as", value="The Barefoot Boy &middot; The Golden Warrior"),
        dict(label="Family", value="Son of Fritz", sub="brother of David, Kerry, Mike and Chris"),
        dict(label="Hall of Fame", value="WWE, 2009", sub="with the Von Erich family"),
        dict(label="Now", value="AEW legend", sub="deal confirmed July 2025"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1957-05-15",
    bornplace="Belleville, Illinois, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=107,
    ld=dict(
        alternateName=["Kevin Ross Adkisson", "Kevin Adkisson", "The Barefoot Boy", "The Golden Warrior"],
        award=["NWA American Heavyweight Championship (5 reigns)",
               "WCWA World Heavyweight Championship (1 reign)",
               "NWA World Six-Man Tag Team Championship, Texas version (7 reigns)",
               "WCWA World Tag Team Championship (3 reigns)",
               "NWA North American Heavyweight Championship (1 reign, 1995)",
               "Wrestling Observer Newsletter Match of the Year (1984)",
               "WWE Hall of Fame (2009, Von Erich family)",
               "St. Louis Wrestling Hall of Fame (2016)",
               "Cauliflower Alley Club Lou Thesz Award (2017)"],
        knowsAbout=["Professional wrestling", "World Class Championship Wrestling", "Tag team wrestling"],
        description="Kevin Von Erich (Kevin Ross Adkisson) is an American retired professional "
                    "wrestler, the son of Fritz Von Erich and the last surviving Von Erich brother. "
                    "The barefoot star of World Class Championship Wrestling held the NWA American "
                    "Heavyweight Championship five times and the WCWA World Heavyweight "
                    "Championship, feuded with the Fabulous Freebirds, and accepted the family's "
                    "WWE Hall of Fame induction in 2009.",
        sameAs=["https://en.wikipedia.org/wiki/Kevin_Von_Erich"],
    ),
)
