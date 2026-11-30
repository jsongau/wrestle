# -*- coding: utf-8 -*-
"""JD McDonagh - dossier data.

Compiled November 30, 2026, FROM data/jd-mcdonagh.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-30 he is on Raw as a member of
The Judgment Day (the November 9, 2026 Raw results list him with Liv Morgan,
Dominik Mysterio and Roxanne Perez). His last confirmed result is the July 18,
2026 SNME loss to Danhausen.

Sections and deliberate omissions:
  * No Signature section: no verified star rating.
  * No walk-out band, finisher or social links: not verified.
  * The NXT Cruiserweight reign is 439 days in Wikipedia's lead and 438 in its
    body; the page says "more than 430 days" in stats and prints both in copy.
  * The 2020 Speaking Out allegation is recorded in the .md (with his denial and
    the absence of any published finding) and is not printed on the page.
  * Rows without a confirmed date or result (OTT first title win, the McDonagh
    over Balor match, the Joe Hendry match) are prose only.
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    # ---- independents
    dict(result="L", date="2018-08-18", promo="IND",
         event="OTT", opponent="WALTER",
         stip="Inaugural OTT World title reign ends", title="OTT World Heavyweight Championship"),
    dict(result="W", date="2019-09-15", promo="IND", type="tag",
         event="PROGRESS Chapter 95", opponent="Grizzled Young Veterans, Aussie Open",
         stip="Three-way, with Scotty Davis; stripped June 2020 after 278 days",
         title="PROGRESS Tag Team Championship"),
    # ---- NXT UK / NXT
    dict(result="W", date="2018-10-31", promo="NXT", event="NXT UK", opponent="Tucker",
         stip="NXT UK debut", title=""),
    dict(result="L", date="2018-11-28", promo="NXT", event="NXT UK", opponent="Pete Dunne",
         stip="Title match", title="NXT UK Championship"),
    dict(result="W", date="2019-03-06", promo="NXT", event="NXT UK", opponent="Travis Banks",
         stip="Falls count anywhere", title=""),
    dict(result="L", date="2020-01-12", promo="NXT", event="NXT UK TakeOver: Blackpool II",
         opponent="Tyler Bate", stip="Singles", title=""),
    dict(result="W", date="2020-01-25", promo="NXT", landmark=True,
         event="Worlds Collide", opponent="Travis Banks, Isaiah Scott, Angel Garza",
         stip="Fatal four-way; starts the longest reign in the title's history",
         title="NXT Cruiserweight Championship"),
    dict(result="W", date="2020-02-19", promo="NXT", event="NXT", opponent="Lio Rush",
         stip="Title defense", title="NXT Cruiserweight Championship"),
    dict(result="W", date="2021-03-18", promo="NXT", event="NXT UK", opponent="Trent Seven",
         stip="Title defense", title="NXT Cruiserweight Championship"),
    dict(result="L", date="2021-04-08", promo="NXT", landmark=True,
         event="NXT Stand & Deliver, Night 2", opponent="Santos Escobar",
         stip="Ladder match; reign ends", title="NXT Cruiserweight Championship"),
    dict(result="L", date="2022-01-27", promo="NXT", event="NXT UK", opponent="Ilja Dragunov",
         stip="Empty-arena title match", title="NXT UK Championship"),
    dict(result="L", date="2022-05-12", promo="NXT", landmark=True,
         event="NXT UK, 200th episode", opponent="Ilja Dragunov",
         stip="Loser leaves NXT UK; his last NXT UK appearance", title=""),
    dict(result="L", date="2022-08-16", promo="NXT", landmark=True,
         event="NXT Heatwave", opponent="Bron Breakker",
         stip="First match as JD McDonagh for the top title", title="NXT Championship"),
    dict(result="W", date="2022-09-20", promo="NXT", event="NXT", opponent="Tyler Bate",
         stip="Earns another title shot", title=""),
    dict(result="L", date="2022-10-22", promo="NXT", event="NXT Halloween Havoc",
         opponent="Bron Breakker, Ilja Dragunov", stip="Triple threat", title="NXT Championship"),
    dict(result="L", date="2022-12-10", promo="NXT", event="NXT Deadline",
         opponent="Iron Survivor Challenge field", stip="Won by Grayson Waller", title=""),
    dict(result="L", date="2023-04-01", promo="NXT", event="NXT Stand & Deliver",
         opponent="Fatal five-way field", stip="Won by Wes Lee", title="NXT North American Championship"),
    dict(result="W", date="2023-05-02", promo="NXT", event="NXT", opponent="Dragon Lee",
         stip="Final NXT match", title=""),
    # ---- WWE main roster
    dict(result="L", date="2023-11-04", promo="WWE", event="Crown Jewel Kickoff", opponent="Sami Zayn",
         stip="Singles", title=""),
    dict(result="L", date="2023-11-25", promo="WWE", type="tag", event="Survivor Series WarGames",
         opponent="Cody Rhodes, Seth Rollins, Sami Zayn, Jey Uso & Randy Orton",
         stip="Men's WarGames with The Judgment Day; thrown off the cage", title=""),
    dict(result="L", date="2023-12-18", promo="WWE", event="Raw", opponent="R-Truth",
         stip="Street fight, loser leaves The Judgment Day; he stayed anyway", title=""),
    dict(result="L", date="2024-01-27", promo="WWE", event="Royal Rumble", opponent="The 2024 Rumble field",
         stip="Entered No. 23; eliminated by Jey Uso in about three seconds", title=""),
    dict(result="L", date="2024-02-05", promo="WWE", event="Raw", opponent="The Miz",
         stip="Singles", title=""),
    dict(result="W", date="2024-06-24", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="R-Truth & The Miz",
         stip="With Finn Balor; Liv Morgan helps; first main-roster title", title="World Tag Team Championship"),
    dict(result="W", date="2024-09-16", promo="WWE", type="tag", event="Raw", opponent="The New Day",
         stip="First defense, with Balor", title="World Tag Team Championship"),
    dict(result="W", date="2024-11-25", promo="WWE", type="tag", event="Raw", opponent="The War Raiders",
         stip="Title defense, with Balor", title="World Tag Team Championship"),
    dict(result="L", date="2024-12-16", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The War Raiders",
         stip="Damian Priest interferes; reign ends at 175 days", title="World Tag Team Championship"),
    dict(result="W", date="2025-06-30", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The New Day",
         stip="With Balor; second reign", title="World Tag Team Championship"),
    dict(result="L", date="2025-10-20", promo="WWE", type="tag",
         event="Raw", opponent="AJ Styles & Dragon Lee",
         stip="Reign ends at 112 days", title="World Tag Team Championship"),
    dict(result="L", date="2026-04-19", promo="WWE", landmark=True,
         event="WrestleMania 42, Night 2", opponent="Penta, Je'Von Evans, Dragon Lee, Rey Mysterio, Rusev",
         stip="Six-man ladder match; Penta retains", title="Intercontinental Championship"),
    dict(result="L", date="2026-07-18", promo="WWE",
         event="Saturday Night's Main Event", opponent="Danhausen",
         stip="No disqualification; Karl-Anthony Towns helps Danhausen", title=""),
]

DATA = dict(
    slug="jd-mcdonagh",
    name="JD McDonagh",
    realname="Jordan Devlin",
    epithet="The Irish Ace of The Judgment Day",
    hook="Record, Titles & The Judgment Day",
    art="jd-mcdonagh",

    meta_desc=("JD McDonagh, formerly Jordan Devlin: the longest NXT Cruiserweight Championship reign, NXT UK "
               "and NXT title matches with Ilja Dragunov and Bron Breakker, and two World Tag Team title reigns "
               "with Finn Balor in The Judgment Day. Sourced record."),
    og_desc=("Trained by Finn Balor in Bray, then his tag partner on Raw: the record Cruiserweight reign, the "
             "rename, The Judgment Day and two World Tag Team title reigns. All sourced."),
    tw_desc="JD McDonagh: Finn Balor's student, the longest-reigning NXT Cruiserweight champion, now The Judgment Day.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2006",
    height_imp="5&#8242;10&#8243;",
    weight_lb="195",
    vitals_tagline="The Judgment Day",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/jordan-devlin"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/JD_McDonagh"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; World Tag Team Champion &middot; Longest NXT Cruiserweight reign &middot; The Judgment Day",
    hero_tag="Bray, County Wicklow, Ireland &middot; <em>Irish independents &middot; OTT &middot; PROGRESS "
             "&middot; NXT UK &middot; NXT &middot; WWE &middot; 2006&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE Raw, The Judgment Day",
    now_tail=(" &middot; back from hand surgery since February 16, 2026; helped put Finn Balor out of the group "
              "on April 6, 2026"),
    hstats=[
        dict(value="2",    x=True,  label="World Tag Title Reigns"),
        dict(value="438",  x=False, label="Day Cruiserweight Reign"),
        dict(value="2",    x=True,  label="OTT World Title Reigns"),
        dict(value="2006", x=False, label="Pro Debut"),
    ],
    ghost_link="From Finn Balor's student in Bray to his partner on Raw",
    vlabel="Est. 2006 &middot; Bray, County Wicklow",
    mono="JD",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>JD McDonagh</b> was born Jordan Devlin in Bray, County Wicklow, on March 15, 1990. Finn Balor, "
        "then Fergal Devitt, and Paul Tracey trained him from 16, and he debuted on May 28, 2006. He spent "
        "about six months in Japan at 21 and won tag titles across Ireland and Britain. He was the "
        "inaugural OTT World Heavyweight Champion in 2018 until WALTER beat him on August 18. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">438</span>'
        '<span class="pull-cap">days or more as NXT Cruiserweight Champion, the longest reign in the title&rsquo;s history</span></span>'
        "In NXT UK he won the NXT Cruiserweight Championship at Worlds Collide on January 25, 2020. He held "
        "it until Santos Escobar won a ladder match at Stand & Deliver on April 8, 2021.",

        "Ilja Dragunov beat him for the NXT UK title in January 2022 and then sent him out of NXT UK in a "
        "loser-leaves match on May 12, 2022. Weeks later NXT renamed him JD McDonagh. He debuted on July 5, "
        "2022 by attacking Bron Breakker, then lost to Breakker for the NXT Championship at Heatwave and "
        "again in a triple threat with Dragunov at Halloween Havoc. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">World Tag Team Championship reigns with Finn Balor, 2024 and 2025</span></span>'
        "Drafted to Raw in 2023, he joined The Judgment Day on November 13, 2023. With Balor he won the "
        "World Tag Team Championship from R-Truth and The Miz on June 24, 2024 and held it 175 days. They won "
        "it again from The New Day on June 30, 2025 and held it 112 days.",

        "The injuries came in between. A moonsault to the floor on the January 27, 2025 Raw left him with "
        "broken ribs and a punctured lung, and he was out about three months. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">seconds, roughly, in the 2024 Royal Rumble before Jey Uso threw him out</span></span>'
        "In December 2025 he had hand surgery and returned on February 16, 2026. On April 6, 2026 The "
        "Judgment Day turned on Balor, the man who trained him, and McDonagh told him &ldquo;You lied to all "
        "of us.&rdquo; He wrestled his first WrestleMania match in a six-man ladder match for the "
        "Intercontinental title on April 19, 2026, and lost to Danhausen at Saturday Night's Main Event on "
        "July 18.",

        "Two figures in the sources need care. The Cruiserweight reign is 439 days in his biography's summary "
        "and 438 in its body; this page uses the lower number. And his second OTT World title reign is listed "
        "without dates, so only the first appears in the record table. As of November 30, 2026 he is on Raw "
        "in The Judgment Day with Liv Morgan, Dominik Mysterio and Roxanne Perez.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "NXT", "WWE"],
        promo_labels={"IND": "Independents", "NXT": "NXT UK &amp; NXT", "WWE": "WWE main roster"},
        stats=[
            ("2&times;", "World Tag titles"),
            ("438",      "Day Cruiserweight reign"),
            ("2&times;", "NXT title shots, 2022"),
            ("175",      "Day first tag reign"),
            ("2023",     "Joined Judgment Day"),
            ("2006",     "Debut"),
        ],
        lead=("Thirty-one documented matches and title changes from 2018 to 2026, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was verified. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "World Tag Team"),
            ("1&times;", "NXT Cruiserweight"),
            ("2&times;", "OTT World"),
            ("1&times;", "PROGRESS Tag"),
        ],
        lead=("A record reign in NXT, two tag reigns with his trainer on Raw, and a decade of belts on the "
              "Irish and British circuit before that."),
        rows=[
            dict(ic="WT", name="World Tag Team Championship", count="2",
                 sub="With Finn Balor &middot; June 24, 2024 from R-Truth and The Miz, lost December 16, 2024 to "
                     "The War Raiders, 175 days &middot; June 30, 2025 from The New Day, lost October 20, 2025 to "
                     "AJ Styles and Dragon Lee, 112 days"),
            dict(ic="CW", name="NXT Cruiserweight Championship", count="1",
                 sub="January 25, 2020 at Worlds Collide &middot; lost April 8, 2021 to Santos Escobar &middot; "
                     "<b>438 or 439 days</b>, the longest reign in the title&rsquo;s history"),
            dict(ic="OTT", name="OTT World Heavyweight Championship", count="2",
                 sub="Inaugural champion, February 3, 2018 to August 18, 2018, lost to WALTER &middot; also OTT "
                     "No Limits Champion once"),
            dict(ic="PR", name="PROGRESS Tag Team Championship", count="1",
                 sub="With Scotty Davis, September 15, 2019 at Chapter 95 &middot; stripped June 2020 after 278 "
                     "days"),
            dict(ic="Z1", name="Zero1 NWA International Lightweight Tag Team Championship", count="1",
                 sub="With Shawn Guinness, during his time in Japan"),
            dict(ic="IR", name="Irish and British tag titles", count="2+",
                 sub="BCW Tag Team and PBW Tag Team, both with Sean South &middot; also NWA Ireland Tag Team"),
            dict(ic="IJ", name="Irish Junior Heavyweight Championship", count="1",
                 sub="Listed in his championships"),
            dict(ic="SL", name="Slammy Award", count="1",
                 sub="Faction of the Year, 2024, with The Judgment Day"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Since 2023 he has been one of <a class="opp-link" href="/factions/judgment-day/">The Judgment Day</a>, '
              'beside <a class="opp-link" href="/wrestlers/finn-balor/">Finn Balor</a> until April 2026, '
              '<a class="opp-link" href="/wrestlers/dominik-mysterio/">Dominik Mysterio</a> and '
              '<a class="opp-link" href="/wrestlers/raquel-rodriguez/">Raquel Rodriguez</a>.'),
        cards=[
            dict(era="WWE &middot; 2023&ndash;present",
                 name="The Judgment Day",
                 members="With Finn Balor (until April 6, 2026), Dominik Mysterio, Liv Morgan, Carlito, Raquel Rodriguez, Roxanne Perez",
                 desc="Full member from November 13, 2023. Part of the revamped group of August 5, 2024 that "
                      "replaced Damian Priest and Rhea Ripley. Slammy Faction of the Year, 2024."),
            dict(era="WWE &middot; 2024&ndash;2025",
                 name="Balor &amp; McDonagh",
                 members="Finn Balor, JD McDonagh",
                 desc="Two World Tag Team Championship reigns, 175 and 112 days. Balor trained him in Bray "
                      "before either reached WWE."),
            dict(era="PROGRESS &middot; 2019&ndash;2020",
                 name="Devlin &amp; Davis",
                 members="Jordan Devlin, Scotty Davis",
                 desc="PROGRESS Tag Team Champions from September 15, 2019 until they were stripped in June 2020."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names. WWE made him change the one he built his reputation on.",
        cards=[
            dict(mono="AA", era="Early career", name="Aguila Artois &middot; Aguila II",
                 desc="Masked-style names from his first years, listed in his biography."),
            dict(mono="FD", era="Japan", name="Frank David",
                 desc="Listed among his ring names; he spent about six months in Japan from age 21."),
            dict(mono="JD", era="2006&ndash;2022", name="Jordan Devlin",
                 desc="His own name, and the one he held the OTT, PROGRESS and NXT Cruiserweight titles under."),
            dict(mono="JM", era="NXT &middot; WWE &middot; 2022&ndash;present", name="JD McDonagh",
                 desc="Announced in an NXT vignette on June 21, 2022. Debuted July 5 by attacking Bron Breakker."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty years, most of them under another name.",
        rows=[
            dict(year="2006", title="Debut", desc="First match May 28, trained by Fergal Devitt and Paul Tracey."),
            dict(year="2018", title="OTT World champion",
                 desc="Inaugural champion February 3; loses to WALTER August 18. NXT UK debut October 31."),
            dict(year="2019", title="PROGRESS tag champion", desc="Wins the titles with Scotty Davis on September 15."),
            dict(year="2020", title="Cruiserweight champion",
                 desc="Wins at Worlds Collide on January 25; an interim title is created in April because he "
                      "cannot travel during COVID-19."),
            dict(year="2021", title="The reign ends", desc="Santos Escobar wins the ladder match on April 8."),
            dict(year="2022", title="Out of NXT UK, into NXT",
                 desc="Loses to Ilja Dragunov twice, becomes JD McDonagh in June, and challenges Bron Breakker "
                      "at Heatwave and Halloween Havoc."),
            dict(year="2023", title="The Judgment Day",
                 desc="Last NXT match May 2, drafted to Raw, full member of The Judgment Day November 13."),
            dict(year="2024", title="Tag champion",
                 desc="Wins the World Tag Team titles with Balor on June 24 and loses them December 16."),
            dict(year="2025", title="Hurt, back, champion again",
                 desc="Broken ribs and a punctured lung on January 27; back April 21; second tag reign June 30 to "
                      "October 20; hand surgery in December."),
            dict(year="2026", title="Balor out, WrestleMania in",
                 desc="Returns February 16, turns on Balor April 6, wrestles at WrestleMania 42 on April 19, loses "
                      "to Danhausen July 18."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who stood in his way, and the one who trained him.",
        cards=[
            dict(name="Ilja Dragunov", slug="ilja-dragunov",
                 desc="Took the NXT UK title in January 2022, sent him out of NXT UK in May, and was in the 2022 "
                      "Halloween Havoc triple threat."),
            dict(name="Bron Breakker", slug="bron-breakker",
                 desc="Attacked on McDonagh's NXT debut, then beat him for the NXT Championship twice in 2022."),
            dict(name="Finn Balor", slug="finn-balor",
                 desc="Trainer, partner for two World Tag Team title reigns, and the man The Judgment Day threw out "
                      "on April 6, 2026."),
            dict(name="The War Raiders",
                 desc="Beaten in a November 2024 defense, then took the titles on December 16, 2024."),
            dict(name="The New Day",
                 desc="Beaten in the first defense in 2024 and for the second title in June 2025."),
            dict(name="Danhausen",
                 desc="Took The Judgment Day's money to curse Oba Femi, kept it, and beat McDonagh at SNME with Karl-"
                      "Anthony Towns' help."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Five straight WWE games.",
        rows=[
            dict(when="2022", title="WWE 2K22", kind="Game", desc="Playable as Jordan Devlin."),
            dict(when="2023&ndash;2026", title="WWE 2K23 to WWE 2K26", kind="Game", desc="Playable as JD McDonagh."),
            dict(when="2024", title="Slammy Award", kind="Award", desc="Faction of the Year with The Judgment Day."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("438", "Day Cruiserweight reign"),
            ("287", "Days as World Tag champ"),
            ("2",   "NXT title matches, 2022"),
        ],
        rows=[
            dict(name="Longest NXT Cruiserweight Championship reign",
                 sub="January 25, 2020 to April 8, 2021: 438 days by one count, 439 by another."),
            dict(name="Inaugural OTT World Heavyweight Champion",
                 sub="February 3, 2018."),
            dict(name="Two World Tag Team title reigns with his own trainer",
                 sub="175 days in 2024 and 112 days in 2025 beside Finn Balor, 287 days in all (computed)."),
            dict(name="Challenged for both the NXT UK and NXT Championships",
                 sub="NXT UK (Pete Dunne, 2018; Ilja Dragunov, 2022) and NXT (Bron Breakker, 2022)."),
            dict(name="Back three months after a punctured lung",
                 sub="Hurt January 27, 2025; returned April 21, 2025."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/jordan-devlin"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/JD_McDonagh"),
        dict(k="Wrestling Inc", v="McDonagh on Balor's removal",
             href="https://www.wrestlinginc.com/2120052/wwe-raw-jd-mcdonagh-finn-balor-judgment-day-removal-lied"),
        dict(k="POST Wrestling", v="Danhausen beats McDonagh at SNME",
             href="https://www.postwrestling.com/2026/07/18/karl-anthony-towns-helps-danhausen-defeat-jd-mcdonagh-at-snme/"),
        dict(k="Fightful", v="Raw results, November 9, 2026",
             href="https://fightful.com/wrestling/wwe-raw-results-11-9-2026-cody-rhodes-bayley-vs-michin-judgment-day-more"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jd-mcdonagh.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="Is JD McDonagh the same wrestler as Jordan Devlin?",
             a="Yes. Jordan Devlin is his real name and the name he used until NXT announced the change to JD "
               "McDonagh on June 21, 2022.",
             q_ld="Is JD McDonagh the same person as Jordan Devlin?",
             a_ld="Yes. JD McDonagh's real name is Jordan Devlin, the name he wrestled under until WWE renamed him "
                  "in June 2022."),
        dict(q="Did Finn Balor train JD McDonagh?",
             a="Yes. Balor, then wrestling as Fergal Devitt, trained him with Paul Tracey from age 16. They later "
               "won the World Tag Team Championship together twice.",
             q_ld="Did Finn Balor train JD McDonagh?",
             a_ld="Yes. Finn Balor, under his real name Fergal Devitt, trained JD McDonagh in Ireland along with "
                  "Paul Tracey."),
        dict(q="How long was JD McDonagh's NXT Cruiserweight title reign?",
             a="From January 25, 2020 to April 8, 2021, the longest in the title's history. His biography gives "
               "439 days in one place and 438 in another.",
             q_ld="How long did JD McDonagh hold the NXT Cruiserweight Championship?",
             a_ld="Jordan Devlin, now JD McDonagh, held the NXT Cruiserweight Championship from January 25, 2020 to "
                  "April 8, 2021, about 438 days, the longest reign in the title's history."),
        dict(q="How many tag titles has JD McDonagh won in WWE?",
             a="Two World Tag Team Championship reigns with Finn Balor: June 24 to December 16, 2024, and June 30 "
               "to October 20, 2025.",
             q_ld="How many times has JD McDonagh won the World Tag Team Championship?",
             a_ld="JD McDonagh has won the World Tag Team Championship twice, both times with Finn Balor, in 2024 "
                  "and 2025."),
        dict(q="When did JD McDonagh join The Judgment Day?",
             a="He became a full member on the November 13, 2023 Raw, after months of working alongside the group.",
             q_ld="When did JD McDonagh join The Judgment Day?",
             a_ld="JD McDonagh became a full member of The Judgment Day on WWE Raw on November 13, 2023."),
        dict(q="Why did The Judgment Day kick out Finn Balor?",
             a="On the April 6, 2026 Raw the group attacked Balor and removed him. McDonagh's stated reason, to "
               "Balor's face, was &ldquo;You lied to all of us.&rdquo;",
             q_ld="When was Finn Balor kicked out of The Judgment Day?",
             a_ld="Finn Balor was removed from The Judgment Day on WWE Raw on April 6, 2026, with JD McDonagh among "
                  "the members who turned on him."),
        dict(q="What injuries has JD McDonagh had?",
             a="Broken ribs and a punctured lung from a moonsault to the floor on January 27, 2025, which kept him "
               "out about three months, and hand surgery in December 2025. He returned on February 16, 2026.",
             q_ld="What injuries has JD McDonagh suffered?",
             a_ld="JD McDonagh suffered broken ribs and a punctured lung on WWE Raw on January 27, 2025 and had hand "
                  "surgery in December 2025, returning in February 2026."),
        dict(q="Has JD McDonagh wrestled at WrestleMania?",
             a="Yes. His first WrestleMania match was the six-man ladder match for Penta's Intercontinental title at "
               "WrestleMania 42 Night 2 on April 19, 2026. Penta retained.",
             q_ld="Has JD McDonagh wrestled at WrestleMania?",
             a_ld="Yes. JD McDonagh wrestled in a six-man ladder match for the Intercontinental Championship at "
                  "WrestleMania 42 on April 19, 2026, won by Penta."),
        dict(q="Where is JD McDonagh from?",
             a="Bray, County Wicklow, Ireland. He was born on March 15, 1990 and has a degree from University "
               "College Dublin.",
             q_ld="Where is JD McDonagh from?",
             a_ld="JD McDonagh is from Bray, County Wicklow, Ireland, where he was born on March 15, 1990."),
        dict(q="What is JD McDonagh doing in 2026?",
             a="He is on Raw as a member of The Judgment Day with Liv Morgan, Dominik Mysterio and Roxanne Perez, "
               "as of November 30, 2026. His last confirmed result was the July 18 SNME loss to Danhausen.",
             q_ld="What is JD McDonagh doing in 2026?",
             a_ld="As of November 30, 2026, JD McDonagh wrestles on WWE Raw as a member of The Judgment Day."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jordan Devlin"),
        dict(label="Born", value="March 15, 1990", sub="Bray, County Wicklow, Ireland &middot; age 36"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="195 lb", sub="88 kg &middot; as billed"),
        dict(label="Trained by", value="Finn Balor &middot; Paul Tracey", sub="Balor as Fergal Devitt"),
        dict(label="Debut", value="May 28, 2006"),
        dict(label="Education", value="University College Dublin", sub="BA"),
        dict(label="Rename", value="June 21, 2022", sub="Jordan Devlin to JD McDonagh"),
        dict(label="Brand", value="Raw", sub="The Judgment Day, as of November 30, 2026"),
        dict(label="Also known as", value="Jordan Devlin &middot; Aguila Artois &middot; Aguila II &middot; Frank David"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-03-15",
    bornplace="Bray, County Wicklow, Ireland",
    nationality="Ireland",
    height_cm=178,
    weight_kg=88,
    ld=dict(
        alternateName=["Jordan Devlin", "Aguila Artois", "Aguila II", "Frank David"],
        award=["World Tag Team Championship (2 reigns, with Finn Balor)",
               "NXT Cruiserweight Championship (1 reign, 2020-2021, the longest in the title's history)",
               "OTT World Heavyweight Championship (2 reigns, inaugural champion)",
               "PROGRESS Tag Team Championship (1 reign, with Scotty Davis)",
               "Slammy Award, Faction of the Year (2024)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT UK", "Irish professional wrestling"],
        description="JD McDonagh, real name Jordan Devlin, is an Irish professional wrestler signed to WWE. Trained "
                    "by Finn Balor, he held the NXT Cruiserweight Championship for the longest reign in its history "
                    "and has won the World Tag Team Championship twice with Balor as a member of The Judgment Day "
                    "on Raw.",
        sameAs=["https://en.wikipedia.org/wiki/JD_McDonagh",
                "https://www.wwe.com/superstars/jordan-devlin"],
    ),
)
