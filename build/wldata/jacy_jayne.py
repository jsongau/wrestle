# -*- coding: utf-8 -*-
"""Jacy Jayne - dossier data.

Compiled November 30, 2026, from data/jacy-jayne.md (every fact there carries a URL).
New page, nothing harvested. She is the reigning WWE Women's United States Champion
(won August 14, 2026; WWE.com still calls her champion on November 28, 2026) and was on
the losing Team Cargill in women's WarGames at Survivor Series on November 28, 2026.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified.
  * No social links, no nickname. Not verified.
  * Record rows left out (prose only): the Vengeance Day 2022 defense (no day), the
    August 2022 SmackDown tournament match (opponents not named), Halloween Havoc 2023
    (partner not named), the TNA Heatwave title loss (date not given), and the Stand &amp;
    Deliver 2026 title loss (end date computed from a 137-day reign).
  * The PWI Women's 250 No. 11 (2025) entry is marked citation needed on Wikipedia; not printed.
  * world_titles="0". NXT and TNA Knockouts titles are not counted as world titles here.
"""

ROWS = [
    # ---- NXT
    dict(result="L", date="2020-09-23", promo="WWE", type="tag",
         event="NXT", opponent="Battle royal field",
         stip="First NXT appearance; Candice LeRae wins", title=""),
    dict(result="L", date="2021-07-20", promo="WWE", landmark=True,
         event="NXT", opponent="Franky Monet",
         stip="Debut as Jacy Jayne", title=""),
    dict(result="W", date="2021-10-26", promo="WWE", landmark=True, type="tag",
         event="NXT Halloween Havoc", opponent="Io Shirai & Zoey Stark, Indi Hartwell & Persia Pirotta",
         stip="With Gigi Dolin; ladder triple threat", title="NXT Women's Tag Team Championship"),
    dict(result="L", date="2022-04-02", promo="WWE", type="tag",
         event="NXT Stand &amp; Deliver Kickoff", opponent="Dakota Kai & Raquel Gonz&aacute;lez",
         stip="With Gigi Dolin; the 158-day reign ends", title="NXT Women's Tag Team Championship"),
    dict(result="W", date="2022-04-05", promo="WWE", landmark=True, type="tag",
         event="NXT", opponent="Dakota Kai & Raquel Gonz&aacute;lez",
         stip="With Gigi Dolin; Mandy Rose interferes; second reign", title="NXT Women's Tag Team Championship"),
    dict(result="L", date="2022-04-19", promo="WWE",
         event="NXT", opponent="Roxanne Perez",
         stip="Perez's NXT debut", title=""),
    dict(result="L", date="2022-07-05", promo="WWE", landmark=True, type="tag",
         event="NXT The Great American Bash", opponent="Cora Jade & Roxanne Perez",
         stip="With Gigi Dolin; the 91-day reign ends", title="NXT Women's Tag Team Championship"),
    dict(result="W", date="2023-01-10", promo="WWE", type="tag",
         event="NXT New Year's Evil", opponent="20-woman battle royal field",
         stip="Co-winner with Gigi Dolin", title=""),
    dict(result="L", date="2023-02-04", promo="WWE", type="tag",
         event="NXT Vengeance Day", opponent="Roxanne Perez & Gigi Dolin",
         stip="Triple threat, Perez retains", title="NXT Women's Championship"),
    dict(result="L", date="2023-03-07", promo="WWE",
         event="NXT Roadblock", opponent="Gigi Dolin",
         stip="Singles, after she turned on Dolin", title=""),
    dict(result="W", date="2023-05-02", promo="WWE",
         event="NXT", opponent="Gigi Dolin",
         stip="Singles", title=""),
    dict(result="L", date="2023-05-30", promo="WWE", landmark=True,
         event="NXT", opponent="Gigi Dolin",
         stip="Weaponized Steel Cage", title=""),
    dict(result="W", date="2023-08-15", promo="WWE",
         event="NXT", opponent="Thea Hail",
         stip="Singles; she later joins Chase University", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", type="tag",
         event="NXT Stand &amp; Deliver", opponent="Fallon Henley, Thea Hail & Kelani Jordan",
         stip="With Kiana James and Izzi Dame", title=""),
    dict(result="L", date="2024-04-30", promo="WWE",
         event="NXT Spring Breakin' Night 2", opponent="Thea Hail",
         stip="Singles; broken nose", title=""),
    dict(result="L", date="2025-03-27", promo="TNA",
         event="TNA Impact", opponent="Masha Slamovich",
         stip="TNA in-ring debut", title=""),
    dict(result="W", date="2025-05-27", promo="WWE", landmark=True,
         event="NXT", opponent="Stephanie Vaquer",
         stip="Fatal Influence interferes; ends Vaquer's 77-day reign", title="NXT Women's Championship"),
    dict(result="W", date="2025-06-10", promo="WWE",
         event="NXT", opponent="Lainey Reid",
         stip="Title defense", title="NXT Women's Championship"),
    dict(result="W", date="2025-07-13", promo="WWE",
         event="Evolution 2025", opponent="Jordynne Grace",
         stip="Title defense; Blake Monroe turns on Grace", title="NXT Women's Championship"),
    dict(result="W", date="2025-07-20", promo="TNA", landmark=True,
         event="TNA Slammiversary", opponent="Masha Slamovich",
         stip="Winner takes all; double champion", title="TNA Knockouts World Championship"),
    dict(result="W", date="2025-09-27", promo="WWE",
         event="NXT No Mercy", opponent="Lola Vice",
         stip="Title defense", title="NXT Women's Championship"),
    dict(result="L", date="2025-10-25", promo="WWE", landmark=True,
         event="NXT Halloween Havoc", opponent="Tatum Paxley",
         stip="The 151-day reign ends", title="NXT Women's Championship"),
    dict(result="W", date="2025-11-18", promo="WWE", landmark=True,
         event="NXT Gold Rush", opponent="Tatum Paxley",
         stip="Izzi Dame turns on Paxley; second reign", title="NXT Women's Championship"),
    # ---- Main roster
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble 2026", opponent="Women's Royal Rumble field",
         stip="Entrant No. 24; eliminates Kelani Jordan, eliminated by Sol Ruca", title=""),
    dict(result="L", date="2026-04-14", promo="WWE",
         event="NXT Revenge Night 1", opponent="Lola Vice",
         stip="Rematch for the title she had just lost", title="NXT Women's Championship"),
    dict(result="L", date="2026-04-24", promo="WWE",
         event="SmackDown", opponent="Rhea Ripley",
         stip="DQ when Henley and Reid attack Ripley; first night on SmackDown", title=""),
    dict(result="W", date="2026-08-01", promo="WWE", type="tag",
         event="SummerSlam 2026 Night 1", opponent="The Bella Twins & Paige",
         stip="Fatal Influence six-woman tag", title=""),
    dict(result="W", date="2026-08-14", promo="WWE", landmark=True,
         event="SmackDown", opponent="Tiffany Stratton",
         stip="Rolling Encore ends Stratton's 112-day reign",
         title="WWE Women's United States Championship"),
    dict(result="W", date="2026-08-28", promo="WWE",
         event="SmackDown", opponent="Paige",
         stip="Title defense; roll-up after Henley and Reid distract Paige",
         title="WWE Women's United States Championship"),
    dict(result="W", date="2026-09-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Alexa Bliss & Jade Cargill",
         stip="Money in the Bank qualifier; pins Bliss", title=""),
    dict(result="L", date="2026-10-10", promo="WWE", type="tag",
         event="Money in the Bank 2026", opponent="Women's ladder match field",
         stip="Tiffany Stratton wins the briefcase", title=""),
    dict(result="L", date="2026-11-28", promo="WWE", landmark=True, type="tag",
         event="Survivor Series: WarGames, Houston", opponent="Team Flair",
         stip="Women's WarGames for Team Cargill; her Rolling Encore hits Cargill by mistake", title=""),
]

DATA = dict(
    slug="jacy-jayne",
    name="Jacy Jayne",
    realname="Taylor Grado",
    epithet="Fatal Influence Leader",
    hook="Record & Titles",
    art="jacy-jayne",

    meta_desc=("Jacy Jayne: Toxic Attraction's two-time NXT Women's Tag champion with Gigi Dolin, "
               "two-time NXT Women's Champion, TNA Knockouts World Champion, Fatal Influence leader "
               "and, since August 14, 2026, WWE Women's United States Champion. Sourced record."),
    og_desc=("Two NXT tag reigns, two NXT Women's reigns, a TNA Knockouts title and the Women's US "
             "title on SmackDown. Sourced record, titles and timeline."),
    tw_desc="Jacy Jayne: Women's US Champion, 2x NXT Women's champ, ex-TNA Knockouts champ, Fatal Influence leader.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2018",
    height_imp="5&#8242;6&#8243;",
    weight_lb="114",
    world_titles="0",
    vitals_tagline="Jersey City, New Jersey",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="US", title="Jayne wins the Women's US title", sub="SmackDown, August 14, 2026",
             tag="Read", href="https://www.wwe.com/shows/smackdown/2026-08-14"),
        dict(ic="WG", title="Survivor Series: WarGames 2026", sub="Team Cargill, November 28, 2026",
             tag="Read", href="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
        dict(ic="NT", title="NXT Women's Tag title history", sub="Toxic Attraction's two reigns",
             tag="Read", href="https://www.wwe.com/titlehistory/nxt-womens-tag-team-championship"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Jacy_Jayne"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Avery Taylor &middot; Toxic Attraction &middot; Fatal Influence",
    hero_tag="Jersey City, New Jersey &middot; <em>Independents &middot; NXT &middot; TNA &middot; SmackDown &middot; 2018&ndash;present</em>",
    now_label="NOW",
    now_bold="SmackDown, WWE Women's United States Champion",
    now_tail=(" &middot; 108 days into the reign on November 30, 2026, two nights after Team "
              "Cargill lost women's WarGames"),
    hstats=[
        dict(value="2",   x=True,  label="NXT Women's reigns"),
        dict(value="2",   x=True,  label="NXT Women's Tag reigns"),
        dict(value="1",   x=True,  label="TNA Knockouts reign"),
        dict(value="108", x=False, label="Days as US champ, Nov. 30"),
    ],
    ghost_link="From Avery Taylor in Florida to Women's US Champion on SmackDown",
    vlabel="Est. 2018 &middot; Jersey City, NJ",
    mono="JJ",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Jacy Jayne</b> has won gold in every stop of her WWE run. She held the NXT Women's Tag "
        "Team Championship twice with Gigi Dolin in Toxic Attraction and the NXT Women's "
        "Championship twice as leader of Fatal Influence. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">108</span>'
        '<span class="pull-cap">days as WWE Women&rsquo;s United States Champion on November 30, 2026</span></span>'
        "On August 14, 2026 she pinned Tiffany Stratton with the Rolling Encore to win the WWE "
        "Women's United States Championship on SmackDown. WWE.com still lists her as champion after "
        "Survivor Series on November 28.",

        "She was born Taylor Grado on June 2, 1996, in New Jersey. She started training at World "
        "Wrestling Academy in New Port Richey, Florida, in 2017, under Jay Lethal and Matt Sydal. "
        "She debuted as Avery Taylor on May 30, 2018 and won the ACW Women's title twice. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">158</span>'
        '<span class="pull-cap">days, the first Toxic Attraction tag reign, October 2021 to April 2022</span></span>'
        "WWE announced her signing on February 24, 2021. With Dolin she won the NXT Women's Tag "
        "titles at Halloween Havoc on October 26, 2021 and held them 158 days.",

        "Two points the short version gets wrong. First, her NXT Women's title wins were not clean "
        "breaks. Fatal Influence helped her beat Stephanie Vaquer in May 2025, and Izzi Dame's turn "
        "on Tatum Paxley handed her the second reign in November 2025. Second, she was a double "
        "champion across companies. She won TNA's Knockouts World Championship at Slammiversary on "
        "July 20, 2025 while holding the NXT title.",

        "She turned on Dolin in February 2023, mentored Thea Hail at Chase University, then turned "
        "on Hail and formed Fatal Influence with Fallon Henley in July 2024. Lola Vice ended her "
        "second NXT reign at Stand &amp; Deliver 2026. Fatal Influence moved to SmackDown on April "
        "24, 2026. She retained the US title against Paige on August 28 and was in the Money in the "
        "Bank ladder match on October 10.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "TNA"],
        promo_labels={"WWE": "WWE &amp; NXT", "TNA": "TNA"},
        stats=[
            ("2&times;", "NXT Women's"),
            ("2&times;", "NXT Women's Tag"),
            ("1&times;", "TNA Knockouts"),
            ("1&times;", "Women's US"),
            ("2&times;", "ACW Women's"),
            ("2026", "SmackDown"),
        ],
        lead=("Thirty-two documented bouts. This is a highlight set, not a career count: her debut, "
              "every title change she was part of, title defenses, the Dolin feud and the 2026 "
              "SmackDown run. Only bouts with a sourced date and opponent are listed. No career "
              "win-loss total is published because none was verified. Filter by match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("288", "Days as NXT Women's champ"),
            ("249", "Days as NXT Women's Tag champ"),
            ("36", "Days as Knockouts champ"),
            ("108", "Days as US champ, Nov. 30"),
        ],
        lead=("Every title she has held in WWE and TNA. Reign lengths are computed from sourced dates "
              "and match Wikipedia, except where the end date had to be computed."),
        rows=[
            dict(ic="US", name="WWE Women's United States Championship", count="1",
                 sub="Won from Tiffany Stratton on SmackDown, August 14, 2026 &middot; retained against "
                     "Paige on August 28 &middot; reigning, 108 days on November 30, 2026"),
            dict(ic="N", name="NXT Women's Championship", count="2",
                 sub="May 27 &ndash; October 25, 2025 (<b>151 days</b>), from Stephanie Vaquer, lost to "
                     "Tatum Paxley at Halloween Havoc &middot; November 18, 2025 to Stand &amp; Deliver "
                     "2026 (<b>137 days</b>), from Paxley at Gold Rush, lost to Lola Vice in a triple threat"),
            dict(ic="NT", name="NXT Women's Tag Team Championship", count="2",
                 sub="Both with Gigi Dolin &middot; October 26, 2021 &ndash; April 2, 2022, from a ladder "
                     "triple threat, lost to Dakota Kai and Raquel Gonz&aacute;lez, 158 days &middot; "
                     "April 5 &ndash; July 5, 2022, lost to Cora Jade and Roxanne Perez, 91 days"),
            dict(ic="K", name="TNA Knockouts World Championship", count="1",
                 sub="Won from Masha Slamovich at Slammiversary, July 20, 2025, title for title &middot; "
                     "lost to Ash by Elegance at Heatwave, August 2025, 36 days"),
            dict(ic="A", name="ACW Women's Championship", count="2",
                 sub="American Combat Wrestling, as Avery Taylor"),
            dict(ic="X", name="WXW Women's Championship", count="1",
                 sub="World Xtreme Wrestling, as Avery Taylor"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Partners",
        lead="Three groups in five years, and the one she leads now.",
        cards=[
            dict(era="NXT &middot; 2021&ndash;2023",
                 name="Toxic Attraction",
                 members="Mandy Rose, Gigi Dolin, Jacy Jayne",
                 desc="Rose's heel trio. Jayne and Dolin held the NXT Women's Tag titles twice. After "
                      "Rose's release in December 2022 they were a tag team until Jayne turned on Dolin "
                      "on February 7, 2023."),
            dict(era="NXT &middot; 2023&ndash;2024",
                 name="Chase University",
                 members="Thea Hail, Riley Osborne, Jacy Jayne",
                 desc="She joined as Hail's mentor after beating her in August 2023. Hail disavowed her "
                      "in March 2024, and Jayne turned on the group a week later."),
            dict(era="NXT &middot; SmackDown &middot; 2024&ndash;present",
                 name="Fatal Influence",
                 members="Jacy Jayne, Fallon Henley, Lainey Reid (Jazmyn Nyx before Reid)",
                 desc="Formed July 9, 2024 and named August 20. They helped Henley win the North "
                      "American title, helped Jayne win the NXT title, and took the WWE Women's Tag "
                      "titles on July 18, 2026."),
            dict(era="SmackDown &middot; 2026",
                 name="Team Cargill",
                 members="Jade Cargill, Michin, Jacy Jayne, Fallon Henley, Lainey Reid",
                 desc="The women's WarGames team at Survivor Series 2026. Her misfired Rolling Encore "
                      "on Cargill split the team, and Team Flair won."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two ring names: <b>Avery Taylor</b> on the independents and <b>Jacy Jayne</b> in WWE.",
        cards=[
            dict(mono="AT", era="Independents &middot; 2018&ndash;2021", name="Avery Taylor",
                 desc="Debuted May 30, 2018 in American Combat Wrestling. Also worked Shine, Evolve, "
                      "Full Impact Pro and WXW, and won three women's titles."),
            dict(mono="JJ", era="NXT &middot; 2021&ndash;2023", name="Toxic Attraction",
                 desc="A heel in Mandy Rose's group, then the one who broke it up by turning on Dolin."),
            dict(mono="JJ", era="NXT &middot; 2023&ndash;2024", name="The mentor",
                 desc="A face for the first time, guiding Thea Hail at Chase University, until she "
                      "turned on the group."),
            dict(mono="JJ", era="NXT &middot; SmackDown &middot; 2024&ndash;present", name="Fatal Influence",
                 desc="Leader of the trio. Two NXT Women's reigns, a TNA Knockouts reign and the "
                      "Women's US title."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Florida wrestling school to titles in NXT, TNA and SmackDown.",
        rows=[
            dict(year="2017", title="Training",
                 desc="Starts at World Wrestling Academy in New Port Richey, Florida."),
            dict(year="2018", title="Avery Taylor",
                 desc="Debuts in American Combat Wrestling on May 30. Wins the ACW Women's title twice "
                      "and the WXW Women's title once."),
            dict(year="2021", title="WWE and the first tag reign",
                 desc="Signing announced February 24. Debuts as Jacy Jayne on July 20. Joins Toxic "
                      "Attraction and wins the NXT Women's Tag titles with Gigi Dolin on October 26."),
            dict(year="2022", title="Second tag reign",
                 desc="Loses the titles April 2 and wins them back April 5. Loses them to Cora Jade and "
                      "Roxanne Perez on July 5. Mandy Rose is released in December."),
            dict(year="2023", title="The Dolin split and Chase U",
                 desc="Turns on Dolin on February 7 and loses a Weaponized Steel Cage match to her on May "
                      "30. Beats Thea Hail on August 15 and joins Chase University."),
            dict(year="2024", title="Fatal Influence",
                 desc="Turns on Chase U in March. Breaks her nose against Hail on April 30. Forms Fatal "
                      "Influence on July 9."),
            dict(year="2025", title="NXT and TNA champion",
                 desc="Debuts in TNA in March. Beats Stephanie Vaquer for the NXT Women's title on May 27. "
                      "Wins TNA's Knockouts title on July 20 and loses it in August. Loses the NXT title "
                      "to Tatum Paxley October 25 and wins it back November 18."),
            dict(year="2026", title="SmackDown and the US title",
                 desc="Enters the Royal Rumble at No. 24. Loses the NXT title to Lola Vice at Stand &amp; "
                      "Deliver. Moves to SmackDown April 24. Beats Tiffany Stratton for the Women's US "
                      "title August 14. Loses the Money in the Bank ladder match October 10 and women's "
                      "WarGames November 28."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners and opponents who shaped her record.",
        cards=[
            dict(name="Gigi Dolin",
                 desc="Her partner for both NXT Women's Tag reigns. Jayne turned on her in February 2023. "
                      "Dolin won two of their three cited singles matches, including the steel cage."),
            dict(name="Tatum Paxley",
                 desc="Took the NXT Women's title from Jayne at Halloween Havoc 2025 and lost it back 24 "
                      "days later. Paxley hit her with a fire extinguisher at WarGames 2026."),
            dict(name="Stephanie Vaquer",
                 desc="Jayne ended Vaquer's 77-day NXT title reign on May 27, 2025. Vaquer won women's "
                      "WarGames against Jayne's team in 2026."),
            dict(name="Thea Hail",
                 desc="Her Chase University student, then her opponent. Hail broke Jayne's nose in their "
                      "April 2024 match."),
            dict(name="Tiffany Stratton",
                 desc="Jayne pinned her for the Women's US title on August 14, 2026. Stratton won the "
                      "Money in the Bank ladder match Jayne was in."),
            dict(name="Lola Vice",
                 desc="Lost to Jayne at No Mercy 2025. Took the NXT title from her at Stand &amp; Deliver "
                      "2026 and beat her again in the rematch."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2023", title="WWE 2K23", kind="Game",
                 desc="Her first appearance as a playable character."),
            dict(when="2024", title="WWE 2K24", kind="Game", desc="Appears again."),
            dict(when="2025", title="WWE 2K25", kind="Game", desc="Appears again."),
            dict(when="2026", title="WWE 2K26", kind="Game", desc="Appears again."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and records, stated the way the sources state them.",
        stats=[
            ("6", "Title reigns in WWE and TNA"),
            ("2", "Belts at once, July 2025"),
            ("49", "PWI Women's 150, 2022"),
        ],
        rows=[
            dict(name="NXT and TNA double champion",
                 sub="Held the NXT Women's and TNA Knockouts World titles together from July 20, 2025."),
            dict(name="Two NXT Women's Championship reigns",
                 sub="151 days in 2025, then 137 days into 2026."),
            dict(name="Two NXT Women's Tag Team reigns",
                 sub="Both with Gigi Dolin, 2021 and 2022."),
            dict(name="WWE Women's United States Champion",
                 sub="From August 14, 2026, her first main-roster title."),
            dict(name="PWI Women's 150",
                 sub="No. 49 in 2022. No. 14 in the 2022 PWI Tag Team 100 with Toxic Attraction."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures from Wikipedia. The second NXT reign's end date is computed from its "
                  "137-day length."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jacy_Jayne"),
        dict(k="WWE.com", v="SmackDown, August 14, 2026", href="https://www.wwe.com/shows/smackdown/2026-08-14"),
        dict(k="TJR Wrestling", v="Stratton's US title reign ends",
             href="https://tjrwrestling.net/news/breaking-tiffany-strattons-wwe-womens-u-s-title-reign-ends-on-smackdown/"),
        dict(k="WWE.com", v="SmackDown, August 28, 2026", href="https://www.wwe.com/shows/smackdown/2026-08-28"),
        dict(k="Fightful", v="SmackDown results, September 18, 2026",
             href="https://www.fightful.com/wrestling/wwe-smackdown-results-9-18-2026-sami-zayn-appears-mitb-qualifiers-more/"),
        dict(k="Wrestling Inc", v="Money in the Bank 2026 results",
             href="https://www.wrestlinginc.com/2281848/wwe-money-in-the-bank-2026-results/"),
        dict(k="WWE.com", v="Survivor Series: WarGames 2026 results",
             href="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
        dict(k="WWE.com", v="NXT Women's Tag Team Championship history",
             href="https://www.wwe.com/titlehistory/nxt-womens-tag-team-championship"),
        dict(k="POST Wrestling", v="Fatal Influence win the tag titles, July 18, 2026",
             href="https://www.postwrestling.com/2026/07/18/fatal-influence-wins-wwe-womens-tag-team-championships-at-saturday-nights-main-event/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Jacy Jayne the Women's United States Champion?",
            a="Yes. She beat Tiffany Stratton for it on SmackDown on August 14, 2026 and retained against "
              "Paige on August 28. WWE.com lists her as champion after Survivor Series on November 28, 2026.",
            q_ld="Is Jacy Jayne the WWE Women's United States Champion?",
            a_ld="Yes. Jacy Jayne won the WWE Women's United States Championship from Tiffany Stratton on "
                 "SmackDown on August 14, 2026 and held it as of November 30, 2026."),
        dict(
            q="How many times was Jacy Jayne NXT Women's Champion?",
            a="Twice. She beat Stephanie Vaquer on May 27, 2025 and held it 151 days until Tatum Paxley "
              "beat her. She won it back from Paxley on November 18, 2025 and lost it to Lola Vice at "
              "Stand &amp; Deliver 2026 after 137 days.",
            q_ld="How many times has Jacy Jayne been NXT Women's Champion?",
            a_ld="Jacy Jayne has been NXT Women's Champion twice, for 151 days in 2025 and 137 days from "
                 "November 18, 2025 into 2026."),
        dict(
            q="Who was in Toxic Attraction?",
            a="Mandy Rose, Gigi Dolin and Jacy Jayne. Jayne and Dolin held the NXT Women's Tag Team "
              "Championship twice. Jayne broke up the team by turning on Dolin on February 7, 2023.",
            q_ld="Who were the members of Toxic Attraction?",
            a_ld="Toxic Attraction was Mandy Rose, Gigi Dolin and Jacy Jayne. Dolin and Jayne were "
                 "two-time NXT Women's Tag Team Champions."),
        dict(
            q="Who is in Fatal Influence?",
            a="Jacy Jayne, Fallon Henley and Lainey Reid. Jazmyn Nyx was the third member before Reid. "
              "The group formed on July 9, 2024 and moved to SmackDown on April 24, 2026.",
            q_ld="Who are the members of Fatal Influence?",
            a_ld="Fatal Influence is Jacy Jayne, Fallon Henley and Lainey Reid. Jazmyn Nyx was an earlier "
                 "member. The group formed in NXT in July 2024."),
        dict(
            q="Was Jacy Jayne TNA Knockouts World Champion?",
            a="Yes. She beat Masha Slamovich in a title-for-title match at Slammiversary on July 20, 2025 "
              "while holding the NXT Women's title. Ash by Elegance beat her for it at Heatwave in August "
              "2025, after 36 days.",
            q_ld="Did Jacy Jayne hold the TNA Knockouts World Championship?",
            a_ld="Yes. Jacy Jayne won the TNA Knockouts World Championship from Masha Slamovich at "
                 "Slammiversary on July 20, 2025 and held it for 36 days."),
        dict(
            q="What is Jacy Jayne's real name?",
            a="Taylor Grado. She was born June 2, 1996, in New Jersey, and wrestled as Avery Taylor on the "
              "independents from 2018.",
            q_ld="What is Jacy Jayne's real name?",
            a_ld="Jacy Jayne's real name is Taylor Grado. She was born on June 2, 1996 in New Jersey."),
        dict(
            q="Who trained Jacy Jayne?",
            a="Jay Lethal and Matt Sydal, at World Wrestling Academy in New Port Richey, Florida, starting "
              "in 2017. She later trained at the WWE Performance Center.",
            q_ld="Who trained Jacy Jayne?",
            a_ld="Jacy Jayne was trained by Jay Lethal and Matt Sydal and at the WWE Performance Center."),
        dict(
            q="What is Jacy Jayne's finisher?",
            a="The Rolling Encore. She pinned Tiffany Stratton with it for the US title. At WarGames 2026 "
              "she hit her own captain, Jade Cargill, with it by mistake.",
            q_ld="What is Jacy Jayne's finishing move?",
            a_ld="Jacy Jayne's finishing move is the Rolling Encore."),
        dict(
            q="Was Jacy Jayne at Survivor Series 2026?",
            a="Yes. She started the women's WarGames match for Team Cargill on November 28, 2026 in "
              "Houston. Team Flair won when Stephanie Vaquer hit the Vaquer Inferno on Cargill.",
            q_ld="Did Jacy Jayne compete at Survivor Series: WarGames 2026?",
            a_ld="Yes. Jacy Jayne was on Team Cargill in the women's WarGames match at Survivor Series on "
                 "November 28, 2026. Team Flair won, according to WWE.com."),
        dict(
            q="How tall is Jacy Jayne?",
            a="She is billed at 5 feet 6 inches and 114 pounds, from Jersey City, New Jersey.",
            q_ld="How tall is Jacy Jayne?",
            a_ld="Jacy Jayne is billed at 5 ft 6 in (168 cm) and 114 lb (52 kg)."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Taylor Grado"),
        dict(label="Born", value="June 2, 1996", sub="New Jersey &middot; age 30"),
        dict(label="Height", value="5&#8242;6&#8243;", sub="168 cm (billed)"),
        dict(label="Weight", value="114 lb", sub="52 kg (billed)"),
        dict(label="Trained", value="2017", sub="Jay Lethal, Matt Sydal, World Wrestling Academy"),
        dict(label="Debut", value="May 30, 2018", sub="as Avery Taylor, ACW"),
        dict(label="WWE signing", value="February 24, 2021", sub="announced"),
        dict(label="Finisher", value="Rolling Encore"),
        dict(label="Status", value="Women's US Champion", sub="SmackDown &middot; Fatal Influence"),
        dict(label="Also known as", value="Avery Taylor"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1996-06-02",
    bornplace="New Jersey, United States",
    nationality="United States",
    height_cm=168,
    weight_kg=52,
    ld=dict(
        alternateName=["Taylor Grado", "Avery Taylor"],
        award=["WWE Women's United States Championship (1 reign, current as of November 2026)",
               "NXT Women's Championship (2 reigns)",
               "NXT Women's Tag Team Championship (2 reigns, with Gigi Dolin)",
               "TNA Knockouts World Championship (1 reign)",
               "ACW Women's Championship (2 reigns)",
               "WXW Women's Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "SmackDown", "TNA Wrestling"],
        description="Jacy Jayne, born Taylor Grado, is an American professional wrestler signed to WWE. "
                    "She is a two-time NXT Women's Champion, a two-time NXT Women's Tag Team Champion "
                    "with Gigi Dolin, a former TNA Knockouts World Champion and, from August 2026, the "
                    "WWE Women's United States Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Jacy_Jayne"],
    ),
)
