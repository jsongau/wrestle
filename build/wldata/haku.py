# -*- coding: utf-8 -*-
"""Haku - dossier data.

Compiled November 30, 2026, from data/haku.md (every fact there carries a URL).
New page, nothing harvested. Haku (Tonga Fifita) is retired from regular
wrestling and, as of the last sourced report, managed his sons Tama Tonga and
Talla Tonga, the MFT, on SmackDown in 2026. The web search budget ran out during
this session, so the "now" line states the sourced 2026 role, not a fresh check.

Deliberate omissions:
  * TV-PG: real-life altercation anecdotes that appear in Wikipedia and in shoot
    interviews are left out entirely. The page describes his reputation only
    through WWE.com's own line about "intimidation and toughness."
  * No career win-loss total. The table is a highlight set of dated bouts with
    a sourced result.
  * Left out of the table because no source gave a result or a day: Survivor
    Series 1987 (Haku pinned Dynamite Kid; team result not opened), the October
    1988 Saturday Night's Main Event match with Hulk Hogan, the 1996 World War 3
    and Starrcade tag title losses to the Outsiders, the January 5, 2016 New
    Japan ten-man (opponents not named), and the 1992 SWS title wins (opponents
    not named for the first). They appear in prose and the titles grid.
  * No Signature section. No star rating for any Haku match was verified.
  * No walk-out band. No entrance theme was verified.
  * No social links. No official account was verified.
  * WWC (Puerto Rico) titles carry no dates or reign counts in the opened text;
    they appear as one grouped line.
  * Slot 5 is "factions": the Islanders, the Heenan Family, the Colossal
    Connection, the Dungeon of Doom, the Faces of Fear, the Firing Squad and the
    MFT all have sourced membership.
"""

ROWS = [
    # ---- WWF, first run
    dict(result="W", date="1988-03-27", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IV", opponent="The British Bulldogs & Koko B. Ware",
         stip="Six-man, with Tama and Bobby Heenan; Heenan pinned Ware, 7:30", title=""),
    dict(result="L", date="1988-12-17", promo="WWF",
         event="The Spectrum", opponent="Randy Savage",
         stip="Title challenge as King Haku", title="WWF Championship"),
    dict(result="W", date="1989-01-15", promo="WWF", landmark=True,
         event="Royal Rumble", opponent="Harley Race",
         stip="King Haku keeps the crown against its former owner", title="King of the WWF crown"),
    dict(result="L", date="1989-04-02", promo="WWF",
         event="WrestleMania V", opponent="Hercules",
         stip="Singles, 6:57, Heenan in Haku's corner", title=""),
    dict(result="L", date="1989-05-13", promo="WWF",
         event="WWF Superstars", opponent="Jim Duggan",
         stip="Duggan takes the crown and becomes King Duggan", title="King of the WWF crown"),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Ultimate Warriors",
         stip="Heenan Family, 4-on-4 elimination; Warrior pinned Heenan last at 20:28", title=""),
    dict(result="W", date="1989-12-13", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Huntsville", opponent="Demolition",
         stip="With Andre the Giant as the Colossal Connection; aired December 30",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1990-04-01", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VI", opponent="Demolition",
         stip="Haku worked the match alone; Andre never tagged in; titles lost",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1991-03-24", promo="WWF", type="tag",
         event="WrestleMania VII", opponent="The Rockers",
         stip="With The Barbarian; Shawn Michaels pinned Haku with a flying bodypress, 10:33", title=""),
    # ---- WCW as Meng
    dict(result="W", date="1995-03-19", promo="WCW",
         event="Uncensored", opponent="Jim Duggan",
         stip="Singles, as Meng", title=""),
    dict(result="L", date="1995-06-18", promo="WCW", landmark=True,
         event="The Great American Bash", opponent="Sting",
         stip="Tournament final for the vacant title", title="WCW United States Championship"),
    dict(result="L", date="1995-09-17", promo="WCW", type="tag",
         event="Fall Brawl", opponent="Hulk Hogan, Randy Savage, Sting & Lex Luger",
         stip="WarGames, Dungeon of Doom team", title=""),
    dict(result="L", date="1996-01-27", promo="WCW",
         event="WCW", opponent="Johnny B. Badd",
         stip="Title challenge", title="WCW World Television Championship"),
    dict(result="W", date="1996-03-24", promo="WCW", type="tag",
         event="Uncensored", opponent="Hulk Hogan & Randy Savage",
         stip="Towers of Doom, eight-on-two with Ric Flair, Arn Anderson, The Barbarian and others",
         title=""),
    dict(result="L", date="1998-08-10", promo="WCW",
         event="Monday Nitro", opponent="Goldberg",
         stip="Goldberg's streak reaches 160-0", title=""),
    dict(result="W", date="2001-01-14", promo="WCW", landmark=True,
         event="Sin", opponent="Terry Funk",
         stip="Title change; Meng is the last WCW Hardcore Champion", title="WCW Hardcore Championship"),
    # ---- WWF return
    dict(result="L", date="2001-07-23", promo="WWF",
         event="Jakked/Metal taping, Buffalo", opponent="Shawn Stasiak",
         stip="His last WWF TV taping", title=""),
    # ---- later
    dict(result="L", date="2012-09-14", promo="IND", type="tag",
         event="Chikara King of Trios", opponent="Team ROH",
         stip="Faces of Pain, with The Barbarian and The Warlord; round one", title=""),
    dict(result="L", date="2016-01-04", promo="NJPW",
         event="Wrestle Kingdom 10 pre-show", opponent="New Japan Rumble field",
         stip="For Tama Tonga's Bullet Club; submitted to Hiroyoshi Tenzan", title=""),
]

DATA = dict(
    slug="haku",
    name="Haku",
    realname="Tonga Fifita",
    epithet="King Haku",
    hook="Record, Crown &amp; the Colossal Connection",
    art="haku",

    meta_desc=("Haku, also Meng in WCW: sumo in Japan at 15, the Islanders with Tama, King Haku in "
               "1988, WWF tag champion with Andre the Giant, the last WCW Hardcore Champion, and "
               "father of Tama Tonga and Tanga Loa. Sourced record and career."),
    og_desc=("From sumo in Japan to the Heenan Family: the Islanders, Harley Race's crown, the "
             "Colossal Connection with Andre, Meng in WCW, and the MFT in 2026, all sourced."),
    tw_desc="Haku: King of the WWF, tag champion with Andre the Giant, Meng in WCW, and the father behind the MFT.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1978",
    height_imp="6&#8242;1&#8243;",
    weight_lb="275",
    vitals_tagline="The Isle of Tonga",
    support_note="Profile &middot; Career &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com alumni page", tag="Visit",
             href="https://www.wwe.com/superstars/haku"),
        dict(ic="BR", title="Career Retrospective", sub="Bleacher Report", tag="Read",
             href="https://bleacherreport.com/articles/2555179-full-career-retrospective-and-greatest-moments-for-haku"),
        dict(ic="HOF", title="Hall of Fame 2026", sub="He inducted Demolition", tag="Read",
             href="https://www.wwe.com/wwe-hall-of-fame-2026-04-17/recap"),
        dict(ic="MFT", title="The MFT, 2026", sub="Wrestling Inc", tag="Read", charity=True,
             href="https://www.wrestlinginc.com/2237584/wwe-smackdown-mft-haku-triple-threat-claim-tag-titles/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWF Tag Team Champion 1989&ndash;1990 &middot; King of the WWF 1988&ndash;1989 &middot; last WCW Hardcore Champion",
    hero_tag="Nuku&#699;alofa, Tonga &middot; billed from the Isle of Tonga &middot; <em>All Japan &middot; "
             "WWF &middot; SWS &middot; WCW &middot; New Japan &middot; 1978&ndash;2025</em>",
    now_label="NOW",
    now_bold="Manager of the MFT on SmackDown",
    now_tail=(" &middot; at ringside when his sons Tama Tonga and Talla Tonga won the WWE Tag Team "
              "Championship on August 14, 2026; inducted Demolition into the WWE Hall of Fame on "
              "April 17, 2026"),
    hstats=[
        dict(value="1",    x=True,  label="WWF Tag Title"),
        dict(value="1988", x=False, label="Crowned King Haku"),
        dict(value="2001", x=False, label="Last WCW Hardcore Champion"),
        dict(value="15",   x=False, label="Age Sent to Sumo"),
    ],
    ghost_link="From a sumo stable in Japan to Harley Race's crown and Andre's corner",
    vlabel="Est. 1978 &middot; Nuku&#699;alofa, Tonga",
    mono="HK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Haku</b> spent four years in Bobby Heenan's stable, and in December "
        "1989 he became a WWF Tag Team Champion beside Andre the Giant. As the Colossal Connection "
        "they beat Demolition at a Superstars taping in Huntsville, Alabama on December 13, 1989. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">109</span>'
        '<span class="pull-cap">days as WWF Tag Team Champions with Andre, December 13, 1989 to April 1, 1990</span></span>'
        "They held the belts until WrestleMania VI on April 1, 1990. Andre's health had failed, so "
        "Haku wrestled Demolition by himself and never tagged him in. After the loss, Haku and "
        "Bobby Heenan turned on Andre. WWE.com opens his profile this way: &ldquo;Few names "
        "throughout WWE history have been more closely associated with intimidation and toughness "
        "than Haku.&rdquo;",

        "He was born Tonga Fifita in Nuku&#699;alofa on February 10, 1959. At 15 he was one of six "
        "Tongan teenagers the king of Tonga sent to Japan to learn sumo; The Barbarian was another. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Fukunoshima</span>'
        '<span class="pull-cap">his sumo name, from his November 1974 debut to his forced retirement in 1976</span></span>'
        "As Fukunoshima he reached Makushita 27 before a dispute after his stablemaster's death "
        "ended his sumo career in 1976. He moved to All Japan Pro Wrestling, debuted in 1978, and "
        "became King Tonga in Montreal, where he teamed with Dino Bravo and beat the Road Warriors "
        "at the Montreal Forum.",

        "The WWF signed him in August 1985. In 1986 Heenan paired him with Tama as the Islanders, "
        "and the team beat the British Bulldogs and Koko B. Ware at WrestleMania IV. When Harley "
        "Race was injured in 1988, Heenan gave Race's crown and robe to Haku. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1989</span>'
        '<span class="pull-cap">Royal Rumble, January 15: King Haku beats the returning Harley Race</span></span>'
        "King Haku challenged Randy Savage for the WWF title on December 17, 1988, beat Race at the "
        "1989 Royal Rumble, and lost the crown to Jim Duggan on May 13, 1989. WCW hired him in 1994 "
        "as Meng, bodyguard to Col. Robert Parker, because the WWF owned the Haku name. Meng ran "
        "with the Dungeon of Doom, formed the Faces of Fear with The Barbarian, lost the 1995 United "
        "States title tournament final to Sting, and won the WCW Hardcore Championship at Sin on "
        "January 14, 2001. Nobody held that title after him.",

        "Two family facts get mixed up. Tama, his Islanders partner, was Sam Fatu, not his son Tama "
        "Tonga. And Haku is not a member of the Anoa'i family, though Dwayne Johnson considers him "
        "an uncle. His own children are Vika, Tevita, who wrestles as Tanga Loa, and two adopted "
        "sons, Alipate, who wrestles as Tama Tonga, and Taula, who wrestled in AEW as Hikuleo and "
        "in WWE as Talla Tonga.",

        "Those sons brought him back. He appeared for Tama Tonga's Bullet Club at Wrestle Kingdom 10 "
        "in January 2016 and sided with his sons against Kenny Omega and the Young Bucks in 2017. "
        "In 2025 he was at WrestleMania 41 to congratulate Jacob Fatu. On April 17, 2026 he stood "
        "with Arn Anderson and The Warlord to induct Demolition, his old rivals, into the WWE Hall "
        "of Fame. From July 2026 he managed Tama Tonga and Talla Tonga, the MFT, on SmackDown, and "
        "he was at ringside on August 14, 2026 when they won the WWE Tag Team Championship.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "IND", "NJPW"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "IND": "Indies", "NJPW": "New Japan"},
        stats=[
            ("1&times;", "WWF Tag title"),
            ("1&times;", "WCW Hardcore title"),
            ("2&times;", "SWS Tag titles"),
            ("1988",     "Crowned King"),
            ("1995",     "U.S. title final"),
            ("2001",     "Last WCW champion"),
        ],
        lead=("Nineteen documented bouts from 1988 to 2016, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. "
              "Matches with no sourced result or day, such as Survivor Series 1987 and the 1996 "
              "tag title losses to the Outsiders, are in the career notes instead. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Tag Team"),
            ("1&times;", "WCW Hardcore"),
            ("2&times;", "SWS Tag Team"),
            ("3&times;", "WLW Heavyweight"),
        ],
        lead=("No world title. His belts came in tag teams, in Japan, and at the very end of WCW. "
              "The crown was a storyline honor, and he wore it for most of a year."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Andre the Giant as the Colossal Connection &middot; won from Demolition "
                     "December 13, 1989, Superstars taping, Huntsville (aired December 30) &middot; "
                     "lost to Demolition at WrestleMania VI, April 1, 1990"),
            dict(ic="HC", name="WCW Hardcore Championship", count="1",
                 sub="Won January 14, 2001 at Sin from Terry Funk &middot; the final champion; he "
                     "left WCW about a week later"),
            dict(ic="SW", name="SWS Tag Team Championship", count="2",
                 sub="With Yoshiaki Yatsu, the first champions &middot; February 14, 1992 &middot; "
                     "lost April 16 to George and Shunji Takano &middot; regained April 18 &middot; "
                     "held until SWS closed June 19, 1992"),
            dict(ic="K", name="King of the WWF crown", count="1",
                 sub="Heenan crowned him in 1988 after Harley Race's injury &middot; beat Race at the "
                     "Royal Rumble, January 15, 1989 &middot; lost to Jim Duggan May 13, 1989"),
            dict(ic="PR", name="WWC titles (Puerto Rico)", count="3",
                 sub="Puerto Rico Heavyweight; North American Tag Team with El Gran Apolo; World Tag "
                     "Team with Hercules Ayala &middot; dates not in the opened source"),
            dict(ic="WL", name="WLW Heavyweight Championship", count="3",
                 sub="Two reigns in 2000 and a third in 2003, World League Wrestling"),
            dict(ic="WX", name="WXW Hardcore Championship", count="2",
                 sub="Both in 2009, as King Haku"),
            dict(ic="BT", name="NCWA and SSW Tag Team Championships", count="2",
                 sub="One of each, both with The Barbarian"),
            dict(ic="CAC", name="Cauliflower Alley Club", count="2",
                 sub="Tag Team Award 2019, with The Barbarian &middot; Frank Gotch Award 2023"),
            dict(ic="S", name="Slammy Award", count="1",
                 sub="1987, the Bobby Heenan Scholarship Award, shared with the Heenan Family"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Heenan's man first, then a bodyguard, then the father in the corner.",
        cards=[
            dict(era="WWF &middot; 1986&ndash;1988",
                 name="The Islanders",
                 members="Haku, Tama; managed by Bobby Heenan",
                 desc="Won a tag team battle royal at Madison Square Garden in 1986, turned heel in "
                      "1987, took the British Bulldogs' dog Matilda, and beat the Bulldogs and Koko "
                      "B. Ware at WrestleMania IV. Tama's last WWF match was April 24, 1988."),
            dict(era="WWF &middot; 1986&ndash;1990",
                 name="The Heenan Family",
                 members="Andre the Giant, Harley Race, Arn Anderson, Tama and others; Bobby Heenan",
                 desc="Shared the 1987 Bobby Heenan Scholarship Slammy and lost as a four-man team "
                      "to the Ultimate Warriors at Survivor Series 1989."),
            dict(era="WWF &middot; 1989&ndash;1990",
                 name="The Colossal Connection",
                 members="Haku, Andre the Giant; Bobby Heenan",
                 desc="Formed in October 1989. WWF Tag Team Champions from December 13, 1989 to "
                      "WrestleMania VI. The team ended with a countout loss in Honolulu on April "
                      "10, 1990."),
            dict(era="WCW &middot; 1995&ndash;1997",
                 name="The Dungeon of Doom",
                 members="Meng, The Barbarian, Kevin Sullivan and others; Jimmy Hart",
                 desc="Meng left Col. Robert Parker for the Dungeon in August 1995 and spent the "
                      "next year fighting Hulk Hogan, including WarGames at Fall Brawl 1995."),
            dict(era="WCW &middot; 1996&ndash;1999",
                 name="The Faces of Fear",
                 members="Meng, The Barbarian; Jimmy Hart",
                 desc="Formed on Nitro on January 29, 1996. They challenged the Outsiders for the "
                      "WCW tag titles in 1996. The Barbarian turned on Meng on February 11, 1999."),
            dict(era="New Japan &middot; 2016&ndash;2017",
                 name="Bullet Club, then the Firing Squad",
                 members="With Tama Tonga and Tanga Loa",
                 desc="Appeared for his son's faction at Wrestle Kingdom 10 and joined his sons "
                      "against Kenny Omega and the Young Bucks at the 2017 G1 Special."),
            dict(era="WWE &middot; 2026",
                 name="The MFT",
                 members="Manager of Tama Tonga and Talla Tonga",
                 desc="Managing his sons on SmackDown from July 2026; WWE Tag Team Champions on "
                      "August 14, 2026 with Haku at ringside."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names, one hold: the Tongan Death Grip.",
        cards=[
            dict(mono="FK", era="Japan &middot; 1974&ndash;1976", name="Fukunoshima",
                 desc="Sumo wrestler, Makushita 27 at his peak. The Japan Sumo Association forced "
                      "his retirement in 1976."),
            dict(mono="KT", era="Montreal &middot; WWF &middot; to 1986", name="King Tonga",
                 desc="Babyface in Montreal and in his first WWF year. He body slammed Big John "
                      "Studd on TV, and Heenan never paid him the promised $15,000."),
            dict(mono="HK", era="WWF &middot; 1986&ndash;1988", name="Haku",
                 desc="Heenan renamed him and paired him with Tama. Heel from 1987."),
            dict(mono="K", era="WWF &middot; 1988&ndash;1989", name="King Haku",
                 desc="Crown and robe from Harley Race. Challenged Randy Savage for the WWF title "
                      "and lost the crown to Jim Duggan."),
            dict(mono="M", era="WCW &middot; 1994&ndash;2001", name="Meng",
                 desc="Col. Robert Parker's bodyguard, then a Dungeon of Doom member, a Face of "
                      "Fear, and the last WCW Hardcore Champion."),
            dict(mono="P", era="2016&ndash;present", name="The father in the corner",
                 desc="Bullet Club appearances with his sons, a Hall of Fame speech for Demolition, "
                      "and the MFT's manager on SmackDown."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Sumo at 15, the Heenan Family at 27, a manager at 67.",
        rows=[
            dict(year="1974", title="Sent to Japan for sumo",
                 desc="One of six Tongan teenagers sent by the king of Tonga. He debuts in November "
                      "1974 as Fukunoshima."),
            dict(year="1976", title="Forced out of sumo",
                 desc="After his stablemaster's death and a dispute, the Japan Sumo Association "
                      "retires him. He joins All Japan Pro Wrestling."),
            dict(year="1978", title="Wrestling debut",
                 desc="He debuts in 1978 and later works Montreal as King Tonga and Puerto Rico for "
                      "the WWC."),
            dict(year="1985", title="WWF debut",
                 desc="King Tonga debuts at a WWF Championship Wrestling taping on August 20."),
            dict(year="1986", title="The Islanders",
                 desc="Renamed Haku and paired with Tama under Bobby Heenan; they win a tag team "
                      "battle royal at Madison Square Garden."),
            dict(year="1988", title="WrestleMania IV, then the crown",
                 desc="The Islanders beat the Bulldogs and Koko B. Ware on March 27. After Harley "
                      "Race's injury, Heenan crowns Haku. He loses a WWF title challenge to Randy "
                      "Savage on December 17."),
            dict(year="1989", title="King, then champion",
                 desc="Beats Race at the Royal Rumble, loses the crown to Jim Duggan on May 13, "
                      "and wins the tag titles with Andre on December 13."),
            dict(year="1990", title="WrestleMania VI",
                 desc="Loses the titles to Demolition on April 1 without a tag from Andre; he and "
                      "Heenan turn on Andre."),
            dict(year="1991", title="With The Barbarian",
                 desc="Loses to the Rockers at WrestleMania VII on March 24."),
            dict(year="1992", title="SWS in Japan",
                 desc="After the Royal Rumble he leaves for Super World of Sports and wins its first "
                      "tag title with Yoshiaki Yatsu on February 14."),
            dict(year="1994", title="Meng",
                 desc="Debuts in WCW on May 28 as Col. Robert Parker's bodyguard."),
            dict(year="1995", title="The Dungeon of Doom",
                 desc="Beats Jim Duggan at Uncensored, loses the U.S. title tournament final to "
                      "Sting on June 18, and joins the Dungeon in August."),
            dict(year="1996", title="The Faces of Fear",
                 desc="Teams with The Barbarian from January 29 and wins the Towers of Doom match "
                      "at Uncensored on March 24."),
            dict(year="1998", title="Goldberg",
                 desc="Loses to Goldberg on Nitro on August 10, the streak's 160th win."),
            dict(year="2001", title="Last WCW Hardcore Champion",
                 desc="Wins the title at Sin on January 14, then returns to the WWF as Haku in the "
                      "Royal Rumble a week later."),
            dict(year="2002", title="Released",
                 desc="His last WWF TV taping was July 23, 2001. The WWF releases him in April "
                      "2002."),
            dict(year="2016", title="Wrestle Kingdom 10",
                 desc="Represents Tama Tonga's Bullet Club in the New Japan Rumble on January 4."),
            dict(year="2017", title="The Firing Squad",
                 desc="Sides with his sons against Kenny Omega and the Young Bucks at the G1 "
                      "Special."),
            dict(year="2025", title="WrestleMania 41",
                 desc="Congratulates Jacob Fatu on winning the United States Championship."),
            dict(year="2026", title="Hall of Fame speech and the MFT",
                 desc="Inducts Demolition on April 17. Manages Tama Tonga and Talla Tonga from July; "
                      "they win the WWE Tag Team Championship on August 14."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams and champions he kept running into.",
        cards=[
            dict(name="Demolition",
                 desc="Beat the Islanders in their January 1987 debut. Haku and Andre took their tag "
                      "titles in December 1989 and lost them back at WrestleMania VI. In 2026 Haku "
                      "inducted them into the Hall of Fame."),
            dict(name="British Bulldog", slug="british-bulldog",
                 desc="The Islanders took the Bulldogs' dog Matilda in 1987. The feud ended at "
                      "WrestleMania IV with an Islanders win. Haku feuded with Davey Boy Smith again "
                      "in 1990."),
            dict(name="Harley Race", slug="harley-race",
                 desc="Haku got Race's crown when Race was injured in 1988, then beat him for it at "
                      "the 1989 Royal Rumble."),
            dict(name="Jim Duggan", slug="jim-duggan",
                 desc="Took the crown from King Haku on May 13, 1989. Meng beat him at Uncensored "
                      "in 1995."),
            dict(name="Andre the Giant", slug="andre-the-giant",
                 desc="Partner as the Colossal Connection, then the target when Haku and Heenan "
                      "turned on him after WrestleMania VI. Their team ended in Honolulu on April "
                      "10, 1990."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Saturday Night's Main Event in October 1988, then a year of Dungeon of Doom "
                      "matches in WCW, from WarGames 1995 to the Towers of Doom in 1996."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A few films and a long run in the video games.",
        rows=[
            dict(when="1978", title="Paradise Alley", kind="Film",
                 desc="A cameo, the year he started wrestling."),
            dict(when="1998", title="WCW/nWo Revenge and WCW/nWo Thunder", kind="Game",
                 desc="Playable as Meng."),
            dict(when="2002", title="WWE Raw", kind="Game",
                 desc="Playable as Haku."),
            dict(when="2015", title="WWE 2K16", kind="Game",
                 desc="Playable as Haku."),
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="Playable as Haku."),
            dict(when="2025", title="The Unbreakable Bunch", kind="Film",
                 desc="Listed among his film appearances."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("109", "Days as WWF Tag Champion"),
            ("15",  "Age sent to Japan for sumo"),
            ("1st", "SWS Tag Team Champion"),
        ],
        rows=[
            dict(name="WWF Tag Team Champion with Andre the Giant",
                 sub="December 13, 1989 to April 1, 1990, as the Colossal Connection."),
            dict(name="The last WCW Hardcore Champion",
                 sub="Won at Sin on January 14, 2001. No one held the title after him."),
            dict(name="First SWS Tag Team Champion",
                 sub="With Yoshiaki Yatsu, February 14, 1992."),
            dict(name="King of the WWF",
                 sub="Crowned in 1988; beat Harley Race at the 1989 Royal Rumble."),
            dict(name="A former sumo wrestler",
                 sub="Fukunoshima, Makushita 27, 1974 to 1976."),
            dict(name="Wrestled a WrestleMania title defense alone",
                 sub="At WrestleMania VI he faced Demolition without a tag from Andre."),
            dict(name="Cauliflower Alley Club honors",
                 sub="Tag Team Award 2019 with The Barbarian; Frank Gotch Award 2023."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Haku is not in "
                  "the WWE Hall of Fame; he inducted Demolition in 2026."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official alumni profile", href="https://www.wwe.com/superstars/haku"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Haku_(wrestler)"),
        dict(k="Wikipedia", v="The Islanders", href="https://en.wikipedia.org/wiki/Islanders_(professional_wrestling)"),
        dict(k="Wikipedia", v="The Colossal Connection", href="https://en.wikipedia.org/wiki/Colossal_Connection"),
        dict(k="Bleacher Report", v="Career retrospective",
             href="https://bleacherreport.com/articles/2555179-full-career-retrospective-and-greatest-moments-for-haku"),
        dict(k="WWE.com", v="Hall of Fame 2026 recap", href="https://www.wwe.com/wwe-hall-of-fame-2026-04-17/recap"),
        dict(k="Wrestling Inc", v="MFT win the tag titles, 2026",
             href="https://www.wrestlinginc.com/2237584/wwe-smackdown-mft-haku-triple-threat-claim-tag-titles/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/haku.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Haku the same wrestler as Meng?",
            a="Yes. Tonga Fifita wrestled as Haku in the WWF and as Meng in WCW from 1994 to 2001. "
              "WCW used a new name because the WWF owned &ldquo;Haku.&rdquo;",
            q_ld="Is Haku the same wrestler as Meng?",
            a_ld="Yes. Tonga Fifita wrestled as Haku in the WWF and as Meng in WCW from 1994 to 2001, "
                 "because the WWF owned the Haku name."),
        dict(
            q="Did Haku and Andre the Giant win the tag titles?",
            a="Yes. As the Colossal Connection they beat Demolition for the WWF Tag Team "
              "Championship at a Superstars taping on December 13, 1989, shown December 30. They "
              "lost the titles back to Demolition at WrestleMania VI on April 1, 1990.",
            q_ld="Did Haku and Andre the Giant win the WWF Tag Team Championship?",
            a_ld="Yes. Haku and Andre the Giant, the Colossal Connection, won the WWF Tag Team "
                 "Championship from Demolition on December 13, 1989 and lost it to Demolition at "
                 "WrestleMania VI on April 1, 1990."),
        dict(
            q="How did Haku become King Haku?",
            a="Harley Race was injured in 1988, and Bobby Heenan gave Race's crown and robe to Haku "
              "at a coronation. King Haku beat the returning Race at the 1989 Royal Rumble and lost "
              "the crown to Jim Duggan on May 13, 1989.",
            q_ld="How did Haku become King Haku?",
            a_ld="After Harley Race was injured in 1988, Bobby Heenan crowned Haku with Race's crown "
                 "and robe. Haku beat Race at the Royal Rumble on January 15, 1989 and lost the "
                 "crown to Jim Duggan on May 13, 1989."),
        dict(
            q="Who was Haku's partner in the Islanders?",
            a="Tama, real name Sam Fatu, under manager Bobby Heenan, from 1986 to 1988. He is not "
              "Haku's son Tama Tonga.",
            q_ld="Who was Haku's partner in the Islanders?",
            a_ld="Haku's Islanders partner was Tama, Sam Fatu, managed by Bobby Heenan from 1986 to "
                 "1988. He is not Haku's son Tama Tonga."),
        dict(
            q="Who are Haku's sons?",
            a="Tevita, who wrestles as Tanga Loa, and two adopted sons: Alipate, who wrestles as "
              "Tama Tonga, and Taula, known as Hikuleo in AEW and Talla Tonga in WWE. He also has "
              "a daughter, Vika.",
            q_ld="Who are Haku's sons?",
            a_ld="Haku's sons are Tanga Loa (Tevita Fifita) and his adopted sons Tama Tonga "
                 "(Alipate) and Talla Tonga (Taula), who wrestled as Hikuleo in AEW."),
        dict(
            q="Is Haku related to The Rock or the Anoa'i family?",
            a="He is not a member of the Anoa'i family. Dwayne Johnson considers him an uncle.",
            q_ld="Is Haku part of the Anoa'i family?",
            a_ld="No. Haku (Tonga Fifita) is not a member of the Anoa'i family, though Dwayne "
                 "Johnson considers him an uncle."),
        dict(
            q="What was Haku's finishing hold?",
            a="The Tongan Death Grip, a nerve hold on the throat, listed by WWE.com as his "
              "signature move.",
            q_ld="What was Haku's finishing move?",
            a_ld="Haku's signature hold was the Tongan Death Grip, a nerve hold on the throat."),
        dict(
            q="Was Haku a sumo wrestler?",
            a="Yes. At 15 he went to Japan with five other Tongan teenagers, The Barbarian among "
              "them. He debuted as Fukunoshima in November 1974, reached Makushita 27, and was "
              "forced to retire in 1976.",
            q_ld="Was Haku a sumo wrestler?",
            a_ld="Yes. Tonga Fifita trained in sumo in Japan from 1974 as Fukunoshima, reached "
                 "Makushita 27, and was forced to retire in 1976 before turning to pro wrestling."),
        dict(
            q="Who was the last WCW Hardcore Champion?",
            a="Meng. He won the title at Sin on January 14, 2001 and left WCW about a week later, "
              "two months before the WWF bought the company.",
            q_ld="Who was the last WCW Hardcore Champion?",
            a_ld="Meng (Haku) was the last WCW Hardcore Champion. He won the title at WCW Sin on "
                 "January 14, 2001."),
        dict(
            q="Is Haku in the WWE Hall of Fame?",
            a="No. He was on stage at the 2026 ceremony on April 17 to induct Demolition, with Arn "
              "Anderson and The Warlord.",
            q_ld="Is Haku in the WWE Hall of Fame?",
            a_ld="Haku has not been inducted into the WWE Hall of Fame. On April 17, 2026 he "
                 "inducted Demolition with Arn Anderson and The Warlord."),
        dict(
            q="What is Haku doing in 2026?",
            a="He manages his sons Tama Tonga and Talla Tonga, the MFT, on SmackDown. He was at "
              "ringside when they won the WWE Tag Team Championship on August 14, 2026.",
            q_ld="What is Haku doing in 2026?",
            a_ld="In 2026 Haku manages his sons Tama Tonga and Talla Tonga, the MFT, on WWE "
                 "SmackDown. They won the WWE Tag Team Championship on August 14, 2026 with Haku at "
                 "ringside."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Tonga Fifita", sub="Tonga &#699;Uli&#699;uli Fifita"),
        dict(label="Born", value="February 10, 1959", sub="Nuku&#699;alofa, Tonga &middot; age 67"),
        dict(label="Billed from", value="The Isle of Tonga", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; as billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; as billed"),
        dict(label="Trained by", value="Giant Baba", sub="also Genichiro Tenryu and Takashi Ishikawa"),
        dict(label="Debut", value="1978", sub="after sumo, 1974&ndash;1976"),
        dict(label="WWF debut", value="August 20, 1985", sub="as King Tonga"),
        dict(label="WCW debut", value="May 28, 1994", sub="as Meng"),
        dict(label="Finisher", value="Tongan Death Grip"),
        dict(label="Manager", value="Bobby Heenan", sub="1986&ndash;1990"),
        dict(label="Also known as", value="King Tonga &middot; King Haku &middot; Meng &middot; Fukunoshima"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-02-10",
    bornplace="Nuku'alofa, Tonga",
    nationality="Tonga",
    height_cm=185,
    weight_kg=125,
    ld=dict(
        alternateName=["Meng", "King Haku", "King Tonga", "Tonga Fifita", "Fukunoshima"],
        award=["WWF Tag Team Championship (1 reign, with Andre the Giant, 1989-1990)",
               "WCW Hardcore Championship (1 reign, 2001)",
               "SWS Tag Team Championship (2 reigns, with Yoshiaki Yatsu, 1992)",
               "WLW Heavyweight Championship (3 reigns)",
               "WXW Hardcore Championship (2 reigns, 2009)",
               "Cauliflower Alley Club Tag Team Award (2019)",
               "Cauliflower Alley Club Frank Gotch Award (2023)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "Sumo", "Tag team wrestling"],
        description="Haku (Tonga Fifita) is a Tongan professional wrestler and former sumo "
                    "wrestler. He teamed with Tama as the Islanders under Bobby Heenan, was "
                    "crowned King Haku in 1988, and won the WWF Tag Team Championship with Andre "
                    "the Giant as the Colossal Connection in 1989. As Meng in WCW he was a member "
                    "of the Dungeon of Doom and the Faces of Fear and the last WCW Hardcore "
                    "Champion. He is the father of Tama Tonga, Tanga Loa and Talla Tonga, whom he "
                    "managed on WWE SmackDown in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Haku_(wrestler)",
                "https://www.wwe.com/superstars/haku"],
    ),
)
