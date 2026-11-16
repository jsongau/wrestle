# -*- coding: utf-8 -*-
"""The Godfather (Charles Wright) - dossier data.

Compiled November 16, 2026, from data/the-godfather.md (every fact there carries
a URL). New page, nothing harvested. He is retired from regular wrestling: his
final WWE match was June 8, 2002 on Velocity, and Wikipedia says he stepped away
in March 2020. The "now" fields describe his standing: WWE Hall of Famer (2016),
a WWE Legends deal (POST Wrestling headline, January 2023), a Papa Shango
appearance in Australia in April 2024 and ringside at the 2025 Royal Rumble. No
2026 match, WWE TV appearance or new role was found in searches on 2026-11-16.

Family-friendly rule (WWE is TV-PG): the 1998-2002 character is described once,
neutrally, as a pimp gimmick with a "Ho Train" entourage. No sexual detail, no
catchphrases, and nothing about the Hall of Fame speech.

Deliberate omissions:
  * No career win-loss total. None was verified. record.total is the row count.
  * No Signature section. No sourced star rating and no confirmed finisher.
  * No walk-out band. Entrance theme title and credits were not confirmed.
  * No social links. No official account verified.
  * Undated or result-less bouts stay in prose: the October 23, 1989 USWA title
    win (opponent not given), SNME XXXI against Bret Hart (no day given), the
    1998 Brawl for All win over 2 Cold Scorpio, the 1998 King of the Ring loss to
    Ken Shamrock, and the July 13, 2007 indie return with D'Lo Brown.
  * The brief asked about the Intercontinental title "in 2000" and tag titles
    "with D'Lo Brown". Both are wrong: the IC reign was 1999, and the only WWF tag
    title was with Bull Buchanan in 2000.
"""

ROWS = [
    # ---- WWF, Papa Shango
    dict(result="W", date="1992-08-29", promo="WWF",
         event="SummerSlam 1992, Wembley Stadium", opponent="Tito Santana",
         stip="Untelevised dark match, as Papa Shango", title=""),
    dict(result="L", date="1992-10-16", promo="WWF",
         event="House show, San Francisco", opponent="Road Warrior Animal",
         stip="Animal's last WWF match of that run", title=""),
    dict(result="L", date="1993-01-24", promo="WWF",
         event="Royal Rumble 1993, Sacramento", opponent="The 1993 Rumble field",
         stip="Out in under 30 seconds, his last WWF PPV of the era", title=""),
    dict(result="L", date="1993-04-04", promo="WWF",
         event="WrestleMania IX", opponent="Tito Santana",
         stip="Untelevised dark match", title=""),
    # ---- WWF, Kama
    dict(result="L", date="1995-08-27", promo="WWF", landmark=True,
         event="SummerSlam 1995, Pittsburgh Civic Arena", opponent="The Undertaker",
         stip="Casket match, the payoff to the stolen urn", title=""),
    # ---- WWF, Kama Mustafa and the Nation
    dict(result="W", date="1997-06-16", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="Ahmed Johnson & The Undertaker",
         stip="With Faarooq, for the Nation of Domination", title=""),
    # ---- WWF, The Godfather
    dict(result="W", date="1999-04-12", promo="WWF", landmark=True,
         event="Raw Is War", opponent="Goldust",
         stip="Title change, his only singles title in the WWF",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-05-25", promo="WWF",
         event="Raw taping, Moline (aired May 31)", opponent="Jeff Jarrett",
         stip="Title lost after 42 days by WWE.com's count",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="2000-03-16", promo="WWF", landmark=True,
         event="SmackDown", opponent="Triple H",
         stip="Non-title pin over the WWF champion", title=""),
    dict(result="L", date="2000-07-24", promo="WWF", landmark=True,
         event="Raw Is War", opponent="Bull Buchanan",
         stip="He had to drop the act if he lost; joins Right to Censor", title=""),
    # ---- WWF, The Goodfather
    dict(result="W", date="2000-11-06", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="The Hardy Boyz",
         stip="With Bull Buchanan, as Right to Censor", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-12-10", promo="WWF", type="tag",
         event="Armageddon 2000, Birmingham", opponent="Edge & Christian, The Dudley Boyz, K-Kwik & Road Dogg",
         stip="Fatal four-way, 9:42; Christian pinned Bubba Ray Dudley",
         title="WWF Tag Team Championship"),
    dict(result="L", date="2001-01-21", promo="WWF",
         event="Royal Rumble 2001", opponent="The 2001 Rumble field",
         stip="Entrant No. 14, eliminated by The Rock", title=""),
    dict(result="L", date="2001-04-01", promo="WWF", type="tag",
         event="WrestleMania X-Seven", opponent="The APA & Tazz",
         stip="Six-man, with Bull Buchanan and Val Venis", title=""),
    dict(result="L", date="2002-01-20", promo="WWF",
         event="Royal Rumble 2002", opponent="The 2002 Rumble field",
         stip="Eliminated by Chuck Palumbo and Christian", title=""),
    dict(result="W", date="2002-06-08", promo="WWE", landmark=True,
         event="Velocity", opponent="Hugh Morrus",
         stip="His final WWE match", title=""),
    dict(result="L", date="2013-01-27", promo="WWE",
         event="Royal Rumble 2013", opponent="The 2013 Rumble field",
         stip="Surprise entrant No. 17, eliminated by Dolph Ziggler", title=""),
]

DATA = dict(
    slug="the-godfather",
    name="The Godfather",
    realname="Charles Thomas Wright",
    epithet="Papa Shango &middot; Kama",
    hook="Record, Titles &amp; Five Faces",
    art="the-godfather",

    meta_desc=("The Godfather (Charles Wright): Papa Shango, Kama of the Million Dollar "
               "Corporation, Kama Mustafa of the Nation of Domination, 1999 Intercontinental "
               "Champion, 2000 tag champion with Bull Buchanan, 2016 WWE Hall of Famer. "
               "Full sourced record."),
    og_desc=("Papa Shango's WrestleMania VIII run-in, Kama and the stolen urn, the Nation, the "
             "1999 Intercontinental title and the Right to Censor tag title, all sourced."),
    tw_desc="The Godfather: Papa Shango, Kama, the Nation, an IC title in 1999 and the 2016 Hall of Fame.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    height_imp="6&#8242;6&#8243;",
    weight_lb="330",
    vitals_tagline="Five faces",
    support_note="Merch &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame 2016", sub="WWE.com announcement",
             tag="Read", charity=True,
             href="https://www.wwe.com/shows/wwe-hall-fame/article/godfather-inducted-wwe-hall-fame-class-2016"),
        dict(ic="IC", title="Intercontinental lineage", sub="WWE.com title history",
             tag="Visit", href="https://www.wwe.com/titlehistory/intercontinental-championship"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2016 &middot; Intercontinental Champion 1999 &middot; Tag Team Champion 2000",
    hero_tag="Las Vegas, Nevada &middot; <em>USWA &middot; WWF &middot; WWE &middot; 1989&ndash;2002 "
             "full-time</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; final WWE match June 8, 2002; on a WWE Legends deal and seen at ringside "
              "for the 2025 Royal Rumble, with no match or WWE TV role found in 2026"),
    hstats=[
        dict(value="1",    x=True,  label="Intercontinental Title"),
        dict(value="1",    x=True,  label="WWF Tag Title"),
        dict(value="2",    x=True,  label="USWA Unified Titles"),
        dict(value="2016", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the voodoo of Papa Shango to the Hall of Fame",
    vlabel="Est. 1989 &middot; Las Vegas, Nevada",
    mono="GF",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>The Godfather</b> is Charles Wright, a Las Vegas native who played offensive tackle "
        "at the University of Nevada, Reno, trained under Larry Sharpe at the Monster Factory, "
        "and debuted in 1989. WWE remembers him as &ldquo;a fun-loving staple of the Attitude "
        "Era.&rdquo; Before that he was four other characters in the WWF alone. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5</span>'
        '<span class="pull-cap">WWF characters: Sir Charles, Papa Shango, Kama, Kama Mustafa, The Godfather</span></span>'
        "In 1992 he was Papa Shango, a voodoo heel who ran in on the Hulk Hogan and Sid Justice "
        "main event at WrestleMania VIII and then cursed The Ultimate Warrior.",

        "In 1995 he came back as Kama, a shoot-style fighter in Ted DiBiase's Million Dollar "
        "Corporation. At WrestleMania XI he attacked Paul Bearer and stole The Undertaker's urn. "
        "He had it melted down into a gold chain. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8.27.95</span>'
        '<span class="pull-cap">the casket match at SummerSlam where The Undertaker got even</span></span>'
        "The Undertaker settled it in a casket match at SummerSlam 1995 in Pittsburgh. In 1997, "
        "as Kama Mustafa, he became what WWE.com calls &ldquo;the muscle of The Nation of "
        "Domination,&rdquo; first under Faarooq and then under The Rock.",

        "In mid-1998 he became The Godfather, a pimp gimmick who walked to the ring with an "
        "entourage he called the Ho Train. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">42</span>'
        '<span class="pull-cap">days as Intercontinental Champion by WWE.com&rsquo;s count, 1999</span></span>'
        "He beat Goldust for the Intercontinental Championship on April 12, 1999, and pinned "
        "Triple H on SmackDown in March 2000. After losing a stipulation match to Bull Buchanan "
        "in July 2000, he joined Right to Censor as The Goodfather. He and Buchanan won the WWF "
        "Tag Team Championship from the Hardy Boyz that November.",

        "Two details get mixed up. The Intercontinental reign was in 1999, not 2000. It ran "
        "from April 12 until Jeff Jarrett beat him at a May 25 taping that aired May 31, and "
        "WWE.com's own dates leave that six-day gap. The tag title was with Bull Buchanan, not "
        "D'Lo Brown. It was his only WWF tag title, and it ended at Armageddon on December 10, "
        "2000.",

        "His final WWE match was a win over Hugh Morrus on Velocity on June 8, 2002, and WWE "
        "released him that December. He made a surprise return in the 2013 Royal Rumble. JBL and "
        "Ron Simmons, the APA, inducted him into the WWE Hall of Fame in Dallas on April 2, "
        "2016. Wikipedia says he stepped away from wrestling in March 2020. He has since "
        "appeared as Papa Shango in Australia in 2024 and sat at ringside for the 2025 Royal "
        "Rumble.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WWE"],
        promo_labels={"WWF": "WWF", "WWE": "WWE"},
        stats=[
            ("1&times;", "Intercontinental title"),
            ("42",       "Days as IC champion"),
            ("1&times;", "WWF Tag title"),
            ("34",       "Day tag reign"),
            ("1989",     "Debut"),
            ("2002",     "Final WWE match"),
        ],
        lead=("Seventeen documented bouts from SummerSlam 1992 to the 2013 Royal Rumble. This "
              "is a highlight set, not a career count. No career win&ndash;loss total is "
              "published because none was verified. Bouts without an exact date or opponent in "
              "a source, such as his 1992 WWF title match with Bret Hart on Saturday Night's "
              "Main Event, are told in the career section instead. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "Intercontinental"),
            ("1&times;", "WWF Tag Team"),
            ("2&times;", "USWA Unified"),
            ("2016",     "Hall of Fame"),
        ],
        lead=("One singles title and one tag title in the WWF, two regional titles in the USWA, "
              "and the Hall of Fame. Reign lengths marked as computed are counted from the dates "
              "below."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="Won April 12, 1999, Raw Is War, from Goldust &middot; lost to Jeff Jarrett at "
                     "the May 25, 1999 Raw taping in Moline, aired May 31 &middot; 42 days per "
                     "WWE.com"),
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Bull Buchanan, as The Goodfather in Right to Censor &middot; won "
                     "November 6, 2000, Raw Is War, from the Hardy Boyz &middot; lost December 10, "
                     "2000, Armageddon, Birmingham, in a fatal four-way won by Edge and Christian "
                     "&middot; 34 days, computed"),
            dict(ic="U", name="USWA Unified World Heavyweight Championship", count="2",
                 sub="First won October 23, 1989 as The Soultaker, held about two weeks &middot; "
                     "second reign as Papa Shango during the WWF&ndash;USWA working agreement, "
                     "dropped to Owen Hart"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2016 &middot; announced February 22, 2016 &middot; inducted April 2, "
                     "2016, American Airlines Center, Dallas, by JBL and Ron Simmons"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Three groups, from a millionaire's payroll to a censorship campaign.",
        cards=[
            dict(era="WWF &middot; 1995&ndash;1996",
                 name="The Million Dollar Corporation",
                 members="Ted DiBiase's stable, with Kama, Sycho Sid and others",
                 desc="DiBiase managed Kama. On DiBiase's orders Kama stole The Undertaker's urn "
                      "at WrestleMania XI, which led to the SummerSlam 1995 casket match."),
            dict(era="WWF &middot; 1997&ndash;1998",
                 name="The Nation of Domination",
                 members="Faarooq, Crush, Savio Vega, The Rock, D'Lo Brown, Kama Mustafa, Mark Henry, Owen Hart",
                 desc="Kama Mustafa joined Faarooq in 1997 and stayed when The Rock took over after "
                      "WrestleMania XIV. The group faded that September and broke up in October "
                      "1998, when Mark Henry attacked The Rock."),
            dict(era="WWF &middot; 2000&ndash;2001",
                 name="Right to Censor",
                 members="Steven Richards, The Goodfather, Bull Buchanan, Val Venis, Ivory",
                 desc="An ultra-conservative group, in WWE.com's words. He joined after losing to "
                      "Buchanan in July 2000 and won the WWF Tag Team Championship with him that "
                      "November. WWE.com says the change &ldquo;would not last for long.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Ten names on three continents. These are the ones that mattered.",
        cards=[
            dict(mono="ST", era="USWA &middot; NJPW &middot; GWF &middot; 1989&ndash;1991", name="The Soultaker",
                 desc="His first name, taken from a tattoo. He won the USWA Unified title with it "
                      "in October 1989. He also worked as Baron Samedi and, in Germany, as Rocky "
                      "Las Vegas."),
            dict(mono="SC", era="WWF &middot; 1991", name="Sir Charles",
                 desc="WWF debut on May 28, 1991, in Tucson. The character was never developed."),
            dict(mono="PS", era="WWF &middot; 1992&ndash;1993", name="Papa Shango",
                 desc="A voodoo heel who debuted February 8, 1992. The WrestleMania VIII run-in and "
                      "the curse on The Ultimate Warrior. He brought the name back in Australia in "
                      "2024."),
            dict(mono="K", era="WWF &middot; 1995&ndash;1998", name="Kama",
                 desc="&ldquo;The Supreme Fighting Machine&rdquo; for Ted DiBiase, then Kama "
                      "Mustafa in the Nation of Domination from 1997."),
            dict(mono="GF", era="WWF &middot; WWE &middot; 1998&ndash;2002", name="The Godfather",
                 desc="A pimp gimmick with an entourage called the Ho Train, from July 27, 1998. "
                      "His wife suggested the name. Inducted into the Hall of Fame under it."),
            dict(mono="G", era="WWF &middot; 2000&ndash;2001", name="The Goodfather",
                 desc="The reformed version in Right to Censor, after the July 2000 loss to Bull "
                      "Buchanan. Tag champion that November."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bartender, voodoo priest, fighter, enforcer, and finally The Godfather.",
        rows=[
            dict(year="1989", title="Debut and a title",
                 desc="Trained by Larry Sharpe at the Monster Factory. Wins the USWA Unified "
                      "title as The Soultaker on October 23."),
            dict(year="1990", title="Abroad",
                 desc="Baron Samedi in South Atlantic Pro Wrestling, The Soultaker in New Japan, "
                      "and Rocky Las Vegas in Germany that November."),
            dict(year="1991", title="Sir Charles",
                 desc="WWF debut in Tucson on May 28. Also works the GWF as The Soultaker in "
                      "August."),
            dict(year="1992", title="Papa Shango",
                 desc="Debuts February 8. Runs in on Hulk Hogan and Sid Justice at WrestleMania "
                      "VIII, curses The Ultimate Warrior, and loses to Bret Hart for the WWF title "
                      "on Saturday Night's Main Event in November."),
            dict(year="1993", title="Out of the WWF",
                 desc="Out of the Royal Rumble in under 30 seconds on January 24, his last WWF "
                      "PPV of the era. Loses a WrestleMania IX dark match to Tito Santana."),
            dict(year="1995", title="Kama",
                 desc="Returns in January for the Million Dollar Corporation. Steals The "
                      "Undertaker's urn at WrestleMania XI and loses the SummerSlam casket match "
                      "on August 27."),
            dict(year="1997", title="The Nation",
                 desc="Joins Faarooq as Kama Mustafa. They beat Ahmed Johnson and The Undertaker "
                      "on Raw on June 16."),
            dict(year="1998", title="The Godfather",
                 desc="Stays with the Nation under The Rock. First walks out with the Ho Train on "
                      "Raw on July 27. The Nation breaks up in October."),
            dict(year="1999", title="Intercontinental Champion",
                 desc="Beats Goldust on April 12. Loses to Jeff Jarrett at the May 25 taping. The "
                      "loss aired May 31, eight days after Owen Hart died at Over the Edge."),
            dict(year="2000", title="The Goodfather",
                 desc="Pins Triple H on SmackDown on March 16. Loses to Bull Buchanan on July 24 "
                      "and joins Right to Censor. Wins the tag titles November 6 and loses them at "
                      "Armageddon on December 10."),
            dict(year="2001", title="Back to The Godfather",
                 desc="Royal Rumble entrant No. 14, eliminated by The Rock. Loses with Buchanan and "
                      "Val Venis to the APA and Tazz at WrestleMania X-Seven."),
            dict(year="2002", title="Last WWE match",
                 desc="Beats Hugh Morrus on Velocity on June 8. Last TV appearance October 7. "
                      "Released in December."),
            dict(year="2007", title="Ring return",
                 desc="Teams with D'Lo Brown against the Blanchard brothers in McMinnville, "
                      "Oregon, on July 13."),
            dict(year="2009", title="Australia",
                 desc="Works Hulk Hogan's Hulkamania tour of Australia in November."),
            dict(year="2013", title="Royal Rumble return",
                 desc="Surprise entrant No. 17 on January 27, eliminated by Dolph Ziggler."),
            dict(year="2016", title="Hall of Fame",
                 desc="Announced February 22. JBL and Ron Simmons induct him in Dallas on April 2."),
            dict(year="2020", title="Steps away",
                 desc="Stops wrestling in March because of COVID-19. Part of The Undertaker's "
                      "farewell at Survivor Series on November 22."),
            dict(year="2024", title="Papa Shango again",
                 desc="Appears as Papa Shango for Battle Championship Wrestling in Australia on "
                      "April 26."),
            dict(year="2025", title="Ringside",
                 desc="At ringside for the Royal Rumble in Indianapolis on February 1."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men across the ring, and the two who later put him in the Hall of Fame.",
        cards=[
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="Kama stole his urn at WrestleMania XI and lost to him in a casket match at "
                      "SummerSlam 1995. In 2020 he stood in the ring for The Undertaker's farewell."),
            dict(name="The Ultimate Warrior", slug="ultimate-warrior",
                 desc="Papa Shango's 1992 curse feud. Warrior left the WWF in November 1992 before "
                      "their scheduled match."),
            dict(name="Ron Simmons", slug="ron-simmons",
                 desc="Faarooq brought Kama Mustafa into the Nation in 1997. As the APA with JBL he "
                      "beat him at WrestleMania X-Seven, and in 2016 the two of them inducted him."),
            dict(name="The Rock", slug="the-rock",
                 desc="His Nation leader from 1998, and the man who eliminated him from the 2001 "
                      "Royal Rumble."),
            dict(name="Triple H", slug="triple-h",
                 desc="Pinned on SmackDown on March 16, 2000, in a non-title match. Wikipedia calls "
                      "it the biggest win of his career."),
            dict(name="Bull Buchanan",
                 desc="Beat him on July 24, 2000 to force the change to The Goodfather, then won "
                      "the tag titles with him that November."),
            dict(name="Goldust", slug="goldust",
                 desc="Lost the Intercontinental Championship to him on April 12, 1999."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Interviews &amp; Appearances",
        lead="Most of his later work is talking about the old work.",
        rows=[
            dict(when="2016", title="WWE Hall of Fame", kind="TV",
                 desc="Inducted by JBL and Ron Simmons in Dallas on April 2, 2016."),
            dict(when="2020", title="Survivor Series", kind="TV",
                 desc="Part of The Undertaker's farewell ceremony on November 22, 2020."),
            dict(when="2021", title="Missing the WrestleMania VIII cue", kind="Interview",
                 desc="Asked by Wrestling Inc whether he got heat for arriving late in the "
                      "Hogan and Sid Justice finish."),
            dict(when="2025", title="Going Ringside, Ep. 118", kind="Podcast",
                 desc="WJXT's wrestling podcast, April 14, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("5", "WWF characters"),
            ("2016", "Hall of Fame"),
            ("No. 17", "2013 Rumble surprise"),
        ],
        rows=[
            dict(name="Five WWF characters in eleven years",
                 sub="Sir Charles (1991), Papa Shango (1992), Kama (1995), Kama Mustafa (1997), "
                     "The Godfather (1998), plus The Goodfather variant in 2000."),
            dict(name="Intercontinental Champion",
                 sub="April 12 to May 25, 1999, 42 days per WWE.com."),
            dict(name="WWF Tag Team Champion",
                 sub="With Bull Buchanan, November 6 to December 10, 2000."),
            dict(name="Pinned the WWF Champion",
                 sub="Triple H, non-title, SmackDown, March 16, 2000."),
            dict(name="Stole The Undertaker's urn",
                 sub="WrestleMania XI, April 2, 1995, for Ted DiBiase."),
            dict(name="Inducted by the APA",
                 sub="JBL and Ron Simmons, his Nation leader and later opponents, April 2, 2016."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Billed "
                  "height and weight are WWE figures."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Hall of Fame 2016 announcement",
             href="https://www.wwe.com/shows/wwe-hall-fame/article/godfather-inducted-wwe-hall-fame-class-2016"),
        dict(k="WWE.com", v="Intercontinental title history",
             href="https://www.wwe.com/titlehistory/intercontinental-championship"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/The_Godfather_(wrestler)"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2016)",
             href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2016)"),
        dict(k="Wikipedia", v="SummerSlam 1995", href="https://en.wikipedia.org/wiki/SummerSlam_(1995)"),
        dict(k="Wikipedia", v="Armageddon 2000", href="https://en.wikipedia.org/wiki/Armageddon_(2000)"),
        dict(k="Wrestling Inc", v="The WrestleMania VIII cue",
             href="https://www.wrestlinginc.com/news/2021/02/the-godfather-on-if-he-received-heat-for-missing-his-cue-at-wrestlemania-viii"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/the-godfather.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is The Godfather's real name?",
            a="Charles Thomas Wright. He was born May 16, 1961, in Las Vegas, Nevada, and played "
              "offensive tackle at the University of Nevada, Reno.",
            q_ld="What is The Godfather wrestler's real name?",
            a_ld="The Godfather's real name is Charles Thomas Wright. He was born on May 16, 1961, "
                 "in Las Vegas, Nevada."),
        dict(
            q="Was The Godfather Papa Shango?",
            a="Yes. Charles Wright played Papa Shango, a voodoo character, in the WWF from "
              "February 1992 into 1993. He ran in at WrestleMania VIII and feuded with The "
              "Ultimate Warrior.",
            q_ld="Was The Godfather also Papa Shango?",
            a_ld="Yes. Charles Wright wrestled as Papa Shango in the WWF from 1992 to 1993 before "
                 "later becoming Kama and then The Godfather."),
        dict(
            q="Was The Godfather Kama?",
            a="Yes. He returned in January 1995 as Kama in Ted DiBiase's Million Dollar "
              "Corporation, stole The Undertaker's urn at WrestleMania XI, and lost a casket match "
              "to him at SummerSlam 1995. In 1997 he became Kama Mustafa in the Nation of "
              "Domination.",
            q_ld="Was The Godfather the wrestler Kama?",
            a_ld="Yes. Charles Wright wrestled as Kama in 1995 in the Million Dollar Corporation "
                 "and as Kama Mustafa in the Nation of Domination from 1997."),
        dict(
            q="Was The Godfather in the Nation of Domination?",
            a="Yes, as Kama Mustafa from 1997. He joined under Faarooq and stayed when The Rock "
              "took over in 1998. The group broke up in October 1998.",
            q_ld="Was The Godfather a member of the Nation of Domination?",
            a_ld="Yes. As Kama Mustafa, Charles Wright was a member of the Nation of Domination "
                 "from 1997 until it disbanded in October 1998."),
        dict(
            q="When was The Godfather Intercontinental Champion?",
            a="In 1999. He beat Goldust on Raw on April 12, 1999, and lost to Jeff Jarrett at a "
              "May 25 taping that aired May 31. WWE.com counts 42 days.",
            q_ld="When did The Godfather win the Intercontinental Championship?",
            a_ld="The Godfather won the WWF Intercontinental Championship from Goldust on April "
                 "12, 1999, and lost it to Jeff Jarrett in May 1999."),
        dict(
            q="Did The Godfather win the tag titles with D'Lo Brown?",
            a="No. His only WWF Tag Team Championship was with Bull Buchanan, as The Goodfather "
              "in Right to Censor. They beat the Hardy Boyz on November 6, 2000, and lost the "
              "titles at Armageddon on December 10, 2000.",
            q_ld="Who did The Godfather win the WWF Tag Team Championship with?",
            a_ld="The Godfather, as The Goodfather, won the WWF Tag Team Championship with Bull "
                 "Buchanan on November 6, 2000, and lost it at Armageddon on December 10, 2000."),
        dict(
            q="What was The Goodfather?",
            a="The reformed version of the character. After losing to Bull Buchanan on July 24, "
              "2000, in a match where he had to give up the act if he lost, he joined Steven "
              "Richards's Right to Censor.",
            q_ld="Who was The Goodfather in WWE?",
            a_ld="The Goodfather was Charles Wright's 2000 character in Right to Censor, adopted "
                 "after he lost to Bull Buchanan on July 24, 2000."),
        dict(
            q="When was The Godfather inducted into the WWE Hall of Fame?",
            a="April 2, 2016, at the American Airlines Center in Dallas, the night before "
              "WrestleMania 32. JBL and Ron Simmons, the APA, inducted him.",
            q_ld="When was The Godfather inducted into the WWE Hall of Fame?",
            a_ld="The Godfather was inducted into the WWE Hall of Fame on April 2, 2016, in "
                 "Dallas, Texas, by John Bradshaw Layfield and Ron Simmons."),
        dict(
            q="When was The Godfather's last match?",
            a="His final WWE match was a win over Hugh Morrus on Velocity on June 8, 2002. He "
              "returned on independent shows from 2007 and entered the 2013 Royal Rumble as a "
              "surprise. Wikipedia says he stepped away from wrestling in March 2020.",
            q_ld="When was The Godfather's last WWE match?",
            a_ld="The Godfather's final WWE match was on June 8, 2002, on Velocity, where he "
                 "defeated Hugh Morrus. He later entered the 2013 Royal Rumble as a surprise."),
        dict(
            q="What is The Godfather doing in 2026?",
            a="He is retired from regular wrestling and is a WWE Hall of Famer. He signed a WWE "
              "Legends deal in 2023 and does signing appearances. No 2026 match or WWE TV "
              "appearance was found as of November 16, 2026.",
            q_ld="What is The Godfather doing in 2026?",
            a_ld="As of November 16, 2026, The Godfather is retired from regular wrestling. He is "
                 "a 2016 WWE Hall of Fame inductee who signed a WWE Legends deal in 2023."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Charles Thomas Wright"),
        dict(label="Born", value="May 16, 1961", sub="Las Vegas, Nevada &middot; age 65"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm, as billed"),
        dict(label="Weight", value="330 lb", sub="150 kg &middot; as billed"),
        dict(label="College", value="Nevada, Reno", sub="offensive tackle"),
        dict(label="Trained by", value="Larry Sharpe", sub="Monster Factory"),
        dict(label="Debut", value="1989"),
        dict(label="Final WWE match", value="June 8, 2002", sub="W over Hugh Morrus, Velocity"),
        dict(label="Hall of Fame", value="Class of 2016", sub="inducted by JBL and Ron Simmons"),
        dict(label="Also known as",
             value="Papa Shango &middot; Kama &middot; Kama Mustafa &middot; The Goodfather &middot; Sir Charles &middot; The Soultaker"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1961-05-16",
    bornplace="Las Vegas, Nevada, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=150,
    ld=dict(
        alternateName=["Charles Wright", "Papa Shango", "Kama", "Kama Mustafa", "The Goodfather",
                       "Sir Charles", "The Soultaker", "Charles Thomas Wright"],
        award=["WWF Intercontinental Championship (1 reign, 1999)",
               "WWF Tag Team Championship (1 reign, with Bull Buchanan, 2000)",
               "USWA Unified World Heavyweight Championship (2 reigns)",
               "WWE Hall of Fame (Class of 2016)"],
        knowsAbout=["Professional wrestling", "WWE", "USWA"],
        description="The Godfather is Charles Wright, an American retired professional wrestler. "
                    "In the WWF he wrestled as Papa Shango, Kama and Kama Mustafa of the Nation "
                    "of Domination before becoming The Godfather in 1998. He won the WWF "
                    "Intercontinental Championship in 1999 and the WWF Tag Team Championship "
                    "with Bull Buchanan in 2000, and was inducted into the WWE Hall of Fame in "
                    "2016.",
        sameAs=["https://en.wikipedia.org/wiki/The_Godfather_(wrestler)"],
    ),
)
