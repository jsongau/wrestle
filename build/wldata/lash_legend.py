# -*- coding: utf-8 -*-
"""Lash Legend - dossier data.

Compiled November 30, 2026, FROM data/lash-legend.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. Cross-checked with
data/nia-jax.md for the shared Irresistible Forces matches.

Status was searched, not recalled: as of 2026-11-30 she is on SmackDown. Her most
recent confirmed match is the Women's Money in the Bank ladder match on October 10,
2026. Whether The Irresistible Forces are still a team in November is not stated
in any opened source; the page says so.

Sections and deliberate omissions:
  * No Signature section: no verified star rating.
  * No walk-out band, finisher, billed weight or social links: not verified.
  * Undated 2022 and 2024 NXT matches (Spring Breakin', the Breakout Tournament,
    Battleground 2024, Crown Jewel 2024) are prose only.
  * The WrestleMania 42 title change is a fatal four-way in data/nia-jax.md and a
    straight loss in Wikipedia's summary; the copy names only who won.
  * Personas: she has wrestled under one name; the personas section covers her
    three on-screen roles instead.
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    # ---- NXT / 205 Live
    dict(result="W", date="2021-12-10", promo="NXT", landmark=True,
         event="205 Live", opponent="Amari Miller", stip="In-ring debut", title=""),
    dict(result="L", date="2022-02-22", promo="NXT", type="tag",
         event="NXT, Dusty Classic tournament", opponent="Io Shirai & Kay Lee Ray",
         stip="First round, with Amari Miller", title=""),
    dict(result="L", date="2022-04-05", promo="NXT", event="NXT", opponent="Nikkita Lyons",
         stip="Singles", title=""),
    dict(result="L", date="2022-04-26", promo="NXT", event="NXT", opponent="Nikkita Lyons",
         stip="Singles rematch", title=""),
    dict(result="L", date="2022-11-11", promo="NXT", type="tag", event="NXT Level Up",
         opponent="Ivy Nile & Tatum Paxley", stip="With Jakara Jackson", title=""),
    dict(result="L", date="2024-02-20", promo="NXT", event="NXT", opponent="Lyra Valkyria",
         stip="Open challenge", title="NXT Women's Championship"),
    dict(result="L", date="2024-07-30", promo="NXT", type="tag", event="NXT: The Great American Bash, Week 1",
         opponent="The Unholy Union", stip="With Jakara Jackson", title="WWE Women's Tag Team Championship"),
    # ---- WWE main roster
    dict(result="L", date="2024-10-11", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Bianca Belair & Jade Cargill",
         stip="SmackDown debut, with Jakara Jackson", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2024-10-18", promo="WWE", event="SmackDown", opponent="Piper Niven",
         stip="First singles win on SmackDown", title=""),
    dict(result="L", date="2024-11-29", promo="WWE", event="SmackDown", opponent="Michin, Piper Niven",
         stip="Triple threat in the inaugural title tournament, replacing Jade Cargill",
         title="WWE Women's United States Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", event="Royal Rumble", opponent="The 2025 women's Rumble field",
         stip="Entered No. 9; 17 minutes; eliminated by Chelsea Green", title=""),
    # ---- TNA
    dict(result="W", date="2025-04-03", promo="TNA", type="tag", event="TNA Impact", opponent="Spitfire",
         stip="TNA in-ring debut, with Jakara Jackson", title=""),
    dict(result="L", date="2025-04-27", promo="TNA", type="tag", event="TNA Rebellion",
         opponent="Four-way field", stip="With Jakara Jackson", title="TNA Knockouts World Tag Team Championship"),
    # ---- WWE
    dict(result="L", date="2025-07-13", promo="WWE", landmark=True, event="Evolution",
         opponent="20-woman battle royal", stip="Runner-up", title=""),
    dict(result="L", date="2025-11-29", promo="WWE", type="tag", event="Survivor Series WarGames",
         opponent="Women's WarGames, opposing team",
         stip="With Becky Lynch and The Kabuki Warriors", title=""),
    dict(result="L", date="2026-01-31", promo="WWE", event="Royal Rumble", opponent="The 2026 women's Rumble field",
         stip="Entered No. 15; five eliminations; eliminated by Rhea Ripley", title=""),
    dict(result="W", date="2026-02-27", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Rhea Ripley & Iyo Sky",
         stip="With Nia Jax; her first championship", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42, Night 1", opponent="Brie Bella & Paige",
         stip="Titles change hands after 50 days (format flagged in the .md)", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-05-01", promo="WWE", type="tag", event="SmackDown",
         opponent="Brie Bella & Paige", stip="Rematch, with Jax", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-05-23", promo="WWE", type="tag", event="Saturday Night's Main Event",
         opponent="Brie Bella & Paige", stip="With Jax; Paige pins Jax", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-08-02", promo="WWE", landmark=True, event="SummerSlam, Night 2",
         opponent="Ladder match field", stip="Won by Chelsea Green", title="WWE Women's Championship (interim)"),
    dict(result="W", date="2026-08-28", promo="WWE", type="tag", event="SmackDown",
         opponent="Tiffany Stratton & Chelsea Green", stip="With Jax; Jax's inside cradle", title=""),
    dict(result="W", date="2026-09-25", promo="WWE", event="SmackDown", opponent="Charlotte Flair, Giulia",
         stip="Triple threat; qualifies for Money in the Bank", title=""),
    dict(result="L", date="2026-10-10", promo="WWE", landmark=True, event="Money in the Bank",
         opponent="Women's ladder match field", stip="Won by Tiffany Stratton", title=""),
]

DATA = dict(
    slug="lash-legend",
    name="Lash Legend",
    realname="Anriel Howard",
    epithet="The Irresistible Force",
    hook="Record, Titles & the Tag Team",
    art="lash-legend",

    meta_desc=("Lash Legend: Texas A&M rebounding record holder and 2019 WNBA draft pick turned WWE Superstar, "
               "Meta-Four in NXT, then Nia Jax's partner in The Irresistible Forces and WWE Women's Tag Team "
               "Champion in 2026. Sourced record and career."),
    og_desc=("From the Seattle Storm draft board to SmackDown: Lashing Out, Meta-Four, The Irresistible Forces "
             "with Nia Jax and a 50-day Women's Tag Team title reign. All sourced."),
    tw_desc="Lash Legend: a WNBA draft pick who became Nia Jax's partner and a WWE Women's Tag Team Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2021",
    height_imp="6&#8242;0&#8243;",
    vitals_tagline="The Irresistible Forces",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/lash-legend"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Lash_Legend"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Women's Tag Team Champion 2026 &middot; The Irresistible Forces &middot; 2019 WNBA draft pick",
    hero_tag="Atlanta, Georgia &middot; <em>Texas A&amp;M &middot; Mississippi State &middot; NXT &middot; TNA "
             "&middot; WWE &middot; 2021&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE SmackDown",
    now_tail=(" &middot; lost the Women's Money in the Bank ladder match on October 10, 2026, her most recent "
              "confirmed match; teamed with Nia Jax through September"),
    hstats=[
        dict(value="1",    x=True,  label="Women's Tag Title Reign"),
        dict(value="50",   x=False, label="Day Title Reign"),
        dict(value="1,002", x=False, label="Texas A&amp;M Rebounds"),
        dict(value="2020", x=False, label="Signed With WWE"),
    ],
    ghost_link="From the 2019 WNBA Draft to Nia Jax's corner",
    vlabel="Est. 2021 &middot; Atlanta, Georgia",
    mono="LL",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Lash Legend</b> was born Anriel Howard in Atlanta on May 6, 1997. Before wrestling she played "
        "guard at Texas A&amp;M, where she became the first player in school history with more than 1,000 "
        "career rebounds and set an NCAA Tournament record with 27 in one game in 2016. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">24th</span>'
        '<span class="pull-cap">overall pick in the 2019 WNBA Draft, by the Seattle Storm</span></span>'
        "She finished at Mississippi State as a First-Team All-SEC player in 2019, went to the Seattle Storm "
        "in the second round of that year's WNBA Draft, and played three games before she was waived. WWE "
        "signed her on December 2, 2020.",

        "NXT introduced her in September 2021 as a talk-show host on &ldquo;Lashing Out with Lash Legend.&rdquo; "
        "She won her first match on 205 Live against Amari Miller on December 10, 2021. Noam Dar brought her "
        "into Meta-Four with Jakara Jackson and Oro Mensah on June 6, 2023, and the group lasted until April "
        "29, 2025. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2nd</span>'
        '<span class="pull-cap">place in the 20-woman battle royal at Evolution, July 13, 2025</span></span>'
        "With Jackson she reached SmackDown on October 11, 2024 in a tag title match against Bianca Belair "
        "and Jade Cargill, and in spring 2025 the pair worked TNA. She was runner-up in the Evolution battle "
        "royal that July.",

        "On November 7, 2025 she came back to SmackDown as a heel, attacked Alexa Bliss and helped Nia Jax "
        "beat Charlotte Flair. WWE later named the team The Irresistible Forces. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">50</span>'
        '<span class="pull-cap">days as WWE Women&rsquo;s Tag Team Champions with Nia Jax, February 27 to April 18, 2026</span></span>'
        "They took the WWE Women's Tag Team Championship from Rhea Ripley and Iyo Sky on February 27, 2026, "
        "her first title, and lost it at WrestleMania 42 when Brie Bella and Paige won. Two rematches failed. "
        "She lost the SummerSlam ladder match for the interim Women's title to Chelsea Green, then qualified "
        "for Money in the Bank and lost that ladder match to Tiffany Stratton on October 10, 2026.",

        "Two things here are not settled by the sources. The WrestleMania 42 title change reads as a straight "
        "loss in her biography and as a fatal four-way in other accounts, so this page names only the "
        "winners. And no source opened for this page says whether The Irresistible Forces are still a team in "
        "November 2026; they were together through September. She married Trick Williams on June 20, 2026 in "
        "Port Antonio, Jamaica.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE", "TNA"],
        promo_labels={"NXT": "NXT &amp; 205 Live", "WWE": "WWE main roster", "TNA": "TNA"},
        stats=[
            ("1&times;", "Women's Tag title"),
            ("50",       "Day reign"),
            ("2&times;", "Royal Rumbles"),
            ("2nd",      "Evolution 2025"),
            ("2024",     "SmackDown debut"),
            ("2021",     "In-ring debut"),
        ],
        lead=("Twenty-four documented matches from 2021 to 2026, a highlight subset and not a career count. No "
              "career win&ndash;loss total is published because none was verified. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWE Women's Tag Team"),
            ("50",       "Day reign"),
            ("No. 73",   "PWI Women's 250"),
            ("1,002",    "College rebounds"),
        ],
        lead="One championship so far, won with Nia Jax, plus the honors from her basketball career.",
        rows=[
            dict(ic="WT", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Nia Jax as The Irresistible Forces &middot; won February 27, 2026 on SmackDown from Rhea "
                     "Ripley and Iyo Sky &middot; lost April 18, 2026 at WrestleMania 42, won by Brie Bella and "
                     "Paige &middot; <b>50 days</b>"),
            dict(ic="PWI", name="PWI Women's 250", count="73",
                 sub="Ranked No. 73 in 2025"),
            dict(ic="SEC", name="First-Team All-SEC", count="1",
                 sub="Mississippi State, 2019 (AP and coaches) &middot; also SEC All-Tournament and AP Honorable "
                     "Mention All-American"),
            dict(ic="TAM", name="Texas A&amp;M rebounding record", count="1,002",
                 sub="First player in school history past 1,000 career rebounds &middot; 27 rebounds in a 2016 NCAA "
                     "Tournament game"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Two groups and one big partner. Since November 2025 she has teamed with '
              '<a class="opp-link" href="/wrestlers/nia-jax/">Nia Jax</a>.'),
        cards=[
            dict(era="NXT &middot; 2023&ndash;2025",
                 name="Meta-Four",
                 members="Noam Dar, Lash Legend, Jakara Jackson, Oro Mensah",
                 desc="Introduced June 6, 2023. Turned face July 30, 2024. Split by mutual agreement, announced "
                      "April 29, 2025."),
            dict(era="NXT &middot; SmackDown &middot; TNA &middot; 2022&ndash;2025",
                 name="Legend &amp; Jackson",
                 members="Lash Legend, Jakara Jackson",
                 desc="Challenged for the WWE Women's Tag Team titles in July and October 2024 and worked TNA "
                      "together in spring 2025."),
            dict(era="SmackDown &middot; 2025&ndash;present",
                 name="The Irresistible Forces",
                 members="Nia Jax, Lash Legend",
                 desc="Aligned November 7, 2025. WWE Women's Tag Team Champions from February 27 to April 18, "
                      "2026. Together through September 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name, three on-screen roles.",
        cards=[
            dict(mono="LO", era="NXT &middot; 2021&ndash;2022", name="The talk-show host",
                 desc="&ldquo;Lashing Out with Lash Legend,&rdquo; a pre-taped segment from September 28, 2021, and "
                      "an on-air clash with Nikkita Lyons at Roadblock 2022."),
            dict(mono="M4", era="NXT &middot; 2023&ndash;2025", name="Meta-Four",
                 desc="Noam Dar's group, heel and then face, with Jakara Jackson as her regular partner."),
            dict(mono="IF", era="SmackDown &middot; 2025&ndash;present", name="The Irresistible Force",
                 desc="The heel who returned to attack Alexa Bliss and stand with Nia Jax."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Basketball to SmackDown in five years.",
        rows=[
            dict(year="2016", title="The rebound record",
                 desc="27 rebounds in an NCAA Tournament game for Texas A&amp;M; SEC All-Freshman."),
            dict(year="2019", title="All-SEC, then the WNBA",
                 desc="First-Team All-SEC at Mississippi State; drafted 24th by the Seattle Storm; debuts May 29."),
            dict(year="2020", title="Signs with WWE", desc="December 2."),
            dict(year="2021", title="Lashing Out",
                 desc="Talk show from September 28; in-ring debut December 10 on 205 Live."),
            dict(year="2022", title="NXT basics",
                 desc="Dusty Classic tournament with Amari Miller; two losses to Nikkita Lyons; Breakout Tournament semifinal."),
            dict(year="2023", title="Meta-Four", desc="Joins Noam Dar's group on June 6."),
            dict(year="2024", title="SmackDown debut",
                 desc="Tag title match with Jackson on October 11; first SmackDown singles win October 18."),
            dict(year="2025", title="TNA, Evolution, Nia Jax",
                 desc="Royal Rumble debut; TNA in the spring; Meta-Four ends April 29; Evolution runner-up July 13; "
                      "aligns with Jax November 7."),
            dict(year="2026", title="Champion",
                 desc="Five eliminations in the Rumble; tag titles February 27 to April 18; marries Trick Williams "
                      "June 20; SummerSlam and Money in the Bank ladder matches."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Short history, already crowded.",
        cards=[
            dict(name="Rhea Ripley", slug="rhea-ripley",
                 desc="With Iyo Sky, lost the tag titles to Jax and Legend on February 27, 2026. Eliminated Legend "
                      "from the 2026 Royal Rumble."),
            dict(name="Paige", slug="paige",
                 desc="With Brie Bella, won the tag titles at WrestleMania 42 and kept them on May 1 and May 23, "
                      "2026."),
            dict(name="Chelsea Green", slug="chelsea-green",
                 desc="Eliminated her from the 2025 Rumble, won the SummerSlam 2026 ladder match, and lost to the "
                      "Irresistible Forces on August 28."),
            dict(name="Tiffany Stratton", slug="tiffany-stratton",
                 desc="Lost to Jax and Legend on August 28, took a stray shot from Legend on September 11, and won "
                      "the Money in the Bank ladder match."),
            dict(name="Nikkita Lyons",
                 desc="Her first NXT feud: the 2022 Roadblock interview and two losses that April."),
            dict(name="Alexa Bliss", slug="alexa-bliss",
                 desc="The target of her November 7, 2025 return attack."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A talk show, a cooking show and two games.",
        rows=[
            dict(when="2021&ndash;22", title="Lashing Out with Lash Legend", kind="TV",
                 desc="Pre-taped NXT talk-show segment from September 28, 2021."),
            dict(when="2024", title="Dash of Lash", kind="YouTube",
                 desc="Cooking show announced September 30, 2024, premiered October 17 with NXT guests."),
            dict(when="2025", title="WWE 2K25", kind="Game", desc="Playable."),
            dict(when="2026", title="WWE 2K26", kind="Game", desc="Appears in the game."),
            dict(when="2019", title="Seattle Storm", kind="WNBA",
                 desc="Second-round pick, three games, debut May 29, 2019 against the Minnesota Lynx."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1,002", "College rebounds"),
            ("27",    "Rebounds in one NCAA game"),
            ("5",     "Eliminations, 2026 Rumble"),
        ],
        rows=[
            dict(name="First Texas A&amp;M player past 1,000 career rebounds",
                 sub="1,002, 2015 to 2018."),
            dict(name="27 rebounds in a 2016 NCAA Tournament game",
                 sub="A tournament record, per her biography."),
            dict(name="Drafted into the WNBA",
                 sub="24th overall, Seattle Storm, 2019."),
            dict(name="WWE Women's Tag Team Champion",
                 sub="With Nia Jax, February 27 to April 18, 2026, 50 days."),
            dict(name="Runner-up in the Evolution 2025 battle royal",
                 sub="A 20-woman field, July 13, 2025."),
            dict(name="Five eliminations in the 2026 Royal Rumble",
                 sub="Entered No. 15; Rhea Ripley eliminated her."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/lash-legend"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Lash_Legend"),
        dict(k="Fightful", v="Jax and Legend win the tag titles, February 27, 2026",
             href="https://www.fightful.com/wrestling/nia-jax-lash-legend-win-wwe-womens-tag-team-titles-on-2-27-wwe-smackdown/"),
        dict(k="Fightful", v="Legend returns and aligns with Nia Jax", href="https://www.fightful.com/?p=267293"),
        dict(k="WWE.com", v="SNME: Paige &amp; Brie Bella vs. The Irresistible Forces",
             href="https://www.wwe.com/shows/snme/2026-05-23/wwe-womens-tag-team-champion-paige-brie-bella-vs-irresistible-forces"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/lash-legend.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="Did Lash Legend play in the WNBA?",
             a="Briefly. The Seattle Storm drafted her 24th overall in 2019 after her Texas A&amp;M and Mississippi "
               "State career. She debuted on May 29, 2019 and was waived after three games.",
             q_ld="Did Lash Legend play in the WNBA?",
             a_ld="Yes. Lash Legend, real name Anriel Howard, was drafted 24th overall by the Seattle Storm in 2019 "
                  "and played three WNBA games before being waived."),
        dict(q="What is Lash Legend's real name?",
             a="Anriel Howard. She was born on May 6, 1997 in Atlanta, Georgia.",
             q_ld="What is Lash Legend's real name?",
             a_ld="Lash Legend's real name is Anriel Howard. She was born on May 6, 1997 in Atlanta."),
        dict(q="Has Lash Legend won a WWE title?",
             a="Yes. She and Nia Jax won the WWE Women's Tag Team Championship from Rhea Ripley and Iyo Sky on "
               "SmackDown on February 27, 2026. It was her first championship. They held it for 50 days.",
             q_ld="Has Lash Legend won a championship in WWE?",
             a_ld="Yes. Lash Legend won the WWE Women's Tag Team Championship with Nia Jax on February 27, 2026 and "
                  "held it until WrestleMania 42 on April 18, 2026."),
        dict(q="What is Lash Legend and Nia Jax's team name?",
             a="The Irresistible Forces. They aligned on SmackDown on November 7, 2025, and WWE gave them the name "
               "in 2026.",
             q_ld="What is the name of Nia Jax and Lash Legend's tag team?",
             a_ld="Nia Jax and Lash Legend team as The Irresistible Forces on WWE SmackDown."),
        dict(q="Who beat Lash Legend and Nia Jax for the tag titles?",
             a="Brie Bella and Paige, at WrestleMania 42 Night 1 on April 18, 2026. Paige filled in for an injured "
               "Nikki Bella. The Irresistible Forces lost rematches on May 1 and May 23.",
             q_ld="Who won the WWE Women's Tag Team Championship from Nia Jax and Lash Legend?",
             a_ld="Brie Bella and Paige won the WWE Women's Tag Team Championship at WrestleMania 42 on April 18, "
                  "2026, ending Nia Jax and Lash Legend's 50-day reign."),
        dict(q="Is Lash Legend married to Trick Williams?",
             a="Yes. They married on June 20, 2026 in Port Antonio, Jamaica.",
             q_ld="Is Lash Legend married to Trick Williams?",
             a_ld="Yes. Lash Legend married WWE wrestler Trick Williams on June 20, 2026 in Port Antonio, Jamaica."),
        dict(q="Was Lash Legend in Meta-Four?",
             a="Yes. Noam Dar introduced her as part of Meta-Four with Jakara Jackson and Oro Mensah on June 6, "
               "2023. The group announced its breakup on April 29, 2025.",
             q_ld="Was Lash Legend a member of Meta-Four?",
             a_ld="Yes. Lash Legend was a member of Meta-Four in NXT with Noam Dar, Jakara Jackson and Oro Mensah "
                  "from June 2023 to April 2025."),
        dict(q="Has Lash Legend wrestled in TNA?",
             a="Yes, with Jakara Jackson in 2025. They debuted at Sacrifice on March 14, won their first match on "
               "Impact on April 3, and lost a four-way for the Knockouts World Tag Team title at Rebellion on April "
               "27.",
             q_ld="Has Lash Legend wrestled in TNA?",
             a_ld="Yes. Lash Legend appeared in TNA with Jakara Jackson in March and April 2025, including a TNA "
                  "Knockouts World Tag Team Championship match at Rebellion."),
        dict(q="What is Lash Legend doing in 2026?",
             a="She is on SmackDown. After the tag title reign she lost the SummerSlam interim-title ladder match "
               "and the Money in the Bank ladder match on October 10, 2026, her most recent confirmed match as of "
               "November 30.",
             q_ld="What is Lash Legend doing in 2026?",
             a_ld="As of November 30, 2026, Lash Legend wrestles on WWE SmackDown. Her most recent confirmed match "
                  "was the Women's Money in the Bank ladder match on October 10, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Anriel Howard"),
        dict(label="Born", value="May 6, 1997", sub="Atlanta, Georgia &middot; age 29"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="College", value="Texas A&amp;M &middot; Mississippi State", sub="guard, 2015&ndash;2019"),
        dict(label="WNBA", value="Seattle Storm, 2019", sub="24th overall pick"),
        dict(label="Signed", value="December 2, 2020", sub="WWE Performance Center"),
        dict(label="In-ring debut", value="December 10, 2021", sub="205 Live, W over Amari Miller"),
        dict(label="Spouse", value="Trick Williams", sub="married June 20, 2026"),
        dict(label="Brand", value="SmackDown", sub="as of November 30, 2026"),
        dict(label="Partner", value="Nia Jax", sub="The Irresistible Forces"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1997-05-06",
    bornplace="Atlanta, Georgia, United States",
    nationality="United States",
    height_cm=183,
    ld=dict(
        alternateName=["Anriel Howard"],
        award=["WWE Women's Tag Team Championship (1 reign, with Nia Jax, 2026)",
               "PWI Women's 250 No. 73 (2025)",
               "First-Team All-SEC (2019)"],
        knowsAbout=["Professional wrestling", "WWE", "Basketball"],
        description="Lash Legend, real name Anriel Howard, is an American professional wrestler signed to WWE and "
                    "a former college basketball player. A 2019 WNBA draft pick of the Seattle Storm, she signed "
                    "with WWE in 2020, was part of Meta-Four in NXT, and won the WWE Women's Tag Team Championship "
                    "with Nia Jax in 2026 as The Irresistible Forces.",
        sameAs=["https://en.wikipedia.org/wiki/Lash_Legend",
                "https://www.wwe.com/superstars/lash-legend"],
    ),
)
