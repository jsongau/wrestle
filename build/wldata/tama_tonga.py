# -*- coding: utf-8 -*-
"""Tama Tonga - dossier data.

Compiled November 30, 2026, FROM data/tama-tonga.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-30 he is on the SmackDown roster.
He left the MFT with Talla Tonga on the June 26, 2026 SmackDown (headline-only,
plus WWE.com's July 8 preview calling him no longer a member). His last confirmed
booking is Finn Balor on July 10, 2026, result unconfirmed. No later match was
found; the page says so instead of guessing.

Sections and deliberate omissions:
  * No Signature section: no verified star rating.
  * No walk-out band: theme not verified.
  * No finisher named: the opened article does not name one.
  * The 2024 WWE tag title loss carries a partner conflict in the source (Tonga
    and Loa in prose, Fatu and Loa in the list); flagged in the .md. The March 20,
    2026 loss has a who-defended conflict (Sikoa or JC Mateo); the copy says "the
    MFT."
  * NEVER 6-man changes without named opponents, the 2020 World Tag League final
    (no date), the last NJPW match (no result), the Royce Keys loss (inferred date)
    and the Finn Balor match (no result) are prose only.
  * No social links verified. No career win-loss total.
"""

ROWS = [
    # ---- CMLL
    dict(result="W", date="2012-11-13", promo="CMLL", type="tag",
         event="CMLL", opponent="Atlantis & Diamante Azul",
         stip="With El Terrible", title="CMLL World Tag Team Championship"),
    dict(result="L", date="2013-07-05", promo="CMLL", type="tag",
         event="CMLL", opponent="Hiroshi Tanahashi & Jushin Liger",
         stip="With El Terrible; titles lost", title="CMLL World Tag Team Championship"),
    dict(result="W", date="2013-09-14", promo="CMLL", type="tag",
         event="CMLL", opponent="Hiroshi Tanahashi & Jushin Liger",
         stip="With Rey Bucanero", title="CMLL World Tag Team Championship"),
    # ---- NJPW: Guerrillas of Destiny
    dict(result="W", date="2016-04-10", promo="NJPW", type="tag", landmark=True,
         event="Invasion Attack", opponent="Togi Makabe & Tomoaki Honma",
         stip="With Tanga Loa; first IWGP tag reign", title="IWGP Tag Team Championship"),
    dict(result="L", date="2016-06-19", promo="NJPW", type="tag",
         event="Dominion", opponent="The Briscoes",
         stip="Titles lost", title="IWGP Tag Team Championship"),
    dict(result="W", date="2016-10-10", promo="NJPW", type="tag",
         event="King of Pro-Wrestling", opponent="The Briscoes",
         stip="Second reign", title="IWGP Tag Team Championship"),
    dict(result="L", date="2017-01-04", promo="NJPW", type="tag",
         event="Tokyo Dome, January 4", opponent="Tomohiro Ishii & Toru Yano",
         stip="Three-way; titles lost", title="IWGP Tag Team Championship"),
    dict(result="W", date="2017-06-11", promo="NJPW", type="tag",
         event="Dominion", opponent="War Machine",
         stip="Third reign", title="IWGP Tag Team Championship"),
    dict(result="L", date="2017-07-01", promo="NJPW", type="tag",
         event="G1 Special in USA", opponent="War Machine",
         stip="Titles lost", title="IWGP Tag Team Championship"),
    dict(result="W", date="2019-02-23", promo="NJPW", type="tag",
         event="Honor Rising, Day 2", opponent="Evil & Sanada",
         stip="Fifth reign", title="IWGP Tag Team Championship"),
    dict(result="L", date="2020-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom 14", opponent="FinJuice",
         stip="Titles lost at the Tokyo Dome", title="IWGP Tag Team Championship"),
    dict(result="L", date="2020-02-21", promo="NJPW", type="tag",
         event="New Japan Road, Korakuen Hall", opponent="Golden Ace",
         stip="Sixth reign ends after 20 days", title="IWGP Tag Team Championship"),
    dict(result="W", date="2021-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom 15", opponent="Dangerous Tekkers",
         stip="Seventh IWGP tag reign", title="IWGP Tag Team Championship"),
    # ---- NJPW: singles
    dict(result="W", date="2022-05-01", promo="NJPW", landmark=True,
         event="Wrestling Dontaku", opponent="Evil",
         stip="First singles title", title="NEVER Openweight Championship"),
    dict(result="L", date="2022-06-12", promo="NJPW",
         event="Dominion", opponent="Karl Anderson",
         stip="Loses to his trainer after 42 days", title="NEVER Openweight Championship"),
    dict(result="W", date="2023-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 17", opponent="Karl Anderson",
         stip="Second reign", title="NEVER Openweight Championship"),
    dict(result="L", date="2023-05-03", promo="NJPW",
         event="Wrestling Dontaku", opponent="David Finlay",
         stip="119-day reign ends", title="NEVER Openweight Championship"),
    dict(result="W", date="2023-10-09", promo="NJPW",
         event="Destruction in Ryogoku", opponent="David Finlay",
         stip="Third reign", title="NEVER Openweight Championship"),
    dict(result="L", date="2023-10-28", promo="NJPW",
         event="Fighting Spirit Unleashed", opponent="Shingo Takagi",
         stip="Title lost", title="NEVER Openweight Championship"),
    dict(result="W", date="2024-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 18", opponent="Shingo Takagi",
         stip="Fourth reign, the night he announced he was leaving NJPW", title="NEVER Openweight Championship"),
    dict(result="L", date="2024-01-22", promo="NJPW",
         event="The New Beginning in Nagoya", opponent="Evil",
         stip="Lumberjack match; last NJPW title", title="NEVER Openweight Championship"),
    # ---- WWE
    dict(result="W", date="2024-05-04", promo="WWE", type="tag", landmark=True,
         event="Backlash France", opponent="Randy Orton & Kevin Owens",
         stip="With Solo Sikoa; WWE in-ring debut; Tanga Loa interferes", title=""),
    dict(result="W", date="2024-07-06", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Cody Rhodes, Randy Orton & Kevin Owens",
         stip="Six-man; Sikoa pins Rhodes", title=""),
    dict(result="W", date="2024-08-02", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="DIY",
         stip="With Tonga Loa; WWE title 112 days after his debut", title="WWE Tag Team Championship"),
    dict(result="L", date="2024-10-25", promo="WWE", type="tag",
         event="SmackDown", opponent="Motor City Machine Guns",
         stip="Titles lost after 84 days (partner flagged in the .md)", title="WWE Tag Team Championship"),
    dict(result="W", date="2024-11-02", promo="WWE", type="tag",
         event="Crown Jewel", opponent="Roman Reigns & The Usos",
         stip="Six-man, with Solo Sikoa and Jacob Fatu", title=""),
    dict(result="L", date="2024-11-30", promo="WWE", type="tag", landmark=True,
         event="Survivor Series WarGames", opponent="Roman Reigns, The Usos, Sami Zayn & CM Punk",
         stip="WarGames, with Sikoa, Fatu, Loa and Bronson Reed", title=""),
    dict(result="L", date="2025-01-24", promo="WWE",
         event="SmackDown", opponent="LA Knight",
         stip="BFT (date inferred, flagged in the .md)", title=""),
    dict(result="W", date="2026-01-23", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Dexter Lumis & Joe Gacy",
         stip="The MFT, with Solo Sikoa, over the Wyatt Sicks", title="WWE Tag Team Championship"),
    dict(result="L", date="2026-03-20", promo="WWE", type="tag",
         event="SmackDown", opponent="Damian Priest & R-Truth",
         stip="The MFT lose the titles after 56 days", title="WWE Tag Team Championship"),
]

DATA = dict(
    slug="tama-tonga",
    name="Tama Tonga",
    realname="Alipate Aloisio Leone",
    epithet="Guerrilla of Destiny",
    hook="Record, Titles & the Family",
    art="tama-tonga",

    meta_desc=("Tama Tonga: founding member of Bullet Club, seven-time IWGP Tag Team Champion with Tanga "
               "Loa as Guerrillas of Destiny, four-time NEVER Openweight Champion, then The Bloodline and "
               "the MFT in WWE with two WWE Tag Team title reigns. Sourced record."),
    og_desc=("Haku's son: Bullet Club in 2013, seven IWGP tag reigns with Tanga Loa, four NEVER titles, "
             "and WWE Tag Team gold in 2024 and 2026 beside Solo Sikoa's family. All sourced."),
    tw_desc="Tama Tonga: Bullet Club founder, seven-time IWGP tag champion, then The Bloodline in WWE.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2008",
    height_imp="6&#8242;0&#8243;",
    weight_lb="209",
    vitals_tagline="Guerrillas of Destiny",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/tama-tonga"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Tama_Tonga"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="7&times; IWGP Tag Team Champion &middot; 4&times; NEVER Openweight Champion &middot; Bullet Club founder",
    hero_tag="Nuku&#699;alofa, Tonga &middot; <em>CMLL &middot; NJPW &middot; ROH &middot; WWE &middot; "
             "2008&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE, SmackDown roster",
    now_tail=(" &middot; left the MFT on June 26, 2026; last confirmed booking was Finn Balor on July 10, "
              "2026, and no later match was found as of November 30"),
    hstats=[
        dict(value="7",    x=True,  label="IWGP Tag Title Reigns"),
        dict(value="4",    x=True,  label="NEVER Openweight Reigns"),
        dict(value="2",    x=True,  label="WWE Tag Title Reigns"),
        dict(value="2013", x=False, label="Bullet Club Founded"),
    ],
    ghost_link="From the first Bullet Club to Solo Sikoa's family",
    vlabel="Est. 2008 &middot; Nuku&#699;alofa, Tonga",
    mono="TT",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Tama Tonga</b> was born Alipate Aloisio Leone in Nuku&#699;alofa, Tonga, on October 15, "
        "1982. He is the nephew and adopted son of the wrestler Haku, the adoptive brother of Tanga Loa "
        "and the older brother of Hikuleo. He debuted in 2008 after training with The Dudley Boyz, "
        "Haku, Jado and Karl Anderson, among others. NJPW brought him in during May 2010, and in CMLL he "
        "won the World Tag Team Championship twice in 2012 and 2013. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">IWGP Tag Team Championship reigns with Tanga Loa, 2016&ndash;2021</span></span>'
        "On May 3, 2013, at Wrestling Dontaku, he was one of the four founding members of Bullet Club "
        "with Prince Devitt, Karl Anderson and Bad Luck Fale.",

        "With Tanga Loa he formed Guerrillas of Destiny. They won the IWGP Tag Team Championship seven "
        "times, starting at Invasion Attack on April 10, 2016, and including a reign won at Wrestle "
        "Kingdom 15 on January 4, 2021. They also won the 2020 World Tag League, the ROH World Tag Team "
        "Championship and four NEVER Openweight 6-Man titles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">NEVER Openweight Championship reigns, May 2022 to January 2024</span></span>'
        "Alone he won the NEVER Openweight Championship four times between May 1, 2022 and January 4, "
        "2024, trading it with his trainer Karl Anderson, David Finlay and Shingo Takagi.",

        "He announced his NJPW exit at Wrestle Kingdom 18 and debuted in WWE on April 12, 2024, attacking "
        "Jimmy Uso beside Solo Sikoa on the SmackDown after WrestleMania XL. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">112</span>'
        '<span class="pull-cap">days from his WWE debut to the WWE Tag Team Championship, August 2, 2024</span></span>'
        "With Tonga Loa he beat DIY for the WWE Tag Team Championship on August 2, 2024. The Bloodline "
        "beat Roman Reigns and the Usos at Crown Jewel and lost WarGames at Survivor Series. LA Knight "
        "wrote him off TV with a car-door angle on April 18, 2025. He came back on October 10, 2025 in "
        "Perth, in his old face paint, to join the MFT, and with Sikoa won the tag titles again on January "
        "23, 2026.",

        "Two points in the sources do not agree. On the 2024 tag title loss to the Motor City Machine Guns, "
        "his biography's prose names Tonga and Loa as the champions while its title list names Jacob Fatu "
        "and Loa. On the March 20, 2026 loss to Damian Priest and R-Truth, one account has JC Mateo "
        "defending in Sikoa's place. As of November 30, 2026 he is on the SmackDown roster. He left the MFT "
        "with Talla Tonga on June 26, 2026, and his last confirmed booking was against Finn Balor on July "
        "10, 2026. No later match was found.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["CMLL", "NJPW", "WWE"],
        promo_labels={"CMLL": "CMLL", "NJPW": "New Japan", "WWE": "WWE"},
        stats=[
            ("7&times;", "IWGP Tag titles"),
            ("4&times;", "NEVER titles"),
            ("2&times;", "WWE Tag titles"),
            ("2&times;", "CMLL Tag titles"),
            ("2020",     "World Tag League"),
            ("2024",     "WWE debut"),
        ],
        lead=("Thirty documented title changes and major matches from 2012 to 2026, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was verified. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("7&times;", "IWGP Tag Team"),
            ("4&times;", "NEVER Openweight"),
            ("2&times;", "WWE Tag Team"),
            ("4&times;", "NEVER 6-Man"),
        ],
        lead=("Tag gold in Mexico, Japan and the United States, and a singles title he won four times."),
        rows=[
            dict(ic="IW", name="IWGP Tag Team Championship", count="7",
                 sub="All with Tanga Loa &middot; first April 10, 2016 at Invasion Attack &middot; last won "
                     "January 4, 2021 at Wrestle Kingdom 15 from Dangerous Tekkers"),
            dict(ic="NV", name="NEVER Openweight Championship", count="4",
                 sub="May 1, 2022 from Evil &middot; January 4, 2023 from Karl Anderson &middot; October 9, "
                     "2023 from David Finlay &middot; January 4, 2024 from Shingo Takagi, lost January 22 to "
                     "Evil"),
            dict(ic="WWE", name="WWE Tag Team Championship", count="2",
                 sub="With Tonga Loa, August 2, 2024 from DIY, 84 days &middot; with Solo Sikoa as the MFT, "
                     "January 23, 2026 from Dexter Lumis and Joe Gacy, 56 days"),
            dict(ic="6M", name="NEVER Openweight 6-Man Tag Team Championship", count="4",
                 sub="2016 with Bad Luck Fale and Yujiro Takahashi &middot; twice in 2017&ndash;2018 with "
                     "Fale &middot; 2018 with Taiji Ishimori and Tanga Loa"),
            dict(ic="WTL", name="World Tag League", count="1",
                 sub="2020, with Tanga Loa, over FinJuice in the final"),
            dict(ic="ROH", name="ROH World Tag Team Championship", count="1",
                 sub="With Tanga Loa"),
            dict(ic="CM", name="CMLL World Tag Team Championship", count="2",
                 sub="With El Terrible, November 13, 2012 &middot; with Rey Bucanero, September 14, 2013"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Family and factions, usually both at once. In WWE he stood beside "
              '<a class="opp-link" href="/wrestlers/solo-sikoa/">Solo Sikoa</a> and '
              '<a class="opp-link" href="/wrestlers/jacob-fatu/">Jacob Fatu</a> in '
              '<a class="opp-link" href="/factions/the-bloodline/">The Bloodline</a>. In Japan he was there '
              'at the start of <a class="opp-link" href="/factions/bullet-club/">Bullet Club</a>.'),
        cards=[
            dict(era="NJPW &middot; 2013&ndash;2022",
                 name="Bullet Club",
                 members="Founders: Prince Devitt, Karl Anderson, Bad Luck Fale, Tama Tonga",
                 desc="Formed May 3, 2013 at Wrestling Dontaku. Guerrillas of Destiny were put out of the "
                      "group in 2022 after Jay White's interference."),
            dict(era="NJPW &middot; 2016&ndash;2024",
                 name="Guerrillas of Destiny",
                 members="Tama Tonga, Tanga Loa",
                 desc="Seven IWGP Tag Team Championship reigns, the 2020 World Tag League and the ROH World "
                      "Tag Team title. Their last NJPW match was February 24, 2024."),
            dict(era="WWE &middot; 2024&ndash;2025",
                 name="The Bloodline",
                 members="Solo Sikoa, Tama Tonga, Tonga Loa, Jacob Fatu",
                 desc="Debuted April 12, 2024 by attacking Jimmy Uso. WWE Tag Team Champions from August 2 to "
                      "October 25, 2024."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="The MFT",
                 members="Solo Sikoa, Tama Tonga, Talla Tonga, JC Mateo",
                 desc="Joined October 10, 2025. Won the WWE Tag Team titles with Sikoa on January 23, 2026. "
                      "Left with Talla Tonga on June 26, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names. The face paint came back in 2025.",
        cards=[
            dict(mono="KK", era="2008&ndash;2010", name="Kava King &middot; Tonga Jr. &middot; Pate Fifita",
                 desc="His early ring names, listed in his biography."),
            dict(mono="TT", era="NJPW &middot; 2010&ndash;2024", name="Tama Tonga",
                 desc="Bullet Club founder and half of Guerrillas of Destiny."),
            dict(mono="SM", era="NJPW", name="Tonga Strong Machine",
                 desc="A masked Strong Machine alias, listed among his ring names."),
            dict(mono="B", era="WWE &middot; 2024&ndash;present", name="Tama Tonga of The Bloodline",
                 desc="Solo Sikoa's enforcer, then the painted MFT member who returned in Perth in October "
                      "2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Fourteen years in New Japan, then WWE inside a week of leaving.",
        rows=[
            dict(year="2008", title="Debut", desc="Trained by The Dudley Boyz, Haku, Jado and Karl Anderson, among others."),
            dict(year="2010", title="NJPW", desc="Debuts in May in the Super Junior Tag Tournament with Davey Richards."),
            dict(year="2012", title="CMLL tag champion", desc="Wins the title with El Terrible on November 13."),
            dict(year="2013", title="Bullet Club",
                 desc="A founding member on May 3. Wins the CMLL tag title again with Rey Bucanero on September 14."),
            dict(year="2016", title="Guerrillas of Destiny",
                 desc="First IWGP Tag Team title with Tanga Loa on April 10; loses it and wins it back from "
                      "the Briscoes."),
            dict(year="2017", title="War Machine", desc="Wins and loses the titles to War Machine in three weeks."),
            dict(year="2019", title="Fifth reign", desc="Beats Evil and Sanada at Honor Rising on February 23."),
            dict(year="2020", title="World Tag League", desc="Wins the tournament with Loa in December."),
            dict(year="2021", title="Seventh reign", desc="Beats Dangerous Tekkers at Wrestle Kingdom 15."),
            dict(year="2022", title="NEVER champion", desc="Wins the NEVER Openweight title from Evil on May 1."),
            dict(year="2023", title="Two more NEVER reigns",
                 desc="Wins at Wrestle Kingdom 17 and again at Destruction in Ryogoku."),
            dict(year="2024", title="To WWE",
                 desc="Fourth NEVER reign January 4, last NJPW match February 24, WWE debut April 12, WWE Tag "
                      "Team title August 2."),
            dict(year="2025", title="Off TV, then the MFT",
                 desc="Written off on April 18 with the car-door angle; returns in Perth on October 10."),
            dict(year="2026", title="Tag champion, then alone",
                 desc="Wins the tag titles with Sikoa January 23, loses them March 20, leaves the MFT June 26."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of them came in pairs.",
        cards=[
            dict(name="The Briscoes",
                 desc="Took the IWGP Tag Team titles from Guerrillas of Destiny in June 2016 and lost them back "
                      "in October."),
            dict(name="Karl Anderson",
                 desc="His trainer and Bullet Club co-founder. Beat him for the NEVER title in June 2022 and "
                      "lost it back at Wrestle Kingdom 17."),
            dict(name="Shingo Takagi",
                 desc="Took the NEVER title in October 2023; Tonga took it back at Wrestle Kingdom 18."),
            dict(name="Kevin Owens", slug="kevin-owens",
                 desc="Bloodied on SmackDown on April 19, 2024, then beaten with Randy Orton at Backlash France "
                      "and at Money in the Bank."),
            dict(name="Roman Reigns", slug="roman-reigns",
                 desc="The Bloodline civil war of 2024: a six-man loss for Reigns and the Usos at Crown Jewel, "
                      "then a WarGames win for Reigns' side."),
            dict(name="LA Knight", slug="la-knight",
                 desc="Beat him in January 2025 and wrote him off TV with the car door in April."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Little outside the ring has been verified.",
        rows=[
            dict(when="2024", title="The Triple H text", kind="Story",
                 desc="Karl Anderson said he texted Triple H to recommend Tonga as his NJPW contract ran out."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="Listed on the WWE 2K26 roster."),
            dict(when="2026", title="The rehearsal-video fine", kind="News",
                 desc="Fined in March for posting footage from SmackDown rehearsal; he called it &ldquo;a "
                      "careless mistake.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("7",   "IWGP Tag reigns"),
            ("4",   "NEVER reigns"),
            ("112", "Days to WWE gold"),
        ],
        rows=[
            dict(name="Founding member of Bullet Club",
                 sub="May 3, 2013, Wrestling Dontaku, with Prince Devitt, Karl Anderson and Bad Luck Fale."),
            dict(name="Seven IWGP Tag Team Championship reigns",
                 sub="All with Tanga Loa, 2016 to 2021."),
            dict(name="Four NEVER Openweight Championship reigns",
                 sub="May 2022 to January 2024, three of them won or lost at the January 4 Tokyo Dome show."),
            dict(name="Tag titles in three countries",
                 sub="CMLL in Mexico, IWGP and NEVER 6-Man in Japan, ROH and WWE in the United States."),
            dict(name="WWE Tag Team Champion 112 days after debuting",
                 sub="April 12 to August 2, 2024."),
            dict(name="2020 World Tag League winner",
                 sub="With Tanga Loa, over FinJuice in the final."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/tama-tonga"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tama_Tonga"),
        dict(k="WWE.com", v="Finn Balor vs. Tama Tonga preview, July 2026",
             href="https://www.wwe.com/shows/smackdown/2026-07-10/finn-balor-vs-tama-tonga"),
        dict(k="Wrestling Inc", v="Tama and Talla Tonga break up the MFT",
             href="https://www.wrestlinginc.com/2203080/wwe-smackdown-tama-tonga-talla-solo-sikoa-mft/"),
        dict(k="F4W", v="Tama Tonga news archive", href="https://react.f4wonline.com/tag/tama-tonga/"),
        dict(k="POST Wrestling", v="Tama Tonga news archive", href="https://www.postwrestling.com/tag/tama-tonga"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/tama-tonga.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="Was Tama Tonga a founding member of Bullet Club?",
             a="Yes. Bullet Club formed on May 3, 2013 at Wrestling Dontaku with Prince Devitt, Karl Anderson, "
               "Bad Luck Fale and Tama Tonga.",
             q_ld="Was Tama Tonga a founding member of Bullet Club?",
             a_ld="Yes. Tama Tonga was one of the four founding members of Bullet Club, formed in New Japan "
                  "Pro-Wrestling on May 3, 2013, with Prince Devitt, Karl Anderson and Bad Luck Fale."),
        dict(q="How many times did Guerrillas of Destiny win the IWGP Tag Team Championship?",
             a="Seven, from Invasion Attack on April 10, 2016 to the reign won at Wrestle Kingdom 15 on January "
               "4, 2021. They also won the 2020 World Tag League.",
             q_ld="How many times did Guerrillas of Destiny win the IWGP Tag Team Championship?",
             a_ld="Guerrillas of Destiny, Tama Tonga and Tanga Loa, won the IWGP Tag Team Championship seven "
                  "times between 2016 and 2021."),
        dict(q="Is Tama Tonga related to Haku?",
             a="Yes. He is Haku's nephew and adopted son. Tanga Loa is his adoptive brother and cousin, and "
               "Hikuleo is his younger brother.",
             q_ld="Is Tama Tonga related to Haku?",
             a_ld="Yes. Tama Tonga is the nephew and adopted son of the wrestler Haku (Tonga Fifita). Tanga "
                  "Loa is his adoptive brother and Hikuleo is his younger brother."),
        dict(q="When did Tama Tonga debut in WWE?",
             a="On April 12, 2024, on the SmackDown after WrestleMania XL, attacking Jimmy Uso alongside Solo "
               "Sikoa. His first WWE match was a tag win with Sikoa over Randy Orton and Kevin Owens at "
               "Backlash France on May 4, 2024.",
             q_ld="When did Tama Tonga debut in WWE?",
             a_ld="Tama Tonga debuted in WWE on SmackDown on April 12, 2024, joining Solo Sikoa in an attack on "
                  "Jimmy Uso. His first WWE match was at Backlash France on May 4, 2024."),
        dict(q="Has Tama Tonga won a title in WWE?",
             a="Yes, the WWE Tag Team Championship twice: with Tonga Loa from DIY on August 2, 2024, and with "
               "Solo Sikoa as the MFT from Dexter Lumis and Joe Gacy on January 23, 2026.",
             q_ld="Has Tama Tonga won a championship in WWE?",
             a_ld="Yes. Tama Tonga won the WWE Tag Team Championship with Tonga Loa on August 2, 2024 and with "
                  "Solo Sikoa on January 23, 2026."),
        dict(q="How many times was Tama Tonga NEVER Openweight Champion?",
             a="Four: from May 1, 2022, January 4, 2023, October 9, 2023 and January 4, 2024. Evil ended the "
               "last reign in a lumberjack match on January 22, 2024.",
             q_ld="How many times did Tama Tonga win the NEVER Openweight Championship?",
             a_ld="Tama Tonga won the NEVER Openweight Championship four times between May 2022 and January "
                  "2024."),
        dict(q="Is Tama Tonga still in the MFT?",
             a="No. He and Talla Tonga walked away from Solo Sikoa on the June 26, 2026 SmackDown, and WWE.com "
               "described him in July as no longer a member of the MFT.",
             q_ld="Is Tama Tonga still a member of the MFT?",
             a_ld="No. Tama Tonga left Solo Sikoa's MFT group on WWE SmackDown on June 26, 2026."),
        dict(q="What is Tama Tonga doing in 2026?",
             a="He is on WWE's SmackDown roster. He held the tag titles with Sikoa from January 23 to March 20, "
               "left the MFT on June 26, and was booked against Finn Balor on July 10. No later match was found "
               "as of November 30, 2026.",
             q_ld="What is Tama Tonga doing in 2026?",
             a_ld="As of November 30, 2026, Tama Tonga is on the WWE SmackDown roster. He held the WWE Tag Team "
                  "Championship from January to March 2026 and left the MFT in June 2026."),
        dict(q="What is Tama Tonga's real name?",
             a="Alipate Aloisio Leone. He was born on October 15, 1982 in Nuku&#699;alofa, Tonga.",
             q_ld="What is Tama Tonga's real name?",
             a_ld="Tama Tonga's real name is Alipate Aloisio Leone. He was born on October 15, 1982 in "
                  "Nukualofa, Tonga."),
        dict(q="Why was Tama Tonga off WWE TV in 2025?",
             a="LA Knight slammed his hand in a car door on SmackDown on April 18, 2025, which wrote him off "
               "television. He returned on October 10, 2025 in Perth.",
             q_ld="Why was Tama Tonga absent from WWE in 2025?",
             a_ld="Tama Tonga was written off WWE television on April 18, 2025 after an angle in which LA Knight "
                  "slammed his hand in a car door. He returned on October 10, 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Alipate Aloisio Leone"),
        dict(label="Born", value="October 15, 1982", sub="Nuku&#699;alofa, Tonga &middot; age 44"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="Weight", value="209 lb", sub="95 kg &middot; as billed"),
        dict(label="Family", value="Haku (adoptive father)", sub="brothers Tanga Loa and Hikuleo"),
        dict(label="Trained by", value="The Dudley Boyz &middot; Haku &middot; Jado &middot; Karl Anderson"),
        dict(label="Debut", value="2008"),
        dict(label="NJPW", value="2010&ndash;2024", sub="last match February 24, 2024"),
        dict(label="WWE debut", value="April 12, 2024", sub="SmackDown"),
        dict(label="Brand", value="SmackDown", sub="as of November 30, 2026"),
        dict(label="Also known as", value="Kava King &middot; Tonga Jr. &middot; Pate Fifita &middot; Tonga Strong Machine"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1982-10-15",
    bornplace="Nukualofa, Tonga",
    nationality="Tonga",
    height_cm=183,
    weight_kg=95,
    ld=dict(
        alternateName=["Alipate Aloisio Leone", "Kava King", "Tonga Jr.", "Pate Fifita", "Tonga Strong Machine"],
        award=["IWGP Tag Team Championship (7 reigns, with Tanga Loa)",
               "NEVER Openweight Championship (4 reigns)",
               "NEVER Openweight 6-Man Tag Team Championship (4 reigns)",
               "WWE Tag Team Championship (2 reigns, 2024 and 2026)",
               "ROH World Tag Team Championship (1 reign, with Tanga Loa)",
               "CMLL World Tag Team Championship (2 reigns)",
               "World Tag League (2020, with Tanga Loa)"],
        knowsAbout=["Professional wrestling", "New Japan Pro-Wrestling", "WWE", "Tag team wrestling"],
        description="Tama Tonga is a Tongan professional wrestler signed to WWE. A founding member of Bullet "
                    "Club in New Japan Pro-Wrestling, he won the IWGP Tag Team Championship seven times with "
                    "Tanga Loa as Guerrillas of Destiny and the NEVER Openweight Championship four times. He "
                    "joined WWE in 2024 as part of Solo Sikoa's Bloodline and has won the WWE Tag Team "
                    "Championship twice.",
        sameAs=["https://en.wikipedia.org/wiki/Tama_Tonga",
                "https://www.wwe.com/superstars/tama-tonga"],
    ),
)
