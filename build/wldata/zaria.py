# -*- coding: utf-8 -*-
"""Zaria - dossier data.

Compiled November 30, 2026, FROM data/zaria.md (every claim is sourced there).
New page: no old page to harvest. Status was searched, not recalled: she lost
the NXT Women's North American Championship to Izzi Dame on NXT on November 24,
2026 (WWE.com). She won it from Tatum Paxley on June 9, 2026 (Wrestling Inc), a
168-day reign by date math. As of 2026-11-30 she is in NXT without a title.

Brief premises: both check out. She and Sol Ruca teamed as ZaRuca. She did NOT
hold the North American title in 2025; she lost it at Halloween Havoc 2025 as
the injured Ruca's stand-in, and the page says so.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings.
  * No walk-out band: entrance theme not verified.
  * No height, weight, birth date or birthplace: none in the opened sources.
    WWE.com bills her from Adelaide, South Australia (tape only). born_iso and
    bornplace are None, so JSON-LD prints null rather than a guess.
  * No world_titles: she has held none.
  * No career win-loss total; record.total is the row count.
  * Media is one row: games and social handles were not verified.
  * Slot 5 is "factions" (The Bradys / Brady LTD and ZaRuca).
  * No rows for matches without a sourced result: the final RCW match with
    Dean Brady, the TNA Knockouts challenge to Jordynne Grace, the October 17,
    2025 SmackDown tag, the February 2026 TNA tag challenge, the March 17, 2026
    triple threat (headline only).
  * Slot 10 is "feats".
"""

ROWS = [
    # ---- Australia
    dict(result="W", date="2020-12-31", promo="RCW", type="tag", landmark=True,
         event="Riot City Wrestling", opponent="Cayden Cornell & Savannah Summers",
         stip="Pro debut as Delta Brady, with Dean Brady", title=""),
    # ---- NXT 2024-2025
    dict(result="W", date="2024-10-29", promo="NXT", landmark=True,
         event="NXT", opponent="Brinley Reece",
         stip="Singles. WWE in-ring debut", title=""),
    dict(result="W", date="2024-11-06", promo="NXT", type="tag",
         event="NXT", opponent="Ten-woman tag, Roxanne Perez's side",
         stip="Ten-woman tag. She pinned Perez", title=""),
    dict(result="L", date="2024-12-07", promo="NXT", type="tag",
         event="Deadline", opponent="Women's Iron Survivor field",
         stip="Iron Survivor Challenge, won by Giulia", title=""),
    dict(result="W", date="2025-02-04", promo="NXT", type="tag",
         event="NXT", opponent="Tatum Paxley & Gigi Dolin",
         stip="Tag, with Sol Ruca. First ZaRuca win", title=""),
    dict(result="W", date="2025-03-04", promo="NXT", type="tag",
         event="NXT", opponent="Chelsea Green & Piper Niven",
         stip="Tag, with Sol Ruca", title=""),
    dict(result="W", date="2025-04-01", promo="NXT",
         event="NXT", opponent="Lash Legend",
         stip="Ladder match qualifier", title=""),
    dict(result="L", date="2025-04-19", promo="NXT", type="tag",
         event="Stand & Deliver", opponent="Ladder match field (Sol Ruca won)",
         stip="Six-woman ladder match for the vacant title. Ruca flipped her off the ladder",
         title="NXT Women's North American Championship"),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution", opponent="Raquel Rodriguez & Roxanne Perez (c), Charlotte Flair & Alexa Bliss, Asuka & Kairi Sane",
         stip="Four-way tag, with Sol Ruca", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-10-25", promo="NXT", landmark=True,
         event="Halloween Havoc", opponent="Blake Monroe",
         stip="Defended for the injured Sol Ruca. Ruca's 189-day reign ends",
         title="NXT Women's North American Championship"),
    # ---- the split
    dict(result="L", date="2026-04-04", promo="NXT",
         event="Stand & Deliver", opponent="Sol Ruca",
         stip="Singles. Kicked out of two Sol Snatchers, not the third", title=""),
    dict(result="W", date="2026-04-21", promo="NXT", landmark=True,
         event="NXT Revenge", opponent="Sol Ruca",
         stip="Last Woman Standing, 16:24", title=""),
    # ---- the title
    dict(result="W", date="2026-06-09", promo="NXT", landmark=True,
         event="NXT", opponent="Tatum Paxley",
         stip="Singles. F-5, spear, F-5. First WWE title",
         title="NXT Women's North American Championship"),
    dict(result="W", date="2026-06-28", promo="NXT",
         event="Great American Bash", opponent="Tatum Paxley",
         stip="First defense", title="NXT Women's North American Championship"),
    dict(result="W", date="2026-07-14", promo="NXT", type="tag",
         event="NXT", opponent="Izzi Dame, Lizzy Rain & Nikkita Lyons",
         stip="Four-way, pinned Lyons", title="NXT Women's North American Championship"),
    dict(result="W", date="2026-09-29", promo="NXT",
         event="NXT", opponent="Thea Hail",
         stip="Singles. Spear and F-5", title="NXT Women's North American Championship"),
    dict(result="L", date="2026-10-31", promo="NXT",
         event="Halloween Havoc", opponent="Izzi Dame",
         stip="Non-title. Busaiku Knee", title=""),
    dict(result="L", date="2026-11-24", promo="NXT", landmark=True,
         event="NXT", opponent="Izzi Dame",
         stip="Running knee. The 168-day reign ends",
         title="NXT Women's North American Championship"),
]

DATA = dict(
    slug="zaria",
    name="Zaria",
    realname="Daria Hodder",
    epithet="The Australian Powerhouse",
    hook="Record & Titles",
    art="zaria",

    meta_desc=("Zaria: NXT Women's North American Champion for 168 days in 2026, Sol Ruca's partner "
               "in ZaRuca and then her rival, and a two-time MCW Women's Champion in Australia. Full "
               "sourced record, titles and career."),
    og_desc=("From Riot City Wrestling with her brother to NXT gold, by way of ZaRuca and the "
             "betrayal of Sol Ruca. Sourced record, titles and career."),
    tw_desc="Zaria: NXT Women's North American Champion, June 9 to November 24, 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2020",
    vitals_tagline="F-5",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="NA", title="NXT, June 9, 2026", sub="Wrestling Inc: the North American title win",
             tag="Read", href="https://www.wrestlinginc.com/2191104/zaria-tears-tatum-paxley-wins-wwe-nxt-womens-na-title/"),
        dict(ic="NX", title="NXT, November 24, 2026", sub="WWE.com results: the title loss",
             tag="Read", href="https://www.wwe.com/shows/wwenxt/2026-11-24/results"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Zaria_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Brady LTD &middot; ZaRuca &middot; NXT",
    hero_tag="Australia &middot; <em>Riot City &middot; MCW &middot; NXT &middot; 2020&ndash;present</em>",
    now_label="NOW",
    now_bold="NXT",
    now_tail=(" &middot; no title; lost the Women's North American Championship to Izzi Dame on "
              "November 24, 2026"),
    hstats=[
        dict(value="168", x=False, label="Day North American reign"),
        dict(value="3",   x=False, label="Title defenses"),
        dict(value="2",   x=True,  label="MCW Women's reigns"),
        dict(value="2",   x=True,  label="RCW tag reigns"),
    ],
    ghost_link="From her brother's tag partner to NXT Women's North American Champion",
    vlabel="Est. 2020 &middot; Adelaide, Australia",
    mono="ZA",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Zaria</b> won her first WWE title on June 9, 2026, when she beat Tatum Paxley for the NXT "
        "Women's North American Championship. She beat Paxley again at the Great American Bash, won a "
        "four-way on July 14, and beat Thea Hail on September 29. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">168</span>'
        '<span class="pull-cap">days as NXT Women&rsquo;s North American Champion, June 9 to November 24, 2026</span></span>'
        "Izzi Dame beat her in a non-title match at Halloween Havoc on October 31, then took the title "
        "from her on NXT on November 24, 2026.",

        "She is Daria Hodder, an Australian who first wrestled as Delta Brady on December 31, 2020, "
        "teaming with her brother, Dean Brady, for Riot City Wrestling. As The Bradys, later Brady LTD, "
        "they held the RCW Tag Team Championship twice. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">woman to hold the RCW Championship and the MCW Intercommonwealth Championship</span></span>'
        "She also won the MCW Women's Championship twice. She tried out for WWE in Perth in February "
        "2024 and first appeared in NXT at Halloween Havoc on October 27, 2024.",

        "One point the usual retelling gets wrong. Zaria lost the North American title at Halloween "
        "Havoc 2025, but she was not the champion. Sol Ruca held it and was injured, so Zaria defended "
        "it in her place. Blake Monroe pinned her, and Ruca's reign ended. Her own reign began in June "
        "2026.",

        "She and Ruca teamed as ZaRuca from late 2024 and challenged for the WWE Women's Tag Team titles "
        "at Evolution in July 2025. At Gold Rush in November 2025 she threw in the towel during Ruca's "
        "title match. On February 24, 2026 she turned on Ruca. Ruca beat her at Stand &amp; Deliver on "
        "April 4, and Zaria won their Last Woman Standing match on April 21. As of November 30, 2026 she "
        "is in NXT without a title.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["RCW", "NXT", "WWE"],
        promo_labels={"RCW": "Riot City", "NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("1&times;", "NXT Women's NA"),
            ("168", "Reign days"),
            ("3", "Defenses"),
            ("2&times;", "MCW Women's"),
            ("2&times;", "RCW Tag"),
            ("2020", "Debut"),
        ],
        lead=("Eighteen documented bouts. This is a highlight set, not a career count: her debut, her "
              "first WWE match, the ZaRuca run, the matches with Sol Ruca after the split, and every "
              "verified match of her title reign. Only bouts with a sourced date, opponent and result "
              "are listed. No career win-loss total is published because none was verified. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("168", "Day NA reign"),
            ("3", "NA title defenses"),
            ("2", "MCW Women's reigns"),
            ("1st", "Woman RCW Champion"),
        ],
        lead=("One WWE title and four Australian ones. The NXT reign length is computed from the two "
              "sourced dates."),
        rows=[
            dict(ic="N", name="NXT Women's North American Championship", count="1",
                 sub="June 9 &ndash; November 24, 2026 &middot; won from Tatum Paxley, lost to Izzi Dame, "
                     "both on NXT &middot; <b>168 days</b> &middot; defenses against Paxley, a four-way "
                     "and Thea Hail"),
            dict(ic="M", name="MCW Women's Championship", count="2",
                 sub="Melbourne City Wrestling &middot; reign dates not verified"),
            dict(ic="I", name="MCW Intercommonwealth Championship", count="1st",
                 sub="Melbourne City Wrestling &middot; the first woman to hold it"),
            dict(ic="R", name="RCW Championship", count="1st",
                 sub="Riot City Wrestling &middot; the first woman to hold it"),
            dict(ic="T", name="RCW Tag Team Championship", count="2",
                 sub="With Dean Brady as The Bradys, later Brady LTD"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Two partnerships: her brother in Australia, Sol Ruca in NXT.",
        cards=[
            dict(era="Riot City Wrestling &middot; 2021&ndash;2024",
                 name="The Bradys / Brady LTD",
                 members="Delta, Dean Brady",
                 desc="Formed in July 2021 with her brother, who got her into wrestling. The team won "
                      "the RCW Tag Team Championship twice. Her last Australian match, on July 6, 2024, "
                      "was against him."),
            dict(era="NXT &middot; 2024&ndash;2026",
                 name="ZaRuca",
                 members="Zaria, Sol Ruca",
                 desc="Formed after Deadline 2024. First win February 4, 2025. They challenged for the "
                      "WWE Women's Tag Team titles at Evolution. It ended when Zaria turned on Ruca on "
                      "February 24, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, two countries.",
        cards=[
            dict(mono="DB", era="Riot City Wrestling &middot; 2020", name="Delta Brady",
                 desc="Her name for her debut on December 31, 2020, beside her brother Dean Brady."),
            dict(mono="D", era="RCW &middot; MCW &middot; 2021&ndash;2024", name="Delta",
                 desc="Champion in both Australian promotions, and the first woman to hold the RCW "
                      "Championship and the MCW Intercommonwealth Championship."),
            dict(mono="ZA", era="NXT &middot; 2024&ndash;present", name="Zaria",
                 desc="Revealed in an October 2024 vignette. Sol Ruca's partner, then her rival, then "
                      "NXT Women's North American Champion."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Four years from a Riot City debut to NXT gold.",
        rows=[
            dict(year="2020", title="Delta Brady",
                 desc="Debuts for Riot City Wrestling on December 31 with her brother, Dean Brady, in a "
                      "tag win."),
            dict(year="2021", title="The Bradys",
                 desc="Forms the team with Brady in July. As The Bradys, later Brady LTD, they win the "
                      "RCW Tag Team title twice."),
            dict(year="2024", title="Perth to NXT",
                 desc="Tries out for WWE in Perth in February. Wrestles Brady in her last Australian match "
                      "on July 6. Appears at Halloween Havoc on October 27 and beats Brinley Reece on "
                      "October 29. Forms ZaRuca after Deadline."),
            dict(year="2025", title="ZaRuca",
                 desc="Wins with Ruca from February. Loses the North American ladder match to her on April "
                      "19 and the Evolution tag four-way on July 13. Loses the title for the injured Ruca "
                      "on October 25 and throws in the towel at Gold Rush on November 18."),
            dict(year="2026", title="Betrayal and gold",
                 desc="Turns on Ruca February 24. Loses to her April 4 and beats her April 21. Wins the "
                      "North American title from Tatum Paxley June 9 and loses it to Izzi Dame "
                      "November 24."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women who shaped her record.",
        cards=[
            dict(name="Sol Ruca",
                 desc="Partner from late 2024. Zaria threw in the towel at Gold Rush and turned on her in "
                      "February 2026. Ruca won at Stand &amp; Deliver; Zaria won the Last Woman Standing "
                      "match."),
            dict(name="Izzi Dame",
                 desc="In the 2025 ladder match and the July 2026 four-way. Beat Zaria at Halloween Havoc "
                      "2026 and for the title on November 24."),
            dict(name="Tatum Paxley",
                 desc="Lost the title to Zaria on June 9, 2026 and the rematch at the Great American "
                      "Bash."),
            dict(name="Blake Monroe",
                 desc="Pinned Zaria at Halloween Havoc 2025 to take the title Zaria was defending for "
                      "Ruca."),
            dict(name="Thea Hail",
                 desc="Challenged for the title on September 29, 2026 and lost to a spear and F-5."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Her media credits were not verified this pass. One verified appearance is listed.",
        rows=[
            dict(when="2025", title="WWE Evolution", kind="Event",
                 desc="Her first premium live event on the main roster, in the Women's Tag Team title "
                      "four-way with Sol Ruca on July 13, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Marks stated the way the sources state them.",
        stats=[
            ("168", "Day NA reign"),
            ("1st", "Woman RCW Champion"),
            ("1st", "Woman MCW IC Champion"),
        ],
        rows=[
            dict(name="First woman to hold the RCW Championship",
                 sub="Riot City Wrestling, as Delta."),
            dict(name="First woman to hold the MCW Intercommonwealth Championship",
                 sub="Melbourne City Wrestling, as Delta."),
            dict(name="NXT Women's North American Champion",
                 sub="168 days, June 9 to November 24, 2026, with three verified defenses."),
            dict(name="Winner of a Last Woman Standing match",
                 sub="Over Sol Ruca on NXT, April 21, 2026, in 16 minutes and 24 seconds."),
        ],
        footnote=("No career win-loss total is published. None was verified. The reign length is date "
                  "math from two sourced dates. Height, weight and birth date are not listed because no "
                  "opened source gave them."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Zaria_(wrestler)"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/zaria"),
        dict(k="Wrestling Inc", v="Wins the North American title, June 9, 2026",
             href="https://www.wrestlinginc.com/2191104/zaria-tears-tatum-paxley-wins-wwe-nxt-womens-na-title/"),
        dict(k="Fightful", v="Great American Bash 2026: first defense",
             href="https://www.fightful.com/wrestling-news/zaria-scores-victory-over-tatum-paxley-to-retain-nxt-womens-north-american-title-at-great-american-bash"),
        dict(k="WWE.com", v="NXT, November 24, 2026: loses the title to Izzi Dame",
             href="https://www.wwe.com/shows/wwenxt/2026-11-24/results"),
        dict(k="Wrestling Inc", v="Halloween Havoc 2025: the stand-in loss",
             href="https://www.wrestlinginc.com/2007215/wwe-halloween-havoc-2025-blake-monroe-womens-north-american-title-zaria-sol-ruca"),
        dict(k="WWE.com", v="NXT Revenge 2026: Last Woman Standing",
             href="https://www.wwe.com/shows/wwenxt/2026-04-21/results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/zaria.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who did Zaria lose the NXT Women's North American title to?",
            a="Izzi Dame, on NXT on <b>November 24, 2026</b>. Dame reversed a Super F-5 into a Codebreaker "
              "and won with a running knee. Dame became the first two-time holder of the title.",
            q_ld="Who did Zaria lose the NXT Women's North American Championship to?",
            a_ld="Zaria lost the NXT Women's North American Championship to Izzi Dame on NXT on November "
                 "24, 2026. Dame became the first two-time NXT Women's North American Champion."),
        dict(
            q="When did Zaria win the North American title?",
            a="On NXT on June 9, 2026. She beat Tatum Paxley with an F-5 on the floor, a spear and a "
              "second F-5. It was her first WWE title.",
            q_ld="When did Zaria win the NXT Women's North American Championship?",
            a_ld="Zaria won the NXT Women's North American Championship from Tatum Paxley on NXT on June "
                 "9, 2026. It was her first championship in WWE."),
        dict(
            q="How long was Zaria's title reign?",
            a="168 days, from June 9 to November 24, 2026. She retained against Paxley at the Great "
              "American Bash, in a four-way on July 14, and against Thea Hail on September 29.",
            q_ld="How long did Zaria hold the NXT Women's North American Championship?",
            a_ld="Zaria held the NXT Women's North American Championship for 168 days, from June 9 to "
                 "November 24, 2026."),
        dict(
            q="Was Zaria champion in 2025?",
            a="No. She lost the North American title at Halloween Havoc on October 25, 2025, but she was "
              "defending it for the injured Sol Ruca. Blake Monroe pinned her, and Ruca's reign ended.",
            q_ld="Did Zaria hold the NXT Women's North American Championship in 2025?",
            a_ld="No. At NXT Halloween Havoc on October 25, 2025, Zaria defended the title for the injured "
                 "Sol Ruca and lost to Blake Monroe. Zaria's own reign began on June 9, 2026."),
        dict(
            q="Did Zaria and Sol Ruca team together?",
            a="Yes, as ZaRuca, from late 2024. Their first win was over Tatum Paxley and Gigi Dolin on "
              "February 4, 2025. They challenged for the WWE Women's Tag Team titles at Evolution in July "
              "2025.",
            q_ld="Did Zaria and Sol Ruca team together?",
            a_ld="Yes. Zaria and Sol Ruca teamed as ZaRuca in NXT from late 2024 and challenged for the WWE "
                 "Women's Tag Team Championship at Evolution 2025."),
        dict(
            q="When did Zaria turn on Sol Ruca?",
            a="On NXT on February 24, 2026, during Ruca's NXT Women's Championship match with Jacy Jayne. "
              "In November 2025 she had already thrown in the towel during Ruca's Gold Rush title match.",
            q_ld="When did Zaria betray Sol Ruca?",
            a_ld="Zaria turned on Sol Ruca on NXT on February 24, 2026, during Ruca's NXT Women's "
                 "Championship match against Jacy Jayne."),
        dict(
            q="Who won the Zaria vs. Sol Ruca matches?",
            a="Ruca won at Stand &amp; Deliver on April 4, 2026, with a third Sol Snatcher. Zaria won the "
              "Last Woman Standing match on NXT on April 21, 2026. She also attacked Ruca during Ruca's "
              "Raw debut on April 20.",
            q_ld="Who won the matches between Zaria and Sol Ruca in 2026?",
            a_ld="Sol Ruca beat Zaria at NXT Stand & Deliver on April 4, 2026. Zaria beat Ruca in a Last "
                 "Woman Standing match on NXT on April 21, 2026."),
        dict(
            q="What was Zaria's name before WWE?",
            a="Delta. She debuted as Delta Brady on December 31, 2020, and wrestled as Delta in Riot City "
              "Wrestling and Melbourne City Wrestling. WWE revealed the name Zaria in October 2024.",
            q_ld="What was Zaria's ring name before WWE?",
            a_ld="Before WWE, Zaria wrestled in Australia as Delta Brady and then Delta, for Riot City "
                 "Wrestling and Melbourne City Wrestling."),
        dict(
            q="Is Zaria related to Dean Brady?",
            a="Yes. Dean Brady is her older brother and the reason she started wrestling. They teamed as "
              "The Bradys, later Brady LTD, and held the RCW Tag Team Championship twice.",
            q_ld="Is Zaria related to Dean Brady?",
            a_ld="Yes. Dean Brady is Zaria's older brother. They teamed in Riot City Wrestling and held the "
                 "RCW Tag Team Championship twice."),
        dict(
            q="What is Zaria's finisher?",
            a="The F-5, which she also hits from the top rope as a Super F-5 and on the floor. A spear "
              "usually sets it up.",
            q_ld="What is Zaria's finishing move?",
            a_ld="Zaria's finisher is the F-5. Match reports also credit her with a Super F-5 from the top "
                 "rope and a spear."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Daria Hodder"),
        dict(label="Billed from", value="Adelaide, South Australia", sub="WWE.com profile"),
        dict(label="Debut", value="December 31, 2020", sub="Riot City Wrestling"),
        dict(label="WWE debut", value="October 29, 2024", sub="NXT, beat Brinley Reece"),
        dict(label="Finisher", value="F-5", sub="also Super F-5 &middot; spear"),
        dict(label="Family", value="Dean Brady", sub="older brother, former tag partner"),
        dict(label="Status", value="NXT", sub="active, no title"),
        dict(label="Also known as", value="Delta &middot; Delta Brady"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso=None,       # not in any opened source; emitted as JSON null, never guessed
    bornplace=None,      # birthplace not sourced; WWE bills her from Adelaide (tape only)
    nationality="Australia",
    ld=dict(
        alternateName=["Daria Hodder", "Delta", "Delta Brady"],
        award=["NXT Women's North American Championship (1 reign, 168 days)",
               "MCW Women's Championship (2 reigns)",
               "MCW Intercommonwealth Championship (first woman to hold it)",
               "RCW Championship (first woman to hold it)",
               "RCW Tag Team Championship (2 reigns, with Dean Brady)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Riot City Wrestling",
                    "Melbourne City Wrestling"],
        description="Zaria, born Daria Hodder, is an Australian professional wrestler signed to WWE. She "
                    "teamed with Sol Ruca as ZaRuca and held the NXT Women's North American Championship "
                    "from June 9 to November 24, 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Zaria_(wrestler)",
                "https://www.wwe.com/superstars/zaria"],
    ),
)
