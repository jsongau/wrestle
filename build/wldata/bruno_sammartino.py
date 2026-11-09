# -*- coding: utf-8 -*-
"""Bruno Sammartino - dossier data.

Compiled November 9, 2026, from data/bruno-sammartino.md (every fact there carries a
URL). New page, nothing harvested. He died in Pittsburgh on April 18, 2018, at 82.
The "now" fields describe legacy only: Hall of Fame, park, statue, record.

Deliberate omissions:
  * No career win-loss total and no Madison Square Garden sellout count. The
    sellout figure ranges from about 45 (Wikipedia, citing records) to "more than
    200" (Vince McMahon, 2013); the page reports the dispute instead of a number.
  * No Signature section. No star rating for any Sammartino match was verified.
  * No walk-out band. No entrance theme was verified.
  * No social links (deceased).
  * Cause of death is not printed. Only Wikipedia gives one; no official
    statement was opened.
  * The last match (August 29, 1987, Baltimore, with Hulk Hogan vs King Kong Bundy
    and One Man Gang) is in the prose and tape, not the table: no source gave
    the result. Undated bouts (Lou Thesz, the Savage lumberjack match, the
    Meadowlands opener) are in the prose only.
  * Slot 5 is "before": he had no factions, and the war years and Pittsburgh
    strongman years are the real pre-WWWF story.
"""

ROWS = [
    dict(result="W", date="1959-12-17", promo="IND",
         event="Pittsburgh", opponent="Dmitri Grabowski",
         stip="Pro debut, pinfall in 19 seconds", title=""),
    dict(result="W", date="1960-01-02", promo="WWF",
         event="Madison Square Garden", opponent="Bull Curry",
         stip="Garden debut, about five minutes", title=""),
    dict(result="W", date="1963-05-17", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Buddy Rogers",
         stip="Title change in 48 seconds; the 2,803-day reign begins",
         title="WWWF World Heavyweight Championship"),
    dict(result="L", date="1971-01-18", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Ivan Koloff",
         stip="Top-rope knee drop; nearly 22,000 fell silent",
         title="WWWF World Heavyweight Championship"),
    dict(result="D", date="1972-09-30", promo="WWF", landmark=True,
         event="Showdown at Shea", opponent="Pedro Morales",
         stip="Curfew draw at 75:05 with the champion, 22,508 at Shea Stadium",
         title="WWWF World Heavyweight Championship"),
    dict(result="W", date="1973-12-10", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Stan Stasiak",
         stip="Title change; first two-time champion",
         title="WWWF World Heavyweight Championship"),
    dict(result="W", date="1976-06-25", promo="WWF", landmark=True,
         event="Showdown at Shea", opponent="Stan Hansen",
         stip="10:19, two months after Hansen broke his neck; PWI Match of the Year",
         title="WWWF World Heavyweight Championship"),
    dict(result="L", date="1977-04-30", promo="WWF", landmark=True,
         event="Baltimore", opponent="Superstar Billy Graham",
         stip="Title change; the 1,237-day second reign ends",
         title="WWWF World Heavyweight Championship"),
    dict(result="W", date="1980-08-09", promo="WWF", landmark=True,
         event="Showdown at Shea", opponent="Larry Zbyszko",
         stip="Steel cage main event, 13:59, against his former student", title=""),
    dict(result="W", date="1986-02-08", promo="WWF",
         event="Boston Garden", opponent="Roddy Piper",
         stip="Steel cage", title=""),
    dict(result="L", date="1986-04-07", promo="WWF",
         event="WrestleMania 2", opponent="20-man battle royal",
         stip="Eliminated The Iron Sheik; Andre the Giant won", title=""),
]

DATA = dict(
    slug="bruno-sammartino",
    name="Bruno Sammartino",
    realname="Bruno Leopoldo Francesco Sammartino",
    epithet="The Living Legend",
    hook="Record, Titles &amp; the Longest Reign",
    art="bruno-sammartino",

    meta_desc=("Bruno Sammartino, the Living Legend: hid from occupying troops as a boy in "
               "Italy, beat Buddy Rogers in 48 seconds in 1963, and held the WWWF title for "
               "2,803 days. Two reigns, Shea Stadium, Hall of Fame 2013. Sourced record and career."),
    og_desc=("The longest reign in the title's history: 2,803 days from Buddy Rogers to Ivan "
             "Koloff, a second reign to Superstar Billy Graham, the Shea cage match, and the "
             "2013 Hall of Fame, all sourced."),
    tw_desc="Bruno Sammartino held the WWWF title for 2,803 days. Nobody has come close since.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1959",
    height_imp="5&#8242;10&#8243;",
    weight_lb="265",
    world_titles="2",
    vitals_tagline="The Living Legend",
    support_note="Profile &middot; Hall of Fame &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/bruno-sammartino"),
        dict(ic="HOF", title="Hall of Fame 2013", sub="WWE announcement", tag="Read",
             href="https://www.wwe.com/classics/wwe-hall-of-fame/bruno-sammartino-announcement"),
        dict(ic="1971", title="The Night Bruno Lost", sub="WWE Classics", tag="Read",
             href="https://www.wwe.com/classics/remembering-the-night-bruno-sammartino-lost-the-wwe-title"),
        dict(ic="GWR", title="Guinness record", sub="Longest reign", tag="Read", charity=True,
             href="https://www.guinnessworldrecords.com/news/2024/1/bruno-sammartinos-record-breaking-reign-as-wwe-champion-is-almost-impossible-to-763354"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2013 &middot; two WWWF reigns &middot; the longest reign in the title&rsquo;s history",
    hero_tag="Pizzoferrato, Italy &middot; Pittsburgh, Pennsylvania &middot; <em>Capitol &middot; Toronto "
             "&middot; WWWF &middot; WWF &middot; 1959&ndash;1987 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died April 18, 2018, in Pittsburgh, age 82",
    now_tail=(" &middot; WWE Hall of Fame 2013; Bruno Sammartino Park in Ross Township since "
              "2021; a statue in his hometown of Pizzoferrato"),
    hstats=[
        dict(value="2,803", x=False, label="Day First Reign"),
        dict(value="2",     x=True,  label="WWWF World Titles"),
        dict(value="48",    x=False, label="Seconds to Beat Rogers"),
        dict(value="2013",  x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a mountain hideout in Abruzzo to the main event at the Garden",
    vlabel="Est. 1959 &middot; Pittsburgh, Pennsylvania",
    mono="BS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bruno Sammartino</b> held the WWWF World Heavyweight Championship for 2,803 days, "
        "from May 17, 1963 to January 18, 1971. No reign of that title has come close since. "
        "He won it at Madison Square Garden by beating Buddy Rogers in 48 seconds, and he lost it "
        "in the same building to Ivan Koloff, when nearly 22,000 people went silent. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2,803</span>'
        '<span class="pull-cap">days in his first reign, May 17, 1963 to January 18, 1971, the longest in the title&rsquo;s history</span></span>'
        "He won it back from Stan Stasiak on December 10, 1973, the first man to hold it twice, "
        "and kept it for another 1,237 days until Superstar Billy Graham beat him in Baltimore "
        "on April 30, 1977. Add the two together and he was champion for more than eleven years.",

        "He was born in Pizzoferrato, in the mountains of Abruzzo, on October 6, 1935. His "
        "father left for Pittsburgh when Bruno was four. When German troops occupied the town "
        "during World War II, his mother hid her children on a mountaintop called Valla Rocca "
        "and slipped back into town for food. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">565 lb</span>'
        '<span class="pull-cap">bench press world record, 1959, without wraps and with a two-second pause</span></span>'
        "The family reached Pittsburgh in 1950. He spoke no English, was sickly, and was bullied "
        "at Schenley High School, so he started lifting. He nearly made the 1956 Olympic "
        "weightlifting team, set a bench press record in 1959, and debuted as a wrestler in "
        "Pittsburgh that December.",

        "The big outdoor nights came at Shea Stadium. He wrestled champion Pedro Morales to a "
        "75-minute curfew draw there in 1972. In 1976 he beat Stan Hansen there, two months after "
        "Hansen had broken his neck at the Garden. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13:59</span>'
        '<span class="pull-cap">steel cage win over Larry Zbyszko, Showdown at Shea, August 9, 1980</span></span>'
        "On August 9, 1980 he headlined Showdown at Shea against Larry Zbyszko, the student who "
        "had turned on him in January, and won the cage match in 13:59. He left full-time "
        "wrestling in 1981, came back as a WWF commentator, and wrestled his last match beside "
        "Hulk Hogan in Baltimore on August 29, 1987.",

        "One famous number on his record does not hold up. WWE.com credits him with 187 "
        "Madison Square Garden sellouts, Guinness says more than 188, and Vince McMahon said "
        "more than 200 in 2013. Wikipedia notes that records indicate about 45, and CBS Sports "
        "called the 187 figure disputed. He drew huge crowds at the Garden for years. This page "
        "does not print a sellout count as fact.",

        "His break with the company was public. In 1981 he sued Capitol Wrestling over unpaid "
        "gate money, and Vince McMahon settled and hired him as a commentator. After 1987 he "
        "criticized WWF steroid use and vulgar storylines on Donahue, Geraldo and CNN. He "
        "accepted the Hall of Fame only after WWE addressed those concerns, and Arnold "
        "Schwarzenegger inducted him at Madison Square Garden on April 6, 2013. He died in "
        "Pittsburgh on April 18, 2018, at 82. His son David also wrestled, with Bruno in his "
        "corner at the first WrestleMania.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF"],
        promo_labels={"IND": "Pittsburgh", "WWF": "WWWF / WWF"},
        stats=[
            ("2&times;", "WWWF World titles"),
            ("2,803",    "Day first reign"),
            ("1,237",    "Day second reign"),
            ("48s",      "Win over Rogers"),
            ("3",        "Shea Stadium bouts"),
            ("1987",     "Last match"),
        ],
        lead=("Eleven documented bouts from 1959 to 1986, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. His "
              "last match, a tag with Hulk Hogan on August 29, 1987, is left out because no "
              "source gave the result. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWWF World Heavyweight"),
            ("4,040",    "Combined days"),
            ("2&times;", "Tag titles"),
            ("2013",     "Hall of Fame"),
        ],
        lead=("Two world title reigns, both started and one ended at Madison Square Garden. The "
              "day counts match the dates exactly. Sources describe the lengths differently, so "
              "the exact days are printed here."),
        rows=[
            dict(ic="W", name="WWWF World Heavyweight Championship", count="2",
                 sub="<b>2,803 days</b>: May 17, 1963, beat Buddy Rogers in 48 seconds, to January 18, "
                     "1971, lost to Ivan Koloff &middot; <b>1,237 days</b>: December 10, 1973, beat Stan "
                     "Stasiak, to April 30, 1977, lost to Superstar Billy Graham &middot; WWE.com calls "
                     "the first reign &ldquo;nearly eight years&rdquo; and the second &ldquo;three-and-a-half "
                     "years&rdquo;"),
            dict(ic="T", name="WWWF International Tag Team Championship", count="1",
                 sub="With Tony Marino, December 8, 1969 &middot; vacated under a company rule that "
                     "kept the world champion from holding it"),
            dict(ic="T", name="International Tag Team Championship (Toronto)", count="1",
                 sub="With Whipper Billy Watson, September 1962"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2013 &middot; announced February 4, 2013 &middot; inducted by Arnold "
                     "Schwarzenegger at Madison Square Garden, April 6, 2013"),
            dict(ic="PWI", name="PWI Wrestler of the Year", count="1", sub="1974"),
            dict(ic="PWI", name="PWI Match of the Year", count="5",
                 sub="Five times, per CBS Sports, including the 1976 Shea Stadium win over Stan Hansen"),
            dict(ic="HOF", name="Other halls of fame", count="3",
                 sub="Professional Wrestling Hall of Fame (2002) &middot; George Tragos/Lou Thesz (2019) "
                     "&middot; International Sports Hall of Fame (2021)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="A war, an ocean, and a barbell came before the belt.",
        cards=[
            dict(era="1935&ndash;1950",
                 name="Pizzoferrato and Valla Rocca",
                 members="Abruzzo, Italy &middot; mother Emilia, father Alfonso",
                 desc="Youngest of seven children, four of whom died young. His father left for "
                      "Pittsburgh when he was four. During the German occupation his mother hid the "
                      "children on the mountain called Valla Rocca."),
            dict(era="1950&ndash;1959",
                 name="The Pittsburgh strongman",
                 members="Schenley High School &middot; trained by Rex Peery",
                 desc="Arrived speaking no English. He took up weightlifting, nearly made the 1956 "
                      "Olympic team, and benched a record 565 lb in 1959. Sportscaster Bob Prince "
                      "put him on television."),
            dict(era="1959&ndash;1962",
                 name="Debut and a suspension",
                 members="Pittsburgh &middot; Capitol Wrestling",
                 desc="Debuted December 17, 1959 and wrestled at the Garden on January 2, 1960. "
                      "After he gave notice to work in San Francisco, missed bookings got him "
                      "suspended, which he blamed on McMahon Sr."),
            dict(era="1962&ndash;1963",
                 name="Toronto",
                 members="Promoter Frank Tunney &middot; partner Whipper Billy Watson",
                 desc="Drew Italian-speaking crowds from March 1962, won a tag title with Watson "
                      "that September, and twice challenged Lou Thesz for the NWA World title."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="He never changed his name or his act. The roles around him changed.",
        cards=[
            dict(mono="IS", era="1959&ndash;1963", name="The Italian Strongman",
                 desc="A record-setting lifter who could fill a building with Italian-speaking "
                      "fans, in Pittsburgh, New York and Toronto."),
            dict(mono="LL", era="WWWF &middot; 1963&ndash;1981", name="The Living Legend",
                 desc="Two reigns and more than eleven years as champion, built on the bearhug and "
                      "the backbreaker."),
            dict(mono="MIC", era="WWF &middot; 1984&ndash;1988", name="Commentator and father",
                 desc="Color commentator on WWF syndicated shows and manager of his son David. "
                      "He came out of retirement for tags after WrestleMania I."),
            dict(mono="CR", era="1988&ndash;2012", name="The critic",
                 desc="Spoke against steroids and vulgar storylines on national TV, and worked for "
                      "the UWF and WCW instead."),
            dict(mono="HOF", era="2013&ndash;2018", name="The Hall of Famer",
                 desc="Inducted by Arnold Schwarzenegger at the Garden in 2013 once WWE answered his "
                      "concerns."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Valla Rocca to Madison Square Garden, and back to Pittsburgh.",
        rows=[
            dict(year="1935", title="Born in Pizzoferrato",
                 desc="October 6, in Abruzzo, Italy."),
            dict(year="WWII", title="Hidden on Valla Rocca",
                 desc="His mother hides the children on a mountaintop during the German occupation "
                      "of Pizzoferrato."),
            dict(year="1950", title="Pittsburgh",
                 desc="The family joins his father. He speaks no English and turns to weightlifting."),
            dict(year="1959", title="Record and debut",
                 desc="Benches 565 lb, then debuts in Pittsburgh on December 17, pinning Dmitri "
                      "Grabowski in 19 seconds."),
            dict(year="1962", title="Toronto",
                 desc="Works for Frank Tunney from March and wins a tag title with Whipper Billy "
                      "Watson in September."),
            dict(year="1963", title="Champion in 48 seconds",
                 desc="Beats Buddy Rogers at Madison Square Garden on May 17 for the WWWF World "
                      "Heavyweight Championship."),
            dict(year="1969", title="Tag champion, briefly",
                 desc="Wins the WWWF International Tag Team title with Tony Marino on December 8 and "
                      "has to give it up."),
            dict(year="1971", title="The Garden goes silent",
                 desc="Ivan Koloff ends the 2,803-day reign on January 18."),
            dict(year="1972", title="75 minutes at Shea",
                 desc="Curfew draw with champion Pedro Morales on September 30."),
            dict(year="1973", title="Champion again",
                 desc="Beats Stan Stasiak on December 10, the first two-time champion."),
            dict(year="1976", title="Broken neck, then Shea",
                 desc="Stan Hansen breaks his neck at the Garden on April 26. Sammartino beats him "
                      "at Shea Stadium in June."),
            dict(year="1977", title="Graham takes the belt",
                 desc="Superstar Billy Graham ends the 1,237-day second reign in Baltimore on April 30."),
            dict(year="1980", title="Showdown at Shea",
                 desc="Beats Larry Zbyszko in a steel cage on August 9."),
            dict(year="1981", title="Retires, sues, returns",
                 desc="Leaves full-time wrestling, sues Capitol Wrestling over gate money, and is "
                      "rehired as a commentator in the settlement."),
            dict(year="1985", title="WrestleMania I",
                 desc="In his son David's corner against Brutus Beefcake. It ends in a double "
                      "disqualification."),
            dict(year="1986", title="Cages and a battle royal",
                 desc="Beats Roddy Piper in a cage on February 8 and is in the WrestleMania 2 battle "
                      "royal on April 7."),
            dict(year="1987", title="Last match",
                 desc="Teams with Hulk Hogan against King Kong Bundy and One Man Gang in Baltimore "
                      "on August 29."),
            dict(year="1988", title="Leaves the WWF",
                 desc="Commentates on Superstars of Wrestling until March, then speaks out against "
                      "steroids and the product."),
            dict(year="2013", title="Hall of Fame",
                 desc="Announced February 4; inducted by Arnold Schwarzenegger at the Garden on "
                      "April 6. Allegheny County names May 17 Bruno Sammartino Day."),
            dict(year="2018", title="Dies at 82",
                 desc="April 18, in Pittsburgh."),
            dict(year="2021", title="Bruno Sammartino Park",
                 desc="Ross Township renames Sangree Park for him on April 23."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who beat him, and the one who could not.",
        cards=[
            dict(name="Ivan Koloff",
                 desc="The Russian Bear, managed by Lou Albano, ended the first reign at the Garden "
                      "on January 18, 1971 with a knee drop from the top turnbuckle."),
            dict(name="Superstar Billy Graham",
                 desc="Ended the second reign in Baltimore on April 30, 1977, after 1,237 days."),
            dict(name="Larry Zbyszko",
                 desc="His student. Zbyszko turned on him on January 22, 1980, and Sammartino beat "
                      "him in the Shea Stadium cage on August 9."),
            dict(name="Stan Hansen",
                 desc="Broke Sammartino's neck with a bad drop at the Garden on April 26, 1976. "
                      "Sammartino came back and beat him at Shea in June."),
            dict(name="Pedro Morales",
                 desc="The 1972 Shea Stadium main event between two babyface champions went 75 "
                      "minutes to a curfew draw."),
            dict(name="Vince McMahon", slug="vince-mcmahon",
                 desc="Settled Sammartino's 1981 lawsuit and hired him to commentate. Sammartino "
                      "then spent 25 years criticizing his company before the 2013 induction."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Books, film, games and a park.",
        rows=[
            dict(when="1990", title="Bruno Sammartino: An Autobiography of Wrestling's Living Legend",
                 kind="Book", desc="Written with Bob Michelucci."),
            dict(when="2006", title="WWE Classic Superstars Series 10", kind="Figure",
                 desc="Jakks Pacific action figure."),
            dict(when="2002&ndash;", title="Video games", kind="Game",
                 desc="Legends of Wrestling II, Showdown: Legends of Wrestling, WWE 2K14, 2K23, 2K24 "
                      "and 2K25."),
            dict(when="2019", title="Bruno Sammartino", kind="Film",
                 desc="Documentary directed by Patrea Patrick on how his war childhood shaped him."),
            dict(when="2021", title="Bruno Sammartino Park", kind="Place",
                 desc="Ross Township, near his home of more than 50 years. His son Darryl said his "
                      "father would be &ldquo;just ecstatic.&rdquo;"),
            dict(when="Italy", title="Pizzoferrato statue", kind="Monument",
                 desc="A statue of him stands in his hometown. A friend visited it with him in 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2,803", "Day first reign"),
            ("4,040", "Days as champion"),
            ("565",   "Lb bench record"),
        ],
        rows=[
            dict(name="Longest reign in the title's history",
                 sub="2,803 days, May 17, 1963 to January 18, 1971, per Guinness, CBS Sports and Wikipedia."),
            dict(name="First two-time champion",
                 sub="Regained the title from Stan Stasiak on December 10, 1973."),
            dict(name="A 48-second title win",
                 sub="Over Buddy Rogers at Madison Square Garden, May 17, 1963."),
            dict(name="Showdown at Shea main event",
                 sub="Steel cage win over Larry Zbyszko, August 9, 1980. Wikipedia gives 36,295 fans; "
                     "WWE.com says over 35,000."),
            dict(name="A 75-minute draw",
                 sub="With Pedro Morales at Shea Stadium, September 30, 1972."),
            dict(name="1959 bench press world record",
                 sub="565 lb (256 kg), with no wraps and a two-second pause."),
            dict(name="PWI Wrestler of the Year 1974",
                 sub="And PWI Inspirational Wrestler of the Year 1976, the year of the broken neck."),
            dict(name="No. 10 of Sports Illustrated's 20 greatest WWE wrestlers",
                 sub="As listed by Wikipedia."),
        ],
        footnote=("No Madison Square Garden sellout count appears as fact on this page. Sources "
                  "range from about 45 to more than 200. No career win-loss total was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/bruno-sammartino"),
        dict(k="WWE Corporate", v="2013 Hall of Fame announcement",
             href="https://corporate.wwe.com/about/news/2013/02-04-2013"),
        dict(k="WWE.com", v="Remembering the night he lost the title",
             href="https://www.wwe.com/classics/remembering-the-night-bruno-sammartino-lost-the-wwe-title"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bruno_Sammartino"),
        dict(k="Wikipedia", v="Showdown at Shea", href="https://en.wikipedia.org/wiki/Showdown_at_Shea"),
        dict(k="CBS Sports", v="Obituary, April 18, 2018",
             href="https://www.cbssports.com/wwe/news/the-living-legend-bruno-sammartino-an-all-time-wrestling-great-dies-at-82"),
        dict(k="Guinness World Records", v="The longest reign",
             href="https://www.guinnessworldrecords.com/news/2024/1/bruno-sammartinos-record-breaking-reign-as-wwe-champion-is-almost-impossible-to-763354"),
        dict(k="TribLive", v="Bruno Sammartino Park dedication, 2021",
             href="https://triblive.com/local/north-hills/my-dad-would-just-be-ecstatic-bruno-sammartino-park-dedicated-in-ross"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bruno-sammartino.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How long was Bruno Sammartino's title reign?",
            a="His first WWWF reign lasted 2,803 days, from May 17, 1963 to January 18, 1971, the "
              "longest in the title's history. His second lasted 1,237 days, from December 10, 1973 "
              "to April 30, 1977. Together that is 4,040 days. WWE.com rounds them to &ldquo;nearly "
              "eight years&rdquo; and &ldquo;three-and-a-half years.&rdquo;",
            q_ld="How long was Bruno Sammartino's WWE Championship reign?",
            a_ld="Bruno Sammartino's first WWWF World Heavyweight Championship reign lasted 2,803 days, "
                 "from May 17, 1963 to January 18, 1971, the longest reign in the title's history. His "
                 "second reign lasted 1,237 days, from December 10, 1973 to April 30, 1977."),
        dict(
            q="How did Bruno Sammartino win the title?",
            a="He beat Buddy Rogers in 48 seconds at Madison Square Garden on May 17, 1963. Rogers "
              "had been hospitalized three times in April for chest pains.",
            q_ld="How did Bruno Sammartino win the WWWF Championship?",
            a_ld="Bruno Sammartino beat Buddy Rogers in 48 seconds at Madison Square Garden on May 17, "
                 "1963 to win the WWWF World Heavyweight Championship."),
        dict(
            q="Who ended Bruno Sammartino's reigns?",
            a="Ivan Koloff ended the first at Madison Square Garden on January 18, 1971, with a knee "
              "drop from the top turnbuckle. Superstar Billy Graham ended the second in Baltimore on "
              "April 30, 1977.",
            q_ld="Who beat Bruno Sammartino for the WWWF Championship?",
            a_ld="Ivan Koloff beat Bruno Sammartino at Madison Square Garden on January 18, 1971, ending "
                 "his first reign. Superstar Billy Graham beat him in Baltimore on April 30, 1977, ending "
                 "his second."),
        dict(
            q="Did Bruno Sammartino really sell out Madison Square Garden 187 times?",
            a="The number is disputed. WWE.com says 187, Guinness says more than 188, and Vince McMahon "
              "said more than 200 in 2013. Wikipedia notes that records indicate about 45, and CBS "
              "Sports called the 187 figure disputed.",
            q_ld="How many times did Bruno Sammartino sell out Madison Square Garden?",
            a_ld="The figure is disputed. WWE.com credits Bruno Sammartino with 187 Madison Square Garden "
                 "sellouts and Vince McMahon said more than 200 in 2013, but Wikipedia notes that records "
                 "indicate about 45."),
        dict(
            q="What happened at Showdown at Shea in 1980?",
            a="Sammartino beat his former student Larry Zbyszko in a steel cage in 13:59 on August 9, "
              "1980, in the main event at Shea Stadium. Wikipedia gives the crowd as 36,295; WWE.com "
              "says over 35,000.",
            q_ld="Who won Bruno Sammartino vs. Larry Zbyszko at Shea Stadium?",
            a_ld="Bruno Sammartino beat Larry Zbyszko in a steel cage match in 13:59 at Showdown at Shea "
                 "on August 9, 1980, at Shea Stadium in New York."),
        dict(
            q="What did Bruno Sammartino go through in World War II?",
            a="When German troops occupied his village of Pizzoferrato, his mother hid him and his "
              "siblings on a mountaintop called Valla Rocca and sneaked into town for food. The family "
              "joined his father in Pittsburgh in 1950.",
            q_ld="What happened to Bruno Sammartino during World War II?",
            a_ld="During the German occupation of Pizzoferrato, Italy, Bruno Sammartino's mother hid him "
                 "and his siblings on a mountaintop called Valla Rocca. The family emigrated to Pittsburgh "
                 "in 1950."),
        dict(
            q="Why did Bruno Sammartino stay away from WWE for so long?",
            a="After 1987 he criticized WWF steroid use and vulgar storylines on Donahue, Geraldo and "
              "CNN. Years earlier he had sued over unpaid gate money. He joined the Hall of Fame in "
              "2013 only after WWE addressed his concerns about drugs and content.",
            q_ld="Why did Bruno Sammartino refuse the WWE Hall of Fame for years?",
            a_ld="Bruno Sammartino publicly criticized steroid use and vulgar storylines in the WWF after "
                 "1987. He accepted WWE Hall of Fame induction in 2013 after WWE addressed his concerns "
                 "about drugs and vulgarity."),
        dict(
            q="Who inducted Bruno Sammartino into the Hall of Fame?",
            a="Arnold Schwarzenegger, at Madison Square Garden on April 6, 2013. WWE had announced him on "
              "February 4, 2013.",
            q_ld="Who inducted Bruno Sammartino into the WWE Hall of Fame?",
            a_ld="Arnold Schwarzenegger inducted Bruno Sammartino into the WWE Hall of Fame at Madison "
                 "Square Garden on April 6, 2013."),
        dict(
            q="When did Bruno Sammartino die?",
            a="April 18, 2018, in Pittsburgh, at 82, after about two months in the hospital.",
            q_ld="When did Bruno Sammartino die?",
            a_ld="Bruno Sammartino died on April 18, 2018, in Pittsburgh, Pennsylvania, at the age of 82."),
        dict(
            q="Is David Sammartino Bruno's son?",
            a="Yes. David, born in 1960, debuted in 1980 against his father's wishes. Bruno managed him "
              "in the WWF and was in his corner at WrestleMania I against Brutus Beefcake. Bruno said in "
              "1998 that the two had been estranged since his retirement.",
            q_ld="Is David Sammartino the son of Bruno Sammartino?",
            a_ld="Yes. David Sammartino, born September 29, 1960, is Bruno Sammartino's son. He wrestled "
                 "in the WWF, AWA and WCW, and his father managed him at WrestleMania I in 1985."),
        dict(
            q="What was Bruno Sammartino's finishing move?",
            a="The bearhug. WWE.com also lists the backbreaker.",
            q_ld="What was Bruno Sammartino's finishing move?",
            a_ld="Bruno Sammartino's finishing move was the bearhug. He also used a backbreaker."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Bruno Leopoldo Francesco Sammartino"),
        dict(label="Born", value="October 6, 1935", sub="Pizzoferrato, Abruzzo, Italy"),
        dict(label="Died", value="April 18, 2018", sub="Pittsburgh, Pennsylvania &middot; age 82"),
        dict(label="Billed from", value="Abruzzi, Italy &middot; Pittsburgh", sub="per WWE.com"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed by WWE.com"),
        dict(label="Weight", value="265 lb", sub="120 kg &middot; as billed by WWE.com"),
        dict(label="Trained by", value="Rex Peery", sub="Wikipedia&rsquo;s infobox also lists Ace Freeman"),
        dict(label="Debut", value="December 17, 1959",
             sub="Pittsburgh &middot; Wikipedia&rsquo;s infobox says October 23, 1959"),
        dict(label="Last match", value="August 29, 1987",
             sub="Baltimore, with Hulk Hogan vs King Kong Bundy &amp; One Man Gang &middot; result not verified"),
        dict(label="Finisher", value="Bearhug", sub="also the backbreaker"),
        dict(label="Hall of Fame", value="Class of 2013", sub="inducted by Arnold Schwarzenegger"),
        dict(label="Family", value="Wife Carol &middot; sons David, Danny, Darryl"),
        dict(label="Also known as", value="The Living Legend &middot; The Italian Strongman"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1935-10-06",
    bornplace="Pizzoferrato, Abruzzo, Italy",
    nationality="United States",
    height_cm=178,
    weight_kg=120,
    ld=dict(
        alternateName=["The Living Legend", "The Italian Strongman", "The Italian Superman",
                       "Bruno Leopoldo Francesco Sammartino"],
        award=["WWWF World Heavyweight Championship (2 reigns: 2,803 days, 1963-1971; 1,237 days, 1973-1977)",
               "WWWF International Tag Team Championship (1 reign, with Tony Marino, 1969)",
               "International Tag Team Championship, Toronto (with Whipper Billy Watson, 1962)",
               "WWE Hall of Fame (Class of 2013)",
               "Professional Wrestling Hall of Fame (2002)",
               "PWI Wrestler of the Year (1974)",
               "PWI Stanley Weston Award (1981)"],
        knowsAbout=["Professional wrestling", "WWE", "Weightlifting", "Wrestling commentary"],
        description="Bruno Sammartino was an Italian-American professional wrestler known as the Living "
                    "Legend. Born in Pizzoferrato, Italy, he survived the German occupation in hiding "
                    "and emigrated to Pittsburgh in 1950. He won the WWWF World Heavyweight "
                    "Championship from Buddy Rogers in 48 seconds on May 17, 1963 and held it for "
                    "2,803 days, the longest reign in the title's history, then held it again for "
                    "1,237 days from 1973 to 1977. He was inducted into the WWE Hall of Fame in 2013 "
                    "by Arnold Schwarzenegger and died on April 18, 2018.",
        deathDate="2018-04-18",
        sameAs=["https://en.wikipedia.org/wiki/Bruno_Sammartino",
                "https://www.wwe.com/superstars/bruno-sammartino"],
    ),
)
