# -*- coding: utf-8 -*-
""""Cowboy" Bob Orton Jr. - dossier data.

Compiled November 16, 2026, from data/bob-orton.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. He is living and
retired. The "now" fields describe the 2024 St. Louis Hall of Fame induction and
the 2025 Cauliflower Alley Club award, never invented activity.

Deliberate omissions:
  * No Signature section. No star rating for any Orton match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No career win-loss total. Cagematch is JS-gated and none was verified.
  * No social links. No official account was verified.
  * The hepatitis report around his 2006 release is kept off the page. Wikipedia
    and the 2006 Wrestling Observer report (via Wrestling Inc) disagree on the
    diagnosis and the retest, so the page states only the release date.
  * Title wins whose opponents the sources do not name (Georgia tag 1973, the
    Florida tag reigns of March and December 1976, UWF 1992 and 1994, SICW 2023)
    are in the titles list and prose, not the record table. So are the
    WrestleMania 21 and SummerSlam 2005 run-ins, which were not his matches.
  * WrestleMania I and WrestleMania 2 rows are absent too: he was a cornerman,
    not a participant. Both are in the prose, career timeline and FAQ.
"""

ROWS = [
    # ---- Florida / NWA territories
    dict(result="W", date="1976-01-20", promo="NWA", type="tag",
         event="Championship Wrestling from Florida, Tampa", opponent="Eddie Graham & Bill Dromo",
         stip="With Bob Roop; Dromo subs for Mike Graham; a 0-day reign", title="NWA Florida Tag Team"),
    # ---- WWF 1982
    dict(result="W", date="1982-02-16", promo="WWF",
         event="WWF debut", opponent="Victor Mercado", stip="First WWF match", title=""),
    dict(result="W", date="1982-04-08", promo="WWF",
         event="WWF", opponent="Bob Backlund",
         stip="Countout; several title rematches follow without a win", title=""),
    # ---- Mid-Atlantic 1983-84
    dict(result="W", date="1983-11-24", promo="NWA", type="tag", landmark=True,
         event="Starrcade '83, Greensboro", opponent="Mark Youngblood & Wahoo McDaniel",
         stip="With Dick Slater, months after the Flair bounty piledriver", title=""),
    dict(result="W", date="1984-01-08", promo="NWA", type="tag", landmark=True,
         event="Mid-Atlantic, Charlotte", opponent="Dory Funk Jr. & Jimmy Valiant",
         stip="With Don Kernodle; tournament final for the vacant title", title="NWA World Tag Team (Mid-Atlantic)"),
    dict(result="L", date="1984-03-04", promo="NWA", type="tag",
         event="Mid-Atlantic, Charlotte", opponent="Wahoo McDaniel & Mark Youngblood",
         stip="With Kernodle; title change", title="NWA World Tag Team (Mid-Atlantic)"),
    # ---- WWF 1985-1987
    dict(result="L", date="1985-02-18", promo="WWF", landmark=True,
         event="The War to Settle the Score, MSG", opponent="Jimmy Snuka",
         stip="Breaks his left forearm; the cast era begins", title=""),
    dict(result="L", date="1985-05-11", promo="WWF", landmark=True,
         event="Saturday Night's Main Event I", opponent="Hulk Hogan",
         stip="Disqualification after Piper interferes", title="WWF Championship"),
    dict(result="D", date="1985-07-08", promo="WWF",
         event="King of the Ring 1985", opponent="Paul Orndorff",
         stip="Double disqualification", title=""),
    dict(result="L", date="1986-03-01", promo="WWF",
         event="Saturday Night's Main Event V", opponent="Mr. T",
         stip="Boxing match; sets up Piper vs. Mr. T at WrestleMania 2", title=""),
    dict(result="L", date="1986-11-29", promo="WWF",
         event="Saturday Night's Main Event VIII", opponent="Roddy Piper",
         stip="After he turned on Piper for Adrian Adonis", title=""),
    dict(result="L", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III", opponent="The Can-Am Connection",
         stip="With Don Muraco, 5:37; the opening match", title=""),
    dict(result="D", date="1987-11-07", promo="WWF",
         event="WWF, Missouri", opponent="Sam Houston",
         stip="His last match of the WWF run", title=""),
    # ---- WCW 1989-1990 and WWF one-offs
    dict(result="W", date="1989-03-30", promo="WCW",
         event="WCW Saturday Night taping, Atlanta", opponent="Shane Douglas",
         stip="WCW debut, managed by Gary Hart", title=""),
    dict(result="W", date="1989-04-02", promo="WCW",
         event="Clash of the Champions VI", opponent="Dick Murdoch",
         stip="Against his former partner", title=""),
    dict(result="L", date="1989-05-07", promo="WCW", landmark=True,
         event="WrestleWar 89", opponent="Dick Murdoch",
         stip="Bullrope match; Orton attacks with the cowbell afterward", title=""),
    dict(result="L", date="1989-10-11", promo="WWF",
         event="House show, Springfield, Illinois", opponent="Ted DiBiase", stip="Singles", title=""),
    dict(result="W", date="1990-05-25", promo="WCW",
         event="House show, Missouri", opponent="Dutch Mantell",
         stip="His last WCW appearance", title=""),
    # ---- independents 1992-1999
    dict(result="L", date="1992-06-22", promo="IND",
         event="UWF", opponent="Paul Orndorff",
         stip="Title change three days into his reign", title="UWF Southern States"),
    dict(result="L", date="1994-11-29", promo="IND",
         event="AWF", opponent="Tito Santana", stip="Title match", title="AWF Heavyweight"),
    dict(result="W", date="1996-10-05", promo="IND",
         event="AWF", opponent="Tito Santana",
         stip="Title change; Santana wins it back the same night", title="AWF Heavyweight"),
    dict(result="L", date="1996-10-05", promo="IND",
         event="AWF", opponent="Tito Santana", stip="Same-night title change", title="AWF Heavyweight"),
    dict(result="L", date="1996-12-07", promo="IND",
         event="Independent", opponent="Tito Santana",
         stip="Title change, per Santana's record", title="USA Pro Heavyweight"),
    dict(result="L", date="1999-10-10", promo="IND",
         event="Heroes of Wrestling", opponent="Jimmy Snuka",
         stip="He retires afterward and sells used cars near St. Louis", title=""),
    # ---- WWE 2005
    dict(result="W", date="2005-10-09", promo="WWE", type="tag", landmark=True,
         event="No Mercy 2005", opponent="The Undertaker",
         stip="Handicap casket match with his son Randy Orton", title=""),
    dict(result="L", date="2005-10-28", promo="WWE", type="tag",
         event="SmackDown", opponent="Roddy Piper, Batista & Eddie Guerrero",
         stip="With Randy Orton and Ken Kennedy; submits to Piper's sleeper", title=""),
    # ---- later independents
    dict(result="L", date="2009-03-28", promo="IND",
         event="Night of Legends", opponent="Jimmy Snuka", stip="Singles", title=""),
    dict(result="L", date="2011-01-29", promo="IND", type="multi",
         event="PWG", opponent="Battle royal field",
         stip="Eliminated by Terry Funk", title=""),
    dict(result="W", date="2011-08-12", promo="IND", type="tag", landmark=True,
         event="JCW Legends and Icons", opponent="Terry Funk & Mick Foley",
         stip="With Roddy Piper, 26 years after WrestleMania I", title=""),
    dict(result="W", date="2012-08-25", promo="IND",
         event="WPPF", opponent="“Cowboy” Troy Hansen", stip="Singles", title=""),
    dict(result="L", date="2016-07-16", promo="IND", type="multi",
         event="Independent", opponent="Khan, Kahagas & Vic the Bruiser",
         stip="Handicap match; the last dated match in Wikipedia's text", title=""),
]

DATA = dict(
    slug="bob-orton",
    name="Bob Orton",
    realname="Robert Keith Orton Jr.",
    epithet="Cowboy",
    hook="Record, Titles & the Cast",
    art="bob-orton",

    meta_desc=("\"Cowboy\" Bob Orton Jr.: Bob Orton Sr.'s son and Randy Orton's father, NWA World "
               "Tag Team champion with Don Kernodle, three-time Florida tag champion, Roddy Piper's "
               "bodyguard at WrestleMania I, the cast he wore for years, and the 2005 WWE Hall of "
               "Fame. Full sourced record."),
    og_desc=("Cowboy Bob Orton: the superplex, the cast, Piper's corner at WrestleMania I, and three "
             "generations of Ortons, all sourced."),
    tw_desc="Bob Orton Jr.: broke his arm in 1985 and kept the cast as a weapon. Sourced record and titles.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1972",
    height_imp="6&#8242;1&#8243;",
    weight_lb="242",
    vitals_tagline="Cowboy",
    support_note="Merch &middot; Profile",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/bobortonjr"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2005 &middot; NWA World Tag Team Champion 1984 &middot; the cast",
    hero_tag="Kansas City, Missouri &middot; <em>Florida &middot; Mid-Atlantic &middot; WWF &middot; "
             "WCW &middot; three generations of Ortons</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; inducted into the St. Louis Wrestling Hall of Fame by his son Randy on May "
              "18, 2024; Cauliflower Alley Club Men's Wrestling Award, August 20, 2025"),
    hstats=[
        dict(value="3",    x=True,  label="Florida Tag Title Reigns"),
        dict(value="1",    x=True,  label="NWA World Tag Title"),
        dict(value="3",    x=False, label="Generations of Ortons"),
        dict(value="2005", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Bob Orton Sr.'s son to Randy Orton's father",
    vlabel="Est. 1972 &middot; Kansas City, Missouri",
    mono="BO",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>&ldquo;Cowboy&rdquo; Bob Orton Jr.</b> is the middle link of a three-generation "
        "wrestling family. He was born Robert Keith Orton Jr. in Kansas City, Missouri, on November "
        "10, 1950. His father was Bob Orton Sr., who wrestled from 1947 to 1981. His son is Randy "
        "Orton. Hiro Matsuda, Eddie Graham and Jack Brisco trained him, and he started in Florida "
        "in 1972 as a referee for Graham before he wrestled. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">NWA Florida Tag Team Championship reigns in 1976, one with his father</span></span>'
        "He was PWI's co-Rookie of the Year in 1973, the year he won the Georgia tag title with Mr. "
        "Wrestling II. In 1976 he held the Florida tag title three times: twice with Bob Roop and "
        "once with his father as The Orton Family. He then won the Florida Heavyweight title.",

        "He was a tag team wrestler first. With Dick Slater he held the Georgia and Macon tag "
        "titles, and in 1983 the two of them collected Harley Race's bounty on Ric Flair with an "
        "aided piledriver. They beat Mark Youngblood and Wahoo McDaniel at the first Starrcade. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1984</span>'
        '<span class="pull-cap">NWA World Tag Team Champion with Don Kernodle, January 8 to March 4</span></span>'
        "On January 8, 1984 in Charlotte he and Don Kernodle won the vacant NWA World Tag Team "
        "Championship, beating Dory Funk Jr. and Jimmy Valiant in a tournament final. Wahoo "
        "McDaniel and Mark Youngblood took it on March 4. He also held four Southeastern tag titles, "
        "with Bob Roop, Jerry Blackwell and Ron Garvin twice.",

        "In March 1984 he joined the WWF as Roddy Piper's bodyguard. On February 18, 1985 at "
        "Madison Square Garden, Jimmy Snuka beat him and he broke his left forearm. He kept a cast "
        "on it, said it was on doctor's orders, and used it to hit people. At WrestleMania I he "
        "swung the cast at Hulk Hogan and hit his own man, Paul Orndorff, and Hogan pinned "
        "Orndorff. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">WrestleManias in a row, 1985 to 1987: Piper\'s corner twice, then the opening match</span></span>'
        "He was in Piper's corner again for the boxing match with Mr. T at WrestleMania 2. Later in "
        "1986 he turned on Piper and sided with Adrian Adonis. He and Don Muraco opened WrestleMania "
        "III and lost to the Can-Am Connection.",

        "A few points get garbled. Orton did not wrestle at WrestleMania I or WrestleMania 2. He was "
        "a cornerman both times. His son Randy inducted him into the WWE Hall of Fame, in the same "
        "class as Piper. WWE.com bills him from Kansas City, Kansas, while "
        "Wikipedia gives Kansas City, Missouri as his birthplace.",

        "After the WWF he wrestled as the masked Billy Gaspar in New Japan and feuded with Dick "
        "Murdoch in WCW in 1989. He retired in 1999 and sold used cars near St. Louis. Randy "
        "inducted him into the WWE Hall of Fame on April 2, 2005. That year he was back on "
        "SmackDown with the cast, helping Randy against The Undertaker, and the two of them beat "
        "The Undertaker in a handicap casket match at No Mercy. WWE released him on February 13, "
        "2006. As of November 16, 2026 he is retired. Randy inducted him into the St. Louis "
        "Wrestling Hall of Fame in 2024.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "WCW", "WWE", "IND"],
        promo_labels={"NWA": "NWA territories", "WWF": "WWF", "WCW": "WCW", "WWE": "WWE 2005",
                      "IND": "Independents"},
        stats=[
            ("3&times;", "Florida tag"),
            ("1&times;", "NWA World Tag"),
            ("4&times;", "Southeastern tag"),
            ("2005",     "Hall of Fame"),
            ("1972",     "Debut"),
            ("2016",     "Last dated match"),
        ],
        lead=("Thirty-one documented bouts and title changes from 1976 to 2016, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Title wins whose opponents the sources do not name, and his cornerman nights "
              "at WrestleMania I and 2, are in the prose instead. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "NWA World Tag Team"),
            ("3&times;", "NWA Florida Tag Team"),
            ("2005",     "Hall of Fame"),
        ],
        lead=("A tag team wrestler's shelf. Counts follow Wikipedia&rsquo;s championship list. The "
              "Florida tag reigns are dated from the title&rsquo;s own history."),
        rows=[
            dict(ic="WT", name="NWA World Tag Team Championship (Mid-Atlantic)", count="1",
                 sub="With Don Kernodle &middot; January 8, 1984, Charlotte, tournament final over Dory "
                     "Funk Jr. and Jimmy Valiant &middot; lost to Wahoo McDaniel and Mark Youngblood, "
                     "March 4, 1984"),
            dict(ic="FT", name="NWA Florida Tag Team Championship", count="3",
                 sub="With Bob Roop, January 20, 1976, Tampa, a 0-day reign &middot; with his father "
                     "Bob Orton Sr. as The Orton Family, March 23, 1976 &middot; with Roop again, "
                     "December 14, 1976 to January 10, 1977"),
            dict(ic="FL", name="NWA Florida Heavyweight Championship", count="1",
                 sub="1976, before May 25; the win took him out of the father-son tag team"),
            dict(ic="GT", name="NWA Georgia Tag Team Championship", count="2",
                 sub="With Mr. Wrestling II, June 9, 1973 &middot; with Dick Slater"),
            dict(ic="MT", name="NWA Macon Tag Team Championship", count="1", sub="With Dick Slater"),
            dict(ic="ST", name="NWA Southeastern Tag Team Championship", count="4",
                 sub="With Bob Roop, Jerry Blackwell, and Ron Garvin twice"),
            dict(ic="IT", name="ICW Southeastern Tag Team Championship", count="3",
                 sub="With his brother Barry Orton, Bob Roop and Tony Peters"),
            dict(ic="GJ", name="NWA Georgia Junior Heavyweight Championship", count="1", sub="Undated"),
            dict(ic="MS", name="Mid-South Mississippi Heavyweight Championship", count="1", sub="Undated"),
            dict(ic="UW", name="UWF Southern States Championship", count="2",
                 sub="June 19, 1992, lost to Paul Orndorff three days later &middot; September 23, "
                     "1994"),
            dict(ic="AW", name="AWF Heavyweight Championship", count="1",
                 sub="Won from Tito Santana on October 5, 1996 and lost back the same night"),
            dict(ic="SI", name="SICW Tag Team Championship", count="1",
                 sub="With Tony Atlas, March 25 to July 8, 2023"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2005 &middot; April 2, 2005, Los Angeles, inducted by Randy Orton"),
            dict(ic="SL", name="St. Louis Wrestling Hall of Fame", count="1",
                 sub="Class of 2024 &middot; May 18, 2024, inducted by Randy Orton"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Most of his gold came with a partner, and two of his partners were family.",
        cards=[
            dict(era="Florida &middot; 1976",
                 name="The Orton Family",
                 members="Bob Orton Sr., Bob Orton Jr.",
                 desc="Father and son won the NWA Florida Tag Team Championship on March 23, 1976. Bob "
                      "Roop replaced Jr. on May 25 after Jr. won the Florida Heavyweight title."),
            dict(era="Florida and the Southeast &middot; 1976",
                 name="With Bob Roop",
                 members="Bob Orton Jr., Bob Roop",
                 desc="Two Florida tag reigns in 1976, one that lasted less than a day, plus "
                      "Southeastern and ICW Southeastern tag titles."),
            dict(era="Georgia and the Mid-Atlantic &middot; 1983",
                 name="With Dick Slater",
                 members="Bob Orton Jr., Dick Slater",
                 desc="Georgia and Macon tag champions. They took Harley Race's bounty on Ric Flair and "
                      "won at Starrcade '83."),
            dict(era="Mid-Atlantic &middot; 1984",
                 name="With Don Kernodle",
                 members="Bob Orton Jr., Don Kernodle",
                 desc="NWA World Tag Team champions from January 8 to March 4, 1984."),
            dict(era="WWF &middot; 1984&ndash;1986",
                 name="Piper's corner",
                 members="Roddy Piper, Paul Orndorff, Bob Orton; later Adrian Adonis",
                 desc="Bodyguard at WrestleMania I and WrestleMania 2. He turned on Piper in 1986 and "
                      "went with Adonis."),
            dict(era="WWF &middot; 1986&ndash;1987",
                 name="With Don Muraco",
                 members="Bob Orton, Don Muraco; managed by Mr. Fuji",
                 desc="Opened WrestleMania III against the Can-Am Connection and split after a brawl "
                      "on Superstars."),
            dict(era="NJPW &middot; 1988&ndash;1989",
                 name="The Gaspar Brothers",
                 members="Billy Gaspar (Orton), Gully Gaspar (Tyler Mane), then Barry Gaspar (Karl Moffat)",
                 desc="Masked pirates in New Japan."),
            dict(era="WWE &middot; 2005",
                 name="With Randy Orton",
                 members="Bob Orton, Randy Orton",
                 desc="Father and son against The Undertaker, from WrestleMania 21 to Armageddon."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A cowboy hat for most of it, a cast for longer than anyone believed, and one mask.",
        cards=[
            dict(mono="C", era="1980&ndash;2016", name="&ldquo;Cowboy&rdquo; Bob Orton",
                 desc="The cowboy gimmick he took to the NWA in 1980 after Florida, Central States and "
                      "Mid-South. The superplex was his finisher."),
            dict(mono="A", era="WWF &middot; 1984", name="&ldquo;Ace&rdquo; Orton",
                 desc="What he was often called as Roddy Piper's bodyguard."),
            dict(mono="BB", era="WWF &middot; 1986", name="&ldquo;Boxing&rdquo; Bob",
                 desc="Also &ldquo;Battling&rdquo; Bob, after the WWF made him take the cast off. He "
                      "boxed Jose Luis Rivera and Mr. T."),
            dict(mono="PH", era="WWF &middot; 1986", name="The pink hat",
                 desc="WWE.com notes the pink cowboy hat he wore after siding with Adrian Adonis."),
            dict(mono="BG", era="NJPW &middot; 1988&ndash;1989", name="Billy Gaspar",
                 desc="One of the masked pirate Gaspar Brothers."),
            dict(mono="IN", era="Other names", name="The Invader",
                 desc="Another ring name Wikipedia lists for him."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Florida to two halls of fame, with the cast in between.",
        rows=[
            dict(year="1972", title="Referee, then wrestler",
                 desc="Starts in Championship Wrestling from Florida under Eddie Graham."),
            dict(year="1973", title="Rookie of the Year",
                 desc="Georgia tag title with Mr. Wrestling II on June 9; PWI co-Rookie of the Year with "
                      "Tony Garea."),
            dict(year="1976", title="The Orton Family",
                 desc="Three Florida tag reigns, one with his father, then the Florida Heavyweight "
                      "title. Works the AWA for Verne Gagne with Bobby Heenan in 1976 and 1978."),
            dict(year="1982", title="WWF debut",
                 desc="Beats Victor Mercado on February 16 and Bob Backlund by countout on April 8."),
            dict(year="1983", title="The Flair bounty",
                 desc="He and Dick Slater piledrive Ric Flair for Harley Race's bounty, then win at "
                      "Starrcade '83 on November 24."),
            dict(year="1984", title="NWA World Tag Team Champion",
                 desc="Wins with Don Kernodle on January 8. In March he joins the WWF as Roddy Piper's "
                      "bodyguard."),
            dict(year="1985", title="The cast",
                 desc="Breaks his left forearm against Jimmy Snuka on February 18, then works Piper's "
                      "corner at WrestleMania I on March 31."),
            dict(year="1986", title="Turns on Piper",
                 desc="Boxes Mr. T in March, works Piper's corner at WrestleMania 2, then sides with "
                      "Adrian Adonis."),
            dict(year="1987", title="WrestleMania III",
                 desc="Opens the show with Don Muraco. His WWF run ends with a draw against Sam Houston "
                      "on November 7."),
            dict(year="1988", title="Billy Gaspar",
                 desc="Masked pirate in New Japan into 1989."),
            dict(year="1989", title="WCW and Road House",
                 desc="Beats Shane Douglas on debut, feuds with Dick Murdoch, and plays a henchman in "
                      "the film Road House."),
            dict(year="1999", title="Retires",
                 desc="Loses to Jimmy Snuka at Heroes of Wrestling on October 10."),
            dict(year="2005", title="Hall of Fame and the return",
                 desc="Randy inducts him on April 2. He helps Randy against The Undertaker from "
                      "WrestleMania 21 to Armageddon."),
            dict(year="2006", title="Released",
                 desc="WWE releases him on February 13."),
            dict(year="2011", title="Piper's partner again",
                 desc="He and Piper beat Terry Funk and Mick Foley at JCW Legends and Icons on August 12."),
            dict(year="2024", title="St. Louis Hall of Fame",
                 desc="Randy inducts him on May 18."),
            dict(year="2025", title="Cauliflower Alley Club",
                 desc="Men's Wrestling Award on August 20 in Las Vegas, presented by his sister Rhonda."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the wrong end of the cast, and the ones who put it there.",
        cards=[
            dict(name="Jimmy Snuka", slug="jimmy-snuka",
                 desc="The February 18, 1985 match that broke Orton's arm and started the cast. Snuka "
                      "beat him again in 1999 and 2009."),
            dict(name="Roddy Piper", slug="roddy-piper",
                 desc="Orton guarded him at two WrestleManias, turned on him in 1986 and lost to him at "
                      "Saturday Night's Main Event VIII. They teamed again in 2011."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The cast shot that hit Orndorff at WrestleMania I, and a WWF title match on "
                      "Saturday Night's Main Event I that Orton lost by DQ."),
            dict(name="Ric Flair", slug="ric-flair",
                 desc="The 1983 bounty piledriver with Dick Slater. Flair came back with a baseball bat."),
            dict(name="Dick Murdoch",
                 desc="His partner in Japan, then his 1989 WCW opponent, ending in a WrestleWar bullrope "
                      "match."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="The 2005 feud beside Randy: the casket match win at No Mercy, the urn on "
                      "SmackDown, and two Tombstones at Armageddon."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life",
        lead="A film role, a few cameos, and a family business.",
        rows=[
            dict(when="1989", title="Road House", kind="Film",
                 desc="A henchman, alongside Patrick Swayze and Terry Funk."),
            dict(when="2010", title="Raw, old-school episode", kind="TV",
                 desc="A legends appearance on November 15, 2010."),
            dict(when="2012", title="SmackDown", kind="TV",
                 desc="Attacked offscreen by Kane on April 10, 2012."),
            dict(when="2017", title="Money in the Bank", kind="TV",
                 desc="Front row with Ric Flair and Sgt. Slaughter on June 18, 2017, and attacked by "
                      "the Singh Brothers."),
            dict(when="1999", title="Used cars", kind="Work",
                 desc="Sold used cars near St. Louis after he retired."),
            dict(when="Family", title="Three generations", kind="Family",
                 desc="Son of Bob Orton Sr., brother of Barry Orton, father of Randy Orton. Married to "
                      "Elaine since 1968."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3",    "Generations"),
            ("1973", "Rookie of the Year"),
            ("3",    "WrestleManias in a row"),
        ],
        rows=[
            dict(name="One of the first to use the superplex as a finisher",
                 sub="WWE.com and Wikipedia both credit him."),
            dict(name="Turned a broken arm into a weapon",
                 sub="Broke his left forearm on February 18, 1985 and wore the cast for years."),
            dict(name="Florida tag champion with his father",
                 sub="The Orton Family, March 23, 1976."),
            dict(name="At the first three WrestleManias",
                 sub="Piper's corner at I and 2, the opening match at III."),
            dict(name="Inducted into two halls of fame by his son",
                 sub="WWE in 2005 and St. Louis in 2024, both by Randy Orton."),
            dict(name="PWI co-Rookie of the Year",
                 sub="1973, tied with Tony Garea."),
            dict(name="Cauliflower Alley Club honors",
                 sub="Family Award in 2005 with Barry Orton and Bob Orton Sr.; Men's Wrestling Award in 2025."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia's list "
                  "has no single title count, so this page prints none."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/bobortonjr"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bob_Orton_Jr."),
        dict(k="Wikipedia", v="Bob Orton Sr.", href="https://en.wikipedia.org/wiki/Bob_Orton"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2005)", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2005)"),
        dict(k="Wikipedia", v="Florida Tag Team title history",
             href="https://en.wikipedia.org/wiki/NWA_Florida_Tag_Team_Championship"),
        dict(k="Wrestling-Titles", v="NWA World Tag Team (Mid-Atlantic) history",
             href="https://www.wrestling-titles.com/us/midatlantic/nwa/ma-nwa-t.html"),
        dict(k="Ringside News", v="St. Louis Hall of Fame, May 2024",
             href="https://ringsidenews.com/2024/05/20/randy-orton-honors-father-cowboy-bob-orton-with-hall-of-fame-induction-in-st-louis"),
        dict(k="Slam Wrestling", v="Cauliflower Alley Club, August 2025",
             href="https://slamwrestling.net/news/natalya-butcher-foley-and-more-honored-by-cauliflower-alley-club"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bob-orton.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Bob Orton Randy Orton's father?",
            a="Yes. &ldquo;Cowboy&rdquo; Bob Orton Jr. is Randy Orton's father, and his own father was "
              "the wrestler Bob Orton Sr. Randy inducted him into the WWE Hall of Fame in 2005.",
            q_ld="Is Bob Orton Jr. Randy Orton's father?",
            a_ld="Yes. Bob Orton Jr. is the father of WWE wrestler Randy Orton and the son of the wrestler "
                 "Bob Orton Sr., making the Ortons a three-generation wrestling family."),
        dict(
            q="Why did Bob Orton wear a cast?",
            a="He broke his left forearm in a match with Jimmy Snuka at Madison Square Garden on February "
              "18, 1985. He kept wearing a cast, claimed it was on doctor's orders, and used it as a "
              "weapon. The WWF made him take it off in early 1986.",
            q_ld="Why did Cowboy Bob Orton wear a cast on his arm?",
            a_ld="Bob Orton broke his left forearm in a match with Jimmy Snuka on February 18, 1985, and "
                 "kept wearing the cast for years, using it as a weapon in his matches."),
        dict(
            q="What happened with Bob Orton at WrestleMania I?",
            a="He was in Roddy Piper and Paul Orndorff's corner against Hulk Hogan and Mr. T. He swung "
              "his cast at Hogan, hit Orndorff by mistake, and Hogan pinned Orndorff. Orton was a "
              "cornerman, not a participant.",
            q_ld="What did Bob Orton do at WrestleMania I?",
            a_ld="At WrestleMania I on March 31, 1985, Bob Orton was in the corner of Roddy Piper and Paul "
                 "Orndorff. He accidentally hit Orndorff with his cast, and Hulk Hogan pinned Orndorff "
                 "to win the match with Mr. T."),
        dict(
            q="Who inducted Bob Orton into the WWE Hall of Fame?",
            a="His son, Randy Orton, on April 2, 2005 at the Universal Amphitheatre in Los Angeles. Ric "
              "Flair inducted Roddy Piper in the same class.",
            q_ld="Who inducted Bob Orton Jr. into the WWE Hall of Fame?",
            a_ld="Randy Orton inducted his father Bob Orton Jr. into the WWE Hall of Fame on April 2, 2005, "
                 "as part of the Class of 2005."),
        dict(
            q="What tag team titles did Bob Orton win?",
            a="The NWA World Tag Team Championship with Don Kernodle in 1984. Three NWA Florida tag "
              "titles in 1976, one with his father. Two Georgia tag titles, with Mr. Wrestling II and "
              "Dick Slater. Four Southeastern tag titles and three ICW Southeastern tag titles.",
            q_ld="What tag team championships did Bob Orton Jr. hold?",
            a_ld="Bob Orton Jr. held the NWA World Tag Team Championship with Don Kernodle in 1984, the NWA "
                 "Florida Tag Team Championship three times in 1976 including once with his father, the "
                 "NWA Georgia Tag Team Championship twice, and the NWA Southeastern Tag Team Championship "
                 "four times."),
        dict(
            q="Did Bob Orton win a tag title with his father?",
            a="Yes. The Orton Family, Bob Orton Sr. and Jr., won the NWA Florida Tag Team Championship on "
              "March 23, 1976.",
            q_ld="Did Bob Orton Jr. win a championship with Bob Orton Sr.?",
            a_ld="Yes. Bob Orton Jr. and his father Bob Orton Sr. won the NWA Florida Tag Team Championship "
                 "as The Orton Family on March 23, 1976."),
        dict(
            q="What was Bob Orton's finishing move?",
            a="The superplex. WWE.com says he was one of the first wrestlers to use it as a finisher. "
              "WWE.com also lists the piledriver.",
            q_ld="What was Bob Orton's finishing move?",
            a_ld="Bob Orton's finishing move was the superplex, and he is credited as one of the first "
                 "wrestlers to use it as a finisher."),
        dict(
            q="What did Bob Orton do in WWE in 2005?",
            a="He came back beside his son Randy against The Undertaker. He hit The Undertaker with the "
              "cast at WrestleMania 21, helped Randy at SummerSlam, and teamed with him to win a handicap "
              "casket match at No Mercy. WWE released him on February 13, 2006.",
            q_ld="What did Bob Orton do in WWE in 2005?",
            a_ld="In 2005 Bob Orton returned to WWE to help his son Randy Orton in a feud with The "
                 "Undertaker, including a handicap casket match win at No Mercy on October 9, 2005. WWE "
                 "released him on February 13, 2006."),
        dict(
            q="Who did Bob Orton team with at WrestleMania III?",
            a="Don Muraco. They opened the show and lost to the Can-Am Connection, Rick Martel and Tom "
              "Zenk, in 5:37.",
            q_ld="Who was Bob Orton's partner at WrestleMania III?",
            a_ld="Bob Orton teamed with Don Muraco at WrestleMania III on March 29, 1987, losing the "
                 "opening match to the Can-Am Connection."),
        dict(
            q="What is Bob Orton doing in 2026?",
            a="He is retired. Randy inducted him into the St. Louis Wrestling Hall of Fame on May 18, "
              "2024, and he received the Cauliflower Alley Club Men's Wrestling Award on August 20, 2025.",
            q_ld="What is Bob Orton Jr. doing in 2026?",
            a_ld="As of November 16, 2026, Bob Orton Jr. is retired from wrestling. He was inducted into the "
                 "St. Louis Wrestling Hall of Fame in 2024 and received the Cauliflower Alley Club Men's "
                 "Wrestling Award in 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Robert Keith Orton Jr."),
        dict(label="Born", value="November 10, 1950", sub="Kansas City, Missouri &middot; age 76"),
        dict(label="Billed from", value="Kansas City", sub="WWE.com says Kansas"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="242 lb", sub="110 kg &middot; as billed"),
        dict(label="Father", value="Bob Orton Sr.", sub="1929&ndash;2006"),
        dict(label="Son", value="Randy Orton"),
        dict(label="Trained by", value="Hiro Matsuda &middot; Eddie Graham &middot; Jack Brisco"),
        dict(label="Debut", value="1972", sub="Florida, first as a referee"),
        dict(label="Finisher", value="Superplex"),
        dict(label="Hall of Fame", value="Class of 2005", sub="inducted by Randy Orton"),
        dict(label="Also known as", value="Cowboy &middot; Ace &middot; Billy Gaspar"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1950-11-10",
    bornplace="Kansas City, Missouri, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=110,
    ld=dict(
        alternateName=["Cowboy Bob Orton", "Bob Orton Jr.", "Robert Keith Orton Jr.", "Ace Orton",
                       "Billy Gaspar", "The Invader"],
        award=["NWA World Tag Team Championship (1 reign, with Don Kernodle, 1984)",
               "NWA Florida Tag Team Championship (3 reigns, 1976)",
               "NWA Florida Heavyweight Championship (1 reign)",
               "NWA Georgia Tag Team Championship (2 reigns)",
               "NWA Southeastern Tag Team Championship (4 reigns)",
               "WWE Hall of Fame (Class of 2005)",
               "St. Louis Wrestling Hall of Fame (Class of 2024)",
               "PWI Rookie of the Year (1973)",
               "Cauliflower Alley Club Men's Wrestling Award (2025)"],
        knowsAbout=["Professional wrestling", "WWE", "Jim Crockett Promotions",
                    "Championship Wrestling from Florida", "Superplex"],
        description="Bob Orton Jr., known as Cowboy Bob Orton, is an American retired professional "
                    "wrestler, the son of Bob Orton Sr. and the father of Randy Orton. He held the NWA "
                    "World Tag Team Championship with Don Kernodle in 1984 and the NWA Florida Tag Team "
                    "Championship three times, was Roddy Piper's bodyguard at WrestleMania I, wore a "
                    "cast as a weapon after breaking his arm in 1985, and was inducted into the WWE Hall "
                    "of Fame in 2005.",
        sameAs=["https://en.wikipedia.org/wiki/Bob_Orton_Jr.",
                "https://www.wwe.com/superstars/bobortonjr"],
    ),
)
