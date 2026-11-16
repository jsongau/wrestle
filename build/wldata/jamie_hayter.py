# -*- coding: utf-8 -*-
"""Jamie Hayter - dossier data.

Compiled November 16, 2026, FROM data/jamie-hayter.md (every claim is sourced
there). New page: no previous Wrestle Lore page existed, so nothing was
harvested. Status was searched, not recalled: on November 14, 2026 she and
Alex Windsor lost the AEW Women's World Tag Team Championship to Wrathlander
(Kris Statlander and Harley Cameron) at Full Gear in Phoenix (AEW's official
title history). She had missed WrestleDream injured.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings.
  * No walk-out theme band: no entrance theme verified.
  * No finisher in the rail: the move name was not confirmed in an opened source.
  * No SEAdLINNNG content: no opened source puts her on a SEAdLINNNG card or
    title list (flagged in the .md).
  * Stardom title wins (January 2020) and the Grand Slam 2024 win over Saraya
    lack an exact day in the opened sources, so they stay in prose, not rows.
  * No career win-loss total. record.total is the honest row count.
  * The brief's "vacated the title" is wrong: she lost it to Toni Storm at
    Double or Nothing 2023, then went out injured. The page says lost.
  * Slot 10 is "feats".
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- UK independents (2015-2021)
    dict(result="L", date="2015-05-02", promo="Indies", landmark=True,
         event="Debut", opponent="Jinny",
         stip="Singles. First match, as Jamie Hayter", title=""),
    dict(result="W", date="2018-06-04", promo="RevPro", landmark=True,
         event="RevPro", opponent="Jinny",
         stip="Singles. Date as reported", title="RevPro British Women's Championship"),
    dict(result="W", date="2018-07-28", promo="RevPro",
         event="RevPro", opponent="Zoe Lucas",
         stip="Singles. Title defense", title="RevPro British Women's Championship"),
    dict(result="W", date="2018-08-05", promo="RevPro",
         event="RevPro", opponent="Bobbi Tyler",
         stip="Singles. Title defense", title="RevPro British Women's Championship"),
    dict(result="W", date="2018-10-04", promo="WWW",
         event="WWW", opponent="Ayesha Raymond",
         stip="Singles", title="WWW Women's Championship"),
    dict(result="W", date="2018-11-18", promo="RevPro",
         event="RevPro", opponent="Kimber Lee",
         stip="Singles. Title defense", title="RevPro British Women's Championship"),
    dict(result="L", date="2018-12-02", promo="RevPro",
         event="RevPro", opponent="Zoe Lucas",
         stip="Singles. Lost the title in her fourth defense", title="RevPro British Women's Championship"),
    dict(result="L", date="2019-05-15", promo="WWE",
         event="NXT UK", opponent="Piper Niven",
         stip="Singles. First WWE appearance", title=""),
    dict(result="W", date="2021-02-07", promo="RevPro",
         event="RevPro", opponent="Gisele Shaw",
         stip="Singles. Second reign", title="RevPro British Women's Championship"),
    # ---- AEW (2019-2026)
    dict(result="L", date="2019-10-23", promo="AEW", landmark=True,
         event="Dynamite", opponent="Britt Baker",
         stip="Singles. AEW debut", title=""),
    dict(result="W", date="2019-11-06", promo="AEW", type="tag",
         event="Dynamite", opponent="Riho & Shanna",
         stip="Tag, with Emi Sakura. First AEW win", title=""),
    dict(result="W", date="2021-11-03", promo="AEW",
         event="Dynamite", opponent="Anna Jay",
         stip="TBS Championship tournament, first round", title=""),
    dict(result="L", date="2022-05-11", promo="AEW",
         event="Dynamite", opponent="Toni Storm",
         stip="Owen Hart tournament quarterfinal", title=""),
    dict(result="L", date="2022-08-06", promo="AEW",
         event="Battle of the Belts III", opponent="Thunder Rosa",
         stip="Singles. Hayter broke her nose", title="AEW Women's World Championship"),
    dict(result="L", date="2022-09-04", promo="AEW", type="tag",
         event="All Out", opponent="Toni Storm, Britt Baker & Hikaru Shida",
         stip="Four-way for the interim title. Storm won", title="AEW Women's World Championship"),
    dict(result="W", date="2022-11-19", promo="AEW", landmark=True,
         event="Full Gear", opponent="Toni Storm",
         stip="Singles. Interim title; full champion four days later",
         title="AEW Women's World Championship"),
    dict(result="W", date="2022-12-21", promo="AEW",
         event="Dynamite: Holiday Bash", opponent="Hikaru Shida",
         stip="Singles. Main event, first defense", title="AEW Women's World Championship"),
    dict(result="W", date="2023-03-05", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="Saraya & Ruby Soho",
         stip="Three-way. Soho joined the Outcasts after", title="AEW Women's World Championship"),
    dict(result="L", date="2023-05-28", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Toni Storm",
         stip="Singles. Ended a 190-day reign; out about 15 months after",
         title="AEW Women's World Championship"),
    dict(result="W", date="2024-08-28", promo="AEW", landmark=True,
         event="Dynamite", opponent="Harley Cameron",
         stip="Singles. First match back from two herniated discs", title=""),
    dict(result="L", date="2024-12-14", promo="AEW",
         event="Collision: Winter Is Coming", opponent="Willow Nightingale",
         stip="International Women's Cup qualifier", title=""),
    dict(result="L", date="2025-01-01", promo="AEW",
         event="Fight for the Fallen", opponent="Julia Hart",
         stip="Singles", title=""),
    dict(result="W", date="2025-01-22", promo="AEW",
         event="Dynamite", opponent="Julia Hart",
         stip="Singles. Rematch", title=""),
    dict(result="W", date="2025-04-12", promo="AEW",
         event="Collision", opponent="Billie Starkz",
         stip="Owen Hart Cup", title=""),
    dict(result="W", date="2025-04-23", promo="AEW",
         event="Dynamite", opponent="Kris Statlander",
         stip="Owen Hart Cup semifinal", title=""),
    dict(result="L", date="2025-05-25", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Mercedes Mone",
         stip="Owen Hart Cup final", title="Owen Hart Cup"),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="Kris Statlander and two others",
         stip="Four-way. Statlander won the title", title="AEW Women's World Championship"),
    dict(result="W", date="2025-10-18", promo="AEW",
         event="WrestleDream", opponent="Thekla",
         stip="Singles", title=""),
    dict(result="L", date="2025-11-12", promo="AEW", type="tag",
         event="Dynamite", opponent="The opposing Blood and Guts team",
         stip="First women's Blood and Guts", title=""),
    dict(result="L", date="2025-12-27", promo="AEW",
         event="Worlds End", opponent="Kris Statlander",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2026-04-12", promo="AEW",
         event="Dynasty", opponent="Thekla",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2026-05-24", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Thekla, Kris Statlander & Hikaru Shida",
         stip="Four-way. Thekla retained", title="AEW Women's World Championship"),
    dict(result="W", date="2026-08-30", promo="AEW", type="tag", landmark=True,
         event="All In: London, Wembley Stadium", opponent="Divine Dominion",
         stip="Tag, with Alex Windsor as The Brawling Birds",
         title="AEW Women's World Tag Team Championship"),
    dict(result="W", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="Divine Dominion",
         stip="Chicago Street Fight. Joined United Empire after",
         title="AEW Women's World Tag Team Championship"),
    dict(result="L", date="2026-11-14", promo="AEW", type="tag", landmark=True,
         event="Full Gear, Phoenix", opponent="Kris Statlander & Harley Cameron",
         stip="Tag, with Alex Windsor. Most recent match",
         title="AEW Women's World Tag Team Championship"),
]

DATA = dict(
    slug="jamie-hayter",
    name="Jamie Hayter",
    realname="Paige Wooding",
    epithet="Ace of Eve",
    hook="Record, Titles & the Comeback",
    art="jamie-hayter",

    meta_desc=("Jamie Hayter: former AEW Women's World Champion and Women's World Tag Team "
               "Champion, Stardom SWA World and Goddesses champion, two-time RevPro British "
               "Women's Champion. Sourced record, titles and the back-injury comeback."),
    og_desc=("Jamie Hayter: AEW Women's World Champion in 2022, tag champion in 2026, SWA World "
             "Champion in Stardom. Every row sourced."),
    tw_desc="Jamie Hayter: AEW world and tag gold, Stardom's SWA title, RevPro twice. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2015",
    height_imp="5&#8242;8&#8243;",
    weight_lb="143",
    world_titles="1",
    vitals_tagline="Southampton",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="TT", title="Women's tag title history", sub="AEW.com", tag="Read",
             href="https://www.allelitewrestling.com/aew-womens-world-tag-team-championship-history"),
        dict(ic="FG", title="Full Gear 2022 title win", sub="Fightful", tag="Read",
             href="https://www.fightful.com/?p=114178"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="AEW Women's World Champion 2022&ndash;2023 &middot; AEW women's tag champion 2026 &middot; Stardom and RevPro gold",
    hero_tag="Eastleigh, Hampshire, England &middot; <em>billed from Southampton &middot; UK indies and "
             "Stardom 2015&ndash;2021, AEW 2019 and 2021&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, United Empire",
    now_tail=(" &middot; she and Alex Windsor lost the AEW Women's World Tag Team titles to Kris "
              "Statlander and Harley Cameron at Full Gear on November 14, 2026"),
    hstats=[
        dict(value="1",   x=True,  label="AEW Women's World Title"),
        dict(value="190", x=False, label="Day AEW Reign"),
        dict(value="2",   x=True,  label="RevPro British Women's Titles"),
        dict(value="15",  x=False, label="Months Out With a Back Injury"),
    ],
    ghost_link="From a Southampton debut in 2015 to AEW gold, a broken back, and gold again",
    vlabel="Est. 2015 &middot; Southampton, England",
    mono="JH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Jamie Hayter</b> was born Paige Wooding in Eastleigh, Hampshire, on April 23, 1995, and "
        "grew up in Southampton. She lost her first match to Jinny on May 2, 2015. A month later she "
        "debuted for Revolution Pro Wrestling, beating Zoe Lucas. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">RevPro British Women\'s Championship reigns, 2018 and 2021</span></span>'
        "She won the RevPro British Women's Championship from Jinny in June 2018 and lost it to Lucas "
        "that December. In October 2018 she also took the WWW Women's title from Ayesha Raymond.",

        "Japan came next. She entered Stardom's 5&#9733;Star Grand Prix in August 2018 and joined "
        "Kagetsu's Oedo Tai in early 2019. In January 2020 she and Bea Priestley won the Goddesses of "
        "Stardom Championship, the first foreign team to hold it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7</span>'
        '<span class="pull-cap">days between her two Stardom title wins, January 2020</span></span>'
        "Seven days later she beat Utami Hayashishita for the SWA World Championship. COVID-19 travel "
        "limits kept her out of Japan, and she vacated it that September.",

        "AEW saw her early. She debuted on Dynamite on October 23, 2019, losing to Britt Baker. She "
        "came back on the first Rampage on August 13, 2021, this time on Baker's side, and signed soon "
        "after. She worked alongside Baker and Rebel. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2021</span>'
        '<span class="pull-cap">the year she returned to AEW as Britt Baker\'s enforcer</span></span>'
        "She lost to Thunder Rosa in the 2021 TBS tournament and again in a 2022 title match, where she "
        "broke her nose.",

        "Full Gear on November 19, 2022 made her. She beat Toni Storm for the interim AEW Women's World "
        "Championship. Four days later Rosa gave up the lineal title through injury, and Hayter became "
        "the full champion. She retained over Saraya and Ruby Soho at Revolution on March 5, 2023. She "
        "did not vacate the belt. She lost it to Storm at Double or Nothing on May 28, 2023, after 190 "
        "days, and then disappeared.",

        "The cause was two fully herniated discs. She first thought it was sciatica and kept training. "
        "She later said she was bed-bound for months and was not sure she would come back. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15</span>'
        '<span class="pull-cap">months between Double or Nothing 2023 and her return at All In</span></span>'
        "She returned at All In in August 2024, attacking Saraya on the pre-show, and beat Harley "
        "Cameron on Dynamite three days later. She beat Saraya at Grand Slam that September.",

        "In 2025 she reached the Owen Hart Cup final with wins over Billie Starkz and Kris Statlander, "
        "then lost to Mercedes Mone at Double or Nothing. Thekla attacked her that week, and she missed "
        "about three months. She beat Thekla at WrestleDream, then lost title shots to Statlander at "
        "All Out and Worlds End, and to Thekla twice in 2026.",

        "Tag gold came instead. She and Alex Windsor named their team The Brawling Birds in February "
        "2026. They beat Divine Dominion for the AEW Women's World Tag Team Championship at Wembley on "
        "August 30, 2026, and beat them again in a Chicago Street Fight at All Out. That night they "
        "joined Will Ospreay's United Empire. An injury from the street fight kept Hayter off "
        "WrestleDream. On November 14, 2026 at Full Gear in Phoenix, Statlander and Cameron took the "
        "titles.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["Indies", "RevPro", "WWW", "WWE", "AEW"],
        promo_labels={"Indies": "Indies", "RevPro": "RevPro", "WWW": "WWW",
                      "WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("1&times;", "AEW Women's World title"),
            ("1&times;", "AEW women's tag title"),
            ("2&times;", "RevPro British Women's titles"),
            ("190",      "Day AEW reign"),
            ("2025",     "Owen Hart Cup final"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from her debut loss to Jinny on May 2, "
              "2015 to the Full Gear tag title loss on November 14, 2026. It is a documented subset, "
              "not a career count. No win&ndash;loss total is printed because none was verified. Her "
              "January 2020 Stardom title wins have no exact day in the sources, so they sit in the "
              "titles section, not here. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",   "AEW Women's World reign"),
            ("190", "Days as AEW champion"),
            ("2",   "Stardom titles in January 2020"),
            ("6",   "Promotions with gold"),
        ],
        lead="Gold in AEW, Stardom, RevPro, WWW and BLW, with a world title on two continents.",
        rows=[
            dict(ic="A", name="AEW Women's World Championship", count="1",
                 sub="November 19, 2022, interim title from Toni Storm at Full Gear &middot; full "
                     "champion November 23 when Thunder Rosa relinquished the lineal title &middot; "
                     "retained at Revolution 2023 &middot; lost to Storm at Double or Nothing, May 28, "
                     "2023 &middot; <b>190 days</b>"),
            dict(ic="TT", name="AEW Women's World Tag Team Championship", count="1",
                 sub="With Alex Windsor as The Brawling Birds &middot; August 30, 2026, from Divine "
                     "Dominion at Wembley &middot; retained at All Out &middot; lost to Kris Statlander "
                     "and Harley Cameron at Full Gear, November 14, 2026"),
            dict(ic="SW", name="SWA World Championship", count="1",
                 sub="January 2020, beat Utami Hayashishita &middot; vacated September 2020 when "
                     "COVID-19 travel limits kept her out of Japan"),
            dict(ic="G", name="Goddesses of Stardom Championship", count="1",
                 sub="January 2020, with Bea Priestley &middot; the first foreign team to hold it"),
            dict(ic="R", name="RevPro British Women's Championship", count="2",
                 sub="June 2018, from Jinny, lost to Zoe Lucas on December 2, 2018 &middot; February 7, "
                     "2021, from Gisele Shaw, vacated June 27, 2021 when she accepted a WWE tryout"),
            dict(ic="W", name="WWW Women's Championship", count="1",
                 sub="October 4, 2018, from Ayesha Raymond. She also held the BLW Women's title once"),
            dict(ic="&#9733;", name="Stardom 5&#9733;Star GP Award", count="1",
                 sub="One award from the Grand Prix tournament"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="A Japanese stable, a dentist's enforcer, a tag team and an empire.",
        cards=[
            dict(era="Stardom &middot; 2019&ndash;2020",
                 name="Oedo Tai",
                 members="Kagetsu, Jamie Hayter, Bea Priestley and others",
                 desc="She joined Kagetsu's heel stable in early 2019 and won the Goddesses of Stardom "
                      "title with Priestley in January 2020."),
            dict(era="AEW &middot; 2021&ndash;2023",
                 name="Britt Baker's crew",
                 members="Britt Baker, Jamie Hayter, Rebel",
                 desc="She returned on the first Rampage on August 13, 2021 to back Baker. After "
                      "Revolution 2023 she and Baker fought The Outcasts together."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="The Brawling Birds",
                 members="Jamie Hayter, Alex Windsor",
                 desc="Named on February 8, 2026. Won the AEW Women's World Tag Team titles at All In "
                      "on August 30, 2026 and lost them at Full Gear on November 14."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="United Empire",
                 members="Will Ospreay, Jamie Hayter, Alex Windsor and others",
                 desc="Hayter and Windsor joined at All Out on September 26, 2026 after helping Ospreay "
                      "against the Death Riders."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for her whole career, worn three ways.",
        cards=[
            dict(mono="AE", era="UK &middot; 2015&ndash;2021", name="Ace of Eve",
                 desc="The British independent regular who won RevPro and WWW gold. The nickname comes "
                      "from Pro Wrestling EVE's She-1 tournament in November 2018."),
            dict(mono="BB", era="AEW &middot; 2021&ndash;2023", name="Baker's enforcer",
                 desc="Britt Baker's ally from August 2021, alongside Rebel, through her 2022 title win."),
            dict(mono="BR", era="AEW &middot; 2026&ndash;present", name="Brawling Bird",
                 desc="Half of a hard-hitting tag team with Alex Windsor, aligned with United Empire."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="England, Japan, then AEW.",
        rows=[
            dict(year="2015", title="Debut",
                 desc="Loses to Jinny on May 2, then beats Zoe Lucas in her RevPro debut in June."),
            dict(year="2017", title="Maiden of Chaos final",
                 desc="Beats Dahlia Black and loses the Pro Wrestling Chaos tournament final to Martina."),
            dict(year="2018", title="RevPro and WWW champion",
                 desc="Wins the RevPro British Women's title in June and the WWW title in October. "
                      "Debuts for Stardom in the 5&#9733;Star GP in August."),
            dict(year="2019", title="Oedo Tai and an AEW debut",
                 desc="Joins Kagetsu's stable, loses to Piper Niven on NXT UK on May 15, and loses to "
                      "Britt Baker on Dynamite on October 23."),
            dict(year="2020", title="Two Stardom belts",
                 desc="Wins the Goddesses of Stardom and SWA World titles in January and vacates the "
                      "SWA belt in September."),
            dict(year="2021", title="Back in AEW",
                 desc="Regains the RevPro title on February 7, vacates it on June 27, and returns to "
                      "AEW on the first Rampage on August 13."),
            dict(year="2022", title="World champion",
                 desc="Breaks her nose against Thunder Rosa in August and beats Toni Storm for the "
                      "interim title at Full Gear on November 19."),
            dict(year="2023", title="Revolution, then gone",
                 desc="Retains at Revolution on March 5, loses the title to Storm on May 28, and is "
                      "sidelined by two herniated discs."),
            dict(year="2024", title="The return",
                 desc="Comes back at All In in August, beats Harley Cameron on August 28, and beats "
                      "Saraya at Grand Slam."),
            dict(year="2025", title="Owen Hart Cup final",
                 desc="Loses the final to Mercedes Mone on May 25, misses three months, beats Thekla at "
                      "WrestleDream, and loses to Kris Statlander at Worlds End."),
            dict(year="2026", title="Tag champion",
                 desc="Forms The Brawling Birds, wins the tag titles at Wembley on August 30, joins "
                      "United Empire, and loses the belts at Full Gear on November 14."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names her title history keeps returning to.",
        cards=[
            dict(name="Toni Storm",
                 desc="Hayter took the interim title from her at Full Gear 2022. Storm won it back at "
                      "Double or Nothing 2023."),
            dict(name="Saraya",
                 desc="Lost to Hayter at Revolution 2023. Hayter's 2024 return started with an attack "
                      "on Saraya, and Hayter beat her at Grand Slam."),
            dict(name="Thunder Rosa",
                 desc="Beat her in the 2021 TBS tournament and at Battle of the Belts III. Rosa's "
                      "injury exit made Hayter full champion."),
            dict(name="Kris Statlander",
                 desc="Hayter beat her in the 2025 Owen Hart Cup. Statlander beat Hayter at Worlds End "
                      "and took her tag titles at Full Gear 2026."),
            dict(name="Thekla",
                 desc="Attacked her in May 2025. Hayter won at WrestleDream 2025 and lost title shots "
                      "to her at Dynasty and Double or Nothing 2026."),
            dict(name="Mercedes Mone",
                 desc="Beat Hayter in the 2025 Owen Hart Cup final at Double or Nothing."),
            dict(name="Julia Hart",
                 desc="Beat Hayter at Fight for the Fallen on January 1, 2025. Hayter won the "
                      "rematch three weeks later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Two interviews where she told her own story.",
        rows=[
            dict(when="2024", title="Interview with Renee Paquette", kind="Interview",
                 desc="September 2024. Said she was bed-bound for months with the back injury and "
                      "nearly retired."),
            dict(when="2025", title="Undisputed interview", kind="Interview",
                 desc="Ahead of the Owen Hart Cup final, under the headline &ldquo;When I'm done with "
                      "Mercedes Mon&eacute;, she's going to remember me.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("7th",  "AEW Women's World Champion"),
            ("1st",  "Foreign Goddesses of Stardom team"),
            ("No. 4", "PWI Women's 250, 2023"),
        ],
        rows=[
            dict(name="Seventh AEW Women's World Champion",
                 sub="Interim title at Full Gear 2022, full champion four days later, 190 days."),
            dict(name="First foreign team to hold the Goddesses of Stardom title",
                 sub="With Bea Priestley, January 2020."),
            dict(name="World and tag champion in AEW",
                 sub="Women's World title in 2022 and Women's World Tag Team title in 2026."),
            dict(name="Back after 15 months",
                 sub="Two herniated discs kept her out from May 2023 to August 2024."),
            dict(name="PWI Women's 250 No. 4",
                 sub="2023. PWI also ranked her and Priestley No. 29 in the 2020 Tag Team 50."),
            dict(name="Sports Illustrated No. 6 wrestler of 2022",
                 sub="ESPN ranked her No. 19 among wrestlers under 30 in 2023."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jamie_Hayter"),
        dict(k="AEW.com", v="Women's World Tag Team title history",
             href="https://www.allelitewrestling.com/aew-womens-world-tag-team-championship-history"),
        dict(k="Fightful", v="Interim title win, Full Gear 2022", href="https://www.fightful.com/?p=114178"),
        dict(k="Fightful", v="Revolution 2023 retention", href="https://www.fightful.com/?p=121048"),
        dict(k="Fightful", v="Her account of the back injury, 2024",
             href="https://www.fightful.com/wrestling/jamie-hayter-details-back-injury-sidelined-her-over-year-thought-she-might-not-return"),
        dict(k="Wrestling Inc", v="Brawling Birds win the tag titles, All In 2026",
             href="https://www.wrestlinginc.com/2247111/aew-all-in-london-2026-brawling-birds-divine-dominion-topple-capture-womens-tag-title/"),
        dict(k="Fightful", v="Injury update, October 2026", href="https://www.fightful.com/?p=334013"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jamie-hayter.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Jamie Hayter still wrestling in 2026?",
            a="Yes. She wrestles in AEW as part of United Empire. She and Alex Windsor lost the AEW "
              "Women's World Tag Team Championship to Kris Statlander and Harley Cameron at Full Gear "
              "on <b>November 14, 2026</b>. An injury from the All Out street fight had kept her off "
              "WrestleDream in October.",
            q_ld="Is Jamie Hayter still wrestling in 2026?",
            a_ld="Yes. Jamie Hayter wrestles for AEW. She and Alex Windsor lost the AEW Women's World "
                 "Tag Team Championship to Kris Statlander and Harley Cameron at AEW Full Gear on "
                 "November 14, 2026, after an injury kept her off WrestleDream in October."),
        dict(
            q="How did Jamie Hayter win the AEW Women's World Championship?",
            a="She beat Toni Storm for the interim title at Full Gear on <b>November 19, 2022</b>. On "
              "the next Dynamite, November 23, Thunder Rosa gave up the lineal title because of injury, "
              "and Hayter became the full champion.",
            q_ld="How did Jamie Hayter win the AEW Women's World Championship?",
            a_ld="Jamie Hayter beat Toni Storm for the interim AEW Women's World Championship at Full "
                 "Gear on November 19, 2022. Thunder Rosa relinquished the lineal title on November "
                 "23, 2022, making Hayter the undisputed champion."),
        dict(
            q="Did Jamie Hayter vacate the AEW Women's title?",
            a="No. She lost it to Toni Storm at Double or Nothing on <b>May 28, 2023</b>, after 190 "
              "days. The injury that followed kept her out for about 15 months.",
            q_ld="Did Jamie Hayter vacate the AEW Women's World Championship?",
            a_ld="No. Jamie Hayter lost the AEW Women's World Championship to Toni Storm at Double or "
                 "Nothing on May 28, 2023, ending a 190-day reign, and was then sidelined by injury."),
        dict(
            q="What injury kept Jamie Hayter out after 2023?",
            a="Two fully herniated discs in her back. She first thought it was sciatica. She said she "
              "was bed-bound for months and was not sure she would return. She came back at All In in "
              "August 2024 and wrestled again on <b>August 28, 2024</b>.",
            q_ld="What injury kept Jamie Hayter out of AEW?",
            a_ld="Jamie Hayter herniated two discs in her back and missed about 15 months after Double "
                 "or Nothing 2023. She returned at AEW All In in August 2024 and beat Harley Cameron "
                 "on Dynamite on August 28, 2024."),
        dict(
            q="What happened at AEW Revolution 2023 with Jamie Hayter?",
            a="She retained the AEW Women's World title over Saraya and Ruby Soho on <b>March 5, "
              "2023</b>. Soho then turned and joined Saraya and Toni Storm as The Outcasts, who feuded "
              "with Hayter and Britt Baker.",
            q_ld="What happened to Jamie Hayter at AEW Revolution 2023?",
            a_ld="At AEW Revolution on March 5, 2023, Jamie Hayter retained the AEW Women's World "
                 "Championship over Saraya and Ruby Soho in a three-way match."),
        dict(
            q="What titles did Jamie Hayter win in Stardom?",
            a="In January 2020 she won the Goddesses of Stardom Championship with Bea Priestley, the "
              "first foreign team to hold it. Seven days later she beat Utami Hayashishita for the "
              "<b>SWA World Championship</b>. She vacated the SWA title in September 2020.",
            q_ld="What titles did Jamie Hayter win in Stardom?",
            a_ld="Jamie Hayter won the Goddesses of Stardom Championship with Bea Priestley and the SWA "
                 "World Championship, both in January 2020. She vacated the SWA title in September 2020."),
        dict(
            q="Who are The Brawling Birds?",
            a="Jamie Hayter and <b>Alex Windsor</b>. They named the team on February 8, 2026, won the "
              "AEW Women's World Tag Team titles at All In on August 30, 2026, and lost them at Full "
              "Gear on November 14.",
            q_ld="Who are The Brawling Birds in AEW?",
            a_ld="The Brawling Birds are Jamie Hayter and Alex Windsor. They held the AEW Women's World "
                 "Tag Team Championship from August 30 to November 14, 2026."),
        dict(
            q="How is Jamie Hayter connected to Britt Baker?",
            a="Hayter lost to Baker in her AEW debut on October 23, 2019. When she returned on the "
              "first Rampage on <b>August 13, 2021</b>, she sided with Baker and became her enforcer "
              "alongside Rebel.",
            q_ld="How is Jamie Hayter connected to Britt Baker?",
            a_ld="Jamie Hayter returned to AEW on August 13, 2021 as Britt Baker's ally and worked "
                 "alongside Baker and Rebel. She had lost to Baker in her AEW debut in 2019."),
        dict(
            q="What is Jamie Hayter's real name?",
            a="<b>Paige Wooding</b>. She was born on April 23, 1995 in Eastleigh, Hampshire, England, "
              "and grew up in Southampton.",
            q_ld="What is Jamie Hayter's real name?",
            a_ld="Jamie Hayter's real name is Paige Wooding. She was born on April 23, 1995 in "
                 "Eastleigh, Hampshire, England."),
        dict(
            q="Did Jamie Hayter wrestle for WWE?",
            a="Once, as enhancement talent. She lost to Piper Niven on NXT UK on <b>May 15, 2019</b>. "
              "She accepted a WWE tryout offer in June 2021 but returned to AEW that August.",
            q_ld="Did Jamie Hayter wrestle for WWE?",
            a_ld="Jamie Hayter appeared once on WWE NXT UK, losing to Piper Niven on May 15, 2019. She "
                 "accepted a WWE tryout offer in June 2021 but signed with AEW later that year."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Paige Wooding"),
        dict(label="Born", value="April 23, 1995", sub="Eastleigh, Hampshire, England &middot; age 31"),
        dict(label="Billed from", value="Southampton, England"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm &middot; billed"),
        dict(label="Weight", value="143 lb", sub="65 kg &middot; billed"),
        dict(label="Debut", value="May 2, 2015", sub="L vs. Jinny"),
        dict(label="Last match", value="November 14, 2026",
             sub="L with Alex Windsor vs. Statlander and Cameron, Full Gear"),
        dict(label="World titles", value="1", sub="AEW Women's World Championship"),
        dict(label="Also known as", value="Ace of Eve"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-04-23",
    bornplace="Eastleigh, Hampshire, England",
    nationality="United Kingdom",
    height_cm=173,
    weight_kg=65,
    ld=dict(
        alternateName=["Paige Wooding"],
        award=["AEW Women's World Championship (1 reign, 2022-2023)",
               "AEW Women's World Tag Team Championship (1 reign, 2026, with Alex Windsor)",
               "SWA World Championship (1 reign, 2020)",
               "Goddesses of Stardom Championship (1 reign, 2020, with Bea Priestley)",
               "RevPro British Women's Championship (2 reigns)",
               "WWW Women's Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "World Wonder Ring Stardom",
                    "Revolution Pro Wrestling"],
        description="Jamie Hayter is an English professional wrestler from Southampton. She is a "
                    "former AEW Women's World Champion and AEW Women's World Tag Team Champion, a "
                    "former SWA World and Goddesses of Stardom Champion in Stardom, and a two-time "
                    "RevPro British Women's Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Jamie_Hayter"],
    ),
)
