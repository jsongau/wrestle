# -*- coding: utf-8 -*-
"""Braun Strowman - dossier data.

Compiled November 30, 2026, FROM data/braun-strowman.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: WWE released him in May 2025 (day disputed,
May 1 vs May 2, so the page says "May 2025"). He won his first match since WWE
at a Great Lakes Championship Wrestling show in Wisconsin on July 11, 2026, and
GLCW has booked him with Erick Rowan against The Good Brothers on December 5,
2026. He hosts Everything on the Menu on USA Network.

Deliberate omissions:
  * No Signature section: no star rating was confirmed in an opened source.
  * No walk-out band: entrance theme credit not verified.
  * No strongman-career copy: the Wikipedia biography could not be opened this
    session and no other opened source covered it. Flagged in the .md.
  * No video game or film rows in Media for the same reason.
  * No social links: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * The April 18, 2025 SmackDown (his last WWE match) has no verified opponent,
    so it is in the tape and career copy, not the record table. The January 22,
    2022 WrestleFest booking with Erick Redbeard has no verified result.
"""

ROWS = [
    # ---- NXT
    dict(result="W", date="2014-12-19", promo="NXT", landmark=True,
         event="NXT live event", opponent="Chad Gable",
         stip="Official debut (single source)", title=""),
    # ---- WWE, Wyatt Family
    dict(result="L", date="2016-02-21", promo="WWE", type="tag",
         event="Fastlane", opponent="Ryback, Big Show & Kane",
         stip="Six-man, with Luke Harper and Erick Rowan", title=""),
    # ---- WWE, Monster Among Men
    dict(result="L", date="2017-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2017 Rumble field",
         stip="Entered No. 7, seven eliminations, most in the match; out by Baron Corbin", title=""),
    dict(result="W", date="2017-10-02", promo="WWE",
         event="Raw", opponent="Seth Rollins",
         stip="Singles, over a reigning Raw Tag champion", title=""),
    dict(result="W", date="2018-04-08", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 34", opponent="Cesaro & Sheamus",
         stip="With Nicholas, a 10-year-old fan from the crowd", title="Raw Tag Team Championship"),
    dict(result="W", date="2018-04-27", promo="WWE", type="tag", landmark=True,
         event="Greatest Royal Rumble", opponent="The 50-man Rumble field",
         stip="13 eliminations, a Rumble record at the time; Big Cass last", title=""),
    dict(result="W", date="2018-06-17", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Men's ladder match field",
         stip="Ladder match, wins the briefcase", title=""),
    dict(result="W", date="2019-04-07", promo="WWE", type="tag",
         event="WrestleMania 35", opponent="Andre the Giant Memorial Battle Royal field",
         stip="Battle royal winner", title=""),
    dict(result="W", date="2019-06-07", promo="WWE",
         event="Super ShowDown", opponent="Bobby Lashley",
         stip="Singles", title=""),
    dict(result="W", date="2019-07-14", promo="WWE",
         event="Extreme Rules", opponent="Bobby Lashley",
         stip="Last Man Standing", title=""),
    dict(result="W", date="2019-08-19", promo="WWE", type="tag",
         event="Raw", opponent="Luke Gallows & Karl Anderson",
         stip="With Seth Rollins (single source)", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-09-15", promo="WWE", type="tag",
         event="Clash of Champions", opponent="Dolph Ziggler & Robert Roode",
         stip="With Seth Rollins, titles lost", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-01-31", promo="WWE", landmark=True,
         event="SmackDown", opponent="Shinsuke Nakamura",
         stip="Title change", title="Intercontinental Championship"),
    dict(result="L", date="2020-03-08", promo="WWE",
         event="Elimination Chamber", opponent="Sami Zayn, Shinsuke Nakamura & Cesaro",
         stip="3-on-1 handicap, Zayn takes the title", title="Intercontinental Championship"),
    dict(result="W", date="2020-04-04", promo="WWE", landmark=True,
         event="WrestleMania 36", opponent="Goldberg",
         stip="Night 1, Orlando, four Running Powerslams", title="Universal Championship"),
    dict(result="L", date="2020-08-23", promo="WWE", landmark=True,
         event="SummerSlam", opponent="The Fiend",
         stip="Falls Count Anywhere, title lost after 141 days", title="Universal Championship"),
    dict(result="L", date="2020-08-30", promo="WWE",
         event="Payback", opponent="Roman Reigns & The Fiend",
         stip="No Holds Barred triple threat, Reigns wins", title="Universal Championship"),
    dict(result="W", date="2021-04-10", promo="WWE",
         event="WrestleMania 37", opponent="Shane McMahon",
         stip="Steel cage, Night 1", title=""),
    dict(result="L", date="2023-02-10", promo="WWE", type="tag",
         event="SmackDown", opponent="The Usos",
         stip="With Ricochet, title shot after a contender tournament", title="WWE Tag Team Championship"),
    dict(result="L", date="2023-04-01", promo="WWE", type="tag",
         event="WrestleMania 39", opponent="The Street Profits and others",
         stip="Showcase fatal four-way tag, with Ricochet; night disputed", title=""),
    dict(result="W", date="2024-09-30", promo="WWE",
         event="Raw", opponent="Bronson Reed",
         stip="Last Monster Standing, after Seth Rollins interfered", title=""),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 Rumble field",
         stip="Entered No. 22, eliminated by John Cena", title=""),
    # ---- independents
    dict(result="W", date="2026-07-11", promo="IND", type="tag", landmark=True,
         event="GLCW, Wisconsin", opponent="Tony Evans, Drew Hernandez & Tommy Boy",
         stip="Handicap, with Kal Herro; first match since WWE", title=""),
]

DATA = dict(
    slug="braun-strowman",
    name="Braun Strowman",
    realname="Adam Scherr",
    epithet="The Monster Among Men",
    hook="Record, Titles & the Rumble Record",
    art="braun-strowman",

    meta_desc=("Braun Strowman, the Monster Among Men: Wyatt Family member, WrestleMania 34 tag "
               "champion with Nicholas, 13-elimination Greatest Royal Rumble winner, Money in the "
               "Bank 2018, Intercontinental and Universal Champion in 2020. Sourced record and "
               "2026 status."),
    og_desc=("The Monster Among Men: the Wyatt Family debut, the 10-year-old tag partner, the "
             "Greatest Royal Rumble record, the WrestleMania 36 title win over Goldberg, and the "
             "2026 indie comeback, all sourced."),
    tw_desc="Braun Strowman: picked a kid from the crowd, won a tag title with him, and later took the Universal Championship from Goldberg.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2014",
    height_imp="6&#8242;8&#8243;",
    weight_lb="385",
    world_titles="1",
    vitals_tagline="Monster Among Men",
    support_note="Watch &middot; Shop",
    sp_items=[
        dict(ic="TV", title="Everything on the Menu", sub="His show on USA Network",
             tag="Watch", href="https://www.postwrestling.com/2026/07/13/braun-strowman-makes-first-post-wwe-in-ring-appearance/"),
        dict(ic="WWE", title="WWE Shop", sub="Superstar merch", tag="Shop",
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Universal Champion 2020 &middot; Greatest Royal Rumble winner &middot; Wyatt Family",
    hero_tag="Sherrills Ford, North Carolina &middot; <em>NXT &middot; WWE &middot; independents "
             "&middot; 2014&ndash;present</em>",
    now_label="NOW",
    now_bold="Independent, booked with Erick Rowan",
    now_tail=(" &middot; released by WWE in May 2025; won his first match since at a GLCW show on July 11, "
              "2026; teams with Erick Rowan against The Good Brothers in Milwaukee on December 5, 2026; "
              "hosts Everything on the Menu on USA Network"),
    hstats=[
        dict(value="1",   x=True,  label="Universal Title"),
        dict(value="13",  x=False, label="Greatest Royal Rumble Eliminations"),
        dict(value="141", x=False, label="Day Universal Reign"),
        dict(value="2",   x=True,  label="Raw Tag Titles"),
    ],
    ghost_link="From the Wyatt Family's black sheep to Universal Champion",
    vlabel="Est. 2014 &middot; Sherrills Ford, North Carolina",
    mono="BS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Braun Strowman</b> came out of the dark on August 24, 2015, the newest member of the "
        "Wyatt Family, attacking Roman Reigns and Dean Ambrose on Raw. A year later the draft "
        "pulled him away from Bray Wyatt and sent him to Raw alone, and he became the Monster "
        "Among Men. At the 2017 Royal Rumble he entered seventh and threw out seven men, the most "
        "in the match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13</span>'
        '<span class="pull-cap">eliminations at the Greatest Royal Rumble, April 27, 2018, breaking the record of 12</span></span>'
        "At the Greatest Royal Rumble in Jeddah on April 27, 2018 he eliminated 13 men, breaking "
        "the single-match record Roman Reigns set in 2014, and won the 50-man match.",

        "Three weeks before that he had won his first title. At WrestleMania 34 on April 8, 2018 "
        "he needed a partner for the Raw Tag Team Championship match and chose Nicholas, a "
        "10-year-old fan in the crowd. They beat Cesaro and Sheamus and gave the belts up the next "
        "night. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10</span>'
        '<span class="pull-cap">the age of Nicholas, his partner for the WrestleMania 34 tag title win</span></span>'
        "He won the Money in the Bank ladder match on June 17, 2018 and the Andre the Giant Memorial "
        "Battle Royal at WrestleMania 35. He held the Raw Tag titles again in 2019, with Seth "
        "Rollins, and took the Intercontinental title from Shinsuke Nakamura on January 31, 2020.",

        "The top title came at WrestleMania 36, held at the WWE Performance "
        "Center in Orlando. There he hit Goldberg with four straight Running Powerslams to win the "
        "Universal Championship on April 4, 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">141</span>'
        '<span class="pull-cap">days as Universal Champion, April 4 to August 23, 2020</span></span>'
        "His old leader took it back from him. The Fiend, Bray Wyatt's new character, beat him in "
        "a Falls Count Anywhere match at SummerSlam on August 23, 2020, and Roman Reigns won the "
        "triple threat rematch at Payback a week later. He beat Shane McMahon in a steel cage at "
        "WrestleMania 37.",

        "WWE released him on June 2, 2021. He wrestled independent dates under his real name, "
        "Adam Scherr, then came back to Raw on September 5, 2022. A neck injury followed: he "
        "revealed on June 1, 2023 that he had undergone neck fusion surgery, and returned on April "
        "29, 2024. WWE released him again in May 2025, a few weeks after his last match on "
        "SmackDown on April 18. On July 11, 2026 he won a handicap match with Kal Herro at a Great "
        "Lakes Championship Wrestling show in Wisconsin, his first match in over a year. GLCW has "
        "booked him to team with Erick Rowan, his Wyatt Family brother, against The Good Brothers "
        "in Milwaukee on December 5, 2026.",

        "Away from the ring he hosts Everything on the Menu, a WWE Studios food and lifestyle show "
        "that premiered on USA Network in October 2025. Its second season airs on Fridays after "
        "SmackDown. In an October 2025 interview he said he missed the ring and that time away had "
        "let long-standing injuries heal.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE", "IND"],
        promo_labels={"NXT": "NXT", "WWE": "WWE", "IND": "Independents"},
        stats=[
            ("1&times;", "Universal title"),
            ("1&times;", "Intercontinental title"),
            ("2&times;", "Raw Tag titles"),
            ("13",       "GRR eliminations"),
            ("2018",     "Money in the Bank"),
            ("2026",     "Indie comeback"),
        ],
        lead=("Twenty-three documented bouts from 2014 to 2026, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. His last "
              "WWE match, on SmackDown on April 18, 2025, is not in the table because the opponent was "
              "not confirmed. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "Universal"),
            ("1&times;", "Intercontinental"),
            ("2&times;", "Raw Tag Team"),
            ("2018",     "Greatest Royal Rumble"),
        ],
        lead=("Every title he held came between April 2018 and August 2020. None came while he was in "
              "the Wyatt Family."),
        rows=[
            dict(ic="U", name="WWE Universal Championship", count="1",
                 sub="Won April 4, 2020, WrestleMania 36, over Goldberg &middot; lost August 23, 2020, "
                     "SummerSlam, to The Fiend, Falls Count Anywhere &middot; <b>141 days</b>"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="1",
                 sub="Won January 31, 2020, SmackDown, over Shinsuke Nakamura &middot; lost March 8, 2020, "
                     "Elimination Chamber, in a handicap match won by Sami Zayn &middot; 37 days"),
            dict(ic="T", name="WWE Raw Tag Team Championship", count="2",
                 sub="With Nicholas, April 8, 2018, WrestleMania 34, over Cesaro and Sheamus, given up "
                     "April 9 &middot; with Seth Rollins, August 19, 2019, over Gallows and Anderson, lost "
                     "September 15, 2019 to Dolph Ziggler and Robert Roode"),
            dict(ic="GR", name="Greatest Royal Rumble", count="1",
                 sub="April 27, 2018, Jeddah &middot; 50-man match &middot; 13 eliminations, then a record"),
            dict(ic="$", name="Money in the Bank", count="1",
                 sub="Men's ladder match, June 17, 2018"),
            dict(ic="AG", name="Andre the Giant Memorial Battle Royal", count="1",
                 sub="WrestleMania 35, April 7, 2019"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('He joined a family before he joined anything else. The stable has its own page: '
              '<a class="opp-link" href="/factions/the-wyatt-family/">The Wyatt Family</a>, led by '
              '<a class="opp-link" href="/wrestlers/bray-wyatt/">Bray Wyatt</a>.'),
        cards=[
            dict(era="WWE &middot; 2015&ndash;2016",
                 name="The Wyatt Family",
                 members="Bray Wyatt, Luke Harper, Erick Rowan, Braun Strowman",
                 desc="Debuted with the group on Raw on August 24, 2015. The July 19, 2016 draft sent him "
                      "to Raw and Wyatt and Rowan to SmackDown."),
            dict(era="WWE &middot; 2018",
                 name="With Nicholas",
                 members="Braun Strowman, Nicholas",
                 desc="One match, one title. They beat Cesaro and Sheamus at WrestleMania 34 and gave the "
                      "Raw Tag belts back the next night."),
            dict(era="WWE &middot; 2019",
                 name="With Seth Rollins",
                 members="Seth Rollins, Braun Strowman",
                 desc="Raw Tag Team Champions from August 19 to September 15, 2019, when Dolph Ziggler and "
                      "Robert Roode beat them at Clash of Champions."),
            dict(era="WWE &middot; 2023",
                 name="With Ricochet",
                 members="Braun Strowman, Ricochet",
                 desc="Won a contender tournament and lost the title shot to The Usos on February 10, 2023. "
                      "His neck surgery ended the team."),
            dict(era="Independents &middot; 2022, 2026",
                 name="The Wyatt reunion",
                 members="Braun Strowman, Erick Rowan",
                 desc="Booked together at Northeast Wrestling in January 2022, under the names Adam Scherr "
                      "and Erick Redbeard, and again at GLCW on December 5, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of it, and his own for a year.",
        cards=[
            dict(mono="NX", era="NXT &middot; 2014&ndash;2015", name="The developmental giant",
                 desc="Signed in 2013 and trained at the Performance Center. Debuted at an NXT live event "
                      "in December 2014."),
            dict(mono="BS", era="WWE &middot; 2015&ndash;2016", name="The black sheep",
                 desc="The fourth member of the Wyatt Family, brought in to attack Reigns and Ambrose."),
            dict(mono="MM", era="WWE &middot; 2016&ndash;2021", name="The Monster Among Men",
                 desc="The singles run: Rumble eliminations, the Greatest Royal Rumble, the briefcase and "
                      "the Universal title."),
            dict(mono="AS", era="Independents &middot; 2021&ndash;2022", name="Adam Scherr",
                 desc="His real name on independent shows after the 2021 release, including GLCW and a "
                      "surprise appearance at ROH Final Battle."),
            dict(mono="BS", era="WWE &middot; 2022&ndash;2025", name="The returning monster",
                 desc="Back on Raw in September 2022, partnered with Ricochet, out for neck fusion "
                      "surgery in 2023, back in April 2024."),
            dict(mono="TV", era="2025&ndash;present", name="The host and the comeback",
                 desc="Host of Everything on the Menu, then a ring return in Wisconsin in July 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Performance Center recruit to Universal Champion, twice released, back in the ring in 2026.",
        rows=[
            dict(year="2013", title="Signs with WWE",
                 desc="Reported signed on May 12, 2013 and sent to the Performance Center in Orlando."),
            dict(year="2014", title="NXT debut",
                 desc="Beats Chad Gable at an NXT live event on December 19."),
            dict(year="2015", title="Joins the Wyatt Family",
                 desc="Debuts on Raw on August 24, attacking Roman Reigns and Dean Ambrose."),
            dict(year="2016", title="Drafted away",
                 desc="Loses a six-man at Fastlane on February 21 with Harper and Rowan. The July 19 draft "
                      "sends him to Raw on his own."),
            dict(year="2017", title="The Rumble standout",
                 desc="Seven eliminations at the Royal Rumble on January 29, the most in the match."),
            dict(year="2018", title="Nicholas, Jeddah and the briefcase",
                 desc="Raw Tag titles with Nicholas at WrestleMania 34 on April 8, the Greatest Royal "
                      "Rumble with 13 eliminations on April 27, and Money in the Bank on June 17."),
            dict(year="2019", title="Battle royal and tag gold",
                 desc="Wins the Andre the Giant Memorial Battle Royal on April 7, beats Bobby Lashley twice, "
                      "and holds the Raw Tag titles with Seth Rollins from August 19 to September 15."),
            dict(year="2020", title="Intercontinental, then Universal",
                 desc="IC title on January 31, lost March 8. Universal title over Goldberg at WrestleMania 36 "
                      "on April 4, lost to The Fiend at SummerSlam on August 23."),
            dict(year="2021", title="Cage win, then release",
                 desc="Beats Shane McMahon in a steel cage at WrestleMania 37 on April 10. Released June 2."),
            dict(year="2022", title="Indies, then back to WWE",
                 desc="Works independent dates as Adam Scherr, booked with Erick Redbeard in January. "
                      "Returns on Raw on September 5."),
            dict(year="2023", title="Neck fusion surgery",
                 desc="Loses a tag title shot with Ricochet on February 10. Reveals the surgery on June 1. "
                      "Appears with Erick Rowan in the August 25 tribute to Bray Wyatt."),
            dict(year="2024", title="Back on Draft night",
                 desc="Returns April 29 and beats Bronson Reed in a Last Monster Standing match on September 30."),
            dict(year="2025", title="Released again",
                 desc="Rumble entrant No. 22 on February 1. Last WWE match April 18, released in May. His "
                      "USA Network show premieres in October."),
            dict(year="2026", title="The comeback",
                 desc="Wins at GLCW on July 11 with Kal Herro. Booked with Erick Rowan for December 5 in "
                      "Milwaukee."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Big men, former family, and one McMahon.",
        cards=[
            dict(name="Roman Reigns", slug="roman-reigns",
                 desc="The first man he attacked on WWE television, on August 24, 2015. Reigns won the "
                      "Payback 2020 triple threat that followed Strowman's title loss."),
            dict(name="Bray Wyatt", slug="bray-wyatt",
                 desc="His Wyatt Family leader in 2015 and 2016. As The Fiend, Wyatt took the Universal "
                      "title from him at SummerSlam 2020 in a Falls Count Anywhere match."),
            dict(name="Goldberg", slug="goldberg",
                 desc="Four Running Powerslams at WrestleMania 36 made Strowman Universal Champion."),
            dict(name="Bobby Lashley", slug="bobby-lashley",
                 desc="Two wins in 2019: Super ShowDown on June 7 and a Last Man Standing match at Extreme "
                      "Rules on July 14."),
            dict(name="Bronson Reed", slug="bronson-reed",
                 desc="A Last Monster Standing match on Raw on September 30, 2024, which Strowman won after "
                      "Seth Rollins interfered."),
            dict(name="Shane McMahon", slug="shane-mcmahon",
                 desc="A steel cage match at WrestleMania 37 on April 10, 2021. Strowman won."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; TV",
        lead="The second job is in front of a camera, not a crowd.",
        rows=[
            dict(when="2025", title="Everything on the Menu", kind="TV",
                 desc="WWE Studios food and lifestyle series on USA Network, premiered October 2025."),
            dict(when="2026", title="Everything on the Menu, season two", kind="TV",
                 desc="Airs Fridays after SmackDown. He returned to film it after a hospital stay for a "
                      "knee infection."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("13", "Greatest Royal Rumble eliminations"),
            ("7",  "Eliminations, Rumble 2017"),
            ("4",  "Powerslams on Goldberg"),
        ],
        rows=[
            dict(name="13 eliminations in one Rumble match",
                 sub="Greatest Royal Rumble, April 27, 2018, breaking Roman Reigns' record of 12 from 2014. "
                     "WWE.com counted it as the single-match record."),
            dict(name="Most eliminations in the 2017 Royal Rumble",
                 sub="Seven, from entry No. 7, in 13 minutes 11 seconds."),
            dict(name="WrestleMania tag title with a 10-year-old partner",
                 sub="Nicholas, at WrestleMania 34 on April 8, 2018, over Cesaro and Sheamus."),
            dict(name="Money in the Bank winner",
                 sub="June 17, 2018."),
            dict(name="Universal Champion at WrestleMania",
                 sub="WrestleMania 36 Night 1, April 4, 2020, over Goldberg."),
            dict(name="Three battle-format wins",
                 sub="The Greatest Royal Rumble, the 2018 Money in the Bank ladder match and the 2019 Andre "
                     "the Giant Memorial Battle Royal."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 13-elimination "
                  "mark was a record when WWE reported it in 2018 and is not claimed as current."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="The Wyatt Family", href="https://en.wikipedia.org/wiki/The_Wyatt_Family"),
        dict(k="OWW", v="Profile and title history", href="https://www.onlineworldofwrestling.com/?p=131427"),
        dict(k="WWE.com", v="Greatest Royal Rumble elimination record",
             href="https://www.wwe.com/shows/greatest-royal-rumble/article/braun-strowman-royal-rumble-match-elimination-record"),
        dict(k="WWE.com", v="WrestleMania 36: Strowman def. Goldberg",
             href="https://www.wwe.com/shows/wrestlemania/wrestlemania-36/goldberg-vs-braun-strowman-results"),
        dict(k="Fightful", v="First match since April 2025",
             href="https://www.fightful.com/wrestling-news/braun-strowman-returns-to-the-ring-for-first-time-since-april-2025/"),
        dict(k="Yahoo Sports", v="Wyatt reunion booked for December 5, 2026",
             href="https://sports.yahoo.com/wrestling/articles/ex-wwe-star-braun-strowman-192638840.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/braun-strowman.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Braun Strowman still in WWE?",
            a="No. WWE released him in May 2025, and his contract expired that July. His last WWE match was "
              "on SmackDown on April 18, 2025. As of November 30, 2026 he works independent shows.",
            q_ld="Is Braun Strowman still in WWE?",
            a_ld="No. WWE released Braun Strowman in May 2025 and his contract expired in July 2025. As of "
                 "November 30, 2026 he wrestles on independent shows and hosts Everything on the Menu on USA "
                 "Network."),
        dict(
            q="When is Braun Strowman's next match?",
            a="GLCW has booked him with Erick Rowan against The Good Brothers, Karl Anderson and Doc Gallows, "
              "at Blizzard Brawl 21 on December 5, 2026 at the Potawatomi Casino Hotel in Milwaukee.",
            q_ld="When is Braun Strowman's next match?",
            a_ld="Braun Strowman is booked to team with Erick Rowan against The Good Brothers at Great Lakes "
                 "Championship Wrestling's Blizzard Brawl 21 on December 5, 2026 in Milwaukee, Wisconsin."),
        dict(
            q="Was Braun Strowman in the Wyatt Family?",
            a="Yes. He debuted with Bray Wyatt, Luke Harper and Erick Rowan on Raw on August 24, 2015. The "
              "draft on July 19, 2016 sent him to Raw and the others to SmackDown, which ended his run in the "
              "group.",
            q_ld="Was Braun Strowman a member of the Wyatt Family?",
            a_ld="Yes. Braun Strowman joined the Wyatt Family on Raw on August 24, 2015 and left when the "
                 "July 19, 2016 WWE draft sent him to Raw while Bray Wyatt and Erick Rowan went to SmackDown."),
        dict(
            q="Who was Braun Strowman's partner at WrestleMania 34?",
            a="Nicholas, a 10-year-old fan he picked from the crowd. They beat Cesaro and Sheamus for the "
              "Raw Tag Team Championship on April 8, 2018 and gave the titles up the next night.",
            q_ld="Who was Braun Strowman's tag partner at WrestleMania 34?",
            a_ld="Braun Strowman teamed with Nicholas, a 10-year-old fan, at WrestleMania 34 on April 8, 2018. "
                 "They beat Cesaro and Sheamus for the Raw Tag Team Championship and relinquished it on "
                 "April 9, 2018."),
        dict(
            q="How did Braun Strowman win the Universal Championship?",
            a="He beat Goldberg at WrestleMania 36 Night 1 on April 4, 2020, with four straight Running "
              "Powerslams, at the WWE Performance Center in Orlando. He held it for 141 days, until The "
              "Fiend beat him at SummerSlam on August 23, 2020.",
            q_ld="How did Braun Strowman win the Universal Championship?",
            a_ld="Braun Strowman beat Goldberg for the WWE Universal Championship at WrestleMania 36 on April "
                 "4, 2020, hitting four Running Powerslams. He lost it to The Fiend at SummerSlam on August 23, "
                 "2020, after 141 days."),
        dict(
            q="How many eliminations did Braun Strowman have at the Greatest Royal Rumble?",
            a="Thirteen, on April 27, 2018 in Jeddah. WWE reported it as a new record for one Rumble match, "
              "breaking the 12 Roman Reigns scored in 2014. He won the 50-man match.",
            q_ld="How many eliminations did Braun Strowman have at the Greatest Royal Rumble?",
            a_ld="Braun Strowman eliminated 13 wrestlers at the Greatest Royal Rumble on April 27, 2018 in "
                 "Jeddah, Saudi Arabia, breaking Roman Reigns' single-match record of 12, and won the match."),
        dict(
            q="Did Braun Strowman win Money in the Bank?",
            a="Yes, the men's ladder match on June 17, 2018.",
            q_ld="Did Braun Strowman win Money in the Bank?",
            a_ld="Yes. Braun Strowman won the men's Money in the Bank ladder match on June 17, 2018."),
        dict(
            q="Why did Braun Strowman miss time in 2023?",
            a="A neck injury. He revealed on June 1, 2023 that he had undergone neck fusion surgery, and he "
              "returned on Raw on April 29, 2024.",
            q_ld="Why was Braun Strowman out of WWE in 2023?",
            a_ld="Braun Strowman had neck fusion surgery, which he revealed on June 1, 2023. He returned to "
                 "WWE on April 29, 2024."),
        dict(
            q="What is Braun Strowman's real name?",
            a="Adam Scherr. He used it on independent shows between his 2021 release and his 2022 WWE return.",
            q_ld="What is Braun Strowman's real name?",
            a_ld="Braun Strowman's real name is Adam Scherr."),
        dict(
            q="What is Braun Strowman's finishing move?",
            a="The Running Powerslam.",
            q_ld="What is Braun Strowman's finishing move?",
            a_ld="Braun Strowman's finishing move is the Running Powerslam."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Adam Scherr"),
        dict(label="Born", value="September 6, 1983", sub="age 43"),
        dict(label="Hometown", value="Sherrills Ford, North Carolina", sub="birthplace not verified"),
        dict(label="Height", value="6&#8242;8&#8243;", sub="203 cm &middot; as billed"),
        dict(label="Weight", value="385 lb", sub="175 kg &middot; as billed, single source"),
        dict(label="Trained at", value="WWE Performance Center"),
        dict(label="Debut", value="December 19, 2014", sub="NXT live event"),
        dict(label="Main roster debut", value="August 24, 2015", sub="Raw, with the Wyatt Family"),
        dict(label="Last WWE match", value="April 18, 2025", sub="SmackDown"),
        dict(label="Finisher", value="Running Powerslam"),
        dict(label="Also known as", value="The Monster Among Men &middot; The Black Sheep &middot; Adam Scherr"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1983-09-06",
    bornplace="Sherrills Ford, North Carolina, United States (hometown)",
    nationality="United States",
    height_cm=203,
    weight_kg=175,
    ld=dict(
        alternateName=["Adam Scherr", "The Monster Among Men"],
        award=["WWE Universal Championship (1 reign, 2020)",
               "WWE Intercontinental Championship (1 reign, 2020)",
               "WWE Raw Tag Team Championship (2 reigns, with Nicholas in 2018 and Seth Rollins in 2019)",
               "Greatest Royal Rumble (2018)",
               "Money in the Bank (2018)",
               "Andre the Giant Memorial Battle Royal (2019)"],
        knowsAbout=["Professional wrestling", "WWE", "The Wyatt Family"],
        description="Braun Strowman is an American professional wrestler known as the Monster Among Men. "
                    "He joined the Wyatt Family in WWE in 2015, won the Raw Tag Team Championship with a "
                    "10-year-old fan named Nicholas at WrestleMania 34, won the 2018 Greatest Royal Rumble "
                    "with 13 eliminations and the 2018 Money in the Bank ladder match, and held the "
                    "Intercontinental and Universal Championships in 2020. WWE released him in 2021 and "
                    "again in May 2025. He returned to the ring on the independent circuit in July 2026.",
        sameAs=["https://www.onlineworldofwrestling.com/?p=131427"],
    ),
)
