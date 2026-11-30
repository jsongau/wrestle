# -*- coding: utf-8 -*-
"""Cedric Alexander - dossier data.

Compiled November 30, 2026, FROM data/cedric-alexander.md (every claim is
sourced there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: TNA since June 2025, re-signed January 2026,
in The System from January 22, 2026. X Division Champion May 14 to August 23,
2026. Added September 14, 2026 to the Bound for Glory (October 11, 2026)
X Division match by rematch clause. That result, and anything after it, could
not be verified (search budget exhausted, results page blocked), and the page
says so instead of guessing.

Sections and deliberate omissions:
  * No Signature section. The Kota Ibushi match has a Meltzer 4.5, but it is one
    rating and a loss; it lives in the overview, feats and FAQ instead.
  * No walk-out theme band: no entrance theme credit was verified.
  * Finisher not printed: no opened source named it.
  * Spouse not printed: Wikipedia contradicts itself (flagged in the .md).
  * No x_url / ig_url: handles not verified.
  * Undated matches (Best in the World 2014, the 2018 tournament rounds,
    Greatest Royal Rumble, SummerSlam 2018, the 24/7 reigns) are in prose and
    the titles section, not the record table.
  * The Hurt Business faction page (/factions/the-hurt-business/) is being
    built in parallel; linked from the factions lead and the support rail.
"""

ROWS = [
    # ---- Ring of Honor
    dict(result="W", date="2011-12-23", promo="ROH", type="tag",
         event="ROH Final Battle 2011", opponent="Tag team gauntlet",
         stip="With Caprice Coleman as C&C Wrestle Factory", title=""),
    dict(result="W", date="2014-05-10", promo="ROH",
         event="ROH", opponent="Roderick Strong",
         stip="Singles", title=""),
    dict(result="L", date="2014-08-09", promo="ROH", landmark=True,
         event="ROH", opponent="Michael Elgin",
         stip="His shot at the top title", title="ROH World Championship"),
    # ---- Cruiserweight Classic and 205 Live
    dict(result="W", date="2016-06-23", promo="WWE",
         event="Cruiserweight Classic", opponent="Clement Petiot",
         stip="Round one", title=""),
    dict(result="L", date="2016-07-14", promo="WWE", landmark=True,
         event="Cruiserweight Classic", opponent="Kota Ibushi",
         stip="Round two; rated 4.5 stars by Dave Meltzer; the crowd chanted for WWE to sign him",
         title=""),
    dict(result="L", date="2018-01-08", promo="WWE",
         event="Raw", opponent="Enzo Amore",
         stip="Countout", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2018-04-08", promo="WWE", landmark=True,
         event="WrestleMania 34", opponent="Mustafa Ali",
         stip="Tournament final for the vacant title", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2018-05-29", promo="WWE",
         event="205 Live", opponent="Buddy Murphy",
         stip="Title defense", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2018-07-10", promo="WWE",
         event="205 Live", opponent="Hideo Itami",
         stip="Title defense", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2018-09-19", promo="WWE",
         event="205 Live", opponent="Drew Gulak",
         stip="Title defense, a month after beating Gulak at SummerSlam", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2018-10-06", promo="WWE", landmark=True,
         event="Super Show-Down", opponent="Buddy Murphy",
         stip="Ends a 181-day reign", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2019-03-19", promo="WWE",
         event="205 Live", opponent="Tony Nese",
         stip="2019 tournament final", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2019-04-16", promo="WWE",
         event="205 Live", opponent="Oney Lorcan",
         stip="His last 205 Live match before the move to Raw", title=""),
    # ---- The Hurt Business and after
    dict(result="W", date="2020-12-20", promo="WWE", type="tag", landmark=True,
         event="TLC", opponent="The New Day",
         stip="With Shelton Benjamin, for The Hurt Business", title="WWE Raw Tag Team Championship"),
    dict(result="L", date="2021-03-15", promo="WWE", type="tag",
         event="Raw", opponent="The New Day",
         stip="With Shelton Benjamin; 85-day reign ends", title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2022-08-08", promo="WWE",
         event="Main Event (taping)", opponent="Shelton Benjamin",
         stip="Singles, against his old partner", title=""),
    dict(result="L", date="2024-10-29", promo="WWE", type="tag",
         event="NXT", opponent="Nathan Frazer & Axiom",
         stip="With Je'Von Evans", title="NXT Tag Team Championship"),
    dict(result="L", date="2025-01-28", promo="WWE",
         event="WWE", opponent="Ethan Page",
         stip="His last WWE match; released February 7, 2025", title=""),
    # ---- independents, 2025
    dict(result="L", date="2025-05-09", promo="IND",
         event="House of Glory", opponent="Mike Santana",
         stip="Singles", title=""),
    dict(result="W", date="2025-05-18", promo="IND",
         event="Deadlock Pro-Wrestling", opponent="Andrew Everett",
         stip="Singles", title=""),
    dict(result="W", date="2025-06-13", promo="IND",
         event="DEFY", opponent="Starboy Charlie",
         stip="Singles", title=""),
    # ---- TNA
    dict(result="L", date="2025-07-20", promo="TNA",
         event="Slammiversary", opponent="Mustafa Ali",
         stip="His first TNA pay-per-view match", title=""),
    dict(result="L", date="2025-08-15", promo="TNA",
         event="Emergence", opponent="Leon Slater",
         stip="Title challenge", title="TNA X Division Championship"),
    dict(result="L", date="2025-10-12", promo="TNA",
         event="Bound for Glory", opponent="Call Your Shot Gauntlet field",
         stip="Gauntlet; eliminated", title=""),
    dict(result="W", date="2025-12-11", promo="TNA",
         event="Impact", opponent="Six-way field",
         stip="Earns the No. 1 contendership", title="TNA X Division Championship"),
    dict(result="W", date="2026-05-14", promo="TNA", landmark=True,
         event="Impact", opponent="Leon Slater",
         stip="Two falls to one; ends Slater's 298-day reign", title="TNA X Division Championship"),
    dict(result="W", date="2026-06-28", promo="TNA", landmark=True,
         event="Slammiversary", opponent="Ultimate X field",
         stip="Ultimate X; retains", title="TNA X Division Championship"),
    dict(result="W", date="2026-07-16", promo="TNA",
         event="Impact", opponent="Fabian Aichner",
         stip="Title defense", title="TNA X Division Championship"),
    dict(result="L", date="2026-08-23", promo="TNA", landmark=True,
         event="Lockdown", opponent="Leon Slater",
         stip="Last Man Standing steel cage; title lost", title="TNA X Division Championship"),
]

DATA = dict(
    slug="cedric-alexander",
    name="Cedric Alexander",
    realname="Cedric Alexander Johnson",
    epithet="Cruiserweight Champion",
    hook="Record, Titles & The Hurt Business",
    art="cedric-alexander",

    meta_desc=("Cedric Alexander: the 2016 Cruiserweight Classic match with Kota Ibushi, WWE "
               "Cruiserweight Champion at WrestleMania 34, Raw Tag Team Champion with Shelton "
               "Benjamin in The Hurt Business, and TNA X Division Champion in 2026. Full sourced record."),
    og_desc=("Cruiserweight Classic breakout, 181-day Cruiserweight champion, Hurt Business tag "
             "champion, 2026 TNA X Division champion, all sourced."),
    tw_desc="Cedric Alexander: the Cruiserweight Classic loss that got him signed, and the titles that followed in WWE and TNA.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2009",
    height_imp="5&#8242;10&#8243;",
    weight_lb="205",
    vitals_tagline="Charlotte, North Carolina",
    support_note="Profile &middot; Faction &middot; Partner",
    sp_items=[
        dict(ic="TNA", title="TNA Roster Profile", sub="tnawrestling.com", tag="Visit", charity=True,
             href="https://tnawrestling.com/roster/cedric-alexander"),
        dict(ic="HB", title="The Hurt Business", sub="MVP, Lashley, Benjamin &amp; Alexander",
             tag="Read", href="/factions/the-hurt-business/"),
        dict(ic="SB", title="Shelton Benjamin", sub="His tag title partner",
             tag="Read", href="/wrestlers/shelton-benjamin/"),
        dict(ic="WP", title="Wikipedia", sub="Full biography",
             tag="Read", href="https://en.wikipedia.org/wiki/Cedric_Alexander"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Cruiserweight Champion &middot; Raw Tag Team Champion &middot; TNA X Division Champion",
    hero_tag="Charlotte, North Carolina &middot; <em>ROH &middot; WWE &middot; TNA &middot; 2009&ndash;present</em>",
    now_label="NOW",
    now_bold="TNA, The System",
    now_tail=(" &middot; re-signed in January 2026; X Division Champion from May 14 to August 23, "
              "2026; booked by rematch clause for the Bound for Glory X Division match on October "
              "11, 2026, result not confirmed here"),
    hstats=[
        dict(value="1",   x=True,  label="Cruiserweight Title"),
        dict(value="181", x=False, label="Day Cruiserweight Reign"),
        dict(value="1",   x=True,  label="Raw Tag Title"),
        dict(value="1",   x=True,  label="TNA X Division Title"),
    ],
    ghost_link="From the Cruiserweight Classic to the X Division",
    vlabel="Est. 2009 &middot; Charlotte, North Carolina",
    mono="CA",

    # ---------------------------------------------------------------- 01 overview
    correction=None,
    overview=[
        "<b>Cedric Alexander</b> got his WWE contract by losing. In the second round of the "
        "Cruiserweight Classic on July 14, 2016 he lost to Kota Ibushi in a match Dave Meltzer "
        "rated 4.5 stars, and the crowd spent the end of it chanting for WWE to sign him. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4.5&#9733;</span>'
        '<span class="pull-cap">Dave Meltzer&rsquo;s rating for the 2016 Cruiserweight Classic loss to Kota Ibushi</span></span>'
        "WWE did. He debuted on Raw that September, became a fixture of 205 Live, and won the "
        "2018 Cruiserweight title tournament by beating Gran Metalik, TJP, Roderick Strong and, "
        "in the final at WrestleMania 34 on April 8, 2018, Mustafa Ali.",

        "He was born Cedric Alexander Johnson in Charlotte, North Carolina on August 16, 1989, "
        "trained at George South's school, and debuted on July 17, 2009. In Ring of Honor he "
        "teamed with Caprice Coleman as C&amp;C Wrestle Factory from 2011, beat Roderick Strong "
        "twice in 2014, and challenged Michael Elgin for the ROH World Championship that August. "
        "He turned heel on Moose with a wrench in May 2015 and left ROH in May 2016.",

        "His Cruiserweight reign lasted 181 days, through defenses against Kalisto, Buddy "
        "Murphy, Hideo Itami and Drew Gulak, until Murphy took the belt at Super Show-Down on "
        "October 6, 2018. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">85</span>'
        '<span class="pull-cap">days as Raw Tag Team Champion with Shelton Benjamin, December 2020 to March 2021</span></span>'
        "On Raw he joined MVP and Bobby Lashley in The Hurt Business on September 7, 2020, and "
        "he and Shelton Benjamin beat The New Day for the Raw Tag Team Championship at TLC on "
        "December 20, 2020. Lashley threw them out in March 2021 and took them back that "
        "September. Alexander turned face in 2022, later teamed with Ashante &ldquo;Thee&rdquo; "
        "Adonis and Je'Von Evans, and was released on February 7, 2025 after nine years.",

        "TNA signed him in June 2025. He re-signed in January 2026 and joined The System that "
        "month by attacking Moose. On May 14, 2026 he beat Leon Slater two falls to one for the "
        "TNA X Division Championship, ending a 298-day reign. He kept it in Ultimate X at "
        "Slammiversary and lost it back to Slater in a Last Man Standing steel cage match at "
        "Lockdown on August 23, 2026. His rematch clause put him in the Bound for Glory X "
        "Division match on October 11; that result is not confirmed on this page.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ROH", "WWE", "IND", "TNA"],
        promo_labels={"ROH": "Ring of Honor", "WWE": "WWE", "IND": "Independents", "TNA": "TNA"},
        stats=[
            ("1&times;", "Cruiserweight title"),
            ("181",      "Day reign"),
            ("1&times;", "Raw Tag title"),
            ("3&times;", "24/7 titles"),
            ("1&times;", "X Division title"),
            ("2009",     "Debut"),
        ],
        lead=("Twenty-nine documented matches from 2011 to 2026, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "Cruiserweight"),
            ("1&times;", "Raw Tag Team"),
            ("1&times;", "X Division"),
            ("3&times;", "24/7"),
        ],
        lead="A champion in three divisions and two companies.",
        rows=[
            dict(ic="CW", name="WWE Cruiserweight Championship", count="1",
                 sub="Won April 8, 2018 at WrestleMania 34 over Mustafa Ali, the 2018 tournament final "
                     "&middot; <b>181 days</b> &middot; lost to Buddy Murphy at Super Show-Down, October "
                     "6, 2018"),
            dict(ic="T", name="WWE Raw Tag Team Championship", count="1",
                 sub="With Shelton Benjamin &middot; beat The New Day at TLC, December 20, 2020 &middot; "
                     "lost back to The New Day on Raw, March 15, 2021, after 85 days"),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub="Beat Leon Slater on Impact, May 14, 2026 &middot; retained in Ultimate X at "
                     "Slammiversary and against Fabian Aichner &middot; lost to Slater at Lockdown, "
                     "August 23, 2026"),
            dict(ic="24", name="WWE 24/7 Championship", count="3",
                 sub="Three reigns; the first a brief one on June 24, 2019"),
            dict(ic="TR", name="WWE Cruiserweight Championship Tournament", count="1",
                 sub="2018 winner: Gran Metalik, TJP, Roderick Strong, then Mustafa Ali"),
            dict(ic="IN", name="Independent championships", count="7",
                 sub="CWF Mid-Atlantic Television, PWI Ultra J, EWA Junior Heavyweight, PWF WORLD-1 "
                     "Heavyweight, EVO Heavyweight, and WrestleForce twice"),
            dict(ic="SL", name="Slammy Award", count="1",
                 sub="2020 Trash Talker of the Year, shared with Lacey Evans"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('The group that made his name on Raw was <a class="opp-link" '
              'href="/factions/the-hurt-business/">The Hurt Business</a>.'),
        cards=[
            dict(era="ROH &middot; 2011&ndash;2015",
                 name="C&C Wrestle Factory",
                 members="Cedric Alexander, Caprice Coleman",
                 desc="His ROH tag team. They won a tag gauntlet at Final Battle 2011 and split at Best "
                      "in the World 2015, after his heel turn."),
            dict(era="WWE &middot; 2020&ndash;2022",
                 name="The Hurt Business",
                 members="MVP, Bobby Lashley, Shelton Benjamin, Cedric Alexander",
                 desc="He joined on September 7, 2020. He and Benjamin held the Raw Tag Team title for "
                      "85 days, were thrown out in March 2021 and came back that September. He beat "
                      "Benjamin on August 8, 2022."),
            dict(era="WWE &middot; 2023&ndash;2024",
                 name="With Ashante \"Thee\" Adonis, then Je'Von Evans",
                 members="Cedric Alexander, Ashante \"Thee\" Adonis; later Je'Von Evans",
                 desc="A SmackDown team from November 2023, then NXT from July 2024. With Evans he lost "
                      "an NXT Tag Team title match on October 29, 2024."),
            dict(era="TNA &middot; 2026",
                 name="The System",
                 members="Cedric Alexander, Bear Bronson, Brian Myers, Eddie Edwards",
                 desc="He and Bronson joined on January 22, 2026. Alexander turned heel by attacking "
                      "Moose, who was then removed from the group."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The same name in every company. The alignment is what changed.",
        cards=[
            dict(mono="CC", era="ROH &middot; 2010&ndash;2016", name="The tag specialist",
                 desc="C&amp;C Wrestle Factory with Caprice Coleman, then a heel with Veda Scott."),
            dict(mono="CW", era="WWE &middot; 2016&ndash;2019", name="The 205 Live ace",
                 desc="The Cruiserweight Classic breakout who became champion at WrestleMania 34."),
            dict(mono="HB", era="WWE &middot; 2020&ndash;2022", name="The Hurt Business",
                 desc="A heel beside MVP, Lashley and Benjamin, and a Raw Tag Team Champion."),
            dict(mono="GG", era="WWE &middot; July 2019", name="Gary Garbutt",
                 desc="A one-off disguise, listed by Wikipedia among his ring names."),
            dict(mono="NX", era="WWE &middot; 2023&ndash;2025", name="The veteran partner",
                 desc="Teamed with Ashante Adonis and then Je'Von Evans in NXT."),
            dict(mono="SY", era="TNA &middot; 2025&ndash;present", name="The System's X Division champion",
                 desc="A babyface debut in June 2025, then a heel turn into The System and the X "
                      "Division title."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="George South's school to champion in WWE and TNA.",
        rows=[
            dict(year="2009", title="Debut",
                 desc="Trained at George South Pro Wrestling School; first match on July 17."),
            dict(year="2011", title="C&C Wrestle Factory",
                 desc="Becomes an ROH regular with Caprice Coleman and wins a Final Battle tag "
                      "gauntlet on December 23."),
            dict(year="2014", title="A shot at the ROH title",
                 desc="Beats Roderick Strong twice and loses to Michael Elgin for the ROH World "
                      "Championship on August 9."),
            dict(year="2016", title="The Cruiserweight Classic",
                 desc="Leaves ROH in May, loses to Kota Ibushi in a 4.5-star match on July 14, and "
                      "debuts on Raw on September 19."),
            dict(year="2018", title="Cruiserweight Champion",
                 desc="Wins the tournament and the title at WrestleMania 34 on April 8; loses it to "
                      "Buddy Murphy on October 6 after 181 days."),
            dict(year="2019", title="To Raw",
                 desc="Loses the 2019 tournament final to Tony Nese, moves to Raw, holds the 24/7 "
                      "title, and reaches the King of the Ring second round."),
            dict(year="2020", title="The Hurt Business",
                 desc="Joins on September 7 and wins the Raw Tag Team title with Shelton Benjamin at "
                      "TLC on December 20."),
            dict(year="2021", title="Out and back in",
                 desc="Loses the tag titles on March 15, is thrown out by Lashley that month, and "
                      "rejoins on September 27."),
            dict(year="2024", title="NXT",
                 desc="Moves to NXT on July 9 and teams with Je'Von Evans."),
            dict(year="2025", title="Released, then TNA",
                 desc="WWE releases him on February 7. He works House of Glory, Deadlock and DEFY, "
                      "then debuts for TNA on June 20."),
            dict(year="2026", title="X Division Champion",
                 desc="Re-signs in January, joins The System on January 22, wins the X Division title "
                      "on May 14, and loses it at Lockdown on August 23."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who gave him his best nights, and took his belts.",
        cards=[
            dict(name="Kota Ibushi",
                 desc="The 2016 Cruiserweight Classic match, rated 4.5 stars by Dave Meltzer. "
                      "Alexander lost and got a contract out of it."),
            dict(name="Buddy Murphy",
                 desc="Alexander beat him in a May 2018 defense. Murphy took the title at Super "
                      "Show-Down and won the rematch at TLC 2018."),
            dict(name="Mustafa Ali",
                 desc="Lost the WrestleMania 34 tournament final to Alexander, then beat him at "
                      "Slammiversary 2025."),
            dict(name="Leon Slater",
                 desc="Beat him at Emergence 2025, lost the X Division title to him on May 14, 2026, "
                      "and took it back at Lockdown."),
            dict(name="Shelton Benjamin", slug="shelton-benjamin",
                 desc="His Hurt Business tag partner and champion beside him, then his opponent on "
                      "August 8, 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A WWE 2K regular since his first full year.",
        rows=[
            dict(when="2K18", title="WWE 2K18", kind="Game", desc="His video game debut."),
            dict(when="2K19&ndash;2K25", title="WWE 2K series", kind="Game",
                 desc="Also in WWE 2K19, 2K20, 2K22, 2K23, 2K24 and 2K25."),
            dict(when="2020", title="Slammy Award", kind="Award",
                 desc="Trash Talker of the Year, shared with Lacey Evans."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("4.5", "Stars vs Ibushi"),
            ("181", "Day Cruiserweight reign"),
            ("298", "Day Slater reign he ended"),
        ],
        rows=[
            dict(name="A 4.5-star match in the Cruiserweight Classic",
                 sub="Against Kota Ibushi, July 14, 2016, per Dave Meltzer."),
            dict(name="Won a WWE title at WrestleMania",
                 sub="Cruiserweight Championship, April 8, 2018, over Mustafa Ali."),
            dict(name="Champion in WWE and TNA",
                 sub="WWE Cruiserweight and Raw Tag Team titles; TNA X Division title in 2026."),
            dict(name="Ended Leon Slater's 298-day X Division reign",
                 sub="May 14, 2026, one day short of the record per F4W."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="TNA", v="Roster profile", href="https://tnawrestling.com/roster/cedric-alexander"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Cedric_Alexander"),
        dict(k="WWE.com", v="WrestleMania 34 result",
             href="https://www.wwe.com/shows/wrestlemania/wrestlemania-34/cedric-alexander-mustafa-ali-results"),
        dict(k="F4W", v="Re-signs with TNA",
             href="https://www.f4wonline.com/news/tna-wrestling/cedric-alexander-re-signs-tna-wrestling-contract"),
        dict(k="Fightful", v="Added to the Bound for Glory 2026 X Division match",
             href="https://www.fightful.com/wrestling-news/cedric-alexander-added-to-x-division-title-match-at-tna-bound-for-glory/"),
        dict(k="Fightful", v="Lockdown 2026 title loss",
             href="https://www.fightful.com/wrestling-news/leon-slater-def-cedric-alexander-to-become-x-division-champion-at-tna-lockdown"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/cedric-alexander.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who did Cedric Alexander lose to in the Cruiserweight Classic?",
            a="Kota Ibushi, in the second round on July 14, 2016. Dave Meltzer rated it 4.5 stars, "
              "and fans chanted for WWE to sign him. He had beaten Clement Petiot in round one.",
            q_ld="Who did Cedric Alexander lose to in the Cruiserweight Classic?",
            a_ld="Cedric Alexander lost to Kota Ibushi in the second round of the 2016 Cruiserweight "
                 "Classic. Dave Meltzer rated the match 4.5 stars, and fans chanted for WWE to sign "
                 "Alexander."),
        dict(
            q="When did Cedric Alexander win the Cruiserweight Championship?",
            a="At WrestleMania 34 on April 8, 2018, beating Mustafa Ali in the final of the 2018 "
              "tournament. He held it 181 days, until Buddy Murphy beat him at Super Show-Down on "
              "October 6, 2018.",
            q_ld="When did Cedric Alexander win the WWE Cruiserweight Championship?",
            a_ld="Cedric Alexander won the WWE Cruiserweight Championship at WrestleMania 34 on April "
                 "8, 2018 by beating Mustafa Ali in a tournament final. He held it for 181 days and "
                 "lost it to Buddy Murphy on October 6, 2018."),
        dict(
            q="Was Cedric Alexander in The Hurt Business?",
            a="Yes. He joined MVP, Bobby Lashley and Shelton Benjamin on September 7, 2020. Lashley "
              "threw him and Benjamin out in March 2021, and the group reunited that September.",
            q_ld="Was Cedric Alexander a member of The Hurt Business?",
            a_ld="Yes. Cedric Alexander joined The Hurt Business, with MVP, Bobby Lashley and Shelton "
                 "Benjamin, on September 7, 2020. He was removed in March 2021 and rejoined on "
                 "September 27, 2021."),
        dict(
            q="Did Cedric Alexander and Shelton Benjamin win tag titles?",
            a="Yes. They beat The New Day for the Raw Tag Team Championship at TLC on December 20, "
              "2020, and lost it back to The New Day on Raw on March 15, 2021, after 85 days.",
            q_ld="Did Cedric Alexander and Shelton Benjamin hold the Raw Tag Team Championship?",
            a_ld="Yes. Cedric Alexander and Shelton Benjamin won the WWE Raw Tag Team Championship "
                 "from The New Day at TLC on December 20, 2020 and held it for 85 days."),
        dict(
            q="When did WWE release Cedric Alexander?",
            a="February 7, 2025, ending a nine-year run. His last WWE match was a loss to Ethan Page "
              "on January 28, 2025.",
            q_ld="When did WWE release Cedric Alexander?",
            a_ld="WWE released Cedric Alexander on February 7, 2025, after nine years with the "
                 "company. His last WWE match was against Ethan Page on January 28, 2025."),
        dict(
            q="What promotion is Cedric Alexander in now?",
            a="TNA Wrestling. He debuted on June 20, 2025, re-signed in January 2026, and joined The "
              "System on January 22, 2026. He was booked for the X Division match at Bound for Glory "
              "on October 11, 2026; that result is not confirmed on this page.",
            q_ld="What promotion does Cedric Alexander wrestle for in 2026?",
            a_ld="As of November 30, 2026, Cedric Alexander wrestles for TNA Wrestling, which he "
                 "joined in June 2025 and re-signed with in January 2026. He is a member of The "
                 "System."),
        dict(
            q="Did Cedric Alexander win the TNA X Division Championship?",
            a="Yes. He beat Leon Slater two falls to one on Impact on May 14, 2026, ending Slater's "
              "298-day reign. He lost it back to Slater in a Last Man Standing steel cage match at "
              "Lockdown on August 23, 2026.",
            q_ld="Did Cedric Alexander win the TNA X Division Championship?",
            a_ld="Yes. Cedric Alexander won the TNA X Division Championship from Leon Slater on May "
                 "14, 2026 and lost it to Slater at Lockdown on August 23, 2026."),
        dict(
            q="Why didn't Cedric Alexander go to AEW?",
            a="He said he had the chance but wanted to do his own thing and not be tied to The Hurt "
              "Business, which MVP, Lashley and Benjamin rebuilt in AEW.",
            q_ld="Why didn't Cedric Alexander sign with AEW?",
            a_ld="Cedric Alexander said he turned down an AEW opportunity because he wanted to do his "
                 "own thing rather than be tied to The Hurt Business."),
        dict(
            q="What is Cedric Alexander's real name?",
            a="Cedric Alexander Johnson. He was born August 16, 1989 in Charlotte, North Carolina.",
            q_ld="What is Cedric Alexander's real name?",
            a_ld="Cedric Alexander's real name is Cedric Alexander Johnson. He was born on August 16, "
                 "1989 in Charlotte, North Carolina."),
        dict(
            q="Who trained Cedric Alexander?",
            a="He trained at George South Pro Wrestling School and debuted on July 17, 2009.",
            q_ld="Where did Cedric Alexander train to wrestle?",
            a_ld="Cedric Alexander trained at George South Pro Wrestling School in North Carolina and "
                 "debuted on July 17, 2009."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Cedric Alexander Johnson"),
        dict(label="Born", value="August 16, 1989", sub="Charlotte, North Carolina &middot; age 37"),
        dict(label="Billed from", value="Charlotte, North Carolina"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="205 lb", sub="93 kg &middot; as billed"),
        dict(label="Trained at", value="George South Pro Wrestling School"),
        dict(label="Debut", value="July 17, 2009"),
        dict(label="WWE debut", value="September 19, 2016", sub="Raw, fatal four-way"),
        dict(label="WWE release", value="February 7, 2025"),
        dict(label="TNA debut", value="June 20, 2025", sub="Impact"),
        dict(label="Faction", value="The System", sub="since January 22, 2026"),
        dict(label="Also known as", value="Gary Garbutt", sub="a July 2019 disguise"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1989-08-16",
    bornplace="Charlotte, North Carolina, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=93,
    ld=dict(
        alternateName=["Cedric Alexander Johnson", "Gary Garbutt"],
        award=["WWE Cruiserweight Championship (1 reign, 2018)",
               "WWE Raw Tag Team Championship (1 reign, with Shelton Benjamin, 2020-2021)",
               "TNA X Division Championship (1 reign, 2026)",
               "WWE 24/7 Championship (3 reigns)",
               "WWE Cruiserweight Championship Tournament (2018)",
               "Slammy Award, Trash Talker of the Year (2020)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA Wrestling", "Ring of Honor",
                    "Cruiserweight wrestling"],
        description="Cedric Alexander is an American professional wrestler from Charlotte, North "
                    "Carolina. After Ring of Honor and the 2016 Cruiserweight Classic, he won the "
                    "WWE Cruiserweight Championship at WrestleMania 34 and the Raw Tag Team "
                    "Championship with Shelton Benjamin as part of The Hurt Business. WWE released "
                    "him in February 2025. He joined TNA Wrestling in June 2025 and held the TNA X "
                    "Division Championship in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Cedric_Alexander",
                "https://tnawrestling.com/roster/cedric-alexander"],
    ),
)
