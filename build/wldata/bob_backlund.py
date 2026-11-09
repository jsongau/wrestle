# -*- coding: utf-8 -*-
"""Bob Backlund - dossier data.

Compiled November 9, 2026, from data/bob-backlund.md (every fact there carries a
URL). New page: several site pages linked /wrestlers/bob-backlund/ and hit a
404; there was no old page to harvest. Status was searched, not recalled: as of
2026-11-09 he is living, retired from the ring (last documented matches April
20-21, 2018 for Dradition in Japan), a 2013 WWE Hall of Famer, and living in
Florida since spring 2023. No death report and no new activity were found.

Deliberate omissions:
  * No career win-loss total. None was verified. record.total is the honest
    row count.
  * No Signature section. No sourced star rating exists for any Backlund match.
  * No walk-out band. No entrance theme credit was verified.
  * No social links. No official account was verified.
  * An unconfirmed health claim (a fan's social-media post repeated by
    Sportskeeda) is logged in the .md with a flag and kept off the page.
  * Undated or month-only bouts (the 1977 Graham countouts, the 1978 Race draw,
    the Bockwinkel draw, the 1982 Billy Robinson draw, the 2007 TNA matches, the
    1994 Royal Rumble) live in prose, not the record table.
  * The 2016 Battleground match was Darren Young's, not his, and its finish is
    reported two ways, so it is prose only.
  * Chris Benoit is not named or linked (site rule). The 1993 Rumble record is
    described as standing "until 2004."
"""

ROWS = [
    # ---- NWA territories
    dict(result="W", date="1976-04-23", promo="NWA",
         event="St. Louis Wrestling Club", opponent="Harley Race",
         stip="Title change", title="NWA Missouri Heavyweight"),
    dict(result="L", date="1976-11-26", promo="NWA",
         event="St. Louis Wrestling Club", opponent="Jack Brisco",
         stip="Title change, seven months in", title="NWA Missouri Heavyweight"),
    # ---- WWWF / WWF, first run
    dict(result="W", date="1978-02-20", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Superstar Billy Graham",
         stip="Pinfall, with Graham's foot on the rope; starts a 2,135-day reign",
         title="WWWF Championship"),
    dict(result="L", date="1979-11-30", promo="NJPW", landmark=True,
         event="New Japan, Tokushima", opponent="Antonio Inoki",
         stip="Title change WWE does not recognize", title="WWF Championship"),
    dict(result="NC", date="1979-12-06", promo="NJPW",
         event="New Japan", opponent="Antonio Inoki",
         stip="Rematch ruled a no contest over Tiger Jeet Singh's interference; Inoki refuses the belt",
         title="WWF Championship"),
    dict(result="W", date="1979-12-17", promo="WWF",
         event="WWF", opponent="Bobby Duncum",
         stip="Texas death match for the vacant title", title="WWF Championship"),
    dict(result="W", date="1980-05-19", promo="WWF",
         event="New York City", opponent="Ken Patera",
         stip="Texas death match; Wrestling Observer Match of the Year", title="WWF Championship"),
    dict(result="W", date="1980-08-09", promo="WWF", type="tag", landmark=True,
         event="Showdown at Shea", opponent="The Wild Samoans",
         stip="With Pedro Morales; vacated under the two-title rule", title="WWF Tag Team Championship"),
    dict(result="W", date="1980-12-10", promo="NJPW", type="tag",
         event="New Japan, Osaka", opponent="Hulk Hogan & Stan Hansen",
         stip="With Antonio Inoki; MSG Tag League final", title=""),
    dict(result="W", date="1981-10-19", promo="WWF",
         event="New York City", opponent="Greg Valentine",
         stip="Backlund's pin, but a dazed referee hands Valentine the belt; title held up",
         title="WWF Championship"),
    dict(result="W", date="1981-11-23", promo="WWF",
         event="New York City", opponent="Greg Valentine",
         stip="Pinfall for the title held up in New York only", title="WWF Championship"),
    dict(result="W", date="1982-06-28", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Jimmy Snuka",
         stip="Steel cage; Snuka misses the dive off the cage; PWI Match of the Year",
         title="WWF Championship"),
    dict(result="L", date="1983-12-26", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="The Iron Sheik",
         stip="Camel clutch; Arnold Skaaland throws in the towel; Backlund never submits",
         title="WWF Championship"),
    dict(result="W", date="1984-08-04", promo="WWF",
         event="WWF", opponent="Salvatore Bellomo",
         stip="His last WWF match for eight years", title=""),
    # ---- WWF, comeback
    dict(result="W", date="1992-07-01", promo="WWF",
         event="White Plains, New York", opponent="Skinner",
         stip="Return match", title=""),
    dict(result="W", date="1992-11-28", promo="WWF",
         event="Madison Square Garden", opponent="Rick Martel",
         stip="First Garden match in more than eight years", title=""),
    dict(result="L", date="1993-01-24", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 1993 Rumble field",
         stip="Lasts 1:01:10, a record until 2004; eliminated by Yokozuna", title=""),
    dict(result="L", date="1993-04-04", promo="WWF",
         event="WrestleMania IX", opponent="Razor Ramon",
         stip="Small package, 3:45", title=""),
    dict(result="L", date="1993-06-12", promo="WWF",
         event="Madison Square Garden", opponent="Bret Hart",
         stip="More than 32 minutes; handshake afterward", title=""),
    dict(result="L", date="1994-07-30", promo="WWF", landmark=True,
         event="WWF Superstars", opponent="Bret Hart",
         stip="Loses, snaps, and locks on the crossface chicken wing", title="WWF Championship"),
    dict(result="W", date="1994-08-26", promo="IND", type="tag",
         event="WAR, Japan", opponent="Fuyuki-Gun",
         stip="With Scott Putski and The Warlord", title="WAR World Six-Man Tag Team"),
    dict(result="W", date="1994-11-23", promo="WWF", landmark=True,
         event="Survivor Series", opponent="Bret Hart",
         stip="Towel match, 35:11; Helen Hart throws in the towel at Owen's urging",
         title="WWF Championship"),
    dict(result="L", date="1994-11-26", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Diesel",
         stip="Untelevised; jackknife powerbomb in about eight seconds", title="WWF Championship"),
    dict(result="L", date="1995-01-22", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1995 Rumble field",
         stip="Eliminated in 16 seconds", title=""),
    dict(result="L", date="1995-04-02", promo="WWF", landmark=True,
         event="WrestleMania XI", opponent="Bret Hart",
         stip="\"I Quit\" match, 9:34; Roddy Piper refereed and ruled he quit in his own hold", title=""),
    dict(result="L", date="1996-05-19", promo="WWF",
         event="Madison Square Garden", opponent="Savio Vega",
         stip="Last match of the comeback run", title=""),
    # ---- Japan, final matches
    dict(result="W", date="2018-04-20", promo="IND", type="tag",
         event="Dradition, Tokyo", opponent="Shinzaki, Sakamoto & Tajiri",
         stip="With Riki Choshu and Tatsumi Fujinami, at 68", title=""),
    dict(result="L", date="2018-04-21", promo="IND", type="tag", landmark=True,
         event="Dradition, Osaka", opponent="Tatsumi Fujinami, Riki Choshu & Funaki",
         stip="With Hiro Saito and Yoshiaki Fujiwara; last documented match", title=""),
]

DATA = dict(
    slug="bob-backlund",
    name="Bob Backlund",
    realname="Robert Louis Backlund",
    epithet="The All-American Boy",
    hook="Record, Titles & the Towel",
    art="bob-backlund",

    meta_desc=("Bob Backlund: 1971 NCAA Division II champion, WWF Champion for 2,135 days from "
               "1978 to 1983, the disputed Inoki switch, the Iron Sheik towel, Mr. Backlund and "
               "the crossface chicken wing, Survivor Series 1994, 2013 Hall of Famer. Full "
               "sourced record and career."),
    og_desc=("The All-American Boy who held the WWF title for nearly six years, lost it on a "
             "towel, and won it back the same way 11 years later as Mr. Backlund. All sourced."),
    tw_desc="Bob Backlund lost the WWF title on a thrown towel in 1983 and won it back on one in 1994.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1973",
    height_imp="6&#8242;1&#8243;",
    weight_lb="234",
    world_titles="2",
    vitals_tagline="Say Mr. Backlund",
    support_note="Merch &middot; Profile",
    sp_items=[
        dict(ic="WWE", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Official Profile", sub="WWE.com Hall of Fame", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/bob-backlund"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2013 &middot; WWF Champion 1978&ndash;1983 &middot; NCAA champion 1971",
    hero_tag="Princeton, Minnesota &middot; <em>AWA &middot; NWA &middot; WWWF/WWF &middot; "
             "New Japan &middot; 1973&ndash;2018 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; last documented match April 21, 2018 in Osaka at 68; inducted into the "
              "WWE Hall of Fame in 2013; moved from Connecticut to Florida in 2023"),
    hstats=[
        dict(value="2,135", x=False, label="Day First Reign"),
        dict(value="2",     x=True,  label="WWF Title Reigns"),
        dict(value="61:10", x=False, label="Royal Rumble 1993"),
        dict(value="1971",  x=False, label="NCAA D-II Champion"),
    ],
    ghost_link="From the NCAA mat to the bow tie and the chicken wing",
    vlabel="Est. 1973 &middot; Princeton, Minnesota",
    mono="BB",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Bob Backlund</b> held the WWF Championship from February 20, 1978 to December 26, "
        "1983. WWE counts that as one reign of 2,135 days, second only to Bruno Sammartino. He "
        "won it at Madison Square Garden by pinning Superstar Billy Graham, whose foot was on "
        "the rope. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2,135</span>'
        '<span class="pull-cap">days in his first reign, as WWE counts it, the second-longest in the title&rsquo;s history</span></span>'
        "He lost it the way no champion had: The Iron Sheik had him in the camel clutch, "
        "Backlund would not give up, and his manager Arnold Skaaland threw in the towel. "
        "Backlund never submitted. Hulk Hogan took the belt from the Sheik about three weeks "
        "later.",

        "He came to wrestling from the amateur mat. He was a state finalist at Princeton High "
        "School in Minnesota and a two-time All-American at Waldorf College. At North Dakota "
        "State he won the 1971 NCAA Division II title at 190 pounds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1971</span>'
        '<span class="pull-cap">NCAA Division II champion at 190 lb for North Dakota State</span></span>'
        "Eddie Sharkey trained him, and he debuted in the AWA in 1973. He beat Terry Funk for "
        "the NWA Western States title in Amarillo in 1974 and Harley Race for the Missouri "
        "title in St. Louis in 1976. The WWWF signed him that year with Skaaland as his "
        "manager.",

        "The long reign had two asterisks. On November 30, 1979 in Tokushima, Japan, Antonio "
        "Inoki beat him for the title. A rematch six days later was ruled a no contest, Inoki "
        "refused the belt, and Backlund won the vacant title from Bobby Duncum on December 17. "
        "WWE does not recognize Inoki&rsquo;s reign. In 1981 a dazed referee handed his belt "
        "to Greg Valentine after Backlund had pinned him, and the title was held up in New "
        "York until Backlund won it back. In 1980 he and Pedro Morales won the WWF Tag Team "
        "Championship at Showdown at Shea and had to give it up under a rule against holding "
        "two titles.",

        "He left the WWF in 1984 and returned in July 1992. At the 1993 Royal Rumble he lasted "
        "61 minutes and 10 seconds, a record that stood until 2004. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">days in his second reign, November 23 to November 26, 1994</span></span>'
        "On July 30, 1994 he lost a title match to Bret Hart, snapped, and locked Hart in the "
        "crossface chicken wing. He came back as <b>Mr. Backlund</b>, in a suit and bow tie, "
        "and signed autographs only for fans who could name the presidents in order. At "
        "Survivor Series on November 23, 1994 he won the title back from Hart when Helen Hart "
        "threw in the towel. Three days later Diesel beat him at the Garden in about eight "
        "seconds.",

        "Outside the ring he ran for Congress for real. In 2000 he was the Republican nominee "
        "in Connecticut&rsquo;s 1st District and lost to John Larson, 71.9 percent to 28.1. He "
        "managed Kurt Angle in 2000, worked a short run in TNA in 2007, and coached Darren "
        "Young on Raw in 2016. WWE inducted him into its Hall of Fame on April 6, 2013, with "
        "Maria Menounos giving the speech. He wrestled his last documented matches in Japan "
        "in April 2018, at 68, and moved to Florida with his wife Corki in 2023.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "NJPW", "IND"],
        promo_labels={"NWA": "NWA territories", "WWF": "WWWF / WWF", "NJPW": "New Japan",
                      "IND": "Japan &amp; indies"},
        stats=[
            ("2,135",    "Day first reign"),
            ("2&times;", "WWF titles"),
            ("1&times;", "WWF Tag title"),
            ("61:10",    "1993 Rumble"),
            ("35:11",    "Survivor Series 1994"),
            ("2018",     "Last match"),
        ],
        lead=("Twenty-eight documented bouts from 1976 to 2018, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was "
              "verified. The Inoki loss is listed because it happened, even though WWE does "
              "not count it. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWF Championship"),
            ("2,135",    "Days, reign one"),
            ("1&times;", "WWF Tag Team"),
            ("2013",     "Hall of Fame"),
        ],
        lead=("WWE recognizes two WWF title reigns. The first ran almost six years and survived "
              "two storyline breaks. The second lasted three days."),
        rows=[
            dict(ic="W", name="WWWF / WWF Championship", count="2",
                 sub="February 20, 1978, from Superstar Billy Graham at Madison Square Garden, to "
                     "December 26, 1983, lost to The Iron Sheik: <b>2,135 days</b> as WWE counts it "
                     "&middot; November 23, 1994, from Bret Hart at Survivor Series, to November 26, "
                     "1994, lost to Diesel: 3 days &middot; Inoki&rsquo;s 1979 win is not recognized"),
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Pedro Morales &middot; August 9, 1980, from the Wild Samoans at Showdown "
                     "at Shea &middot; vacated under the rule against holding two titles"),
            dict(ic="6", name="WAR World Six-Man Tag Team Championship", count="1",
                 sub="With Scott Putski and The Warlord &middot; August 26, 1994, from Fuyuki-Gun "
                     "&middot; dropped a few days later"),
            dict(ic="MO", name="NWA Missouri Heavyweight Championship", count="1",
                 sub="April 23, 1976, from Harley Race in St. Louis &middot; lost to Jack Brisco "
                     "November 26, 1976"),
            dict(ic="WS", name="NWA Western States Heavyweight Championship", count="1",
                 sub="March 1974, from Terry Funk in Amarillo &middot; lost to Karl Von Steiger in May"),
            dict(ic="GA", name="NWA Georgia Tag Team Championship", count="1",
                 sub="With Jerry Brisco &middot; October 1975, from Toru Tanaka and Mr. Fuji "
                     "&middot; held about two months"),
            dict(ic="FL", name="NWA Florida Tag Team Championship", count="1",
                 sub="With Steve Keirn &middot; 1976 &middot; lost to the Hollywood Blonds in October"),
            dict(ic="TL", name="MSG Tag League", count="1",
                 sub="1980, with Antonio Inoki &middot; beat Hulk Hogan and Stan Hansen in the "
                     "final, December 10, Osaka"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2013 &middot; inducted April 6, 2013 by Maria Menounos"),
            dict(ic="NC", name="NCAA Division II Championship", count="1",
                 sub="1971, 190 lb, North Dakota State &middot; fifth at heavyweight in 1972"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, managers, and the men he coached.",
        cards=[
            dict(era="WWWF / WWF &middot; 1976&ndash;1984",
                 name="Arnold Skaaland's champion",
                 members="Bob Backlund; managed by Arnold Skaaland",
                 desc="Skaaland managed him from his WWWF arrival through the whole first reign. "
                      "He also threw in the towel that ended it."),
            dict(era="WWF &middot; 1980",
                 name="Backlund &amp; Pedro Morales",
                 members="Bob Backlund, Pedro Morales",
                 desc="Beat the Wild Samoans for the WWF Tag Team Championship at Showdown at Shea "
                      "on August 9, 1980, then vacated the belts under the two-title rule."),
            dict(era="New Japan &middot; 1980",
                 name="Backlund &amp; Antonio Inoki",
                 members="Bob Backlund, Antonio Inoki",
                 desc="A year after their disputed title switch, they won the 1980 MSG Tag League, "
                      "beating Hulk Hogan and Stan Hansen in the Osaka final."),
            dict(era="WWF &middot; 1996&ndash;1997",
                 name="The Sultan's corner",
                 members="Managers Bob Backlund and The Iron Sheik; The Sultan",
                 desc="The man who beat him in 1983 became his co-manager. They guided the masked "
                      "Sultan, later Rikishi, until Backlund's last appearance of that run on April "
                      "20, 1997."),
            dict(era="WWF &middot; 2000",
                 name="Kurt Angle's mentor",
                 members="Bob Backlund, Kurt Angle",
                 desc="He returned at the 2000 Royal Rumble in Angle's corner. Angle fired him after "
                      "losing both of his titles at WrestleMania 2000."),
            dict(era="WWE &middot; 2016&ndash;2017",
                 name="Darren Young's life coach",
                 members="Bob Backlund, Darren Young",
                 desc="Young asked him to be his life coach on May 5, 2016. The pair were drafted to "
                      "Raw that July, and the act ended with Young's release on October 29, 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One wrestler, two opposite champions.",
        cards=[
            dict(mono="NC", era="Through 1972", name="The amateur",
                 desc="Princeton High School finalist, Waldorf College All-American, and 1971 NCAA "
                      "Division II champion at 190 lb for North Dakota State."),
            dict(mono="AB", era="WWWF / WWF &middot; 1976&ndash;1984", name="The All-American Boy",
                 desc="Clean-cut, polite, and conditioned. He held the title for nearly six years "
                      "and lost it without ever giving up."),
            dict(mono="CB", era="WWF &middot; 1992&ndash;1994", name="The comeback",
                 desc="Back after eight years away. He lasted 61:10 in the 1993 Rumble and still "
                      "shook hands after losing."),
            dict(mono="MR", era="WWF &middot; 1994&ndash;1997", name="Mr. Backlund",
                 desc="Bow tie, suit, and a crossface chicken wing for anyone in reach. He demanded "
                      "the title &ldquo;Mr.&rdquo; and quizzed autograph seekers on the presidents."),
            dict(mono="PR", era="WWF &middot; 1995", name="The candidate",
                 desc="Announced a storyline run for president on Raw on May 5, 1995, with a "
                      "platform that included banning rock music."),
            dict(mono="LC", era="2000&ndash;2017", name="The mentor",
                 desc="Kurt Angle's adviser in 2000, a TNA judge and referee in 2007, and Darren "
                      "Young's life coach in 2016."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="The NCAA mat to the longest WWF reign of its era, then the bow tie.",
        rows=[
            dict(year="1971", title="NCAA Division II champion",
                 desc="Wins the 190 lb title for North Dakota State."),
            dict(year="1973", title="Pro debut",
                 desc="Trained by Eddie Sharkey, he debuts in the AWA."),
            dict(year="1974", title="First title",
                 desc="Beats Terry Funk for the NWA Western States title in Amarillo in March."),
            dict(year="1976", title="St. Louis, then New York",
                 desc="Beats Harley Race for the Missouri title on April 23 and joins the WWWF late "
                      "in the year with Arnold Skaaland."),
            dict(year="1978", title="WWWF Champion",
                 desc="Pins Superstar Billy Graham at the Garden on February 20, then goes 60 "
                      "minutes with NWA champion Harley Race days later."),
            dict(year="1979", title="The Inoki switch",
                 desc="Loses to Antonio Inoki in Tokushima on November 30. The rematch is a no "
                      "contest, Inoki refuses the belt, and Backlund beats Bobby Duncum for it on "
                      "December 17."),
            dict(year="1980", title="Two belts at once",
                 desc="Beats Ken Patera in a Texas death match on May 19, wins the tag titles with "
                      "Pedro Morales on August 9, and wins the MSG Tag League with Inoki."),
            dict(year="1981", title="The held-up title",
                 desc="A referee's mistake hands his belt to Greg Valentine on October 19. Backlund "
                      "wins it back in New York on November 23."),
            dict(year="1982", title="Snuka in the cage",
                 desc="Beats Jimmy Snuka in the Madison Square Garden cage match, PWI's Match of the "
                      "Year."),
            dict(year="1983", title="The towel",
                 desc="Arnold Skaaland throws in the towel with Backlund in The Iron Sheik's camel "
                      "clutch on December 26."),
            dict(year="1984", title="Leaves the WWF",
                 desc="Last WWF match for eight years on August 4. He leaves wrestling in 1985."),
            dict(year="1992", title="Back",
                 desc="Returns on July 1 in White Plains, New York."),
            dict(year="1993", title="61 minutes in the Rumble",
                 desc="Lasts 1:01:10 in the Royal Rumble on January 24 and loses to Razor Ramon at "
                      "WrestleMania IX."),
            dict(year="1994", title="Mr. Backlund, champion again",
                 desc="Snaps after losing to Bret Hart on July 30, wins the title from Hart at "
                      "Survivor Series on November 23, and loses it to Diesel three days later."),
            dict(year="1995", title="I Quit",
                 desc="Loses an &ldquo;I Quit&rdquo; match to Hart at WrestleMania XI on April 2, then "
                      "announces a storyline presidential run."),
            dict(year="1997", title="Manager",
                 desc="Last appearance of his second WWF run on April 20, managing The Sultan."),
            dict(year="2000", title="Angle, then Congress",
                 desc="Mentors Kurt Angle until WrestleMania 2000. On November 7 he loses the race "
                      "for Connecticut's 1st District to John Larson."),
            dict(year="2007", title="TNA",
                 desc="Judges X Division matches, works as a referee and a corner man, and beats "
                      "Alex Shelley at Slammiversary."),
            dict(year="2013", title="Hall of Fame",
                 desc="Inducted April 6 by Maria Menounos."),
            dict(year="2016", title="Darren Young's coach",
                 desc="Agrees to coach Young on May 5; both are drafted to Raw in July."),
            dict(year="2018", title="Last matches",
                 desc="Wrestles for Dradition in Tokyo and Osaka on April 20 and 21, at 68."),
            dict(year="2023", title="Florida",
                 desc="He and his wife Corki move from Connecticut to Florida in the spring."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who took his belt, or tried to.",
        cards=[
            dict(name="Bret Hart", slug="bret-hart",
                 desc="A 32-minute Garden match and a handshake in 1993. Then the July 30, 1994 loss "
                      "that turned him, the Survivor Series towel match he won, and the WrestleMania "
                      "XI &ldquo;I Quit&rdquo; match he lost in his own hold."),
            dict(name="The Iron Sheik",
                 desc="Took the title on December 26, 1983 when Arnold Skaaland threw in the towel. "
                      "Thirteen years later they managed The Sultan together."),
            dict(name="Antonio Inoki",
                 desc="Beat him in Tokushima on November 30, 1979 in a title change WWE does not "
                      "count. A year later they won the MSG Tag League as partners."),
            dict(name="Superstar Billy Graham",
                 desc="Beat Backlund by countout in his first title shot, lost the belt to him on "
                      "February 20, 1978, then lost a cage rematch at the Garden."),
            dict(name="Greg Valentine",
                 desc="Briefly had the belt handed to him by a dazed referee in 1981. Backlund won it "
                      "back in New York and then beat him in a Philadelphia cage with a piledriver."),
            dict(name="Jimmy Snuka",
                 desc="The 1982 Madison Square Garden cage match, where Snuka dove off the top of the "
                      "cage and missed."),
            dict(name="Diesel", slug="diesel",
                 desc="Ended his second reign at the Garden on November 26, 1994 in about eight "
                      "seconds. Fans chanted &ldquo;Eight seconds!&rdquo; for weeks."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Politics",
        lead="A book, a few cameos, and one real election.",
        rows=[
            dict(when="2000", title="Connecticut's 1st District", kind="Campaign",
                 desc="Republican nominee for the U.S. House. Lost to John Larson, 59,331 votes "
                      "(28.1%) to 151,932 (71.9%)."),
            dict(when="2015", title="The All-American Boy", kind="Book",
                 desc="His autobiography, written with Robert H. Miller, published September 18, 2015."),
            dict(when="TV", title="Singled Out", kind="TV",
                 desc="Appeared on the MTV dating show."),
            dict(when="2007", title="In the Land of Merry Misfits", kind="Film",
                 desc="Played Friar Chuck. The film showed at the 2007 Tribeca Film Festival."),
            dict(when="2002&ndash;14", title="Video games", kind="Game",
                 desc="Legends of Wrestling II (2002), Showdown: Legends of Wrestling (2004), and "
                      "WWE SuperCard (2014)."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2,135", "Day first reign"),
            ("61:10", "1993 Rumble"),
            ("8s",    "Second reign's end"),
        ],
        rows=[
            dict(name="Second-longest reign in WWE title history",
                 sub="2,135 days, February 20, 1978 to December 26, 1983, as WWE counts it. Only "
                     "Bruno Sammartino's 2,803 is longer."),
            dict(name="NCAA Division II champion",
                 sub="1971, 190 lb, for North Dakota State."),
            dict(name="WWF Champion and Tag Team Champion at once",
                 sub="Won the tag titles with Pedro Morales on August 9, 1980, then vacated them "
                     "under the rule against holding two belts."),
            dict(name="61 minutes, 10 seconds in the 1993 Royal Rumble",
                 sub="A Royal Rumble longevity record until 2004."),
            dict(name="Lost the title on a towel, won it back on one",
                 sub="Skaaland's towel in 1983, Helen Hart's at Survivor Series 1994. WWE.com calls "
                     "it &ldquo;spectacular irony.&rdquo;"),
            dict(name="A title change in about eight seconds",
                 sub="Diesel beat him on November 26, 1994, tied for the shortest WWF title match "
                     "outside Money in the Bank cash-ins."),
            dict(name="Two-time PWI Wrestler of the Year",
                 sub="1980 and 1982, plus PWI Match of the Year in 1978 and 1982."),
            dict(name="Wrestling Observer Best Technical Wrestler",
                 sub="1980, the same year his Texas death match with Ken Patera was the Observer's "
                     "Match of the Year."),
            dict(name="Won a match at 68",
                 sub="With Riki Choshu and Tatsumi Fujinami for Dradition in Tokyo, April 20, 2018."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 2,135-day "
                  "figure follows WWE, which does not count Antonio Inoki&rsquo;s 1979 reign."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/bob-backlund"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bob_Backlund"),
        dict(k="Wikipedia", v="Survivor Series 1994", href="https://en.wikipedia.org/wiki/Survivor_Series_(1994)"),
        dict(k="Wikipedia", v="WrestleMania XI", href="https://en.wikipedia.org/wiki/WrestleMania_XI"),
        dict(k="Wikipedia", v="Royal Rumble 1993", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1993)"),
        dict(k="CT Election History", v="2000 U.S. House, District 1 result",
             href="https://electionhistory.ct.gov/candidates/view/13601"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bob-backlund.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How long was Bob Backlund WWF Champion?",
            a="WWE counts his first reign as 2,135 days, from February 20, 1978 to December 26, "
              "1983, the second-longest in the title&rsquo;s history behind Bruno Sammartino. His "
              "second reign, in November 1994, lasted three days.",
            q_ld="How long was Bob Backlund WWF Champion?",
            a_ld="Bob Backlund's first WWF Championship reign lasted 2,135 days, from February 20, "
                 "1978 to December 26, 1983, as WWE counts it. It is the second-longest reign in the "
                 "title's history after Bruno Sammartino's. His second reign, from November 23 to "
                 "November 26, 1994, lasted three days."),
        dict(
            q="Did Antonio Inoki beat Bob Backlund for the WWF title?",
            a="Yes, on November 30, 1979 in Tokushima, Japan. The rematch on December 6 was ruled "
              "a no contest, Inoki refused the belt, and Backlund won the vacant title from Bobby "
              "Duncum on December 17. WWE does not recognize Inoki&rsquo;s reign.",
            q_ld="Did Antonio Inoki beat Bob Backlund for the WWF Championship?",
            a_ld="Antonio Inoki beat Bob Backlund for the WWF Championship on November 30, 1979 in "
                 "Tokushima, Japan. After a disputed rematch on December 6, Inoki refused the title "
                 "and it was declared vacant. Backlund won it back on December 17, 1979. WWE does "
                 "not recognize Inoki's reign."),
        dict(
            q="How did Bob Backlund lose the title to The Iron Sheik?",
            a="On December 26, 1983 at Madison Square Garden the Sheik locked him in the camel "
              "clutch. Backlund never submitted. His manager Arnold Skaaland threw in the towel.",
            q_ld="How did Bob Backlund lose the WWF Championship to The Iron Sheik?",
            a_ld="Bob Backlund lost the WWF Championship to The Iron Sheik on December 26, 1983 at "
                 "Madison Square Garden. Backlund was caught in the camel clutch and never "
                 "submitted, but his manager Arnold Skaaland threw in the towel."),
        dict(
            q="How did Bob Backlund beat Bret Hart at Survivor Series 1994?",
            a="It was a towel match on November 23, 1994 in San Antonio. Owen Hart was in "
              "Backlund&rsquo;s corner and persuaded his mother, Helen Hart, to throw in the towel "
              "for Bret after 35 minutes and 11 seconds.",
            q_ld="How did Bob Backlund win the WWF Championship at Survivor Series 1994?",
            a_ld="Bob Backlund beat Bret Hart for the WWF Championship in a towel match at Survivor "
                 "Series on November 23, 1994 in San Antonio, Texas. Owen Hart, Backlund's second, "
                 "persuaded Helen Hart to throw in the towel for Bret. The match lasted 35:11."),
        dict(
            q="Who ended Bob Backlund's second reign?",
            a="Diesel, three days later, at an untelevised Madison Square Garden show on November "
              "26, 1994. The jackknife powerbomb finished it in about eight seconds.",
            q_ld="Who beat Bob Backlund for the WWF Championship in 1994?",
            a_ld="Diesel (Kevin Nash) beat Bob Backlund for the WWF Championship on November 26, "
                 "1994 at Madison Square Garden, three days after Backlund won it. The match is "
                 "reported as lasting about eight seconds."),
        dict(
            q="Why did Bob Backlund turn heel in 1994?",
            a="He lost a title match to Bret Hart on WWF Superstars on July 30, 1994, then snapped "
              "and put Hart in the crossface chicken wing. On Raw two days later he said he was "
              "still the rightful champion and began demanding to be called Mr. Backlund.",
            q_ld="When did Bob Backlund become Mr. Backlund?",
            a_ld="Bob Backlund turned heel after losing to Bret Hart on WWF Superstars on July 30, "
                 "1994, when he attacked Hart with the crossface chicken wing. He confirmed the "
                 "turn on Raw on August 1, 1994 and demanded to be called Mr. Backlund."),
        dict(
            q="What is the crossface chicken wing?",
            a="Backlund&rsquo;s signature submission, listed as his signature move by WWE.com. At "
              "WrestleMania XI Bret Hart beat him with it in an &ldquo;I Quit&rdquo; match.",
            q_ld="What was Bob Backlund's finishing move?",
            a_ld="Bob Backlund's signature move was the crossface chicken wing, a submission hold. "
                 "He also used a piledriver, a bridging German suplex and an atomic drop."),
        dict(
            q="Did Bob Backlund run for Congress?",
            a="Yes. In 2000 he was the Republican nominee for Connecticut&rsquo;s 1st District. "
              "Democrat John Larson won, 151,932 votes to 59,331, or 71.9 percent to 28.1. In 1995 "
              "he also ran a storyline campaign for president on WWF TV.",
            q_ld="Did Bob Backlund run for Congress?",
            a_ld="Yes. Bob Backlund ran as the Republican candidate for Connecticut's 1st "
                 "Congressional District on November 7, 2000. He lost to Democrat John B. Larson, "
                 "who received 71.9 percent of the vote to Backlund's 28.1 percent."),
        dict(
            q="Did Bob Backlund wrestle in college?",
            a="Yes. He won the 1971 NCAA Division II title at 190 pounds for North Dakota State "
              "after two All-American seasons at Waldorf College.",
            q_ld="Was Bob Backlund an NCAA wrestling champion?",
            a_ld="Yes. Bob Backlund won the NCAA Division II championship at 190 pounds in 1971 "
                 "while wrestling for North Dakota State University. He had been an All-American "
                 "at Waldorf College."),
        dict(
            q="When was Bob Backlund inducted into the WWE Hall of Fame?",
            a="April 6, 2013, as part of the Class of 2013. Maria Menounos inducted him.",
            q_ld="When was Bob Backlund inducted into the WWE Hall of Fame?",
            a_ld="Bob Backlund was inducted into the WWE Hall of Fame on April 6, 2013, as part of "
                 "the Class of 2013. He was inducted by Maria Menounos."),
        dict(
            q="Was Bob Backlund Darren Young's life coach?",
            a="Yes. Young asked him on May 5, 2016, and the two were drafted to Raw together that "
              "July. The storyline ended when WWE released Young on October 29, 2017.",
            q_ld="Was Bob Backlund Darren Young's life coach in WWE?",
            a_ld="Yes. Darren Young asked Bob Backlund to be his life coach on May 5, 2016. The pair "
                 "were drafted to Raw in July 2016, and the storyline ended with Young's release on "
                 "October 29, 2017."),
        dict(
            q="What is Bob Backlund doing in 2026?",
            a="He is retired. His last documented matches were in Japan in April 2018, at 68. He "
              "and his wife moved from Connecticut to Florida in 2023. No new public activity was "
              "found as of November 9, 2026.",
            q_ld="Is Bob Backlund still alive and what is he doing in 2026?",
            a_ld="As of November 9, 2026, Bob Backlund is living and retired from wrestling. His "
                 "last documented matches were in Japan on April 20 and 21, 2018. He moved from "
                 "Connecticut to Florida in 2023 and is a 2013 WWE Hall of Fame inductee."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Robert Louis Backlund"),
        dict(label="Born", value="August 14, 1949",
             sub="Princeton, Minnesota &middot; age 77"),
        dict(label="Billed from", value="Princeton, Minnesota", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="234 lb", sub="106 kg, as billed by WWE.com"),
        dict(label="College", value="North Dakota State",
             sub="NCAA Division II champion, 190 lb, 1971 &middot; Waldorf College before that"),
        dict(label="Trained by", value="Eddie Sharkey"),
        dict(label="Debut", value="1973", sub="AWA"),
        dict(label="Last match", value="April 21, 2018",
             sub="Dradition, Osaka, six-man tag"),
        dict(label="Signature", value="Crossface chicken wing"),
        dict(label="Hall of Fame", value="Class of 2013", sub="inducted by Maria Menounos"),
        dict(label="Also known as", value="Mr. Backlund &middot; The All-American Boy"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1949-08-14",
    bornplace="Princeton, Minnesota, United States",
    nationality="United States",
    alumni="North Dakota State University",
    height_cm=185,
    weight_kg=106,
    ld=dict(
        alternateName=["Robert Louis Backlund", "Mr. Backlund", "The All-American Boy"],
        award=["WWF Championship (2 reigns, 1978-1983 and 1994)",
               "WWF Tag Team Championship (1 reign, with Pedro Morales, 1980)",
               "WAR World Six-Man Tag Team Championship (1 reign, 1994)",
               "NWA Missouri Heavyweight Championship (1 reign, 1976)",
               "NWA Western States Heavyweight Championship (1 reign, 1974)",
               "NWA Georgia Tag Team Championship (1 reign, with Jerry Brisco, 1975)",
               "NWA Florida Tag Team Championship (1 reign, with Steve Keirn, 1976)",
               "MSG Tag League (1980, with Antonio Inoki)",
               "NCAA Division II Wrestling Championship, 190 lb (1971)",
               "WWE Hall of Fame (Class of 2013)",
               "Wrestling Observer Newsletter Hall of Fame (2004)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "WWE", "New Japan Pro-Wrestling"],
        description="Bob Backlund is an American retired professional wrestler and former amateur "
                    "wrestler. The 1971 NCAA Division II champion at 190 pounds, he held the "
                    "WWWF/WWF Championship from February 20, 1978 to December 26, 1983, a reign "
                    "WWE counts as 2,135 days, and lost it when Arnold Skaaland threw in the towel "
                    "against The Iron Sheik. As Mr. Backlund he won the title again from Bret Hart "
                    "at Survivor Series 1994 and lost it to Diesel three days later. He ran for "
                    "Congress in Connecticut in 2000 and was inducted into the WWE Hall of Fame in "
                    "2013.",
        sameAs=["https://en.wikipedia.org/wiki/Bob_Backlund",
                "https://www.wwe.com/superstars/bob-backlund"],
    ),
)
