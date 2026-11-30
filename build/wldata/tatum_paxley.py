# -*- coding: utf-8 -*-
"""Tatum Paxley - dossier data.

Compiled November 30, 2026, from data/tatum-paxley.md (every fact there carries a URL).
New page, nothing harvested. She is a reigning WWE Women's Tag Team Champion with Alexa
Bliss (won back November 27, 2026) and was on the winning Team Flair at Survivor Series:
WarGames on November 28, 2026 (WWE.com; Vaquer's Wikipedia disagrees, flagged in the .md).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified.
  * No billed height or weight. Neither Wikipedia nor WWE.com lists them.
  * No social links. Not verified.
  * Record rows left out (prose only): the August 2, 2022 four-way, the October 2024
    casket match (date ambiguous), the January 7, 2025 six-person tag, Deadline 2025 and
    New Year's Evil 2026 against Izzi Dame (dates missing or conflicting), Stand &amp;
    Deliver 2026 (date not given), and the August 28, 2026 Michin match (result unverified).
  * world_titles="0". NXT titles are not counted as world titles.
"""

ROWS = [
    # ---- NXT
    dict(result="W", date="2022-02-15", promo="WWE", landmark=True, type="tag",
         event="NXT Level Up premiere", opponent="Fallon Henley & Kayla Inlay",
         stip="With Ivy Nile; in-ring debut", title=""),
    dict(result="L", date="2022-02-22", promo="WWE", type="tag",
         event="NXT", opponent="Kacy Catanzaro & Kayden Carter",
         stip="With Ivy Nile; Dusty Rhodes Tag Team Classic first round", title=""),
    dict(result="L", date="2023-04-04", promo="WWE",
         event="NXT", opponent="Ivy Nile",
         stip="Singles, after she abandoned Nile in March", title=""),
    dict(result="L", date="2024-03-05", promo="WWE", landmark=True, type="tag",
         event="NXT Roadblock", opponent="The Kabuki Warriors",
         stip="With Lyra Valkyria; Valkyria accidentally kicked her",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2024-04-23", promo="WWE", type="tag",
         event="NXT Spring Breakin' Week 1", opponent="Roxanne Perez & Lyra Valkyria",
         stip="Triple threat, Perez retains", title="NXT Women's Championship"),
    dict(result="L", date="2024-05-28", promo="WWE",
         event="NXT", opponent="Michin",
         stip="Ladder match qualifier", title=""),
    dict(result="L", date="2024-06-14", promo="TNA", landmark=True,
         event="TNA Against All Odds", opponent="Jordynne Grace",
         stip="TNA debut", title="TNA Knockouts World Championship"),
    dict(result="W", date="2024-09-03", promo="WWE",
         event="NXT", opponent="Rosemary",
         stip="Singles; Lyra Valkyria saves her after and they reunite", title=""),
    dict(result="L", date="2024-11-26", promo="WWE",
         event="NXT", opponent="Fallon Henley",
         stip="Title match", title="NXT Women's North American Championship"),
    dict(result="W", date="2025-04-17", promo="TNA", type="tag",
         event="TNA Impact", opponent="Heather by Elegance & Maggie Lee",
         stip="With Gigi Dolin; first TNA win", title=""),
    dict(result="L", date="2025-04-22", promo="WWE", type="tag",
         event="NXT", opponent="Liv Morgan & Raquel Rodriguez",
         stip="With Gigi Dolin, after winning a four-way for the shot",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2025-07-01", promo="WWE", landmark=True, type="tag",
         event="NXT", opponent="Zaria & Sol Ruca",
         stip="With Izzi Dame; the win puts her in The Culling", title=""),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution 2025", opponent="20-woman battle royal field",
         stip="Eliminated early by Nia Jax", title=""),
    dict(result="W", date="2025-07-22", promo="WWE", type="tag",
         event="NXT", opponent="Hank, Tank, Zaria & Sol Ruca",
         stip="The Culling's first match as a full stable", title=""),
    dict(result="L", date="2025-08-05", promo="WWE",
         event="NXT", opponent="Sol Ruca",
         stip="Title match", title="NXT Women's North American Championship"),
    dict(result="W", date="2025-10-14", promo="WWE", type="tag",
         event="NXT", opponent="Battle royal field",
         stip="Wins an NXT Women's title shot", title=""),
    dict(result="W", date="2025-10-25", promo="WWE", landmark=True,
         event="NXT Halloween Havoc", opponent="Jacy Jayne",
         stip="Singles; NXT Moment of the Year 2025", title="NXT Women's Championship"),
    dict(result="L", date="2025-11-18", promo="WWE", landmark=True,
         event="NXT Gold Rush", opponent="Jacy Jayne",
         stip="Izzi Dame turns on her; the 24-day reign ends", title="NXT Women's Championship"),
    dict(result="W", date="2026-03-07", promo="WWE", landmark=True,
         event="NXT Vengeance Day", opponent="Izzi Dame",
         stip="Singles", title="NXT Women's North American Championship"),
    dict(result="W", date="2026-03-17", promo="WWE",
         event="NXT", opponent="Izzi Dame",
         stip="Steel cage; Blake Monroe attacks her after", title="NXT Women's North American Championship"),
    dict(result="W", date="2026-04-21", promo="WWE",
         event="NXT Revenge Week 2", opponent="Blake Monroe",
         stip="Casket match", title=""),
    dict(result="L", date="2026-06-09", promo="WWE", landmark=True,
         event="NXT", opponent="Zaria",
         stip="The 94-day reign ends", title="NXT Women's North American Championship"),
    # ---- SmackDown
    dict(result="W", date="2026-10-09", promo="WWE", landmark=True, type="tag",
         event="SmackDown, Lafayette", opponent="Fallon Henley & Lainey Reid",
         stip="With Alexa Bliss for the injured Charlotte Flair; Cemetery Drive on Henley",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Michin & B-Fab",
         stip="With Alexa Bliss; Jade Cargill strikes her, Styles Clash; 14-day reign ends",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-11-27", promo="WWE", landmark=True, type="tag",
         event="SmackDown", opponent="Michin & B-Fab",
         stip="With Alexa Bliss; she sends B-Fab into the post, Bliss hits Sister Abigail",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-11-28", promo="WWE", landmark=True, type="tag",
         event="Survivor Series: WarGames, Houston", opponent="Team Cargill",
         stip="Women's WarGames for Team Flair; enters with a fire extinguisher", title=""),
]

DATA = dict(
    slug="tatum-paxley",
    name="Tatum Paxley",
    realname="Natalie Elizabeth Holland",
    epithet="The Outcast Champion",
    hook="Record & Titles",
    art="tatum-paxley",

    meta_desc=("Tatum Paxley: USA Powerlifting champion turned NXT outcast, NXT Women's Champion in "
               "2025, NXT Women's North American Champion in 2026, and a two-time WWE Women's Tag "
               "Team Champion with Alexa Bliss on SmackDown. Sourced record and titles."),
    og_desc=("NXT Women's Champion, NXT Women's North American Champion, two WWE Women's Tag reigns "
             "with Alexa Bliss in 2026. Sourced record, titles and timeline."),
    tw_desc="Tatum Paxley: NXT Women's and North American champion, now WWE Women's Tag champ with Alexa Bliss.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2022",
    world_titles="0",
    vitals_tagline="Dallas, Texas",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="SD", title="Paxley and Bliss win the tag titles back", sub="SmackDown, November 27, 2026",
             tag="Read", href="https://www.wwe.com/shows/smackdown/2026-11-27/results"),
        dict(ic="WG", title="Survivor Series: WarGames 2026", sub="Team Flair, November 28, 2026",
             tag="Read", href="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
        dict(ic="WW", title="WWE.com profile", sub="Superstar page",
             tag="Read", href="https://www.wwe.com/superstars/tatum-paxley"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Tatum_Paxley"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NXT &middot; The Culling &middot; SmackDown",
    hero_tag="Dallas, Texas &middot; <em>NXT &middot; TNA &middot; SmackDown &middot; 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="SmackDown, WWE Women's Tag Team Champion with Alexa Bliss",
    now_tail=(" &middot; won the titles back on November 27, 2026, and was on the winning "
              "Team Flair at WarGames the next night"),
    hstats=[
        dict(value="2",  x=True,  label="WWE Women's Tag reigns"),
        dict(value="2",  x=False, label="NXT women's singles titles"),
        dict(value="94", x=False, label="Day North American reign"),
        dict(value="2",  x=True,  label="USA Powerlifting titles"),
    ],
    ghost_link="From powerlifting meets to the NXT outcast to tag gold on SmackDown",
    vlabel="Est. 2022 &middot; Dallas, TX",
    mono="TP",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Tatum Paxley</b> is the NXT misfit who won both of the brand's women's singles titles "
        "and then took tag gold on SmackDown. WWE.com's own bio calls her the outcast, a wrestler "
        "who plays with dolls that look like her coworkers. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWE Women&rsquo;s Tag Team Champion with Alexa Bliss, October and November 2026</span></span>'
        "She beat Jacy Jayne for the NXT Women's Championship at Halloween Havoc on October 25, "
        "2025, and beat Izzi Dame for the NXT Women's North American Championship on March 7, 2026. "
        "She is the second woman, after Stephanie Vaquer, to hold both.",

        "She was born Natalie Elizabeth Holland on October 29, 1996, in Dallas, Texas. She won USA "
        "Powerlifting titles in 2019 and 2021 and signed with WWE in August 2021. Her first match "
        "was on the premiere of NXT Level Up on February 15, 2022, a tag win with Ivy Nile. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">24</span>'
        '<span class="pull-cap">days as NXT Women&rsquo;s Champion, the shortest reign in the title&rsquo;s history</span></span>'
        "Her NXT Women's title reign lasted 24 days. Jayne took it back at Gold Rush on November 18, "
        "2025, after her Culling stablemate Izzi Dame turned on her.",

        "Two things the short version leaves out. First, the Lyra Valkyria story was not one turn. "
        "Paxley stalked Valkyria, saved her, turned on her, and teamed with her again, from November "
        "2023 to September 2024. Second, her tag reigns came by accident. Bliss's regular partner, "
        "Charlotte Flair, was hurt in October 2026, and Paxley took her place.",

        "She debuted on SmackDown on August 7, 2026, helping Flair beat Jade Cargill. On October 9 "
        "she pinned Fallon Henley with Cemetery Drive to win the WWE Women's Tag Team Championship "
        "with Bliss. Michin and B-Fab took the belts on October 23. Paxley and Bliss won them back "
        "on November 27, 2026, and Team Flair won women's WarGames the next night.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "TNA"],
        promo_labels={"WWE": "WWE &amp; NXT", "TNA": "TNA"},
        stats=[
            ("2&times;", "WWE Women's Tag"),
            ("1&times;", "NXT Women's"),
            ("1&times;", "NXT Women's N.A."),
            ("2025", "Moment of the Year"),
            ("2022", "Level Up debut"),
            ("2026", "SmackDown debut"),
        ],
        lead=("Twenty-six documented bouts. This is a highlight set, not a career count: her debut, "
              "every title change she was part of, title challenges, TNA appearances and the 2026 "
              "SmackDown run. Only bouts with a sourced date and opponent are listed. No career "
              "win-loss total is published because none was verified. Filter by match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWE Women's Tag reigns"),
            ("24", "Days as NXT Women's champ"),
            ("94", "Days as N.A. champ"),
            ("2nd", "Woman with both NXT titles"),
        ],
        lead=("Every title she has held. Reign lengths are computed from sourced dates and match "
              "Wikipedia's tables."),
        rows=[
            dict(ic="T", name="WWE Women's Tag Team Championship", count="2",
                 sub="Both with Alexa Bliss &middot; October 9, 2026, from Fallon Henley and Lainey "
                     "Reid on SmackDown, lost to Michin and B-Fab October 23, 14 days &middot; "
                     "November 27, 2026, from Michin and B-Fab, reigning"),
            dict(ic="N", name="NXT Women's Championship", count="1",
                 sub="October 25 &ndash; November 18, 2025 (<b>24 days</b>, the shortest reign) "
                     "&middot; won from Jacy Jayne at Halloween Havoc &middot; lost to Jayne at Gold Rush"),
            dict(ic="NA", name="NXT Women's North American Championship", count="1",
                 sub="March 7 &ndash; June 9, 2026 (<b>94 days</b>) &middot; won from Izzi Dame at "
                     "Vengeance Day &middot; retained in a cage against Dame and against Blake Monroe "
                     "&middot; lost to Zaria on NXT"),
            dict(ic="M", name="NXT Year-End Award", count="2025",
                 sub="Moment of the Year, for winning the NXT Women's Championship at Halloween Havoc"),
            dict(ic="P", name="USA Powerlifting", count="2&times;",
                 sub="USAPL champion in 2019 and 2021, before WWE"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Partners",
        lead="Partners, a stable that turned on her, and the SmackDown trio she joined.",
        cards=[
            dict(era="NXT &middot; 2022&ndash;2023",
                 name="Paxley and Ivy Nile",
                 members="Tatum Paxley, Ivy Nile",
                 desc="Her first partner. They won on the first Level Up and lost in the 2022 Dusty "
                      "Classic. Paxley walked out on Nile in March 2023 and lost to her in April."),
            dict(era="NXT &middot; 2023&ndash;2024",
                 name="Paxley and Lyra Valkyria",
                 members="Tatum Paxley, Lyra Valkyria",
                 desc="Stalker, then ally. They challenged The Kabuki Warriors for the WWE Women's "
                      "Tag titles at Roadblock 2024. Paxley turned on her in April and they reunited "
                      "in September."),
            dict(era="NXT &middot; 2025",
                 name="The Culling",
                 members="Shawn Spears, Izzi Dame, Brooks Jensen, Niko Vance, Tatum Paxley",
                 desc="She joined on July 1, 2025 after a tag win with Dame. WWE.com credits the group "
                      "with her NXT title win. Dame turned on her at Gold Rush and she was thrown out."),
            dict(era="SmackDown &middot; 2026&ndash;present",
                 name="With Charlotte Flair and Alexa Bliss",
                 members="Charlotte Flair, Alexa Bliss, Tatum Paxley",
                 desc="She arrived on August 7, 2026 to help Flair. With Bliss she has won the WWE "
                      "Women's Tag titles twice. All three were on Team Flair at WarGames."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name, <b>Tatum Paxley</b>, and four turns of character.",
        cards=[
            dict(mono="TP", era="NXT &middot; 2022&ndash;2023", name="The rookie",
                 desc="A tag wrestler beside Ivy Nile. She turned heel by leaving Nile mid-match."),
            dict(mono="TP", era="NXT &middot; 2023&ndash;2024", name="The stalker",
                 desc="Returned in November 2023 fixated on Lyra Valkyria. WWE.com says she plays with "
                      "dolls that look like NXT Superstars. Valkyria calls her Tater."),
            dict(mono="TP", era="NXT &middot; 2025", name="The Culling",
                 desc="A heel again in Shawn Spears's group. She won the NXT Women's title as a member "
                      "and was exiled after losing it."),
            dict(mono="TP", era="NXT &middot; SmackDown &middot; 2026", name="The outcast champion",
                 desc="North American Champion in NXT, then a fan favorite on SmackDown beside "
                      "Charlotte Flair and Alexa Bliss."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From powerlifting to two NXT singles titles and tag gold on SmackDown.",
        rows=[
            dict(year="2019", title="Powerlifting",
                 desc="Wins a USA Powerlifting title. She wins another in 2021."),
            dict(year="2021", title="WWE contract",
                 desc="Signs with WWE in August after physical tests and reports to the Performance Center."),
            dict(year="2022", title="Debut",
                 desc="Beats Fallon Henley and Kayla Inlay with Ivy Nile on the first NXT Level Up, "
                      "February 15. Loses in the Dusty Classic a week later."),
            dict(year="2023", title="Turn and return",
                 desc="Abandons Nile on March 14 and loses to her April 4. Returns November 28 fixated "
                      "on Lyra Valkyria."),
            dict(year="2024", title="Valkyria and TNA",
                 desc="Challenges for the WWE Women's Tag titles with Valkyria at Roadblock, March 5. "
                      "Turns on her April 9. Loses a TNA Knockouts title match to Jordynne Grace on "
                      "June 14. Reunites with Valkyria September 3."),
            dict(year="2025", title="The Culling and the NXT title",
                 desc="Loses a WWE Women's Tag title shot with Gigi Dolin on April 22. Joins The Culling "
                      "on July 1. Beats Jacy Jayne for the NXT Women's Championship on October 25 and "
                      "loses it back on November 18 when Izzi Dame turns on her."),
            dict(year="2026", title="North American Champion, then SmackDown",
                 desc="Beats Dame for the North American title on March 7 and loses it to Zaria on "
                      "June 9. Debuts on SmackDown August 7. Wins the WWE Women's Tag titles with Alexa "
                      "Bliss on October 9, loses them October 23, wins them back November 27, and wins "
                      "WarGames with Team Flair on November 28."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners and opponents who shaped her record.",
        cards=[
            dict(name="Lyra Valkyria",
                 desc="The center of her 2023 and 2024 story. Paxley stalked her, saved her, turned on "
                      "her and teamed with her again."),
            dict(name="Jacy Jayne",
                 desc="Paxley took the NXT Women's title from her at Halloween Havoc 2025. Jayne took it "
                      "back 24 days later. They were on opposite sides of WarGames in 2026."),
            dict(name="Izzi Dame",
                 desc="Brought her into The Culling in July 2025 and turned on her at Gold Rush. Paxley "
                      "took the North American title from her on March 7, 2026 and beat her again in a cage."),
            dict(name="Michin",
                 desc="Beat her in a 2024 ladder qualifier. With B-Fab she took the tag titles from "
                      "Paxley and Bliss on October 23, 2026 and lost them back on November 27."),
            dict(name="Jade Cargill",
                 desc="Paxley's SmackDown debut cost Cargill a match with Charlotte Flair. Cargill struck "
                      "her to cost her the tag titles in October 2026. She led the team Paxley beat at WarGames."),
            dict(name="Zaria",
                 desc="Lost to Paxley and Dame in July 2025. Ended Paxley's 94-day North American reign "
                      "on June 9, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2022", title="NXT Level Up", kind="TV",
                 desc="Her in-ring debut aired on the show's first episode, February 15, 2022."),
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="Her video game debut as a playable character."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="Appears again in the next edition."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and records, stated the way the sources state them.",
        stats=[
            ("2nd", "Woman with both NXT titles"),
            ("24", "Day NXT reign, the shortest"),
            ("2", "WWE tag reigns in 2026"),
        ],
        rows=[
            dict(name="Both NXT women's singles titles",
                 sub="The second woman after Stephanie Vaquer to hold the NXT Women's and North American titles."),
            dict(name="Shortest NXT Women's Championship reign",
                 sub="24 days, October 25 to November 18, 2025, per Wikipedia."),
            dict(name="First women's casket match in WWE",
                 sub="Won over Wendy Choo in October 2024, per Wikipedia."),
            dict(name="NXT Moment of the Year 2025",
                 sub="For the Halloween Havoc title win over Jacy Jayne."),
            dict(name="Two WWE Women's Tag reigns with Alexa Bliss",
                 sub="October 9, 2026, and again on November 27, 2026."),
            dict(name="PWI Women's 250",
                 sub="No. 141 in 2024."),
        ],
        footnote=("No career win-loss total is published. None was verified. No billed height or "
                  "weight is printed because no opened source lists one. Reign lengths are computed "
                  "from sourced dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tatum_Paxley"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/tatum-paxley"),
        dict(k="WWE.com", v="SmackDown results, November 27, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-11-27/results"),
        dict(k="WWE.com", v="Survivor Series: WarGames 2026 results",
             href="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
        dict(k="WWE.com", v="SmackDown results, October 23, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-10-23/results"),
        dict(k="Sacnilk", v="New champions crowned on SmackDown, October 9, 2026",
             href="https://www.sacnilk.com/news/new-champions-crowned-on-wwe-smackdown-october-9-2026"),
        dict(k="Wrestling Inc", v="Main roster debut, August 7, 2026",
             href="https://www.wrestlinginc.com/2232967/wwe-smackdown-tatum-paxley-debuts-main-roster-charlotte-flair-main-event/"),
        dict(k="F4W", v="Zaria wins the North American title, June 2026",
             href="https://www.f4wonline.com/news/nxt/zaria-wins-wwe-nxt-womens-north-american-championship/"),
        dict(k="Wikipedia", v="NXT Women's North American Championship history",
             href="https://en.wikipedia.org/wiki/NXT_Women%27s_North_American_Championship"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Tatum Paxley a champion right now?",
            a="Yes. She and Alexa Bliss won the WWE Women's Tag Team Championship back from Michin and "
              "B-Fab on SmackDown on November 27, 2026. It is their second reign together.",
            q_ld="Is Tatum Paxley a WWE champion?",
            a_ld="Yes. Tatum Paxley and Alexa Bliss won the WWE Women's Tag Team Championship from Michin "
                 "and B-Fab on SmackDown on November 27, 2026, their second reign together."),
        dict(
            q="How many times has Tatum Paxley held the WWE Women's Tag Team Championship?",
            a="Twice, both with Alexa Bliss. They won it from Fallon Henley and Lainey Reid on October 9, "
              "2026, lost it to Michin and B-Fab on October 23, and won it back on November 27.",
            q_ld="How many times has Tatum Paxley been WWE Women's Tag Team Champion?",
            a_ld="Tatum Paxley has been WWE Women's Tag Team Champion twice, both times with Alexa Bliss, "
                 "in October 2026 and from November 27, 2026."),
        dict(
            q="Was Tatum Paxley NXT Women's Champion?",
            a="Yes, once. She beat Jacy Jayne at Halloween Havoc on October 25, 2025 and lost the title "
              "back to Jayne at Gold Rush on November 18, 2025. The 24-day reign is the shortest in the "
              "title's history.",
            q_ld="Was Tatum Paxley NXT Women's Champion?",
            a_ld="Yes. Tatum Paxley won the NXT Women's Championship from Jacy Jayne on October 25, 2025 "
                 "and lost it back to Jayne on November 18, 2025, a 24-day reign."),
        dict(
            q="Was Tatum Paxley NXT Women's North American Champion?",
            a="Yes. She beat Izzi Dame at Vengeance Day on March 7, 2026 and held the title 94 days, until "
              "Zaria beat her on NXT on June 9, 2026.",
            q_ld="Was Tatum Paxley NXT Women's North American Champion?",
            a_ld="Yes. Tatum Paxley held the NXT Women's North American Championship from March 7 to June "
                 "9, 2026, a reign of 94 days."),
        dict(
            q="Why did Izzi Dame turn on Tatum Paxley?",
            a="Dame turned on her during the NXT Women's title rematch with Jacy Jayne at Gold Rush on "
              "November 18, 2025. Paxley lost the title and was thrown out of The Culling. She took the "
              "North American title from Dame four months later.",
            q_ld="When did Izzi Dame turn on Tatum Paxley?",
            a_ld="Izzi Dame turned on Tatum Paxley at NXT Gold Rush on November 18, 2025, costing her the "
                 "NXT Women's Championship and ending her time in The Culling."),
        dict(
            q="When did Tatum Paxley debut on SmackDown?",
            a="On August 7, 2026. She and the returning Alexa Bliss helped Charlotte Flair beat Jade "
              "Cargill, and Paxley dove off the top rope to the floor.",
            q_ld="When did Tatum Paxley join the WWE main roster?",
            a_ld="Tatum Paxley debuted on the WWE main roster on the August 7, 2026 episode of SmackDown, "
                 "helping Charlotte Flair beat Jade Cargill."),
        dict(
            q="What is Tatum Paxley's real name?",
            a="Natalie Elizabeth Holland. She was born October 29, 1996, in Dallas, Texas, and her married "
              "name is Beidelschies.",
            q_ld="What is Tatum Paxley's real name?",
            a_ld="Tatum Paxley's real name is Natalie Elizabeth Holland. She was born on October 29, 1996 "
                 "in Dallas, Texas."),
        dict(
            q="Who is Tatum Paxley married to?",
            a="Javier Bernal, a wrestler whose real name is Randy Jos&eacute; Beidelschies. They were "
              "engaged in September 2023 and married on September 28, 2024.",
            q_ld="Who is Tatum Paxley's husband?",
            a_ld="Tatum Paxley married wrestler Javier Bernal (Randy Jose Beidelschies) on September 28, 2024."),
        dict(
            q="What is Tatum Paxley's finisher?",
            a="Cemetery Drive. She pinned Fallon Henley with it to win the WWE Women's Tag titles on "
              "October 9, 2026.",
            q_ld="What is Tatum Paxley's finishing move?",
            a_ld="Tatum Paxley's finishing move is the Cemetery Drive."),
        dict(
            q="Did Tatum Paxley do sports before wrestling?",
            a="Yes. She was a two-time USA Powerlifting champion, in 2019 and 2021, and has a cheerleading "
              "background.",
            q_ld="What sport did Tatum Paxley compete in before WWE?",
            a_ld="Tatum Paxley was a two-time USA Powerlifting (USAPL) champion, in 2019 and 2021, before "
                 "signing with WWE in 2021."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Natalie Elizabeth Holland"),
        dict(label="Born", value="October 29, 1996", sub="Dallas, Texas &middot; age 30"),
        dict(label="Billed from", value="Dallas, Texas", sub="WWE.com"),
        dict(label="Trained", value="WWE Performance Center", sub="signed August 2021"),
        dict(label="Debut", value="February 15, 2022", sub="NXT Level Up premiere"),
        dict(label="Finisher", value="Cemetery Drive"),
        dict(label="Spouse", value="Javier Bernal", sub="married September 28, 2024"),
        dict(label="Before WWE", value="Powerlifting", sub="USAPL champion 2019, 2021"),
        dict(label="Status", value="WWE Women's Tag Champion", sub="SmackDown &middot; with Alexa Bliss"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1996-10-29",
    bornplace="Dallas, Texas, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Natalie Holland"],
        award=["WWE Women's Tag Team Championship (2 reigns, with Alexa Bliss, current as of November 2026)",
               "NXT Women's Championship (1 reign)",
               "NXT Women's North American Championship (1 reign)",
               "NXT Year-End Award, Moment of the Year (2025)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "SmackDown", "Powerlifting"],
        description="Tatum Paxley, born Natalie Elizabeth Holland, is an American professional wrestler "
                    "signed to WWE. She is a former NXT Women's Champion and NXT Women's North American "
                    "Champion and, with Alexa Bliss, a two-time WWE Women's Tag Team Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Tatum_Paxley",
                "https://www.wwe.com/superstars/tatum-paxley"],
    ),
)
