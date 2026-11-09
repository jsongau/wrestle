# -*- coding: utf-8 -*-
"""Al Snow - dossier data.

Compiled November 9, 2026, from data/al-snow.md (every fact there carries a URL
or a sibling site dossier that does). New page: no earlier Wrestle Lore page to
harvest. He is alive and active as a minority owner and head trainer of Ohio
Valley Wrestling, per the OVW roster on Wikipedia and Wrestling Inc. (May 2025),
and he spoke for OVW as co-owner after the March 12, 2026 referee injury.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any Snow match was verified.
  * No walk-out band. His entrance themes were not confirmed in an opened source.
  * No social links. No official account was verified.
  * The brief's "Too Cool?" lead found no source tying Snow to Too Cool; omitted.
  * King of the Ring 1998 (Snow and Head vs Too Much) and A Matter of Respect
    1998 (vs Bam Bam Bigelow) are prose only: their dates were not confirmed in an
    opened source. The Raw 15th Anniversary battle royal is prose only: winner
    not confirmed.
  * The 1995 ECW match with Chris Benoit is not mentioned (site rule).
"""

ROWS = [
    # ---- Ohio indies, SMW, early ECW
    dict(result="W", date="1985-05-05", promo="IND", landmark=True,
         event="Midwest Championship Wrestling", opponent="Jim Lancaster",
         stip="Beats his own trainer for the promotion's title", title="MCW Heavyweight"),
    dict(result="L", date="1994-11-19", promo="NWA",
         event="NWA World title tournament", opponent="Chris Candido",
         stip="Tournament final", title="NWA World Heavyweight (vacant)"),
    dict(result="L", date="1994-12-10", promo="ECW",
         event="ECW debut", opponent="Taz",
         stip="First ECW match, against The Tazmaniac", title=""),
    dict(result="W", date="1995-04-07", promo="IND", type="tag", landmark=True,
         event="Smoky Mountain Wrestling", opponent="The Rock 'n' Roll Express",
         stip="Tag, with Unabomb (Glenn Jacobs, later Kane); date per one source",
         title="SMW Tag Team Championship"),
    # ---- WWF 1995-97
    dict(result="W", date="1995-10-23", promo="WWF", landmark=True,
         event="Monday Night Raw", opponent="Bryan Walsh",
         stip="Debut as the masked Avatar", title=""),
    dict(result="L", date="1996-02-20", promo="WWF",
         event="WWF TV", opponent="Shawn Michaels",
         stip="One match as Shinobi", title=""),
    dict(result="L", date="1996-03-17", promo="WWF",
         event="House show, Madison Square Garden", opponent="Justin Bradshaw",
         stip="Avatar's last appearance", title=""),
    dict(result="L", date="1997-09-20", promo="WWF",
         event="One Night Only", opponent="Tiger Ali Singh",
         stip="Last WWF match before the move to ECW", title=""),
    # ---- ECW 1997-98
    dict(result="W", date="1998-03-01", promo="ECW", type="tag", landmark=True,
         event="Living Dangerously, Asbury Park", opponent="Shane Douglas & Chris Candido",
         stip="Tag, with Lance Storm; Snow pins the world champion", title=""),
    dict(result="L", date="1998-05-03", promo="ECW", landmark=True,
         event="Wrestlepalooza, Marietta", opponent="Shane Douglas",
         stip="13:05; billed as his ECW farewell", title="ECW World Heavyweight Championship"),
    # ---- WWF 1998-2002
    dict(result="W", date="1998-10-18", promo="WWF",
         event="Judgment Day", opponent="Marc Mero", stip="Singles", title=""),
    dict(result="W", date="1998-11-15", promo="WWF",
         event="Survivor Series", opponent="Jeff Jarrett",
         stip="WWF title tournament, first round", title="WWF Championship (vacant)"),
    dict(result="L", date="1998-11-15", promo="WWF",
         event="Survivor Series", opponent="Mankind",
         stip="WWF title tournament, second round", title="WWF Championship (vacant)"),
    dict(result="L", date="1999-02-14", promo="WWF",
         event="St. Valentine's Day Massacre", opponent="Hardcore Holly",
         stip="For the title Mankind vacated", title="WWF Hardcore Championship (vacant)"),
    dict(result="L", date="1999-03-28", promo="WWF",
         event="WrestleMania XV", opponent="Hardcore Holly & Billy Gunn",
         stip="Triple threat, Holly pins Snow, 7:06", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-04-25", promo="WWF", landmark=True,
         event="Backlash, Providence", opponent="Hardcore Holly",
         stip="First reign, 91 days", title="WWF Hardcore Championship"),
    dict(result="L", date="1999-07-25", promo="WWF",
         event="Fully Loaded", opponent="Big Boss Man",
         stip="Ends the first reign", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-08-22", promo="WWF",
         event="SummerSlam, Minneapolis", opponent="Big Boss Man",
         stip="Second reign, 2 days", title="WWF Hardcore Championship"),
    dict(result="L", date="1999-08-24", promo="WWF",
         event="WWF TV", opponent="Big Boss Man",
         stip="Ends the second reign", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-09-26", promo="WWF",
         event="Unforgiven", opponent="Big Boss Man",
         stip="Kennel from Hell; the Observer's 1999 worst worked match", title=""),
    dict(result="L", date="1999-10-12", promo="WWF",
         event="WWF TV", opponent="Big Boss Man",
         stip="Ends the third reign, 35 days", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-11-02", promo="WWF", type="tag", landmark=True,
         event="SmackDown taping, Philadelphia", opponent="Hardcore Holly & Crash Holly",
         stip="Tag, with Mankind; aired November 4", title="WWF World Tag Team Championship"),
    dict(result="L", date="1999-11-08", promo="WWF", type="tag",
         event="Raw is War, State College", opponent="New Age Outlaws",
         stip="Tag, with Mankind; titles change hands", title="WWF World Tag Team Championship"),
    dict(result="L", date="1999-11-14", promo="WWF", type="tag",
         event="Survivor Series", opponent="New Age Outlaws",
         stip="Tag, with Mankind and Head, 13:59", title="WWF World Tag Team Championship"),
    dict(result="L", date="2000-04-02", promo="WWF", type="tag",
         event="WrestleMania 2000", opponent="Test & Albert",
         stip="Head Cheese, with Steve Blackman", title=""),
    dict(result="W", date="2000-08-29", promo="WWF", landmark=True,
         event="SmackDown, Fayetteville", opponent="Perry Saturn",
         stip="48 days; WWE counts 45 from the air date", title="WWF European Championship"),
    dict(result="L", date="2000-10-16", promo="WWF",
         event="Raw, Detroit", opponent="William Regal",
         stip="Ends the European reign", title="WWF European Championship"),
    dict(result="W", date="2001-01-22", promo="WWF",
         event="Raw is War, Lafayette", opponent="Raven",
         stip="Fourth reign; Raven took it back the same day", title="WWF Hardcore Championship"),
    dict(result="W", date="2001-02-11", promo="WWF",
         event="House show, Boston", opponent="Hardcore Holly",
         stip="Fifth reign; lost to Raven the same day", title="WWF Hardcore Championship"),
    dict(result="L", date="2001-11-18", promo="WWF",
         event="Survivor Series", opponent="Christian",
         stip="Christian retains", title="WWF European Championship"),
    dict(result="L", date="2002-01-20", promo="WWF",
         event="Royal Rumble", opponent="The 2002 Rumble field",
         stip="Eliminated Lance Storm", title=""),
    dict(result="W", date="2002-03-11", promo="WWF", landmark=True,
         event="Raw, Detroit", opponent="Goldust",
         stip="Sixth and last reign; lost to Maven the next day", title="WWF Hardcore Championship"),
    dict(result="L", date="2002-04-21", promo="WWE", type="tag",
         event="Backlash", opponent="Billy & Chuck",
         stip="Tag, with Maven; champions retain", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-04-12", promo="WWE",
         event="Raw", opponent="Tajiri",
         stip="One match as Five Star Ninja", title=""),
    # ---- TNA
    dict(result="L", date="2010-08-08", promo="TNA",
         event="Hardcore Justice", opponent="Rhino",
         stip="Three-way, won by Rhino", title=""),
    dict(result="L", date="2012-10-14", promo="TNA",
         event="Bound for Glory", opponent="Joey Ryan", stip="Singles", title=""),
    dict(result="L", date="2013-01-12", promo="TNA", type="tag",
         event="Joker's Wild", opponent="Matt Morgan & Robbie T",
         stip="Tag, with Joey Ryan", title=""),
    dict(result="W", date="2016-12-08", promo="TNA", type="tag",
         event="Impact", opponent="The Tribunal",
         stip="Double strap match, with Mahabali Shera", title=""),
    # ---- OVW
    dict(result="W", date="2022-08-27", promo="IND", type="tag", landmark=True,
         event="OVW The Big One", opponent="Adam Revolver & Joe Mack",
         stip="Tag, with Doug Basham, as OVW's owner-operator", title=""),
]

DATA = dict(
    slug="al-snow",
    name="Al Snow",
    realname="Allen Ray Sarven",
    epithet="The Man With Head",
    hook="Record, Titles & the Teacher",
    art="al-snow",

    meta_desc=("Al Snow: Lima, Ohio journeyman, SMW tag champion with Unabomb, Avatar and Leif "
               "Cassidy in the WWF, the ECW wrestler who found Head, six-time Hardcore champion, "
               "tag champion with Mankind, Tough Enough coach and the OVW owner from Netflix's "
               "Wrestlers. Full sourced record."),
    og_desc=("Avatar, Leif Cassidy, Head, six Hardcore title reigns, a tag title with Mankind, "
             "Tough Enough, and the trainer who kept Ohio Valley Wrestling alive. All sourced."),
    tw_desc="Al Snow: failed gimmicks in the WWF, a mannequin head in ECW, six Hardcore titles, then the man who kept OVW open.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1982",
    height_imp="6&#8242;1&#8243;",
    weight_lb="235",
    vitals_tagline="Six names, then Head",
    support_note="Watch &middot; Read &middot; Train",
    sp_items=[
        dict(ic="N", title="Wrestlers on Netflix", sub="OVW docuseries, 2023",
             tag="Watch", href="https://www.netflix.com/tudum/articles/wrestlers-cast-guide"),
        dict(ic="OV", title="Ohio Valley Wrestling", sub="His promotion",
             tag="Read", href="https://en.wikipedia.org/wiki/Ohio_Valley_Wrestling"),
        dict(ic="KY", title="Speaker Series", sub="Kentucky to the World",
             tag="Visit", href="https://www.kentuckytotheworld.org/speaker-series-presenters/al-snow"),
        dict(ic="W", title="Biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Al_Snow"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Six-time Hardcore champion &middot; tag champion with Mankind &middot; OVW head trainer",
    hero_tag="Lima, Ohio &middot; <em>Ohio indies &middot; SMW &middot; WWF &middot; ECW &middot; "
             "TNA &middot; OVW &middot; 1982&ndash;present</em>",
    now_label="NOW",
    now_bold="OVW minority owner and head trainer",
    now_tail=(" &middot; bought Ohio Valley Wrestling in 2018, sold control in 2021, stayed on "
              "after Morley Sports Management took a majority stake in 2025; spoke for OVW after "
              "the March 12, 2026 referee injury"),
    hstats=[
        dict(value="6",    x=True,  label="Hardcore Title Reigns"),
        dict(value="1",    x=True,  label="Tag Title with Mankind"),
        dict(value="1",    x=True,  label="European Title"),
        dict(value="2018", x=False, label="Year He Bought OVW"),
    ],
    ghost_link="From the Lima gym to the mannequin head to the school that made Cody Rhodes",
    vlabel="Est. 1982 &middot; Lima, Ohio",
    mono="AS",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Al Snow</b> spent sixteen years as a skilled wrestler nobody could sell, then sold "
        "himself with a mannequin head. He was born Allen Ray Sarven in Lima, Ohio, on July 18, "
        "1963, trained under Jim Lancaster at Midwest Championship Wrestling, and debuted in "
        "1982. On May 5, 1985 he beat Lancaster for that promotion's title. Through the 1980s and "
        "early 1990s he worked independent shows across the Midwest and collected regional belts "
        "by the dozen. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1995</span>'
        '<span class="pull-cap">SMW Tag Team Championship with Unabomb, the man later known as Kane</span></span>'
        "In Smoky Mountain Wrestling he teamed with Unabomb, the future Kane, and the pair took "
        "the SMW Tag Team Championship from the Rock 'n' Roll Express. In 1996 the Wrestling "
        "Observer voted him its Most Underrated wrestler.",

        "The WWF signed him in August 1995 and could not find him a character. He debuted as the "
        "masked Avatar on Raw on October 23, 1995. He was Shinobi for one night against Shawn "
        "Michaels. From February 1996 he was Leif Cassidy, Marty Jannetty's partner in the New "
        "Rockers, and when Jannetty left in December he was losing on television. In July 1997 "
        "the WWF loaned him to ECW.",

        "ECW is where Head was born. He came back as Al Snow in August 1997, talking to a "
        "mannequin head. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13:05</span>'
        '<span class="pull-cap">his ECW World title match with Shane Douglas at Wrestlepalooza, May 3, 1998</span></span>'
        "At Living Dangerously on March 1, 1998 he pinned world champion Shane Douglas in a tag "
        "match. At Wrestlepalooza on May 3 he lost to Douglas for the ECW World Heavyweight "
        "Championship in 13:05. The WWF called him back that month, and Head came with him.",

        "The second WWF run is the one people remember. He formed the J.O.B. Squad with Bob "
        "Holly and 2 Cold Scorpio, and became the face of the Hardcore division. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&times;</span>'
        '<span class="pull-cap">WWF Hardcore Championship reigns, April 1999 to March 2002, 129 days in all</span></span>'
        "He won the WWF Hardcore Championship six times between April 25, 1999 and March 11, "
        "2002, trading it with Big Boss Man four times in 1999. With Mankind he won the WWF World "
        "Tag Team Championship from the Hollys in November 1999. He held the European title for 48 "
        "days in 2000, teamed with Steve Blackman as Head Cheese, and coached the first seasons of "
        "Tough Enough. After that came Sunday Night Heat commentary beside Jonathan Coachman, then "
        "the trainer's chair at Ohio Valley Wrestling, where his students included Cody Rhodes.",

        "He is often called OVW's owner, and that has not been fully true since 2021. Snow bought "
        "the Louisville promotion from founder Danny Davis, announced April 6, 2018. On January "
        "5, 2021 a group led by Matt Jones and Craig Greenberg bought majority interest, and Snow "
        "kept running the day-to-day operation. Morley Sports Management, a UK firm, took a "
        "majority stake on May 1, 2025. Snow stayed as a minority owner and head trainer. That is "
        "the role Netflix filmed for Wrestlers, released September 13, 2023: a man booking shows, "
        "paying wrestlers and keeping a small promotion open.",

        "He has not stopped. Between WWE and OVW he worked as a TNA agent and wrestler from 2010 "
        "to 2017, judged Gut Check, and lost to Joey Ryan at Bound for Glory 2012. His "
        "autobiography, Self-Help, came out from ECW Press in April 2019. When referee Dallas "
        "Edwards was hurt during an OVW match on March 12, 2026, Snow spoke for the company as "
        "co-owner. He said a breakdown in communication had delayed stopping the match and that "
        "OVW was adding referee training and ringside response measures. In April 2026 he "
        "announced he had been named an honorary Kentucky Colonel.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "NWA", "ECW", "WWF", "WWE", "TNA"],
        promo_labels={"IND": "Indies, SMW &amp; OVW", "NWA": "NWA", "ECW": "ECW",
                      "WWF": "WWF", "WWE": "WWE", "TNA": "TNA"},
        stats=[
            ("6&times;", "Hardcore titles"),
            ("1&times;", "World Tag title"),
            ("1&times;", "European title"),
            ("1995",     "SMW Tag title"),
            ("1998",     "ECW title shot"),
            ("2022",     "OVW tag win"),
        ],
        lead=("Thirty-nine documented bouts and title changes from 1985 to 2022, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. The Hardcore title rows follow WWE&rsquo;s official title history; "
              "the tag title win is dated to the Philadelphia taping, two days before it aired. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("6&times;", "WWF Hardcore"),
            ("1&times;", "WWF World Tag Team"),
            ("1&times;", "WWF European"),
            ("2011",     "Legends Pro HOF"),
        ],
        lead=("He never held a world title. The belts he did hold came in bunches: the Hardcore "
              "title six times, a short tag reign with his friend Mick Foley, and a European run "
              "with Head in costume."),
        rows=[
            dict(ic="HC", name="WWF Hardcore Championship", count="6",
                 sub="April 25, 1999, Backlash, from Hardcore Holly, 91 days &middot; August 22, 1999, "
                     "SummerSlam, from Big Boss Man, 2 days &middot; September 7, 1999, SmackDown, "
                     "awarded by The British Bulldog, 35 days &middot; January 22, 2001, Raw, from "
                     "Raven, same day &middot; February 11, 2001, Boston, from Hardcore Holly, same "
                     "day &middot; March 11, 2002, Raw, from Goldust, lost to Maven next day "
                     "&middot; <b>129 days</b> in all"),
            dict(ic="T", name="WWF World Tag Team Championship", count="1",
                 sub="With Mankind &middot; beat Hardcore and Crash Holly at a November 2, 1999 "
                     "taping in Philadelphia, aired November 4 &middot; lost to the New Age Outlaws "
                     "on Raw, November 8, 1999"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="August 29, 2000, SmackDown, Fayetteville, from Perry Saturn &middot; 48 days "
                     "(45 recognized by WWE) &middot; lost to William Regal October 16, 2000"),
            dict(ic="SM", name="SMW Tag Team Championship", count="1",
                 sub="With Unabomb (Glenn Jacobs) &middot; from the Rock 'n' Roll Express, dated "
                     "April 7, 1995 by one source"),
            dict(ic="MW", name="Midwest Championship Wrestling title", count="1",
                 sub="May 5, 1985, from his trainer Jim Lancaster"),
            dict(ic="IN", name="Regional titles", count="30+",
                 sub="Wikipedia lists about thirty, including GWA Tag Team &times;5 with Mike Kelly "
                     "and MCW-ICW United States &times;6; not adopted here as a count"),
            dict(ic="HOF", name="Legends Pro Wrestling Hall of Fame", count="1",
                 sub="Class of 2011"),
            dict(ic="WO", name="Wrestling Observer Most Underrated", count="1",
                 sub="1996, the year he was wrestling as Avatar and Leif Cassidy"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He made a career out of teams nobody expected to work.",
        cards=[
            dict(era="SMW &middot; 1995",
                 name="Al Snow &amp; Unabomb",
                 members="Al Snow, Unabomb (Glenn Jacobs, later Kane)",
                 desc="Took the SMW Tag Team Championship from the Rock 'n' Roll Express. Wikipedia "
                      "calls the team the Dynamic Duo."),
            dict(era="WWF &middot; 1996&ndash;1997",
                 name="The New Rockers",
                 members="Leif Cassidy, Marty Jannetty",
                 desc="A revival of Jannetty's Rockers name, from February 1996. It ended when "
                      "Jannetty left the WWF in December 1996."),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="J.O.B. Squad",
                 members="Al Snow, Bob Holly, 2 Cold Scorpio; later The Blue Meanie, Gillberg",
                 desc="A late-1998 stable. It broke up in "
                      "February 1999 when Scorpio was released."),
            dict(era="WWF &middot; 1999",
                 name="Al Snow &amp; Mankind",
                 members="Al Snow, Mankind (Mick Foley), Head",
                 desc="Won the World Tag Team Championship from the Hollys in November 1999 and "
                      "lost it to the New Age Outlaws on Raw on November 8."),
            dict(era="WWF &middot; 2000",
                 name="Head Cheese",
                 members="Al Snow, Steve Blackman",
                 desc="His 2000 team with Blackman. They lost to Test and Albert "
                      "at WrestleMania 2000."),
            dict(era="TNA &middot; 2016",
                 name="The Tribunal",
                 members="Al Snow, Basille Baraka, Baron Dax",
                 desc="Formed May 24, 2016. Snow later turned on it and beat it with Mahabali "
                      "Shera in a double strap match on December 8, 2016."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names before the one that stuck, and the one that stuck needed a prop.",
        cards=[
            dict(mono="SM", era="WWF &middot; 1993", name="Steve Moore",
                 desc="Enhancement matches, including losses to Marty Jannetty and The Undertaker."),
            dict(mono="AV", era="WWF &middot; 1995&ndash;1996", name="Avatar",
                 desc="Masked, debuting on Raw on October 23, 1995. The last appearance was a "
                      "loss to Justin Bradshaw at Madison Square Garden on March 17, 1996."),
            dict(mono="SH", era="WWF &middot; 1996", name="Shinobi",
                 desc="One match, a loss to Shawn Michaels on February 20, 1996."),
            dict(mono="LC", era="WWF &middot; 1996&ndash;1997", name="Leif Cassidy",
                 desc="Marty Jannetty's partner in the New Rockers. The Observer named him Most "
                      "Underrated in 1996."),
            dict(mono="H", era="ECW &middot; WWF &middot; 1997&ndash;2002", name="Al Snow and Head",
                 desc="The mannequin head, first carried in ECW in 1997, then into six Hardcore "
                      "reigns. Head even dressed up during the 2000 European title run."),
            dict(mono="5N", era="WWE &middot; 2004", name="Five Star Ninja",
                 desc="One Raw match, a loss to Tajiri on April 12, 2004."),
            dict(mono="OV", era="2007&ndash;present", name="The trainer",
                 desc="Tough Enough coach, OVW head trainer under WWE, TNA agent, then owner, "
                      "minority owner and head trainer of OVW."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Lima to Louisville by way of every promotion that would book him.",
        rows=[
            dict(year="1982", title="Debut",
                 desc="Trained by Jim Lancaster at Midwest Championship Wrestling. Sources disagree "
                      "on the exact date."),
            dict(year="1985", title="Beats his trainer",
                 desc="Wins the Midwest Championship Wrestling title from Lancaster on May 5."),
            dict(year="1993", title="Steve Moore",
                 desc="WWF enhancement matches, plus WCW appearances in 1993 and 1995."),
            dict(year="1994", title="NWA final, ECW debut",
                 desc="Loses the NWA World title tournament final to Chris Candido on November 19 "
                      "and his first ECW match to The Tazmaniac on December 10."),
            dict(year="1995", title="SMW gold, then the WWF",
                 desc="SMW tag champion with Unabomb. Signs with the WWF in August and debuts as "
                      "Avatar on October 23. Runs the Body Slammers school in Lima from 1995 to "
                      "1997, with D'Lo Brown as his assistant."),
            dict(year="1996", title="Leif Cassidy",
                 desc="One night as Shinobi, then the New Rockers with Marty Jannetty until "
                      "December."),
            dict(year="1997", title="Loaned to ECW",
                 desc="Sent to ECW in July; back as Al Snow in August, where Head begins."),
            dict(year="1998", title="Douglas, then home",
                 desc="Pins Shane Douglas at Living Dangerously on March 1, loses the ECW title "
                      "match to him on May 3, and returns to the WWF in May. Survivor Series "
                      "tournament: beats Jeff Jarrett, loses to Mankind."),
            dict(year="1999", title="Hardcore and the tag titles",
                 desc="Three Hardcore reigns, the Kennel from Hell win over Big Boss Man at "
                      "Unforgiven, and the World Tag Team Championship with Mankind in November."),
            dict(year="2000", title="Head Cheese and Europe",
                 desc="Loses with Steve Blackman at WrestleMania 2000; holds the European title "
                      "from August 29 to October 16."),
            dict(year="2001", title="Tough Enough",
                 desc="Two one-day Hardcore reigns, a commissioner race lost to William Regal in "
                      "March, and the first season of Tough Enough as a coach."),
            dict(year="2002", title="Last Hardcore reign",
                 desc="Beats Goldust on March 11, loses to Maven a day later; is in the ring when "
                      "Brock Lesnar debuts on March 18. Moves to Sunday Night Heat commentary."),
            dict(year="2007", title="OVW head trainer",
                 desc="WWE assigns him to Ohio Valley Wrestling. WWE ends the OVW deal in "
                      "February 2008 and releases him."),
            dict(year="2010", title="TNA",
                 desc="Agent tryout in March, back on Impact in July with the ECW alumni. Stays "
                      "until June 19, 2017."),
            dict(year="2018", title="Buys OVW",
                 desc="Takes over the Louisville promotion from Danny Davis, announced April 6."),
            dict(year="2019", title="Self-Help",
                 desc="His autobiography, written with Ross Owen Williams, from ECW Press."),
            dict(year="2021", title="Sells control, keeps running it",
                 desc="Matt Jones and Craig Greenberg buy majority interest on January 5."),
            dict(year="2023", title="Wrestlers on Netflix",
                 desc="The OVW docuseries is released September 13. OVW sells out a Thursday "
                      "show for the first time in eight years."),
            dict(year="2025", title="Morley Sports Management",
                 desc="The UK firm takes a majority stake on May 1. Snow stays as minority owner "
                      "and head trainer."),
            dict(year="2026", title="The referee injury",
                 desc="After Dallas Edwards is hurt on March 12, Snow announces new ringside "
                      "protocols. In April he is named an honorary Kentucky Colonel."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he traded belts and storylines with.",
        cards=[
            dict(name="Big Boss Man",
                 desc="Took the Hardcore title from Snow three times in 1999 and lost it to him at "
                      "SummerSlam. The feud ran through the Pepper the chihuahua storyline and the "
                      "Kennel from Hell at Unforgiven, which the Observer voted the year's worst "
                      "worked match."),
            dict(name="Hardcore Holly",
                 desc="J.O.B. Squad partner turned opponent. Holly beat him for the vacant "
                      "Hardcore title in February 1999 and pinned him at WrestleMania XV. Snow "
                      "took the belt from him at Backlash."),
            dict(name="Mick Foley", slug="mick-foley",
                 desc="As Mankind, Foley beat him in the 1998 Survivor Series tournament. A year "
                      "later they were tag champions. Snow later turned on him, and in TNA in "
                      "2008 he sided with Kurt Angle against Foley."),
            dict(name="Shane Douglas", slug="shane-douglas",
                 desc="Snow pinned the ECW World champion in a tag match at Living Dangerously "
                      "1998, then lost the title match to him at Wrestlepalooza."),
            dict(name="Raven", slug="raven",
                 desc="Two Hardcore reigns in 2001 ended the same day they began, both to Raven."),
            dict(name="William Regal", slug="william-regal",
                 desc="Took the European title from Snow on October 16, 2000, then beat him for "
                      "the WWF Commissioner job in March 2001."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Teaching",
        lead="The microphone, the classroom and the camera.",
        rows=[
            dict(when="2001&ndash;", title="Tough Enough", kind="TV",
                 desc="Coach for the show's first three seasons and again on Tough Enough IV."),
            dict(when="2002&ndash;04", title="Sunday Night Heat", kind="Commentary",
                 desc="Commentator beside Jonathan Coachman, turning heel with him in 2003. "
                      "Moved to Velocity in September 2004."),
            dict(when="2012", title="TNA Gut Check", kind="TV",
                 desc="A judge on the tryout segment from May 2012."),
            dict(when="2019", title="Self-Help", kind="Book",
                 desc="Self-Help: Life Lessons from the Bizarre Wrestling Career of Al Snow, with "
                      "Ross Owen Williams, ECW Press."),
            dict(when="2023", title="Wrestlers", kind="Netflix",
                 desc="Docuseries on OVW, directed by Greg Whiteley with BBC Studios Los Angeles, "
                      "released September 13, 2023."),
            dict(when="1993&ndash;2024", title="Films", kind="Film",
                 desc="Rudy (uncredited), Overtime (2011, lead), Dorothy and the Witches of Oz "
                      "(2012), and two 2024 Little Monsters features, Unnatural and Home-less for "
                      "the Holidays."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("6",   "Hardcore reigns"),
            ("129", "Days as Hardcore champion"),
            ("48",  "Days as European champion"),
        ],
        rows=[
            dict(name="Six WWF Hardcore Championship reigns",
                 sub="April 1999 to March 2002, 129 days in all, per WWE's title history."),
            dict(name="Tag champion with Mick Foley",
                 sub="Beat the Hollys at a November 2, 1999 taping; lost to the New Age Outlaws "
                     "November 8."),
            dict(name="Pinned the ECW World champion",
                 sub="Shane Douglas, in a tag match at Living Dangerously, March 1, 1998."),
            dict(name="Teamed with the future Kane for SMW gold",
                 sub="SMW Tag Team Championship with Unabomb, from the Rock 'n' Roll Express."),
            dict(name="Coached the first Tough Enough",
                 sub="And the next two seasons, plus Tough Enough IV."),
            dict(name="Trained a generation at OVW",
                 sub="Cody Rhodes, Shawn Spears and Damien Sandow among his students."),
            dict(name="Kept OVW open",
                 sub="Bought it in 2018 from founder Danny Davis, who did not want to close it."),
            dict(name="Wrestling Observer Most Underrated, 1996",
                 sub="Voted while he was working as Avatar and Leif Cassidy."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia "
                  "lists about thirty regional titles, which this page does not adopt as a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Al_Snow"),
        dict(k="Wikipedia", v="Hardcore Championship title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Hardcore_Champions"),
        dict(k="Wikipedia", v="European Championship title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_European_Champions"),
        dict(k="Wikipedia", v="Ohio Valley Wrestling ownership history",
             href="https://en.wikipedia.org/wiki/Ohio_Valley_Wrestling"),
        dict(k="F4W", v="Tag title win with Mankind",
             href="https://www.f4wonline.com/news/other-wrestling/daily-pro-wrestling-history-1102-mankind-al-snow-win-wwf-tag-titles-223821"),
        dict(k="F4W", v="Snow's statement on the 2026 referee injury",
             href="https://www.f4wonline.com/news/other-wrestling/al-snow-issues-statement-on-ovw-referee-suffering-medical-emergency"),
        dict(k="Wrestling Inc.", v="Where he is now, May 2025",
             href="https://www.wrestlinginc.com/1853359/wwe-al-snow-doing-now/"),
        dict(k="Netflix", v="Wrestlers cast guide",
             href="https://www.netflix.com/tudum/articles/wrestlers-cast-guide"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/al-snow.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Does Al Snow still own OVW?",
            a="Partly. He bought Ohio Valley Wrestling from founder Danny Davis in 2018. A group led "
              "by Matt Jones and Craig Greenberg bought majority interest on January 5, 2021, and "
              "Morley Sports Management took a majority stake on May 1, 2025. Snow remains a "
              "minority owner and the head trainer.",
            q_ld="Does Al Snow still own Ohio Valley Wrestling?",
            a_ld="Al Snow is a minority owner of Ohio Valley Wrestling. He bought OVW in 2018, sold "
                 "majority interest to a group led by Matt Jones and Craig Greenberg in January 2021, "
                 "and stayed on as a minority owner and head trainer after Morley Sports Management "
                 "acquired a majority stake effective May 1, 2025."),
        dict(
            q="Where did Al Snow's Head gimmick start?",
            a="In ECW. The WWF loaned him there in July 1997, and he came back as Al Snow in August "
              "carrying a mannequin head. He brought Head with him when the WWF recalled him in May "
              "1998.",
            q_ld="Where did Al Snow's Head gimmick start?",
            a_ld="Al Snow's mannequin head gimmick, Head, began in ECW in 1997 after the WWF loaned "
                 "him to the promotion. He kept it when he returned to the WWF in May 1998."),
        dict(
            q="How many times was Al Snow Hardcore champion?",
            a="Six. He won it from Hardcore Holly at Backlash 1999, from Big Boss Man at SummerSlam "
              "1999, by award from The British Bulldog in September 1999, from Raven and from Holly "
              "in 2001, and from Goldust on March 11, 2002. The six reigns total 129 days.",
            q_ld="How many times was Al Snow WWF Hardcore Champion?",
            a_ld="Al Snow held the WWF Hardcore Championship six times between April 25, 1999 and "
                 "March 12, 2002, for 129 days in total."),
        dict(
            q="Did Al Snow and Mankind win the tag titles?",
            a="Yes. They beat Hardcore and Crash Holly for the WWF World Tag Team Championship at a "
              "November 2, 1999 taping in Philadelphia, aired on SmackDown November 4. The New Age "
              "Outlaws took the titles on Raw on November 8 and beat them again at Survivor Series.",
            q_ld="Did Al Snow and Mankind win the WWF Tag Team Championship?",
            a_ld="Yes. Al Snow and Mankind defeated Hardcore Holly and Crash Holly for the WWF World "
                 "Tag Team Championship in November 1999, on a SmackDown taped November 2 and aired "
                 "November 4. They lost the titles to the New Age Outlaws on Raw on November 8, 1999."),
        dict(
            q="Was Al Snow Leif Cassidy?",
            a="Yes. From February 1996 he wrestled as Leif Cassidy, Marty Jannetty's partner in the "
              "New Rockers. Before that he was the masked Avatar, debuting on Raw on October 23, "
              "1995.",
            q_ld="Was Al Snow Leif Cassidy and Avatar?",
            a_ld="Yes. Al Snow wrestled in the WWF as the masked Avatar from October 1995 and as "
                 "Leif Cassidy of the New Rockers, with Marty Jannetty, from February 1996."),
        dict(
            q="Did Al Snow team with Kane?",
            a="Yes, before Kane existed. In Smoky Mountain Wrestling he teamed with Unabomb, played "
              "by Glenn Jacobs, and they won the SMW Tag Team Championship from the Rock 'n' Roll "
              "Express in 1995.",
            q_ld="Did Al Snow team with Kane?",
            a_ld="Yes. Al Snow teamed with Glenn Jacobs, then called Unabomb and later known as Kane, "
                 "in Smoky Mountain Wrestling, where they won the SMW Tag Team Championship in 1995."),
        dict(
            q="Who did Al Snow train?",
            a="At OVW under WWE from 2007, his students included Cody Rhodes, Shawn Spears and Damien "
              "Sandow. He also coached the first three seasons of Tough Enough and Tough Enough IV, "
              "and he is still OVW's head trainer.",
            q_ld="Who did Al Snow train?",
            a_ld="Al Snow trained Cody Rhodes, Shawn Spears and Damien Sandow at Ohio Valley "
                 "Wrestling, coached on WWE's Tough Enough, and is OVW's head trainer."),
        dict(
            q="Is Al Snow in Netflix's Wrestlers?",
            a="Yes. Wrestlers, released September 13, 2023 and directed by Greg Whiteley, follows "
              "Snow's effort to keep Ohio Valley Wrestling running and pay its roster.",
            q_ld="Is Al Snow in the Netflix series Wrestlers?",
            a_ld="Yes. The Netflix docuseries Wrestlers, released September 13, 2023, follows Al Snow "
                 "and Ohio Valley Wrestling."),
        dict(
            q="Did Al Snow work for TNA?",
            a="Yes. After a March 2010 agent tryout he worked as an agent and on-screen talent until "
              "his release on June 19, 2017. He lost to Joey Ryan at Bound for Glory 2012 and judged "
              "the Gut Check tryouts.",
            q_ld="Did Al Snow work for TNA Wrestling?",
            a_ld="Yes. Al Snow worked for TNA, later Impact Wrestling, as an agent and wrestler from "
                 "2010 until his release on June 19, 2017."),
        dict(
            q="What is Al Snow doing in 2026?",
            a="He is a minority owner and head trainer of OVW. After referee Dallas Edwards was hurt "
              "at an OVW show on March 12, 2026, he announced new ringside protocols. In April 2026 "
              "he said he had been made an honorary Kentucky Colonel.",
            q_ld="What is Al Snow doing in 2026?",
            a_ld="As of November 2026, Al Snow is a minority owner and head trainer of Ohio Valley "
                 "Wrestling in Louisville. In March 2026 he announced updated safety protocols after "
                 "an OVW referee was injured during a match."),
        dict(
            q="What was Al Snow's finishing move?",
            a="The Snow Plow, per Online World of Wrestling. He also used a moonsault and a "
              "wheelbarrow suplex he called the Snowplex.",
            q_ld="What was Al Snow's finishing move?",
            a_ld="Al Snow's finishing move was the Snow Plow."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Allen Ray Sarven"),
        dict(label="Born", value="July 18, 1963", sub="Lima, Ohio &middot; age 63"),
        dict(label="Billed from", value="Lima, Ohio"),
        dict(label="Height", value="6&#8242;1&#8243;",
             sub="185 cm, per Wikipedia; one profile lists 6&#8242;0&#8243;"),
        dict(label="Weight", value="235 lb", sub="107 kg &middot; as billed"),
        dict(label="Trained by", value="Jim Lancaster"),
        dict(label="Debut", value="1982", sub="three different dates in print"),
        dict(label="WWF debut", value="October 23, 1995", sub="as Avatar, on Raw"),
        dict(label="Finisher", value="Snow Plow"),
        dict(label="Prop", value="Head", sub="a mannequin head, from ECW in 1997"),
        dict(label="Role now", value="OVW minority owner, head trainer"),
        dict(label="Also known as", value="Avatar &middot; Leif Cassidy &middot; Steve Moore"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-07-18",
    bornplace="Lima, Ohio, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=107,
    ld=dict(
        alternateName=["Allen Ray Sarven", "Leif Cassidy", "Avatar", "Steve Moore", "Shinobi",
                       "Five Star Ninja"],
        award=["WWF Hardcore Championship (6 reigns, 1999-2002)",
               "WWF World Tag Team Championship (1 reign, with Mankind, 1999)",
               "WWF European Championship (1 reign, 2000)",
               "SMW Tag Team Championship (with Unabomb, 1995)",
               "Legends Pro Wrestling Hall of Fame (2011)",
               "Wrestling Observer Newsletter Most Underrated (1996)"],
        knowsAbout=["Professional wrestling", "WWE", "Extreme Championship Wrestling",
                    "Ohio Valley Wrestling", "Wrestling training", "Wrestling commentary"],
        description="Al Snow is an American professional wrestler and trainer from Lima, Ohio. "
                    "After wrestling in the WWF as Avatar and as Leif Cassidy of the New Rockers, "
                    "he created his mannequin head gimmick, Head, in ECW in 1997, then won the WWF "
                    "Hardcore Championship six times, the WWF World Tag Team Championship with "
                    "Mankind and the WWF European Championship. He coached Tough Enough, trained "
                    "at Ohio Valley Wrestling, worked for TNA, bought OVW in 2018 and remains a "
                    "minority owner and head trainer. He appears in the 2023 Netflix series "
                    "Wrestlers.",
        sameAs=["https://en.wikipedia.org/wiki/Al_Snow"],
    ),
)
