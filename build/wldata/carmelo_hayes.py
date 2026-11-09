# -*- coding: utf-8 -*-
"""Carmelo Hayes - dossier data.

Compiled November 9, 2026 from data/carmelo-hayes.md, which carries a URL for every
claim (Wikipedia, WWE.com, Wrestling Inc., Sports Illustrated, Fightful, Bleacher
Report, plus sourced sibling files for Trick Williams, Jimmy Uso, The Miz, R-Truth,
Swerve Strickland and the NXT Championship lineage). New page: nothing to harvest.

Deliberate omissions:
  * No Signature section. No Wrestling Observer or Cagematch star rating was
    verified for any of his matches. The 2023 No Mercy match is covered in Feats
    as NXT's Match of the Year instead.
  * No walk-out theme band. The entrance theme's title and artist were not
    verified in any opened source.
  * No Right Now (pulse) section: no social post was verified quote for quote.
  * Some US title defenses (Gargano, Nakamura, Fenix, Cardona, Wagner Jr.) have no
    verified show date, so they appear in the Titles text, not as record rows.
    The July 10, 2026 match with Trick Williams ended in a DQ with no stated
    winner, so it is in the Career text, not the record.
  * No career win-loss total. record.total is the honest row count.
  * No world titles counted: WWE does not class the NXT Championship as a world
    title, and the US title is a secondary title.
  * Status "on Raw with The 946, no title, as of November 9, 2026" rests on the
    October 12 and November 2, 2026 Raw reports. WWE.com still shows a SmackDown
    logo on his profile (flagged in the .md).
"""

ROWS = [
    # ------------------------------------------------------------ independents
    dict(result="L", date="2014-04-12", promo="IND", landmark=True,
         event="Chaotic Wrestling", opponent="Mikey Webb",
         stip="Singles, pro debut as Chris­tian Casanova", title=""),
    dict(result="W", date="2015-06-19", promo="IND",
         event="NCW", opponent="Triplelicious",
         stip="Singles, first title", title="NCW New England Championship"),
    dict(result="L", date="2015-09-25", promo="IND", type="tag",
         event="NCW", opponent="Scott Levesque, Osiris",
         stip="Triple threat, Levesque wins", title="NCW New England Championship"),
    dict(result="W", date="2017-03-17", promo="IND",
         event="Chaotic Wrestling", opponent="Mike Verna",
         stip="Singles", title="Chaotic Wrestling New England Championship"),
    dict(result="L", date="2017-08-04", promo="IND",
         event="Chaotic Wrestling", opponent="Donovan Dijak",
         stip="Singles", title="Chaotic Wrestling New England Championship"),
    dict(result="W", date="2019-03-29", promo="IND",
         event="Chaotic Wrestling", opponent="J.T. Dunn",
         stip="Singles", title="Chaotic Wrestling Heavyweight Championship"),
    dict(result="W", date="2019-07-21", promo="ROH",
         event="ROH Mass Hysteria", opponent="Jimmy Preston",
         stip="Singles, Ring of Honor debut", title=""),
    dict(result="W", date="2019-08-30", promo="IND",
         event="Chaotic Wrestling", opponent="Anthony Greene",
         stip="Singles, second reign; Chaotic's 12th Triple Crown Champion",
         title="Chaotic Wrestling Heavyweight Championship"),
    dict(result="W", date="2020-12-19", promo="IND", type="tag",
         event="Limitless Wrestling", opponent="The Vacationland Cup field",
         stip="Vacationland Cup, wins the vacant title", title="Limitless Wrestling World Championship"),
    dict(result="L", date="2021-03-19", promo="IND",
         event="Limitless Wrestling", opponent="Daniel Garcia",
         stip="Singles, his last indie title reign ends", title="Limitless Wrestling World Championship"),
    # ------------------------------------------------------------ NXT
    dict(result="L", date="2021-06-01", promo="WWE", landmark=True,
         event="NXT", opponent="Kushida",
         stip="Open challenge, NXT debut", title="NXT Cruiserweight Championship"),
    dict(result="W", date="2021-08-24", promo="WWE", type="tag",
         event="NXT", opponent="The Breakout Tournament field",
         stip="Breakout Tournament final; beat Josh Briggs, Odyssey Jones and Duke Hudson across the bracket",
         title=""),
    dict(result="W", date="2021-10-12", promo="WWE", landmark=True,
         event="NXT", opponent="Isaiah \"Swerve\" Scott",
         stip="Breakout contract cash-in. First WWE title", title="NXT North American Championship"),
    dict(result="W", date="2021-12-05", promo="WWE", type="tag",
         event="NXT WarGames", opponent="The opposing WarGames team",
         stip="WarGames, with Team 2.0", title=""),
    dict(result="W", date="2022-01-04", promo="WWE", landmark=True,
         event="NXT New Year's Evil", opponent="Roderick Strong",
         stip="Unification; the Cruiserweight title is retired",
         title="NXT North American & Cruiserweight Championships"),
    dict(result="L", date="2022-04-02", promo="WWE", type="tag",
         event="NXT Stand & Deliver", opponent="Cameron Grimes and three others",
         stip="Five-way ladder match, Grimes wins. The 172-day reign ends",
         title="NXT North American Championship"),
    dict(result="W", date="2022-06-04", promo="WWE",
         event="NXT In Your House", opponent="Cameron Grimes",
         stip="Singles, second reign begins", title="NXT North American Championship"),
    dict(result="W", date="2022-07-05", promo="WWE",
         event="NXT", opponent="Grayson Waller",
         stip="Singles", title="NXT North American Championship"),
    dict(result="W", date="2022-08-16", promo="WWE",
         event="NXT", opponent="Giovanni Vinci",
         stip="Singles", title="NXT North American Championship"),
    dict(result="W", date="2022-09-04", promo="WWE",
         event="NXT Worlds Collide", opponent="Ricochet",
         stip="Singles", title="NXT North American Championship"),
    dict(result="L", date="2022-09-13", promo="WWE",
         event="NXT", opponent="Solo Sikoa",
         stip="Singles. The 101-day reign ends", title="NXT North American Championship"),
    dict(result="L", date="2022-10-22", promo="WWE", type="tag",
         event="NXT Halloween Havoc", opponent="The vacant-title field",
         stip="Multi-man match for the vacant title", title="NXT North American Championship"),
    dict(result="L", date="2022-12-10", promo="WWE", type="tag",
         event="NXT Deadline", opponent="Grayson Waller and the Iron Survivor field",
         stip="Iron Survivor Challenge, Waller wins", title=""),
    dict(result="W", date="2023-04-01", promo="WWE", landmark=True,
         event="NXT Stand & Deliver, Los Angeles", opponent="Bron Breakker",
         stip="Singles. Ends Breakker's 362-day reign", title="NXT Championship"),
    dict(result="W", date="2023-05-28", promo="WWE",
         event="NXT Battleground", opponent="Bron Breakker",
         stip="Singles, rematch", title="NXT Championship"),
    dict(result="W", date="2023-05-30", promo="WWE",
         event="NXT", opponent="Noam Dar",
         stip="Singles", title="NXT Championship"),
    dict(result="W", date="2023-06-27", promo="WWE",
         event="NXT Gold Rush Night 2", opponent="Baron Corbin",
         stip="Singles", title="NXT Championship"),
    dict(result="W", date="2023-07-30", promo="WWE",
         event="NXT Great American Bash", opponent="Ilja Dragunov",
         stip="Singles", title="NXT Championship"),
    dict(result="L", date="2023-09-30", promo="WWE", landmark=True,
         event="NXT No Mercy", opponent="Ilja Dragunov",
         stip="Singles, NXT's 2023 Match of the Year. The 182-day reign ends",
         title="NXT Championship"),
    dict(result="W", date="2023-10-17", promo="WWE", type="tag",
         event="NXT", opponent="Fatal four-way field",
         stip="Fatal four-way, earns a title shot", title=""),
    dict(result="L", date="2023-10-31", promo="WWE",
         event="NXT Halloween Havoc Night 2", opponent="Ilja Dragunov",
         stip="Singles, with Trick Williams out after a backstage attack", title="NXT Championship"),
    dict(result="W", date="2023-12-09", promo="WWE",
         event="NXT Deadline", opponent="Lexis King",
         stip="Singles", title=""),
    dict(result="L", date="2024-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2024 men's Rumble field",
         stip="Royal Rumble, entered No. 5", title=""),
    dict(result="L", date="2024-02-04", promo="WWE", type="tag", landmark=True,
         event="NXT Vengeance Day", opponent="The opposing finalists",
         stip="Dusty Rhodes Tag Team Classic final with Trick Williams; Hayes hits him with a chair after",
         title=""),
    dict(result="L", date="2024-04-06", promo="WWE", landmark=True,
         event="NXT Stand & Deliver, Philadelphia", opponent="Trick Williams",
         stip="Singles, the grudge match after the betrayal", title=""),
    dict(result="L", date="2024-04-16", promo="WWE",
         event="NXT", opponent="Trick Williams",
         stip="Steel cage. His final NXT match", title=""),
    # ------------------------------------------------------------ SmackDown
    dict(result="L", date="2024-07-06", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The men's ladder match field",
         stip="Money in the Bank ladder match", title=""),
    dict(result="NC", date="2024-10-25", promo="WWE",
         event="SmackDown", opponent="Andrade",
         stip="Game 7 of a best-of-seven, LA Knight refereeing. Series ends 3-3-1", title=""),
    dict(result="L", date="2024-11-02", promo="WWE", type="tag",
         event="Crown Jewel, Riyadh", opponent="LA Knight, Andrade",
         stip="Triple threat, Knight retains", title="WWE United States Championship"),
    dict(result="L", date="2025-01-31", promo="WWE",
         event="SmackDown", opponent="Jimmy Uso",
         stip="Singles, rematch after a January 17 DQ finish", title=""),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 men's Rumble field",
         stip="Royal Rumble, entered No. 4, eliminated by Bron Breakker", title=""),
    dict(result="W", date="2025-02-14", promo="WWE",
         event="SmackDown", opponent="R-Truth",
         stip="Singles, Truth's SmackDown brand debut", title=""),
    dict(result="W", date="2025-04-18", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The battle royal field",
         stip="Andre the Giant Memorial Battle Royal, eliminates Andrade last", title=""),
    dict(result="W", date="2025-09-16", promo="WWE", type="tag",
         event="NXT Homecoming", opponent="DIY",
         stip="Tag, reunited with Trick Williams; The Miz helps", title=""),
    dict(result="W", date="2025-12-26", promo="WWE", landmark=True,
         event="SmackDown (taped December 19)", opponent="Ilja Dragunov",
         stip="Open challenge. Only main-roster title", title="WWE United States Championship"),
    dict(result="W", date="2026-01-16", promo="WWE",
         event="SmackDown", opponent="Leon Slater",
         stip="Open challenge", title="WWE United States Championship"),
    dict(result="L", date="2026-02-20", promo="WWE", type="tag",
         event="SmackDown", opponent="Trick Williams, Damian Priest",
         stip="Triple threat, Elimination Chamber qualifier; Williams wins", title=""),
    dict(result="L", date="2026-03-27", promo="WWE", landmark=True,
         event="SmackDown", opponent="Sami Zayn",
         stip="Open challenge; Trick Williams's errant punch sets up the Helluva Kick",
         title="WWE United States Championship"),
    dict(result="L", date="2026-08-14", promo="WWE",
         event="SmackDown", opponent="Baron Corbin",
         stip="Singles, End of Days after four First 48s", title="WWE United States Championship"),
]

DATA = dict(
    slug="carmelo-hayes",
    name="Carmelo Hayes",
    realname="Christian Brigham",
    epithet="HIM",
    hook="Titles, Record & Career",
    art="carmelo-hayes",

    meta_desc=("Carmelo Hayes went from Christian Casanova on the New England indies to the last "
               "NXT Cruiserweight Champion, two-time North American Champion, NXT Champion and "
               "US Champion. Trick Williams, The 946, full record, titles and FAQ."),
    og_desc=("The final NXT Cruiserweight Champion, 182 days as NXT Champion, a 98-day US title "
             "reign, and a heel turn into The 946 on Raw in October 2026."),
    tw_desc="Carmelo Hayes: indie Triple Crown, NXT Champion, US Champion, now with The 946.",

    # ---------------------------------------------------------------- identity bar
    debut_label="DEBUT",
    debut_year="2014",
    height_imp="5&#8242;10&#8243;",
    weight_lb="210",
    vitals_tagline="Melo Don't Miss",
    support_note="Merch &middot; Games &middot; Watch",
    x_url="https://x.com/Carmelo_WWE",
    ig_url="https://www.instagram.com/carmelo_wwe/",
    sp_items=[
        dict(ic="CH", title="Carmelo Hayes Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable since WWE 2K23, including WWE 2K26",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/carmelo-hayes"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NXT Champion &middot; US Champion &middot; the last Cruiserweight Champion &middot; he is HIM",
    hero_tag="Framingham, Massachusetts &middot; <em>Indies &middot; NXT &middot; SmackDown &middot; Raw &middot; 2014&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw, with The 946",
    now_tail=(" &middot; joined Royce Keys's group by attacking The Bloodline on October 12, 2026; "
              "no title since losing the US Championship on March 27 &middot; as of November 9, 2026"),
    hstats=[
        dict(value="2",   x=True,  label="NA Titles"),
        dict(value="182", x=False, label="Day NXT Title Reign"),
        dict(value="98",  x=False, label="Day US Title Reign"),
        dict(value="3",   x=False, label="Overall Pick, 2024 Draft"),
    ],
    ghost_link="From the Chaotic Wrestling Triple Crown to the last Cruiserweight title in WWE",
    vlabel="Debut 2014 &middot; Framingham, Massachusetts",
    mono="CH",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Carmelo Hayes</b> spent seven years on the New England independents before WWE "
        "signed him. He debuted for Chaotic Wrestling on April 12, 2014 as Chris­tian Casanova, "
        "worked a Michael Jackson gimmick billed as \"The Thriller of New England,\" and became "
        "Chaotic's twelfth Triple Crown Champion on August 30, 2019. He also held the Limitless "
        "Wrestling World Championship before WWE signed him on February 12, 2021. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">182</span>'
        '<span class="pull-cap">days as NXT Champion, April 1 to September 30, 2023</span></span>'
        "NXT is where he built the name. He won the 2021 Breakout Tournament, cashed in its "
        "title-shot contract on Isaiah \"Swerve\" Scott for the North American Championship on "
        "October 12, 2021, and beat Roderick Strong on January 4, 2022 to unify it with the "
        "Cruiserweight title. That made him the last NXT Cruiserweight Champion. He won the "
        "North American title a second time, then beat Bron Breakker for the NXT Championship "
        "at Stand &amp; Deliver on April 1, 2023 and held it 182 days.",

        "Trick Williams was at his side for all of it. Williams came in as his friend and hype "
        "man in the Trick Melo Gang, and in August 2023 told Hayes to go shine on his own. On "
        "February 4, 2024, after the two lost the Dusty Rhodes Tag Team Classic final at "
        "Vengeance Day, Hayes hit Williams with a steel chair. He later admitted he was behind "
        "the October 2023 backstage attack on Williams too, saying Williams was stealing his "
        "spotlight. Williams beat him at Stand &amp; Deliver on April 6, 2024 and in a steel "
        "cage on April 16, which was Hayes's last NXT match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No.&nbsp;3</span>'
        '<span class="pull-cap">overall pick in the 2024 Draft, the first NXT talent taken in round one</span></span>'
        "Ten days later SmackDown took him third overall in the 2024 Draft. WWE.com calls him "
        "the first NXT Superstar drafted in the first round.",

        "One number needs its counting rule. Hayes won the United States Championship from Ilja "
        "Dragunov in an open challenge taped on December 19, 2025 and lost it to Sami Zayn on "
        "March 27, 2026. Counted from the taping, that is 98 days. WWE counts from the night "
        "the episode aired, December 26, which makes it 91. This dossier prints 98 and notes "
        "both. A second point: the NXT Championship is not a world title by WWE's own "
        "classification, so this page counts no world titles for him.",

        "The main-roster run has been mostly near misses. He lost a US title triple threat at "
        "Crown Jewel in 2024, teamed with The Miz as \"Melo Don't Miz\" in 2025, and won the "
        "Andre the Giant Memorial Battle Royal on April 18, 2025. The Miz turned on him that "
        "September, which made him a fan favorite again. The US title reign followed. Trick "
        "Williams cost him that title on March 27, 2026, and Hayes missed WrestleMania 42 "
        "three weeks later. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">946</span>'
        '<span class="pull-cap">the Raw faction he joined on October 12, 2026</span></span>'
        "Baron Corbin beat him for the US title on SmackDown on August 14. Hayes went quiet for "
        "weeks, then came back on Raw on October 12, 2026, attacked The Bloodline, and joined "
        "Royce Keys's group The 946. As of November 9, 2026 he holds no title and works on Raw "
        "as a heel.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "ROH", "IND"],
        promo_labels={"WWE": "WWE / NXT", "ROH": "ROH", "IND": "Indie"},
        stats=[
            ("2&times;", "NA titles"),
            ("1",        "NXT title"),
            ("1",        "US title"),
            ("1",        "Cruiserweight, the last"),
            ("182",      "Day NXT reign"),
            ("2025",     "Battle Royal win"),
        ],
        lead=("Every title change we could date, his NXT Championship defenses, the Trick "
              "Williams matches, and the TV milestones from his 2014 debut to his August 14, 2026 "
              "US title match with Baron Corbin. This is a highlight set, not a career count, and "
              "no career win&ndash;loss total is published because none was verified. NXT matches "
              "are filed under WWE. Filter by match type, tap any column header to sort, and turn "
              "spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",        "WWE United States"),
            ("1",        "NXT Championship"),
            ("2&times;", "NXT North American"),
            ("1",        "NXT Cruiserweight"),
        ],
        lead=("Five WWE reigns across four championships, plus a run of New England indie belts. "
              "WWE.com says he was the first to hold the Cruiserweight, North American and NXT "
              "titles."),
        rows=[
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="2025&ndash;26, won from Ilja Dragunov in an open challenge taped December 19, "
                     "2025 and aired December 26; defended against Johnny Gargano, Shinsuke "
                     "Nakamura, Dragunov twice, Leon Slater, Rey Fenix, Matt Cardona and El Hijo de "
                     "Dr. Wagner Jr.; lost to Sami Zayn on SmackDown on March 27, 2026 after Trick "
                     "Williams's errant punch. <b>98 days</b> from the taping, 91 as WWE counts it"),
            dict(ic="N", name="NXT Championship", count="1",
                 sub="2023, won from Bron Breakker at Stand &amp; Deliver on April 1, ending a "
                     "362-day reign; retained against Breakker, Noam Dar, Baron Corbin and Ilja "
                     "Dragunov; lost to Dragunov at No Mercy on September 30 after <b>182 days</b>. "
                     "WWE does not class this title as a world championship"),
            dict(ic="NA", name="NXT North American Championship", count="2",
                 sub="2021&ndash;22, cashed in on Isaiah \"Swerve\" Scott on October 12, 2021; lost "
                     "a five-way ladder match to Cameron Grimes at Stand &amp; Deliver on April 2, "
                     "2022 after 172 days &middot; 2022, regained from Grimes at In Your House on "
                     "June 4; beat Grayson Waller, Giovanni Vinci and Ricochet; lost to Solo Sikoa "
                     "on September 13 after 101 days"),
            dict(ic="CW", name="NXT Cruiserweight Championship", count="1",
                 sub="2022, beat Roderick Strong at New Year's Evil on January 4 to unify it with "
                     "the North American title. The Cruiserweight title was retired, so he is its "
                     "<b>final champion</b>"),
            dict(ic="CH", name="Chaotic Wrestling titles", count="4",
                 sub="Heavyweight twice (March 29, 2019 over J.T. Dunn; August 30, 2019 over "
                     "Anthony Greene, for the Triple Crown), New England (March 17 to August 4, "
                     "2017) and Tag Team with Triplelicious as Killanova Inc. (2018)"),
            dict(ic="LW", name="Limitless Wrestling World Championship", count="1",
                 sub="Won the Vacationland Cup on December 19, 2020; lost to Daniel Garcia on "
                     "March 19, 2021, a month after signing with WWE"),
            dict(ic="NE", name="NCW New England Championship", count="1",
                 sub="June 19 to September 25, 2015. Also listed: Liberty States Heavyweight, LPW "
                     "Tag Team (with Elia Markopoulos) and NEW Live Championships"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Three alliances. Two ended with somebody getting hit.",
        cards=[
            dict(era="NXT &middot; 2021&ndash;24",
                 name="Trick Melo Gang",
                 members="Carmelo Hayes and Trick Williams",
                 desc="Formed after the 2021 Breakout Tournament, with Williams as the friend and "
                      "hype man. Heels at first, fan favorites from April 2023. Williams ended it "
                      "amicably in August 2023. Hayes ended it for good with a chair on February 4, "
                      "2024. They teamed once more at NXT Homecoming on September 16, 2025."),
            dict(era="SmackDown &middot; 2025",
                 name="Melo Don't Miz",
                 members="Carmelo Hayes and The Miz",
                 desc="Started February 21, 2025, named after Hayes's catchphrase \"Melo Don't "
                      "Miss.\" The Miz attacked him in September 2025 as Hayes went to accept Sami "
                      "Zayn's US title open challenge."),
            dict(era="Raw &middot; 2026&ndash;present",
                 name="The 946",
                 members="Royce Keys, Jaida Parker, Bronco Nima, Lucien Price, Carmelo Hayes, Cruz Montana",
                 desc="The group that has targeted The Bloodline since August 2026. Hayes joined on "
                      "October 12, 2026 by attacking Solo Sikoa and the Usos at the end of Raw. "
                      "Wrestling Inc reports that Keys asked WWE to bring him in."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two names, four versions of the same confidence.",
        cards=[
            dict(mono="CC", era="Indies &middot; 2014&ndash;21", name="Christian Casanova",
                 desc="The New England name. A Michael Jackson gimmick with the moonwalk, billed as "
                      "\"The Thriller of New England,\" then a heel turn in November 2016. Chaotic "
                      "Wrestling Triple Crown, Limitless World Champion, and an ROH debut win in "
                      "July 2019."),
            dict(mono="HIM", era="NXT &middot; 2021&ndash;24", name="HIM",
                 desc="Carmelo Hayes, with Trick Williams as his hype man. The Breakout Tournament, "
                      "the last Cruiserweight title, two North American reigns, the NXT title, "
                      "then the turn on Trick Williams."),
            dict(mono="MD", era="SmackDown &middot; 2024&ndash;26", name="Melo Don't Miss",
                 desc="Drafted third overall in 2024. A heel through the Andrade series and the Miz "
                      "team, then a fan favorite after the Miz turned on him in September 2025, and "
                      "US Champion for 98 days."),
            dict(mono="946", era="Raw &middot; 2026&ndash;present", name="The 946 heel",
                 desc="Back on TV on October 12, 2026 after weeks away, attacking The Bloodline with "
                      "Royce Keys's group. A heel again for the first time since September 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twelve years, five promotions' belts, one hype man turned rival.",
        rows=[
            dict(year="2014", title="Christian Casanova",
                 desc="Debuts for Chaotic Wrestling on April 12, losing to Mikey Webb, after "
                      "training under Brian Fury at the New England Pro Wrestling Academy."),
            dict(year="2015&ndash;18", title="New England titles",
                 desc="NCW New England Champion in 2015, Chaotic New England Champion in 2017, "
                      "Chaotic tag champion with Triplelicious in 2018."),
            dict(year="2019", title="Triple Crown and ROH",
                 desc="Wins the Chaotic Heavyweight title on March 29, debuts for Ring of Honor with "
                      "a win over Jimmy Preston on July 21, and wins the Chaotic title again on "
                      "August 30 to complete the Triple Crown."),
            dict(year="2020", title="Limitless World Champion",
                 desc="Teams with Tasha Steelz as Culture SZN at GCW For The Culture on October 9 "
                      "and wins the Vacationland Cup for the Limitless title on December 19."),
            dict(year="2021", title="Signed and on TV",
                 desc="Signs with WWE on February 12. Loses to Kushida on his NXT debut on June 1, "
                      "wins the Breakout Tournament on August 24, and cashes in on Swerve Scott for "
                      "the North American title on October 12."),
            dict(year="2022", title="The last Cruiserweight Champion",
                 desc="Unifies the titles over Roderick Strong on January 4, loses the North "
                      "American title in a ladder match on April 2, wins it back on June 4, and "
                      "loses it to Solo Sikoa on September 13."),
            dict(year="2023", title="NXT Champion",
                 desc="Beats Bron Breakker at Stand & Deliver on April 1 and holds the title 182 "
                      "days until Ilja Dragunov beats him at No Mercy on September 30, in NXT's "
                      "Match of the Year."),
            dict(year="2024", title="The chair, then SmackDown",
                 desc="Turns on Trick Williams at Vengeance Day on February 4, loses to him at Stand "
                      "& Deliver and in a cage, and goes to SmackDown as the No. 3 draft pick on "
                      "April 26. Feuds with Andrade and loses a US title triple threat at Crown "
                      "Jewel on November 2."),
            dict(year="2025", title="Battle Royal, then gold",
                 desc="Teams with The Miz from February 21, wins the Andre the Giant Memorial Battle "
                      "Royal on April 18, gets engaged to Kelani Jordan on July 1, turns face when "
                      "the Miz attacks him in September, and wins the US title from Ilja Dragunov at "
                      "a December 19 taping."),
            dict(year="2026", title="Title lost, then The 946",
                 desc="Loses the US title to Sami Zayn on March 27 and misses WrestleMania 42. A July "
                      "10 match with Trick Williams ends in a DQ when Baron Corbin returns, and "
                      "Corbin beats him for the title on August 14. Joins The 946 on Raw on October "
                      "12."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he went through, and who went through him.",
        cards=[
            dict(name="Trick Williams", slug="trick-williams",
                 desc="Best friend and hype man from 2021. Hayes hit him with a chair on February 4, "
                      "2024 and admitted ordering the October 2023 backstage attack. Williams beat "
                      "him at Stand & Deliver and in a cage. In 2026 Williams beat him in an "
                      "Elimination Chamber qualifier and cost him the US title with an errant punch "
                      "on March 27."),
            dict(name="Ilja Dragunov",
                 desc="Hayes retained the NXT title against him at the Great American Bash in July "
                      "2023, then lost it to him at No Mercy that September in NXT's Match of the "
                      "Year. In December 2025 Hayes took the US title from him in an open challenge "
                      "and beat him twice more in defenses."),
            dict(name="Bron Breakker", slug="bron-breakker",
                 desc="Hayes ended Breakker's 362-day NXT Championship reign at Stand & Deliver on "
                      "April 1, 2023 and beat him again at Battleground on May 28."),
            dict(name="Andrade",
                 desc="A best-of-seven series on SmackDown in 2024 that finished 3&ndash;3&ndash;1 "
                      "after LA Knight, refereeing game 7, attacked both men on October 25. They met "
                      "again at Crown Jewel and in the final two of the 2025 Battle Royal."),
            dict(name="The Miz", slug="the-miz",
                 desc="Partner from February 2025 as Melo Don't Miz. The Miz attacked him in "
                      "September 2025, the turn that made Hayes a fan favorite."),
            dict(name="Baron Corbin",
                 desc="Back in WWE in July 2026, Corbin threw Hayes off the ropes to end his July 10 "
                      "match with Trick Williams, then beat him for the US title on August 14 with "
                      "End of Days."),
            dict(name="The Bloodline",
                 desc="His first target in The 946. He attacked Solo Sikoa and the Usos on Raw on "
                      "October 12, 2026 and was part of the beatdown that put Jey Uso through the "
                      "announce desk on November 2."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A video game regular since 2023, and a rankings name.",
        rows=[
            dict(when="2023&ndash;", title="WWE 2K", kind="Game",
                 desc="Debuted in WWE 2K23, then on the roster in WWE 2K24, 2K25 and 2K26."),
            dict(when="2023", title="ESPN 30 under 30", kind="Ranking",
                 desc="No. 7 on ESPN's list of the 30 best pro wrestlers under 30. Also listed in "
                      "the 2023 PWI 500."),
            dict(when="2026", title="On missing WrestleMania", kind="Interview",
                 desc="To Michael Fairman in Las Vegas the week of WrestleMania 42: \"It sucked, it "
                      "definitely sucked and it was heartbreaking.\" (Sports Illustrated)"),
            dict(when="Catchphrase", title="\"Melo Don't Miss\"", kind="Line",
                 desc="His catchphrase, which named the 2025 team with The Miz. WWE.com's bio opens "
                      "with the other one: he is HIM."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the rules that make them true.",
        stats=[
            ("Last", "NXT Cruiserweight Champion"),
            ("No. 3", "2024 Draft pick"),
            ("12th", "Chaotic Triple Crown"),
        ],
        rows=[
            dict(name="First to hold the Cruiserweight, North American and NXT Championships",
                 sub="WWE.com's wording. Cruiserweight and North American in 2021&ndash;22, NXT in 2023."),
            dict(name="Final NXT Cruiserweight Champion",
                 sub="January 4, 2022, over Roderick Strong at New Year's Evil. The title was retired "
                     "on unification."),
            dict(name="First NXT Superstar drafted in the first round",
                 sub="No. 3 overall to SmackDown, April 26, 2024 (WWE.com)."),
            dict(name="NXT 2023 Match of the Year",
                 sub="His title loss to Ilja Dragunov at No Mercy, September 30, 2023."),
            dict(name="2025 Andre the Giant Memorial Battle Royal winner",
                 sub="SmackDown, April 18, 2025, eliminating Andrade last."),
            dict(name="2021 NXT Breakout Tournament winner",
                 sub="Final on August 24, 2021. The title-shot contract won him the North American "
                     "title seven weeks later."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. No world titles "
                  "are counted because WWE does not class the NXT Championship as a world title. "
                  "He had not wrestled at WrestleMania as of November 9, 2026."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X / Twitter", v="@Carmelo_WWE", href="https://x.com/Carmelo_WWE"),
        dict(k="Instagram", v="@carmelo_wwe", href="https://www.instagram.com/carmelo_wwe/"),
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/carmelo-hayes"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Carmelo_Hayes"),
        dict(k="Wrestling Inc.", v="US title lost to Sami Zayn, March 27, 2026",
             href="https://www.wrestlinginc.com/2134158/wwe-united-states-champion-carmelo-hayes-dethroned-open-challenge-sami-zayn-trick-williams-interference"),
        dict(k="Wrestling Inc.", v="Why he joined The 946",
             href="https://www.wrestlinginc.com/2284909/carmelo-hayes-946-wwe-raw-royce-keys/"),
        dict(k="Sports Illustrated", v="On the title loss and WrestleMania 42",
             href="https://www.si.com/fannation/wrestling/wwe/carmelo-hayes-reacts-to-dropping-men-u-s-title-and-missing-wrestlemania-42"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/carmelo-hayes.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Carmelo Hayes's real name?",
            a="Chris­tian Brigham. He was born on August 1, 1994 in Framingham, Massachusetts, and "
              "wrestled on the New England independents as <b>Chris­tian Casanova</b> from 2014 to 2021.",
            q_ld="What is Carmelo Hayes's real name?",
            a_ld="Carmelo Hayes's real name is Christian Brigham. He was born on August 1, 1994 in "
                 "Framingham, Massachusetts, and wrestled on the New England independent circuit as "
                 "Christian Casanova from 2014 until he signed with WWE in 2021."),
        dict(
            q="Is Carmelo Hayes on Raw or SmackDown?",
            a="Raw, as of November 9, 2026. He spent 2024 to August 2026 on SmackDown, then joined "
              "<b>The 946</b> on Raw on October 12, 2026. His WWE.com profile still shows a "
              "SmackDown logo.",
            q_ld="Is Carmelo Hayes on Raw or SmackDown?",
            a_ld="As of November 9, 2026, Carmelo Hayes appears on WWE Raw as a member of The 946. "
                 "He was on SmackDown from the April 2024 Draft until August 2026 and joined The 946 "
                 "on Raw on October 12, 2026."),
        dict(
            q="Why did Carmelo Hayes join The 946?",
            a="On screen, he returned after weeks away and attacked The Bloodline at the end of Raw "
              "on October 12, 2026. Off screen, Wrestling Inc, citing False Finish, reported that "
              "group leader Royce Keys asked WWE to bring him in.",
            q_ld="Why did Carmelo Hayes join The 946?",
            a_ld="Carmelo Hayes joined The 946 on WWE Raw on October 12, 2026 by attacking The "
                 "Bloodline at the end of the show. Wrestling Inc, citing False Finish, reported "
                 "that 946 leader Royce Keys asked WWE to bring Hayes into the group."),
        dict(
            q="Has Carmelo Hayes been NXT Champion?",
            a="Once. He beat Bron Breakker at Stand &amp; Deliver on <b>April 1, 2023</b> and lost "
              "to Ilja Dragunov at No Mercy on September 30, 2023, after 182 days.",
            q_ld="Has Carmelo Hayes been NXT Champion?",
            a_ld="Yes. Carmelo Hayes won the NXT Championship from Bron Breakker at NXT Stand and "
                 "Deliver on April 1, 2023 and lost it to Ilja Dragunov at NXT No Mercy on September "
                 "30, 2023, a reign of 182 days."),
        dict(
            q="Was Carmelo Hayes United States Champion?",
            a="Yes, once. He beat Ilja Dragunov in an open challenge taped December 19, 2025 and "
              "lost to Sami Zayn on March 27, 2026. That is 98 days from the taping, or 91 as WWE "
              "counts it from the December 26 air date.",
            q_ld="Was Carmelo Hayes the WWE United States Champion?",
            a_ld="Yes. Carmelo Hayes won the WWE United States Championship from Ilja Dragunov in an "
                 "open challenge taped on December 19, 2025 and aired December 26, 2025. He lost it "
                 "to Sami Zayn on SmackDown on March 27, 2026, a reign of 98 days from the taping or "
                 "91 days as WWE recognizes it."),
        dict(
            q="Why did Carmelo Hayes turn on Trick Williams?",
            a="He said Williams was stealing his spotlight. After they lost the Dusty Rhodes Tag "
              "Team Classic final at Vengeance Day on February 4, 2024, Hayes hit him with a chair, "
              "and he later admitted he was behind the October 2023 backstage attack. Williams beat "
              "him at Stand &amp; Deliver on April 6, 2024.",
            q_ld="Why did Carmelo Hayes turn on Trick Williams?",
            a_ld="Carmelo Hayes said Trick Williams was stealing his spotlight. He attacked Williams "
                 "with a steel chair after they lost the Dusty Rhodes Tag Team Classic final at NXT "
                 "Vengeance Day on February 4, 2024, and later admitted he had been behind an "
                 "October 2023 backstage attack on Williams. Williams beat Hayes at NXT Stand and "
                 "Deliver on April 6, 2024."),
        dict(
            q="Was Carmelo Hayes the last NXT Cruiserweight Champion?",
            a="Yes. As North American Champion he beat Cruiserweight Champion Roderick Strong at New "
              "Year's Evil on <b>January 4, 2022</b> to unify the titles, and the Cruiserweight "
              "title was retired.",
            q_ld="Was Carmelo Hayes the last NXT Cruiserweight Champion?",
            a_ld="Yes. Carmelo Hayes, then NXT North American Champion, beat NXT Cruiserweight "
                 "Champion Roderick Strong at NXT New Year's Evil on January 4, 2022 to unify the "
                 "two titles. The Cruiserweight Championship was retired, making Hayes its final "
                 "champion."),
        dict(
            q="Has Carmelo Hayes wrestled at WrestleMania?",
            a="Not as of November 9, 2026. He lost the US title three weeks before WrestleMania 42 "
              "and was left off the card. His 2025 Andre the Giant Memorial Battle Royal win "
              "happened on SmackDown, not at WrestleMania.",
            q_ld="Has Carmelo Hayes wrestled at WrestleMania?",
            a_ld="As of November 9, 2026, Carmelo Hayes has not wrestled a match at WrestleMania. He "
                 "lost the United States Championship on March 27, 2026 and was not on the "
                 "WrestleMania 42 card. His 2025 Andre the Giant Memorial Battle Royal win took "
                 "place on SmackDown."),
        dict(
            q="What is Carmelo Hayes's finisher?",
            a="Nothing But Net, the move WWE.com lists. He also uses the First 48; he hit it four "
              "times in his August 14, 2026 title match with Baron Corbin.",
            q_ld="What is Carmelo Hayes's finishing move?",
            a_ld="Carmelo Hayes's finishing move is Nothing But Net, as listed on his WWE.com "
                 "profile. He also uses a move called the First 48."),
        dict(
            q="Who is Carmelo Hayes engaged to?",
            a="WWE wrestler Kelani Jordan (Lea Mitchell). They got engaged on July 1, 2025 and "
              "announced it on July 5.",
            q_ld="Who is Carmelo Hayes engaged to?",
            a_ld="Carmelo Hayes is engaged to WWE wrestler Kelani Jordan, whose real name is Lea "
                 "Mitchell. They became engaged on July 1, 2025 and announced it on July 5, 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Christian Brigham"),
        dict(label="Born", value="August 1, 1994", sub="Framingham, Massachusetts &middot; age 32"),
        dict(label="Billed from", value="Boston, Mass.", sub="WWE.com &middot; Worcester also used"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm, billed"),
        dict(label="Weight", value="210 lb", sub="95 kg, billed"),
        dict(label="Trained by", value="Brian Fury", sub="New England Pro Wrestling Academy"),
        dict(label="Debut", value="April 12, 2014", sub="Chaotic Wrestling, as Christian Casanova"),
        dict(label="Signed", value="February 12, 2021", sub="NXT debut June 1, 2021"),
        dict(label="Drafted", value="April 26, 2024", sub="SmackDown, No. 3 overall"),
        dict(label="Finisher", value="Nothing But Net", sub="also the First 48"),
        dict(label="Faction", value="The 946", sub="Raw, since October 12, 2026"),
        dict(label="Also known as", value="Christian Casanova &middot; HIM &middot; Melo"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1994-08-01",
    bornplace="Framingham, Massachusetts, U.S.",
    nationality="United States",
    height_cm=178,
    weight_kg=95,
    ld=dict(
        alternateName=["Christian Brigham", "Christian Casanova", "Melo"],
        award=["WWE United States Championship (1 reign, 2025-2026)",
               "NXT Championship (1 reign, 2023)",
               "NXT North American Championship (2 reigns, 2021-2022)",
               "NXT Cruiserweight Championship (final champion, 2022)",
               "NXT Breakout Tournament winner (2021)",
               "Andre the Giant Memorial Battle Royal winner (2025)",
               "Chaotic Wrestling Triple Crown Champion (2019)",
               "Limitless Wrestling World Championship (1 reign, 2020-2021)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Independent wrestling"],
        description="Carmelo Hayes is an American professional wrestler signed to WWE. As "
                    "Christian Casanova he became a Chaotic Wrestling Triple Crown Champion and "
                    "Limitless Wrestling World Champion. In NXT he won the 2021 Breakout "
                    "Tournament, two NXT North American Championships, the final NXT Cruiserweight "
                    "Championship and the NXT Championship. Drafted to SmackDown third overall in "
                    "2024, he won the 2025 Andre the Giant Memorial Battle Royal and held the WWE "
                    "United States Championship from December 2025 to March 2026. In October 2026 "
                    "he joined The 946 on Raw.",
        sameAs=["https://x.com/Carmelo_WWE",
                "https://www.instagram.com/carmelo_wwe/",
                "https://en.wikipedia.org/wiki/Carmelo_Hayes",
                "https://www.wwe.com/superstars/carmelo-hayes"],
    ),
)
