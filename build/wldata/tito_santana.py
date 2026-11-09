# -*- coding: utf-8 -*-
"""Tito Santana - dossier data.

Compiled November 9, 2026, from data/tito-santana.md (every fact there carries a
URL). New page: there was no old Wrestle Lore page to harvest. Status was
searched, not recalled: as of 2026-11-09 he is alive (73), retired from the ring
since November 25, 2022, and retired from teaching since June 15, 2023. The most
recent dated coverage found was November 2025; no 2026 item was found, so the
"now" line claims no 2026 activity.

Deliberate omissions:
  * No career win-loss total. None was verified (Cagematch is JS-gated).
  * No Signature section. No star rating for any Santana match was verified.
  * No walk-out band. No solo entrance theme was confirmed. Strike Force's
    "Girls in Cars" is noted in the .md only.
  * No social links. No official account was verified.
  * The brief's "ECW 2000" premise did not check out. His ECW run was 1993
    (Eastern Championship Wrestling title over Don Muraco). His 2000 appearance
    was a single WCW Nitro match. Both are on the page with their real dates.
  * Times for WrestleMania VI, VII and VIII were not confirmed and are left out.
  * Survivor Series 1988 and SNME July 28, 1990 appear on other Wrestle Lore
    pages but were not confirmed in an opened source here; left out.
  * The 1984 Iron Sheik title match has no verified date, so it is in prose only.
"""

ROWS = [
    # ---- Territories, AWA & Houston
    dict(result="L", date="1977-02-23", promo="IND", landmark=True,
         event="Championship Wrestling from Florida", opponent="Crusher Verdu",
         stip="Pro debut", title=""),
    dict(result="L", date="1981-03-01", promo="IND",
         event="AWA, St. Paul", opponent="Nick Bockwinkel",
         stip="Singles", title=""),
    dict(result="W", date="1981-11-01", promo="IND",
         event="Houston Wrestling", opponent="Nick Bockwinkel",
         stip="Wins the Gold Cup Tournament", title=""),
    dict(result="L", date="1982-05-13", promo="IND",
         event="AWA, Winnipeg", opponent="Nick Bockwinkel",
         stip="Singles", title=""),
    dict(result="L", date="1982-08-29", promo="IND", type="tag",
         event="AWA, St. Paul", opponent="The High Flyers",
         stip="First team-up with Rick Martel; Jim Brunzell pinned Santana",
         title="AWA World Tag Team Championship"),
    # ---- WWF, first run
    dict(result="W", date="1979-04-17", promo="WWF",
         event="Championship Wrestling", opponent="Mike Hall",
         stip="WWF debut", title=""),
    dict(result="W", date="1979-10-22", promo="WWF", type="tag", landmark=True,
         event="House show, Madison Square Garden", opponent="The Valiant Brothers",
         stip="With Ivan Putski; title change, 173-day reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1980-04-12", promo="WWF", type="tag",
         event="House show, Philadelphia", opponent="The Wild Samoans",
         stip="With Ivan Putski; titles change hands", title="WWF Tag Team Championship"),
    # ---- WWF, the Intercontinental years
    dict(result="W", date="1984-02-11", promo="WWF", landmark=True,
         event="Boston Garden", opponent="Don Muraco",
         stip="Sunset flip; first Mexican-American IC champion", title="Intercontinental Championship"),
    dict(result="L", date="1984-09-24", promo="WWF",
         event="London Gardens, London, Ontario", opponent="Greg Valentine",
         stip="Pinfall, 2:52, then the figure-four put him on a stretcher",
         title="Intercontinental Championship"),
    dict(result="W", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="The Executioner",
         stip="The first match in WrestleMania history; figure-four submission, 4:05", title=""),
    dict(result="W", date="1985-07-06", promo="WWF", landmark=True,
         event="Civic Center, Baltimore", opponent="Greg Valentine",
         stip="Steel cage, escaped over the top, 10:25", title="Intercontinental Championship"),
    dict(result="L", date="1986-02-08", promo="WWF",
         event="Boston Garden", opponent="Randy Savage",
         stip="Pinfall, 10:29, after a foreign object", title="Intercontinental Championship"),
    dict(result="L", date="1986-04-07", promo="WWF", type="tag",
         event="WrestleMania 2", opponent="Terry Funk & Hoss Funk",
         stip="With Junkyard Dog; Jimmy Hart's megaphone", title=""),
    dict(result="L", date="1987-03-14", promo="WWF", type="tag",
         event="Saturday Night's Main Event X", opponent="The Hart Foundation",
         stip="With Danny Spivey; challengers", title="WWF Tag Team Championship"),
    dict(result="L", date="1987-03-29", promo="WWF", type="tag",
         event="WrestleMania III", opponent="The Hart Foundation & Danny Davis",
         stip="Six-man, with the British Bulldogs, 8:52", title=""),
    # ---- Strike Force
    dict(result="W", date="1987-10-27", promo="WWF", type="tag", landmark=True,
         event="Superstars, Syracuse", opponent="The Hart Foundation",
         stip="Strike Force; Neidhart submits to Martel's Boston crab; 152-day reign",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1988-03-27", promo="WWF", type="tag",
         event="WrestleMania IV", opponent="Demolition",
         stip="Fuji held Santana, Ax hit Martel with the cane, 12:33",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag", landmark=True,
         event="WrestleMania V", opponent="The Brain Busters",
         stip="Martel walked out after an accidental forearm; Anderson pinned Santana, 9:17",
         title=""),
    dict(result="W", date="1989-10-14", promo="WWF", landmark=True,
         event="King of the Ring 1989", opponent="Rick Martel",
         stip="Tournament final, after Bad News Brown, The Warlord and Akeem", title=""),
    dict(result="W", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="Martel's team",
         stip="Dream Team; Martel pinned Santana first, Rhodes and Beefcake survived", title=""),
    # ---- 1990-1993
    dict(result="L", date="1990-04-01", promo="WWF",
         event="WrestleMania VI", opponent="The Barbarian",
         stip="Pinfall", title=""),
    dict(result="L", date="1990-04-23", promo="WWF",
         event="Superstars taping, Austin", opponent="Mr. Perfect",
         stip="Tournament final for the vacant title; aired May 19", title="Intercontinental Championship (vacant)"),
    dict(result="L", date="1990-10-30", promo="WWF",
         event="The Main Event IV taping", opponent="Rick Martel",
         stip="Submission; aired November 23", title=""),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Ted DiBiase's team and others",
         stip="Grand Finale Match of Survival; Hogan and Warrior survived", title=""),
    dict(result="L", date="1991-03-24", promo="WWF",
         event="WrestleMania VII", opponent="The Mountie",
         stip="About a minute, cattle prod", title=""),
    dict(result="W", date="1991-10-05", promo="WWF",
         event="House show, Barcelona", opponent="The Undertaker",
         stip="El Matador gets the pin", title=""),
    dict(result="L", date="1992-04-05", promo="WWF",
         event="WrestleMania VIII", opponent="Shawn Michaels",
         stip="Opening bout, pinfall", title=""),
    dict(result="W", date="1993-04-04", promo="WWF",
         event="WrestleMania IX (dark match)", opponent="Papa Shango",
         stip="Untelevised opener; his ninth straight WrestleMania", title=""),
    dict(result="W", date="1993-08-08", promo="ECW", landmark=True,
         event="Hardcore TV, Philadelphia", opponent="Don Muraco",
         stip="Title change, 32 days, later forfeited", title="ECW Heavyweight Championship"),
    dict(result="W", date="1993-08-13", promo="WWF", landmark=True,
         event="Wildwood, New Jersey", opponent="Damien Demento",
         stip="His last WWF match", title=""),
    # ---- Indies & WCW
    dict(result="W", date="1996-12-07", promo="IND",
         event="Independent", opponent="Bob Orton Jr.",
         stip="Title change, held to March 1999", title="USA Pro Heavyweight Championship"),
    dict(result="W", date="2000-01-10", promo="WCW", landmark=True,
         event="Nitro", opponent="Jeff Jarrett",
         stip="Dungeon match; his only WCW appearance", title=""),
    dict(result="W", date="2005-08-27", promo="IND",
         event="WrestleReunion 2", opponent="Greg Valentine",
         stip="Title change", title="IWA Heavyweight Championship"),
    dict(result="W", date="2012-05-06", promo="IND",
         event="RCW", opponent="Tokyo Dragon",
         stip="Title change", title="RCW Championship"),
    dict(result="W", date="2022-11-25", promo="IND", landmark=True,
         event="BCW 49, East Burwood, Australia", opponent="This Guy",
         stip="His last match", title=""),
]

DATA = dict(
    slug="tito-santana",
    name="Tito Santana",
    realname="Merced Sol&iacute;s",
    epithet="El Matador",
    hook="Record, Titles &amp; the Opening Bell",
    art="tito-santana",

    meta_desc=("Tito Santana: West Texas State tight end, WWF tag champion with Ivan Putski and Rick "
               "Martel, two-time Intercontinental Champion, winner of the first match at WrestleMania, "
               "1989 King of the Ring, 1993 ECW champion, New Jersey teacher, 2004 Hall of Famer. "
               "Full sourced record and career."),
    og_desc=("The first match at WrestleMania, two Intercontinental reigns, Strike Force, El Matador, "
             "King of the Ring 1989 and years in a New Jersey classroom, all sourced."),
    tw_desc="Tito Santana opened WrestleMania, held the Intercontinental title twice, then taught Spanish for years.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;2&#8243;",
    weight_lb="235",
    vitals_tagline="The first match at WrestleMania",
    support_note="Merch &middot; Books &middot; Watch",
    sp_items=[
        dict(ic="TS", title="Tito Santana Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="BK", title="Tales From the Ring", sub="His 2008 book",
             tag="Read", href="https://www.abebooks.com/9781596703254/Tito-Santanas-Tales-Ring-Santana-1596703253/plp"),
        dict(ic="IWF", title="IWF Training Camp", sub="Where he trains wrestlers",
             tag="Visit", href="https://www.campiwf.com/tito-santana"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/titosantana"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; King of the Ring 1989 &middot; the first match at WrestleMania",
    hero_tag="Mission, Texas &middot; billed from &ldquo;Tocula,&rdquo; Mexico &middot; <em>Florida &middot; "
             "AWA &middot; WWF &middot; ECW &middot; 1977&ndash;2022 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; last match November 25, 2022 in Australia; retired from teaching in New Jersey "
              "on June 15, 2023; inducted into the International Professional Wrestling Hall of Fame "
              "on October 12, 2025"),
    hstats=[
        dict(value="2",    x=True,  label="Intercontinental Reigns"),
        dict(value="2",    x=True,  label="WWF Tag Titles"),
        dict(value="9",    x=False, label="Straight WrestleManias"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Buffaloes tight end to the man who opened WrestleMania",
    vlabel="Est. 1977 &middot; Mission, Texas",
    mono="TS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Tito Santana</b> wrestled the first match in WrestleMania history and won it. On March "
        "31, 1985 at Madison Square Garden he made The Executioner submit to the figure-four in 4:05. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">Intercontinental Championship reigns, 1984 and 1985&ndash;1986</span></span>'
        "He had already held WWF gold. He won the World Tag Team "
        "Championship with Ivan Putski at the Garden on October 22, 1979, and he ended Don Muraco's "
        "Intercontinental reign at the Boston Garden on February 11, 1984 with a sunset flip. That "
        "made him the first Mexican-American to hold the title.",

        "Greg Valentine took the belt from him in London, Ontario on September 24, 1984 and put him "
        "on a stretcher with the figure-four. Santana got it back on July 6, 1985 in a steel cage in "
        "Baltimore, climbing over the top after kicking the door into Valentine's face. Valentine "
        "smashed the old belt afterward, so Santana was the first champion to wear the new one. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">152</span>'
        '<span class="pull-cap">days as WWF Tag Team Champion with Rick Martel as Strike Force, 1987&ndash;1988</span></span>'
        "He kept the figure-four as his own. Randy Savage took the title from him on February 8, "
        "1986 with a foreign object hidden in his tights. With Rick Martel he formed Strike Force in "
        "1987 and took the tag titles from the Hart Foundation on October 27. Demolition beat them "
        "at WrestleMania IV.",

        "He came to wrestling from football. Merced Sol&iacute;s was born in Mission, Texas on May "
        "10, 1953, played tight end at West Texas State, and was steered toward the ring by his "
        "quarterback, Tully Blanchard. Ted DiBiase was a teammate. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">9</span>'
        '<span class="pull-cap">consecutive WrestleManias, I through IX, matched only by Hulk Hogan per WWE.com</span></span>'
        "The Kansas City Chiefs cut him in 1975 and he caught 17 passes for the BC Lions in 1976. "
        "Hiro Matsuda and Bob Orton trained him, and he debuted in Florida on February 23, 1977. "
        "Before the WWF made him a star he worked the AWA, where he first teamed with Martel in "
        "1982, and Houston, where he beat Nick Bockwinkel for the 1981 Gold Cup.",

        "Two details about his record are often stated loosely. WWE.com says he and Hulk Hogan are "
        "the only wrestlers to compete at each of the first nine WrestleManias. That is true, but "
        "his ninth appearance was an untelevised dark match over Papa Shango, so Wikipedia counts "
        "his official WrestleMania record as 1&ndash;7. His ECW title is also real but early. He "
        "beat Don Muraco for the Eastern Championship Wrestling title on August 8, 1993 and "
        "forfeited it a month later, a year before the reigns WWE recognizes. He never wrestled "
        "for ECW in 2000. His one match that year was in WCW, a win over Jeff Jarrett on Nitro.",

        "Martel turned on him at WrestleMania V, and Santana beat him in the final of the 1989 King "
        "of the Ring. In September 1991 he came back as El Matador, a Spanish bullfighter, and "
        "pinned The Undertaker in Barcelona that October. His last WWF match was in August 1993. "
        "He called WWF shows in Spanish from 1997 to 1998, then spent years teaching physical "
        "education in Bound Brook and Spanish in Roxbury, New Jersey, retiring on June 15, 2023. "
        "Shawn Michaels inducted him into the WWE Hall of Fame on March 13, 2004.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "ECW", "WCW"],
        promo_labels={"IND": "Territories, AWA &amp; indies", "WWF": "WWF", "ECW": "ECW", "WCW": "WCW"},
        stats=[
            ("2&times;", "IC title reigns"),
            ("2&times;", "WWF Tag titles"),
            ("1989",     "King of the Ring"),
            ("1985",     "Opened WrestleMania"),
            ("1993",     "ECW champion"),
            ("2022",     "Last match"),
        ],
        lead=("Thirty-six documented bouts and title changes from 1977 to 2022, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Intercontinental"),
            ("2&times;", "WWF Tag Team"),
            ("1&times;", "ECW (1993)"),
            ("2004",     "Hall of Fame"),
        ],
        lead=("He never held a WWF world title. He challenged the Iron Sheik for it in 1984 at the "
              "Spectrum and got a double disqualification. The belts he did hold made him one of the "
              "steadiest champions of the 1980s."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Heavyweight Championship", count="2",
                 sub="February 11, 1984, Boston Garden, over Don Muraco; lost to Greg Valentine "
                     "September 24, 1984, London, Ontario &middot; July 6, 1985, steel cage, Baltimore, "
                     "over Valentine; lost to Randy Savage February 8, 1986, Boston Garden"),
            dict(ic="T", name="WWF World Tag Team Championship", count="2",
                 sub="With Ivan Putski: October 22, 1979, Madison Square Garden, over the Valiant "
                     "Brothers; 173 days, lost to the Wild Samoans April 12, 1980 &middot; With Rick "
                     "Martel as Strike Force: October 27, 1987, Syracuse, over the Hart Foundation; "
                     "152 days, lost to Demolition at WrestleMania IV"),
            dict(ic="E", name="ECW Heavyweight Championship", count="1",
                 sub="August 8, 1993, Hardcore TV, Philadelphia, over Don Muraco; 32 days; forfeited, "
                     "and Shane Douglas was awarded it. Predates the reigns WWE recognizes (from 1994)"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="October 14, 1989, Providence &middot; beat Bad News Brown, The Warlord, Akeem "
                     "and Rick Martel"),
            dict(ic="GC", name="Houston Wrestling Gold Cup", count="1",
                 sub="1981 &middot; beat Nick Bockwinkel on November 1"),
            dict(ic="WS", name="NWA Western States Tag Team Championship", count="1",
                 sub="With Ted DiBiase, 1979, Western States Sports in Texas"),
            dict(ic="AW", name="AWF Heavyweight Championship", count="2",
                 sub="The first champion, November 1994 over Bob Orton Jr., and the last, regained "
                     "from Orton in October 1996"),
            dict(ic="US", name="USA Pro Heavyweight Championship", count="1",
                 sub="December 7, 1996 over Bob Orton Jr.; held until March 11, 1999"),
            dict(ic="IW", name="IWA Heavyweight Championship", count="1",
                 sub="August 27, 2005, WrestleReunion 2, over Greg Valentine"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; March 13, 2004, inducted by Shawn Michaels"),
            dict(ic="HF", name="Other halls of fame", count="5",
                 sub="Salón del Catch (2008), New England (2011), Professional Wrestling Hall of Fame "
                     "(2013), Lou Thesz Award (2024), International Professional Wrestling Hall of "
                     "Fame (2025)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was the partner people trusted, until one of them did not.",
        cards=[
            dict(era="Texas &middot; 1979",
                 name="With Ted DiBiase",
                 members="Tito Santana, Ted DiBiase",
                 desc="Western States Sports tag champions in 1979. They had been teammates at "
                      "West Texas State."),
            dict(era="WWF &middot; 1979&ndash;1980",
                 name="With Ivan Putski",
                 members="Tito Santana, Ivan Putski",
                 desc="WWF World Tag Team Champions for 173 days after beating the Valiant Brothers "
                      "at the Garden. PWI named them Tag Team of the Year for 1979."),
            dict(era="AWA &amp; WWF &middot; 1982, 1987&ndash;1989",
                 name="Strike Force",
                 members="Tito Santana, Rick Martel",
                 desc="First paired in an AWA title shot in 1982. Reformed in 1987, won the WWF tag "
                      "titles from the Hart Foundation, lost them to Demolition, and split when "
                      "Martel walked out at WrestleMania V."),
            dict(era="WWF &middot; 1989",
                 name="The Dream Team",
                 members="Dusty Rhodes, Brutus Beefcake, The Red Rooster, Tito Santana",
                 desc="Survivor Series team on November 23, 1989. Martel eliminated Santana first, "
                      "and the team won anyway."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, and one of them lasted.",
        cards=[
            dict(mono="RB", era="Georgia &amp; All Japan &middot; 1977&ndash;1978", name="Richard Blood",
                 desc="His name in Georgia in 1977 and, as Dick Blood, on an All Japan tour in late "
                      "1978."),
            dict(mono="TS", era="WWF &middot; 1979&ndash;1991", name="Tito Santana",
                 desc="The babyface the WWF trusted with two Intercontinental reigns, two tag title "
                      "runs and the opening match of WrestleMania. Flying forearm, figure-four."),
            dict(mono="SF", era="WWF &middot; 1987&ndash;1989", name="Strike Force",
                 desc="One half of the tag team with Rick Martel, named for the promise to strike "
                      "the Islanders with force."),
            dict(mono="EM", era="WWF &middot; 1991&ndash;1993", name="El Matador",
                 desc="A Spanish bullfighter, introduced in September 1991. He pinned The "
                      "Undertaker in Barcelona that October."),
            dict(mono="ES", era="WWF &middot; 1997&ndash;1998", name="The Spanish voice",
                 desc="Spanish-language commentator from April 1997 until his release in May 1998."),
            dict(mono="MR", era="New Jersey &middot; to 2023", name="Mr. Sol&iacute;s",
                 desc="Physical education teacher in Bound Brook and Spanish teacher in Roxbury, "
                      "retiring on June 15, 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Tight end to opening act to classroom.",
        rows=[
            dict(year="1975", title="Cut by the Chiefs",
                 desc="Undrafted out of West Texas State, signed by Kansas City and cut in camp."),
            dict(year="1976", title="BC Lions",
                 desc="Thirteen CFL games, 17 catches, 329 yards, one touchdown."),
            dict(year="1977", title="Pro debut",
                 desc="Loses to Crusher Verdu in Florida on February 23, then works Georgia as "
                      "Richard Blood."),
            dict(year="1979", title="WWF debut and first tag title",
                 desc="Beats Mike Hall on April 17 and wins the WWF tag titles with Ivan Putski on "
                      "October 22."),
            dict(year="1980", title="AWA and Houston",
                 desc="Loses the tag titles on April 12, leaves the WWF, tours New Japan, then "
                      "works the AWA and Houston through 1983."),
            dict(year="1981", title="Gold Cup",
                 desc="Beats Nick Bockwinkel for the Houston Gold Cup on November 1."),
            dict(year="1983", title="Back in the WWF",
                 desc="Returns full-time in July and starts the Don Muraco feud."),
            dict(year="1984", title="Intercontinental Champion",
                 desc="Beats Muraco on February 11; loses to Greg Valentine on September 24."),
            dict(year="1985", title="WrestleMania and the cage",
                 desc="Wins the first match at WrestleMania on March 31 and takes the title back "
                      "from Valentine in a Baltimore cage on July 6."),
            dict(year="1986", title="Savage takes the belt",
                 desc="Loses the title on February 8; loses with Junkyard Dog at WrestleMania 2."),
            dict(year="1987", title="Strike Force",
                 desc="Forms the team with Rick Martel and wins the tag titles on October 27."),
            dict(year="1988", title="Demolition",
                 desc="Loses the titles at WrestleMania IV on March 27."),
            dict(year="1989", title="Betrayed, then crowned",
                 desc="Martel walks out on him at WrestleMania V; Santana beats him for the King of "
                      "the Ring on October 14."),
            dict(year="1990", title="Near miss",
                 desc="Loses the Intercontinental tournament final to Mr. Perfect; survives with his "
                      "team in the Survivor Series Grand Finale."),
            dict(year="1991", title="El Matador",
                 desc="The bullfighter debuts in September and pins The Undertaker in Barcelona on "
                      "October 5."),
            dict(year="1993", title="ECW title, last WWF match",
                 desc="Dark-match win at WrestleMania IX, ECW title over Muraco on August 8, last "
                      "WWF match on August 13."),
            dict(year="1997", title="Spanish commentary",
                 desc="Calls WWF shows in Spanish until May 1998."),
            dict(year="2000", title="One night in WCW",
                 desc="Beats Jeff Jarrett on Nitro on January 10."),
            dict(year="2004", title="Hall of Fame",
                 desc="Inducted on March 13 by Shawn Michaels."),
            dict(year="2008", title="First book",
                 desc="Tito Santana's Tales From the Ring. Don't Call Me Chico followed in 2019."),
            dict(year="2022", title="Last match",
                 desc="Beats This Guy at BCW 49 in Australia on November 25."),
            dict(year="2023", title="Leaves the classroom",
                 desc="Retires from teaching; his last day is June 15."),
            dict(year="2025", title="Another hall",
                 desc="Inducted into the International Professional Wrestling Hall of Fame in Albany "
                      "on October 12."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of his belts.",
        cards=[
            dict(name="Greg Valentine",
                 desc="Took the Intercontinental title from him in 1984 and injured his leg with the "
                      "figure-four. Santana won it back in the 1985 Baltimore cage, then made the "
                      "hold his own. He beat Valentine again for an IWA title in 2005."),
            dict(name="Don Muraco",
                 desc="The 1983 feud ended with Santana's sunset flip and the Intercontinental title "
                      "on February 11, 1984. Nine years later Santana took the ECW title from him."),
            dict(name="Rick Martel",
                 desc="Partner in 1982 and in Strike Force. He walked out at WrestleMania V, and "
                      "Santana beat him in the 1989 King of the Ring final. Martel answered at "
                      "Survivor Series and The Main Event IV."),
            dict(name="Randy Savage", slug="randy-savage",
                 desc="Won the Intercontinental title from him at the Boston Garden on February 8, "
                      "1986 with an object hidden in his tights."),
            dict(name="Demolition",
                 desc="Ended Strike Force's reign at WrestleMania IV, with Mr. Fuji's cane deciding "
                      "it."),
            dict(name="Shawn Michaels", slug="shawn-michaels",
                 desc="Beat him in the WrestleMania VIII opener. Twelve years later Michaels gave "
                      "his Hall of Fame induction speech."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books, Mic &amp; Games",
        lead="He wrote it down himself.",
        rows=[
            dict(when="1997&ndash;98", title="WWF Spanish broadcasts", kind="Commentary",
                 desc="Spanish-language commentator from April 1997 to May 1998."),
            dict(when="2008", title="Tito Santana's Tales From the Ring", kind="Book",
                 desc="His first book, from Sports Publishing."),
            dict(when="2019", title="Don't Call Me Chico", kind="Book",
                 desc="His second book, released independently."),
            dict(when="2024", title="Saturday Night's Main Event", kind="TV",
                 desc="An invited guest in the crowd for the revival premiere on December 14, 2024."),
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="Playable through the Saturday Night's Main Event DLC pack, as reported in "
                      "headlines."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st", "Match in WrestleMania history"),
            ("9",   "Straight WrestleManias"),
            ("1st", "Mexican-American IC champion"),
        ],
        rows=[
            dict(name="Won the first match in WrestleMania history",
                 sub="March 31, 1985, Madison Square Garden: The Executioner submitted to the "
                     "figure-four at 4:05."),
            dict(name="Competed at each of the first nine WrestleManias",
                 sub="WWE.com says only he and Hulk Hogan did. The ninth was a dark match, so his "
                     "official record there is 1&ndash;7."),
            dict(name="First Mexican-American Intercontinental Champion",
                 sub="February 11, 1984, over Don Muraco."),
            dict(name="First to wear the new Intercontinental belt",
                 sub="Valentine smashed the old one after the July 6, 1985 cage match."),
            dict(name="1989 King of the Ring",
                 sub="Four wins in one night in Providence, the last over Rick Martel."),
            dict(name="Pinned The Undertaker in 1991",
                 sub="As El Matador, Barcelona, October 5, 1991."),
            dict(name="Halls of fame from 2004 to 2025",
                 sub="WWE (2004), Salón del Catch (2008), New England (2011), Professional Wrestling "
                     "Hall of Fame (2013), Lou Thesz Award (2024), International (2025)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/titosantana"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tito_Santana"),
        dict(k="Wikipedia", v="Strike Force", href="https://en.wikipedia.org/wiki/Strike_Force_(professional_wrestling)"),
        dict(k="Wikipedia", v="King of the Ring 1989", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1989)"),
        dict(k="Wikipedia", v="World Tag Team Champions list",
             href="https://en.wikipedia.org/wiki/List_of_World_Tag_Team_Champions_(WWE,_1971%E2%80%932010)"),
        dict(k="History of WWE", v="Intercontinental title history",
             href="https://thehistoryofwwe.com/wwe-intercontinental-title-history/"),
        dict(k="Fightful", v="All-time WrestleMania results",
             href="https://www.fightful.com/wrestling/resources/all-time-wrestlemania-results"),
        dict(k="PWInsider", v="IPWHOF class of 2025",
             href="https://pwinsider.com/article/199737/tito-atlas-trish-rocky-johnson-johnny-rodz-being-inducted-into-ipwhof-this-october-in-albany.html?p=1"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/tito-santana.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who won the first match in WrestleMania history?",
            a="Tito Santana. He beat The Executioner (Buddy Rose) with the figure-four "
              "leglock in 4:05 to open WrestleMania I at Madison Square Garden on March 31, 1985.",
            q_ld="Who won the first match in WrestleMania history?",
            a_ld="Tito Santana won the first match in WrestleMania history, defeating The Executioner "
                 "by figure-four submission in 4:05 at WrestleMania I, Madison Square Garden, March 31, "
                 "1985."),
        dict(
            q="How many times was Tito Santana Intercontinental Champion?",
            a="Twice. He beat Don Muraco on February 11, 1984 at the Boston Garden and lost to Greg "
              "Valentine on September 24, 1984. He won it back from Valentine in a steel cage in "
              "Baltimore on July 6, 1985 and lost it to Randy Savage on February 8, 1986.",
            q_ld="How many times was Tito Santana Intercontinental Champion?",
            a_ld="Tito Santana was WWF Intercontinental Champion twice: from February 11, 1984, when "
                 "he beat Don Muraco, to September 24, 1984, and from July 6, 1985, when he beat Greg "
                 "Valentine in a steel cage, to February 8, 1986, when he lost to Randy Savage."),
        dict(
            q="Who were Tito Santana's tag team partners for his WWF tag titles?",
            a="Ivan Putski, with whom he beat the Valiant Brothers on October 22, 1979, and Rick "
              "Martel as Strike Force, who beat the Hart Foundation on October 27, 1987.",
            q_ld="Who did Tito Santana win the WWF Tag Team Championship with?",
            a_ld="Tito Santana won the WWF World Tag Team Championship twice: with Ivan Putski on "
                 "October 22, 1979, and with Rick Martel as Strike Force on October 27, 1987."),
        dict(
            q="Why did Strike Force break up?",
            a="At WrestleMania V on April 2, 1989, Santana's flying forearm hit Martel by accident. "
              "Martel left him alone in the ring and the Brain Busters won. Santana beat Martel in "
              "the King of the Ring final that October.",
            q_ld="Why did Strike Force break up?",
            a_ld="Strike Force split at WrestleMania V on April 2, 1989, when Rick Martel walked out "
                 "on Tito Santana after Santana accidentally hit him with a flying forearm. The Brain "
                 "Busters won the match."),
        dict(
            q="Did Tito Santana wrestle in every one of the first nine WrestleManias?",
            a="Yes. WWE.com says only he and Hulk Hogan did. His WrestleMania IX match, a win over "
              "Papa Shango, was an untelevised dark match, so Wikipedia lists his official "
              "WrestleMania record as 1&ndash;7.",
            q_ld="Did Tito Santana compete at the first nine WrestleManias?",
            a_ld="Yes. According to WWE.com, Tito Santana and Hulk Hogan are the only wrestlers to "
                 "compete at each of the first nine WrestleManias. His WrestleMania IX match was an "
                 "untelevised dark match."),
        dict(
            q="Was Tito Santana ECW champion?",
            a="Yes, in 1993. He beat Don Muraco for the Eastern Championship Wrestling title on "
              "August 8, 1993 and forfeited it a month later. WWE only counts ECW reigns from 1994. "
              "He did not wrestle for ECW in 2000; his one match that year was in WCW.",
            q_ld="Was Tito Santana ECW Heavyweight Champion?",
            a_ld="Yes. Tito Santana won the Eastern Championship Wrestling Heavyweight Championship "
                 "from Don Muraco on August 8, 1993 and held it for 32 days before forfeiting it."),
        dict(
            q="Who was El Matador?",
            a="Tito Santana's Spanish bullfighter character, introduced in the WWF in September "
              "1991. As El Matador he pinned The Undertaker in Barcelona on October 5, 1991.",
            q_ld="Who was El Matador in the WWF?",
            a_ld="El Matador was Tito Santana's Spanish bullfighter gimmick in the WWF, introduced in "
                 "September 1991."),
        dict(
            q="Did Tito Santana play pro football?",
            a="Briefly. He played tight end at West Texas State, signed with the Kansas City Chiefs "
              "in 1975 and was cut in camp, then played 13 games for the BC Lions of the CFL in "
              "1976.",
            q_ld="Did Tito Santana play professional football?",
            a_ld="Tito Santana played tight end at West Texas State, was cut by the Kansas City "
                 "Chiefs in 1975, and played 13 games for the BC Lions in the Canadian Football "
                 "League in 1976."),
        dict(
            q="Was Tito Santana a teacher?",
            a="Yes. He taught physical education at Smalley Elementary School in Bound Brook and "
              "Spanish at Eisenhower Middle School in Roxbury, New Jersey. He retired from teaching "
              "in June 2023; his last day was June 15.",
            q_ld="Was Tito Santana a schoolteacher?",
            a_ld="Yes. Tito Santana taught physical education in Bound Brook, New Jersey and Spanish "
                 "at Eisenhower Middle School in Roxbury, New Jersey, retiring in June 2023."),
        dict(
            q="When was Tito Santana inducted into the WWE Hall of Fame?",
            a="March 13, 2004, as part of the Class of 2004. Shawn Michaels inducted him.",
            q_ld="When was Tito Santana inducted into the WWE Hall of Fame?",
            a_ld="Tito Santana was inducted into the WWE Hall of Fame on March 13, 2004, with Shawn "
                 "Michaels giving the induction speech."),
        dict(
            q="What is Tito Santana doing in 2026?",
            a="He is retired. His last match was on November 25, 2022 in Australia, and he left "
              "teaching in June 2023. He entered the International Professional Wrestling Hall of "
              "Fame on October 12, 2025. No 2026 activity had been reported as of November 9, 2026.",
            q_ld="What is Tito Santana doing in 2026?",
            a_ld="As of November 9, 2026, Tito Santana is retired from wrestling and teaching. His "
                 "last match was on November 25, 2022, and he was inducted into the International "
                 "Professional Wrestling Hall of Fame on October 12, 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Merced Sol&iacute;s"),
        dict(label="Born", value="May 10, 1953", sub="Mission, Texas &middot; age 73"),
        dict(label="Billed from", value="&ldquo;Tocula,&rdquo; Mexico",
             sub="per WWE.com; possibly a misspelling of Toluca"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm &middot; as billed"),
        dict(label="Weight", value="235 lb", sub="107 kg &middot; as billed"),
        dict(label="Trained by", value="Hiro Matsuda &middot; Bob Orton"),
        dict(label="College", value="West Texas State", sub="tight end, No. 72"),
        dict(label="Debut", value="February 23, 1977", sub="Florida, lost to Crusher Verdu"),
        dict(label="WWF debut", value="April 17, 1979", sub="beat Mike Hall"),
        dict(label="Last match", value="November 25, 2022",
             sub="W over This Guy, BCW 49, Australia"),
        dict(label="Signature", value="Flying forearm", sub="and the figure-four leglock"),
        dict(label="Hall of Fame", value="Class of 2004", sub="inducted by Shawn Michaels"),
        dict(label="Also known as", value="El Matador &middot; Richard Blood"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1953-05-10",
    bornplace="Mission, Texas, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=107,
    ld=dict(
        alternateName=["Merced Solis", "El Matador", "Richard Blood", "Dick Blood"],
        award=["WWF Intercontinental Heavyweight Championship (2 reigns, 1984; 1985-1986)",
               "WWF World Tag Team Championship (2 reigns, with Ivan Putski 1979-1980 and Rick Martel 1987-1988)",
               "ECW Heavyweight Championship (1 reign, 1993)",
               "King of the Ring (1989)",
               "Houston Wrestling Gold Cup (1981)",
               "NWA Western States Tag Team Championship (with Ted DiBiase, 1979)",
               "WWE Hall of Fame (Class of 2004)",
               "Professional Wrestling Hall of Fame (2013)",
               "International Professional Wrestling Hall of Fame (2025)"],
        knowsAbout=["Professional wrestling", "WWE", "American football", "Spanish language",
                    "Physical education"],
        description="Tito Santana is an American retired professional wrestler and teacher, born "
                    "Merced Solis. A former West Texas State tight end, he won the WWF World Tag "
                    "Team Championship with Ivan Putski in 1979 and with Rick Martel as Strike Force "
                    "in 1987, held the Intercontinental Championship twice, won the first match in "
                    "WrestleMania history in 1985, won the 1989 King of the Ring, wrestled as El "
                    "Matador, and held the ECW title in 1993. He was inducted into the WWE Hall of "
                    "Fame in 2004 and taught in New Jersey schools until 2023.",
        sameAs=["https://en.wikipedia.org/wiki/Tito_Santana",
                "https://www.wwe.com/superstars/titosantana"],
    ),
)
