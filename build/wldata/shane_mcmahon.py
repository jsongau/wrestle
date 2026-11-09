# -*- coding: utf-8 -*-
"""Shane McMahon - dossier data.

Compiled November 9, 2026, from data/shane-mcmahon.md (every fact there carries a
URL). New page: /wrestlers/shane-mcmahon/ was a dead link from the Vince McMahon
page, and no old page existed to harvest.

Status as searched on 2026-11-09: released by WWE on February 2, 2022; last match
the WrestleMania 39 segment with The Miz on April 2, 2023, where he tore his quad;
reported off WWE contract since June 2024; met Tony Khan in July 2024 with nothing
announced; Fightful Select reported on May 8, 2026 that he had not been added back
to WWE's active roster. No later match, signing or TV appearance was found.

Deliberate omissions:
  * No career win-loss total. Cagematch is JavaScript-gated; record.total is the
    honest row count.
  * Signature cards carry a dash, not stars. No Observer or Cagematch rating for
    any Shane match was confirmed in an opened source.
  * No walk-out band. "Here Comes the Money" (debuted at Backlash, April 29, 2001)
    is sourced, but its performer credit appears only in search-result titles and
    no streaming link was verified, so the band has nothing honest to link.
  * No social links in the support panel. No account was verified this session.
  * The WrestleMania 39 bout is not a Shane win or loss (Snoop Dogg took the pin),
    so it is a dash-free NC row.
"""

ROWS = [
    # ---- WWF, 1999-2001
    dict(result="W", date="1999-02-15", promo="WWF", landmark=True,
         event="Raw is War", opponent="X-Pac",
         stip="Title change, his first championship", title="WWF European Championship"),
    dict(result="W", date="1999-03-28", promo="WWF",
         event="WrestleMania XV", opponent="X-Pac",
         stip="Retained with help from the Mean Street Posse and Triple H", title="WWF European Championship"),
    dict(result="L", date="1999-08-22", promo="WWF",
         event="SummerSlam", opponent="Test",
         stip="Love Her or Leave Her street fight over Stephanie", title=""),
    dict(result="W", date="2000-05-21", promo="WWF",
         event="Judgment Day", opponent="Big Show",
         stip="With help from Test and Albert", title=""),
    dict(result="W", date="2000-08-21", promo="WWF",
         event="Raw is War", opponent="Steve Blackman",
         stip="Title change, with help from Edge and Christian", title="WWF Hardcore Championship"),
    dict(result="L", date="2000-08-27", promo="WWF",
         event="SummerSlam", opponent="Steve Blackman",
         stip="Title lost after a fall from the stage set", title="WWF Hardcore Championship"),
    dict(result="W", date="2001-04-01", promo="WWF", landmark=True,
         event="WrestleMania X-Seven", opponent="Vince McMahon",
         stip="Street fight, 14:11, Mick Foley refereeing; Coast to Coast into a trash can", title=""),
    dict(result="W", date="2001-04-29", promo="WWF",
         event="Backlash", opponent="Big Show",
         stip="Last Man Standing", title=""),
    dict(result="L", date="2001-06-24", promo="WWF", landmark=True,
         event="King of the Ring", opponent="Kurt Angle",
         stip="Street fight, 25:58; the glass that would not break; Angle Slam from the top rope", title=""),
    dict(result="L", date="2001-11-18", promo="WWF", type="tag", landmark=True,
         event="Survivor Series", opponent="Team WWF (The Rock's team)",
         stip="Winner-take-all elimination, Team Alliance; fired the next night", title=""),
    # ---- WWE, 2003-2009
    dict(result="W", date="2003-08-24", promo="WWE",
         event="SummerSlam", opponent="Eric Bischoff",
         stip="Falls Count Anywhere", title=""),
    dict(result="L", date="2003-09-21", promo="WWE",
         event="Unforgiven", opponent="Kane",
         stip="Last Man Standing", title=""),
    dict(result="L", date="2003-11-16", promo="WWE",
         event="Survivor Series", opponent="Kane",
         stip="Ambulance match", title=""),
    dict(result="W", date="2006-03-18", promo="WWE",
         event="Saturday Night's Main Event", opponent="Shawn Michaels",
         stip="Street fight, won with a Sharpshooter", title=""),
    dict(result="W", date="2006-04-30", promo="WWE", type="tag",
         event="Backlash", opponent="Shawn Michaels & \"God\"",
         stip="Tag, with Vince McMahon", title=""),
    dict(result="L", date="2006-09-17", promo="WWE", type="tag",
         event="Unforgiven", opponent="D-Generation X",
         stip="Hell in a Cell, with Vince McMahon; hurt by a Michaels elbow onto a chair", title=""),
    dict(result="W", date="2007-04-29", promo="WWE", type="tag",
         event="Backlash", opponent="Bobby Lashley",
         stip="3-on-1 handicap with Vince McMahon and Umaga; Vince took the title",
         title="ECW World Championship"),
    dict(result="L", date="2007-05-20", promo="WWE",
         event="Judgment Day", opponent="Bobby Lashley",
         stip="Rematch from Backlash", title=""),
    dict(result="L", date="2009-02-15", promo="WWE",
         event="No Way Out", opponent="Randy Orton",
         stip="No Holds Barred", title=""),
    # ---- WWE, 2016-2023
    dict(result="L", date="2016-04-03", promo="WWE", landmark=True,
         event="WrestleMania 32", opponent="The Undertaker",
         stip="Hell in a Cell, 30:05, control of Raw at stake; Leap of Faith off the cell", title=""),
    dict(result="L", date="2017-04-02", promo="WWE",
         event="WrestleMania 33", opponent="AJ Styles",
         stip="Singles", title=""),
    dict(result="L", date="2017-10-08", promo="WWE",
         event="Hell in a Cell", opponent="Kevin Owens",
         stip="Hell in a Cell, Sami Zayn interfered", title=""),
    dict(result="W", date="2018-04-08", promo="WWE", type="tag",
         event="WrestleMania 34", opponent="Kevin Owens & Sami Zayn",
         stip="Tag, with Daniel Bryan in his first match back", title=""),
    dict(result="W", date="2018-11-02", promo="WWE", landmark=True,
         event="Crown Jewel", opponent="Dolph Ziggler",
         stip="WWE World Cup final, replacing The Miz; under three minutes", title=""),
    dict(result="W", date="2019-01-27", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The champions",
         stip="Tag, with The Miz; title change", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-02-17", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The Usos",
         stip="Tag, with The Miz; titles lost", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-04-07", promo="WWE",
         event="WrestleMania 35", opponent="The Miz",
         stip="Falls Count Anywhere", title=""),
    dict(result="W", date="2019-05-19", promo="WWE",
         event="Money in the Bank", opponent="The Miz",
         stip="Steel cage, won by escape", title=""),
    dict(result="W", date="2019-06-07", promo="WWE",
         event="Super ShowDown", opponent="Roman Reigns",
         stip="Singles", title=""),
    dict(result="L", date="2019-07-14", promo="WWE", type="tag",
         event="Extreme Rules", opponent="Roman Reigns & The Undertaker",
         stip="No Holds Barred tag, with Drew McIntyre", title=""),
    dict(result="L", date="2019-08-11", promo="WWE",
         event="SummerSlam", opponent="Kevin Owens",
         stip="Singles", title=""),
    dict(result="L", date="2019-10-04", promo="WWE",
         event="SmackDown 20th Anniversary", opponent="Kevin Owens",
         stip="Ladder match; fired as the stipulation", title=""),
    dict(result="L", date="2021-04-10", promo="WWE",
         event="WrestleMania 37", opponent="Braun Strowman",
         stip="Steel cage, Night 1", title=""),
    dict(result="L", date="2022-01-29", promo="WWE",
         event="Royal Rumble", opponent="The 2022 Rumble field",
         stip="Final three, eliminated by Brock Lesnar; released four days later", title=""),
    dict(result="NC", date="2023-04-02", promo="WWE", landmark=True,
         event="WrestleMania 39", opponent="The Miz",
         stip="Tore his quad minutes in; Snoop Dogg took over and pinned The Miz", title=""),
]

DATA = dict(
    slug="shane-mcmahon",
    name="Shane McMahon",
    realname="Shane Brandon McMahon",
    epithet="Shane O&rsquo;Mac",
    hook="Record, Falls & the Front Office",
    art="shane-mcmahon",

    meta_desc=("Shane McMahon: referee at the first Royal Rumble, European and Hardcore champion, "
               "the WrestleMania X-Seven street fight with Vince, the on-air WCW purchase, the Kurt "
               "Angle street fight, the Hell in a Cell leap at WrestleMania 32, and his status in "
               "2026. Full sourced record."),
    og_desc=("Shane O'Mac: the boss's son who fell off the Cell, bought WCW on television, ran "
             "SmackDown and called himself the Best in the World. Every match sourced."),
    tw_desc="Shane McMahon: an executive by day who kept jumping off things at WrestleMania.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1988",
    height_imp="6&#8242;2&#8243;",
    weight_lb="230",
    vitals_tagline="Here comes the money",
    support_note="Profile &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WrestleMania 37 result", sub="WWE.com", tag="Visit",
             href="https://wwe.com/shows/wrestlemania/wrestlemania-37/braun-strowman-vs-shane-mcmahon-results"),
        dict(ic="W", title="Biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Shane_McMahon"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="European &amp; Hardcore champion &middot; 2018 World Cup winner &middot; the boss&rsquo;s son who jumped",
    hero_tag="Gaithersburg, Maryland &middot; billed from Greenwich, Connecticut &middot; <em>WWF &middot; "
             "WWE &middot; 1988&ndash;2023</em>",
    now_label="NOW",
    now_bold="Out of WWE, no promotion",
    now_tail=(" &middot; released February 2, 2022; last match April 2, 2023 at WrestleMania 39; "
              "met AEW&rsquo;s Tony Khan in July 2024 with nothing announced; not on WWE&rsquo;s "
              "active roster as of May 2026"),
    hstats=[
        dict(value="2",     x=True,  label="Singles Titles (European, Hardcore)"),
        dict(value="1",     x=True,  label="Tag Title Reign, with The Miz"),
        dict(value="1988",  x=False, label="Refereed the First Royal Rumble"),
        dict(value="30:05", x=False, label="Hell in a Cell at WrestleMania 32"),
    ],
    ghost_link="From the warehouse at 15 to the top of the Cell",
    vlabel="Est. 1988 &middot; Gaithersburg, Maryland",
    mono="SM",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Shane McMahon</b> is the son of Vince and Linda McMahon, and for twenty-five years "
        "he was the one member of the family who threw himself off things. He was born in "
        "Gaithersburg, Maryland on January 15, 1970, started in the WWF warehouse at 15 filling "
        "merchandise orders, and refereed the first Royal Rumble on January 24, 1988 under the "
        "name Shane Stevens. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">30:05</span>'
        '<span class="pull-cap">Hell in a Cell with The Undertaker at WrestleMania 32, April 3, 2016</span></span>'
        "He never held a world title. He held the European Championship, the Hardcore "
        "Championship and, with The Miz, the SmackDown Tag Team Championship, and he won the "
        "2018 WWE World Cup. His reputation comes from the falls: the Leap of Faith off the top "
        "of the Cell at WrestleMania 32, the Coast to Coast dropkick into a trash can, and a King "
        "of the Ring street fight with Kurt Angle in which the glass would not break.",

        "His first run on camera began in 1998, when he signed Steve Austin against his father's "
        "wishes and then turned heel at Survivor Series to join The Corporation. He beat X-Pac "
        "for the European title on February 15, 1999, lost the &ldquo;Love Her or Leave Her&rdquo; "
        "street fight to Test at SummerSlam 1999, and took the Hardcore title from Steve Blackman "
        "in August 2000. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">67,925</span>'
        '<span class="pull-cap">in the Astrodome for Shane vs Vince at WrestleMania X-Seven, April 1, 2001</span></span>'
        "On April 1, 2001 he beat his father in a street fight at WrestleMania X-Seven in 14:11. "
        "Mick Foley refereed, Linda stood up from a wheelchair to low-blow Vince, and Shane "
        "finished it with the Coast to Coast. Twelve weeks later Kurt Angle beat him in 25:58 at "
        "King of the Ring after several attempts to throw him through glass dropped him on his "
        "head and neck.",

        "Shane did not buy WCW. The WWF bought it, and the deal was announced on March 23, 2001. "
        "On March 26, during the Raw simulcast with the final WCW Monday Nitro, Shane appeared at "
        "the Nitro venue in Panama City Beach and told his father the contract read &ldquo;Shane "
        "McMahon.&rdquo; That was the storyline. It set up the Invasion, in which Shane fronted "
        "WCW and Stephanie fronted ECW as The Alliance. The Alliance lost the winner-take-all "
        "match at Survivor Series on November 18, 2001, and Shane was fired on Raw the next night.",

        "The real job was in the office. He helped launch WWF.com in 1997 and became Executive "
        "Vice President of Global Media, working TV deals in Brazil and Mexico. He wrestled part "
        "time through the 2000s, against Eric Bischoff, Kane, Shawn Michaels and DX, Bobby "
        "Lashley and Randy Orton, then announced on October 1, 2009 that he was leaving WWE. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2010</span>'
        '<span class="pull-cap">CEO of China Broadband, later YOU On Demand and Ideanomics</span></span>'
        "From 2010 he ran China Broadband, renamed YOU On Demand, as CEO, then served as vice "
        "chairman and, from 2021, executive chairman of the company that became Ideanomics. He "
        "resigned in 2025 after it went bankrupt. He returned to Raw on February 22, 2016, "
        "after nearly seven years away, and lost the Hell in a Cell match that followed. From "
        "2016 he was SmackDown commissioner, with Daniel Bryan as general manager.",

        "The 2019 run was the strangest. After winning the World Cup at Crown Jewel as The "
        "Miz's replacement, he called himself the &ldquo;Best in the World,&rdquo; won the "
        "SmackDown tag titles with The Miz in January, then feuded with him and beat him at "
        "WrestleMania 35 and Money in the Bank. He beat Roman Reigns at Super ShowDown and lost "
        "a ladder match to Kevin Owens on October 4, 2019 that got him fired. He hosted Raw "
        "Underground in 2020, lost a cage match to Braun Strowman at WrestleMania 37, and was "
        "released on February 2, 2022, days after the Royal Rumble. His last match was a "
        "surprise at WrestleMania 39 on April 2, 2023: his leg gave out minutes into a bout "
        "with The Miz, Triple H announced a torn quad, and Snoop Dogg took the pin. He met "
        "AEW owner Tony Khan in July 2024 and described it as &ldquo;a great meeting.&rdquo; "
        "Nothing came of it publicly. As of November 9, 2026 he is not under contract with "
        "either company.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WWE"],
        promo_labels={"WWF": "WWF", "WWE": "WWE"},
        stats=[
            ("1&times;", "European title"),
            ("1&times;", "Hardcore title"),
            ("1&times;", "SmackDown Tag title"),
            ("2018",     "World Cup winner"),
            ("0",        "World titles"),
            ("2023",     "Last match"),
        ],
        lead=("Thirty-five documented bouts from 1999 to 2023, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was "
              "verified. The March 26, 2001 WCW &ldquo;purchase&rdquo; is not here because it "
              "was a promo, not a match. The WrestleMania 39 bout is marked no contest for Shane: "
              "he was hurt and Snoop Dogg took the pin. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="&mdash;", event="WrestleMania X-Seven, Houston", opponent="Vince McMahon",
             stip="Street fight, 14:11, Mick Foley refereeing; PWI Feud of the Year 2001"),
        dict(rating="&mdash;", event="King of the Ring 2001, East Rutherford", opponent="Kurt Angle",
             stip="Street fight, 25:58; the glass that would not break"),
        dict(rating="&mdash;", event="WrestleMania 32, Arlington", opponent="The Undertaker",
             stip="Hell in a Cell, 30:05; the Leap of Faith through the broadcast table"),
        dict(rating="&mdash;", event="WrestleMania 35", opponent="The Miz",
             stip="Falls Count Anywhere; the Best in the World run"),
    ],
    signature_count_word="four",
    signature_lead=("The four nights people mean when they say Shane O&rsquo;Mac. No star rating was "
                    "confirmed in an opened source, so the cards show a dash."),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "European"),
            ("1&times;", "Hardcore"),
            ("1&times;", "SmackDown Tag"),
        ],
        lead=("Three championships and a tournament, spread across twenty years. He retired the "
              "first one himself."),
        rows=[
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="Won from X-Pac on Raw is War, February 15, 1999 &middot; retained at "
                     "WrestleMania XV, March 28 &middot; retired by Shane on Sunday Night Heat, "
                     "April 4, 1999; Mideon later revived it"),
            dict(ic="HC", name="WWF Hardcore Championship", count="1",
                 sub="Won from Steve Blackman on Raw is War, August 21, 2000, with Edge and "
                     "Christian&rsquo;s help &middot; lost back to Blackman at SummerSlam, August 27"),
            dict(ic="T", name="WWE SmackDown Tag Team Championship", count="1",
                 sub="With The Miz &middot; won at the Royal Rumble, January 27, 2019 &middot; lost "
                     "to The Usos at Elimination Chamber, February 17, 2019"),
            dict(ic="WC", name="WWE World Cup", count="1",
                 sub="Crown Jewel, November 2, 2018 &middot; replaced The Miz in the final and beat "
                     "Dolph Ziggler in under three minutes"),
            dict(ic="PWI", name="Pro Wrestling Illustrated awards", count="2",
                 sub="Rookie of the Year 1999 (he declined it) &middot; Feud of the Year 2001, vs "
                     "Vince McMahon"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He usually ran the group rather than joined it.",
        cards=[
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Corporation &amp; the Corporate Ministry",
                 members="Vince and Shane McMahon, The Rock, Big Boss Man, Ken Shamrock, Test, Kane, Chyna, Triple H",
                 desc="Shane joined his father's heel group at Survivor Series on November 15, 1998. "
                      "In 1999 it merged with The Undertaker's Ministry, with Shane fronting it."),
            dict(era="WWF &middot; 1999&ndash;2000",
                 name="The Mean Street Posse",
                 members="Shane McMahon's corner men",
                 desc="They helped him keep the European title at WrestleMania XV and backed him "
                      "through the 1999 run."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="Shane (WCW), Stephanie (ECW), Booker T and other WCW and ECW talent",
                 desc="The Invasion storyline built on his on-air WCW &ldquo;purchase.&rdquo; It lost "
                      "the winner-take-all match at Survivor Series on November 18, 2001."),
            dict(era="WWE &middot; 2018&ndash;2019",
                 name="Shane McMahon &amp; The Miz",
                 members="Shane McMahon, The Miz",
                 desc="Formed after the World Cup. They won the SmackDown tag titles at the 2019 "
                      "Royal Rumble and lost them to The Usos three weeks later. The two "
                      "then feuded."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name the whole way, plus the one he used with a whistle.",
        cards=[
            dict(mono="SS", era="WWF &middot; 1988&ndash;1990s", name="Shane Stevens, referee",
                 desc="Refereed the first Royal Rumble on January 24, 1988. First person to walk "
                      "out at WrestleMania VI. A backstage official by WrestleMania VIII."),
            dict(mono="BS", era="WWF &middot; 1998&ndash;2000", name="The boss's son",
                 desc="Signed Steve Austin, then joined The Corporation. European champion, "
                      "Mean Street Posse, the Test feud."),
            dict(mono="$", era="WWF &middot; 2001", name="Here Comes the Money",
                 desc="The babyface son who beat his father at WrestleMania X-Seven, then the "
                      "WCW owner of the Invasion. His theme debuted at Backlash, April 29, 2001."),
            dict(mono="LF", era="WWE &middot; 2003&ndash;2009", name="The part-time daredevil",
                 desc="Falls Count Anywhere with Bischoff, Last Man Standing and an ambulance with "
                      "Kane, Hell in a Cell with DX."),
            dict(mono="EX", era="2010&ndash;2016", name="The executive",
                 desc="CEO of China Broadband and YOU On Demand after leaving WWE. Off television "
                      "for nearly seven years."),
            dict(mono="C", era="WWE &middot; 2016&ndash;2019", name="The commissioner",
                 desc="Back on Raw on February 22, 2016, then SmackDown commissioner with Daniel "
                      "Bryan as general manager."),
            dict(mono="BW", era="WWE &middot; 2019", name="Best in the World",
                 desc="The self-crowned heel after the 2018 World Cup. Feuds with The Miz, Roman "
                      "Reigns and Kevin Owens."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Warehouse, referee shirt, boardroom, Hell in a Cell.",
        rows=[
            dict(year="1985", title="Warehouse at 15",
                 desc="Starts in the WWF warehouse filling merchandise orders."),
            dict(year="1988", title="Referees the first Royal Rumble",
                 desc="Works as Shane Stevens on January 24, 1988."),
            dict(year="1993", title="Boston University",
                 desc="Graduates with a communications degree."),
            dict(year="1997", title="WWF.com",
                 desc="Helps launch the company's website."),
            dict(year="1998", title="Joins The Corporation",
                 desc="Signs Steve Austin against his father, then turns heel at Survivor Series "
                      "on November 15."),
            dict(year="1999", title="European champion",
                 desc="Beats X-Pac on February 15, keeps the title at WrestleMania XV and retires "
                      "it in April. Loses to Test at SummerSlam."),
            dict(year="2000", title="Hardcore champion",
                 desc="Beats Big Show at Judgment Day. Wins the Hardcore title August 21 and loses "
                      "it at SummerSlam six days later."),
            dict(year="2001", title="Vince, WCW, Angle, the Alliance",
                 desc="On-air WCW purchase March 26; beats Vince at WrestleMania X-Seven April 1; "
                      "loses to Kurt Angle at King of the Ring June 24; the Alliance loses at "
                      "Survivor Series November 18."),
            dict(year="2003", title="Bischoff and Kane",
                 desc="Beats Eric Bischoff at SummerSlam, then loses Last Man Standing and Ambulance "
                      "matches to Kane."),
            dict(year="2006", title="The McMahons vs DX",
                 desc="Street fight win over Shawn Michaels in March, tag win at Backlash, Hell in "
                      "a Cell loss at Unforgiven in September."),
            dict(year="2007", title="Battle of the Billionaires",
                 desc="Involved at WrestleMania 23; helps Vince take the ECW title from Bobby "
                      "Lashley at Backlash."),
            dict(year="2009", title="Leaves WWE",
                 desc="Loses to Randy Orton at No Way Out; announces his departure October 1, "
                      "effective January 1, 2010."),
            dict(year="2010", title="China Broadband",
                 desc="Becomes CEO of the company later named YOU On Demand."),
            dict(year="2016", title="Return and the Cell",
                 desc="Returns on Raw February 22; loses to The Undertaker in Hell in a Cell at "
                      "WrestleMania 32 on April 3; becomes SmackDown commissioner."),
            dict(year="2017", title="Styles and Owens",
                 desc="Loses to AJ Styles at WrestleMania 33 and to Kevin Owens inside the Cell in "
                      "October. Survives a helicopter crash on July 19."),
            dict(year="2018", title="World Cup winner",
                 desc="Teams with Daniel Bryan at WrestleMania 34; wins the World Cup at Crown "
                      "Jewel on November 2."),
            dict(year="2019", title="Best in the World",
                 desc="Tag champion with The Miz, then beats him at WrestleMania 35. Beats Roman "
                      "Reigns, loses to Kevin Owens twice and is fired on October 4."),
            dict(year="2020", title="Raw Underground",
                 desc="Hosts the segment from August 3 until it ends after September 21."),
            dict(year="2021", title="Cage match",
                 desc="Loses to Braun Strowman inside a cage at WrestleMania 37 on April 10. Becomes "
                      "executive chairman of the YOU On Demand successor company."),
            dict(year="2022", title="Released",
                 desc="Eliminated by Brock Lesnar in the final three of the Royal Rumble on January "
                      "29; released on February 2."),
            dict(year="2023", title="The torn quad",
                 desc="Surprise WrestleMania 39 match with The Miz on April 2 ends in injury; Snoop "
                      "Dogg takes the pin."),
            dict(year="2024", title="Off contract, meets Tony Khan",
                 desc="Reported no longer under WWE contract in June; meets AEW's owner in July. "
                      "No deal announced."),
            dict(year="2026", title="Still outside WWE",
                 desc="Fightful Select reports on May 8 that he has not been added back to WWE's "
                      "active roster. No return found as of November 9."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Family first, then everyone who could catch him.",
        cards=[
            dict(name="Vince McMahon",
                 desc="His father and his most famous opponent. Shane signed Austin to spite him in "
                      "1998, beat him in a street fight at WrestleMania X-Seven, teamed with him "
                      "against DX in 2006, and fought him for control of Raw in 2016."),
            dict(name="Kurt Angle",
                 desc="King of the Ring, June 24, 2001: a 25:58 street fight. The glass would not "
                      "break, and Shane kept landing on his head before Angle won with a top-rope "
                      "Angle Slam."),
            dict(name="The Undertaker",
                 desc="Hell in a Cell at WrestleMania 32, 30:05, with the Leap of Faith off the top "
                      "of the Cell. They met again in a No Holds Barred tag at Extreme Rules 2019."),
            dict(name="Kane",
                 desc="The 2003 feud: a Last Man Standing loss at Unforgiven and an Ambulance match "
                      "loss at Survivor Series. The Wrestling Observer named it the worst feud of "
                      "2003."),
            dict(name="Shawn Michaels",
                 desc="2006: Shane eliminated him from the Royal Rumble, beat him in a street fight "
                      "with a Sharpshooter, and lost to DX inside the Cell at Unforgiven."),
            dict(name="Kevin Owens",
                 desc="Four meetings from 2017 to 2019, ending with the SmackDown 20th anniversary "
                      "ladder match that got Shane fired."),
            dict(name="The Miz",
                 desc="Tag champions, then enemies: Falls Count Anywhere at WrestleMania 35, a cage "
                      "at Money in the Bank, and the WrestleMania 39 segment where Shane tore his "
                      "quad."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Business",
        lead="Part of his career happened in boardrooms, and part of it on camera outside the ring.",
        rows=[
            dict(when="1997", title="WWF.com", kind="Digital",
                 desc="He helped launch the company's website."),
            dict(when="1999", title="Beyond the Mat", kind="Film",
                 desc="Appears in the wrestling documentary."),
            dict(when="2002", title="Rollerball", kind="Film",
                 desc="A cameo."),
            dict(when="2010&ndash;25", title="China Broadband, YOU On Demand, Ideanomics", kind="Business",
                 desc="CEO, then vice chairman, then executive chairman until his 2025 resignation."),
            dict(when="2019", title="NCIS: Los Angeles", kind="TV",
                 desc="Two episodes as Steve Evans."),
            dict(when="2020", title="Raw Underground", kind="TV",
                 desc="Host of the Raw segment, August 3 to September 21."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="Voice work in WWF Attitude, then playable in several WWE 2K titles, "
                      "SuperCard, Champions and Mayhem."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("30:05", "Cell match at WrestleMania 32"),
            ("25:58", "Street fight with Angle"),
            ("14:11", "Street fight with Vince"),
        ],
        rows=[
            dict(name="Refereed the first Royal Rumble",
                 sub="January 24, 1988, as Shane Stevens."),
            dict(name="First person out at WrestleMania VI",
                 sub="April 1, 1990, Toronto."),
            dict(name="Beat his father at WrestleMania",
                 sub="WrestleMania X-Seven, April 1, 2001, before 67,925 in the Astrodome. PWI Feud "
                     "of the Year."),
            dict(name="Leap of Faith off the Hell in a Cell",
                 sub="WrestleMania 32, April 3, 2016, AT&amp;T Stadium. Undertaker moved and Shane "
                     "went through the broadcast table."),
            dict(name="2018 WWE World Cup winner",
                 sub="Beat Dolph Ziggler in under three minutes at Crown Jewel, November 2, 2018."),
            dict(name="Turned down a PWI award",
                 sub="Named Rookie of the Year in 1999 and declined it."),
            dict(name="Ran a public company",
                 sub="CEO of China Broadband from 2010, later executive chairman of Ideanomics."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The "
                  "Wrestling Observer twice named his feuds the worst of the year (2003, 2006), "
                  "which is part of the record too."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="WrestleMania 37 result", href="https://wwe.com/shows/wrestlemania/wrestlemania-37/braun-strowman-vs-shane-mcmahon-results"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Shane_McMahon"),
        dict(k="Wikipedia", v="WrestleMania X-Seven", href="https://en.wikipedia.org/wiki/WrestleMania_X-Seven"),
        dict(k="Wikipedia", v="WrestleMania 32", href="https://en.wikipedia.org/wiki/WrestleMania_32"),
        dict(k="Wikipedia", v="King of the Ring 2001", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(2001)"),
        dict(k="Sports Illustrated", v="WrestleMania 39 torn quad, April 3, 2023",
             href="https://www.si.com/wrestling/2023/04/03/shane-mcmahon-injury-status-real-torn-quad-wrestlemania-39"),
        dict(k="WBRC", v="Tony Khan meeting statement, August 2, 2024",
             href="https://www.wbrc.com/2024/08/02/shane-mcmahon-meets-with-aew-owner-tony-khan-arlington-texas-issues-statement"),
        dict(k="WrestleZone", v="Roster-page fact check, May 8, 2026",
             href="https://www.wrestlezone.com/news/1637750-fact-check-shane-mcmahon-wwe-return-rumors"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/shane-mcmahon.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Shane McMahon really buy WCW?",
            a="No. The WWF bought WCW, and the deal was announced on March 23, 2001. On March 26, "
              "during the Raw simulcast with the last WCW Monday Nitro, Shane said from the Nitro "
              "venue that the contract read &ldquo;Shane McMahon.&rdquo; It was a storyline that "
              "led to the Invasion and The Alliance.",
            q_ld="Did Shane McMahon really buy WCW?",
            a_ld="No. The WWF purchased WCW, announced on March 23, 2001. Shane McMahon's claim on "
                 "the March 26, 2001 Raw and WCW Monday Nitro simulcast that the contract carried "
                 "his name was a storyline that set up the 2001 Invasion angle."),
        dict(
            q="Who won Shane vs Vince McMahon at WrestleMania X-Seven?",
            a="Shane, in a street fight lasting 14:11 on April 1, 2001 in Houston. Mick Foley "
              "refereed. Linda McMahon rose from a wheelchair to low-blow Vince, and Shane won with "
              "a Coast to Coast dropkick into a trash can.",
            q_ld="Who won Shane McMahon vs Vince McMahon at WrestleMania X-Seven?",
            a_ld="Shane McMahon beat Vince McMahon in a street fight at WrestleMania X-Seven on "
                 "April 1, 2001 at the Reliant Astrodome in Houston. The match lasted 14:11 and "
                 "Mick Foley was the special referee."),
        dict(
            q="What happened in Shane McMahon vs The Undertaker at WrestleMania 32?",
            a="The Undertaker won the Hell in a Cell match in 30:05 on April 3, 2016. Control of "
              "Raw was at stake for Shane. He climbed the Cell and dove with the Leap of Faith, "
              "The Undertaker moved, and Shane crashed through a broadcast table. A Tombstone "
              "finished it and Shane left on a stretcher.",
            q_ld="Who won Shane McMahon vs The Undertaker at WrestleMania 32?",
            a_ld="The Undertaker beat Shane McMahon in a Hell in a Cell match at WrestleMania 32 on "
                 "April 3, 2016 in Arlington, Texas, in 30:05. McMahon missed a dive from the top of "
                 "the cell and went through a broadcast table."),
        dict(
            q="What happened in Shane McMahon vs Kurt Angle at King of the Ring 2001?",
            a="Angle won a 25:58 street fight on June 24, 2001 in East Rutherford, New Jersey. "
              "Angle tried several times to throw Shane through a glass panel, and each failed "
              "attempt dropped Shane on his head and neck. Angle won with an Angle Slam from the "
              "top rope.",
            q_ld="Who won Shane McMahon vs Kurt Angle at King of the Ring 2001?",
            a_ld="Kurt Angle beat Shane McMahon in a street fight at King of the Ring on June 24, "
                 "2001, in 25:58, with an Angle Slam from the top rope."),
        dict(
            q="How did Shane McMahon get hurt at WrestleMania 39?",
            a="He returned unannounced on Night 2, April 2, 2023, for an impromptu match with The "
              "Miz that Snoop Dogg set up. His left leg gave out after a leapfrog a few minutes in. "
              "Triple H announced a torn quad. Snoop Dogg knocked out The Miz and pinned him with "
              "the People's Elbow.",
            q_ld="How did Shane McMahon get injured at WrestleMania 39?",
            a_ld="Shane McMahon tore his quad minutes into an impromptu match with The Miz on Night "
                 "2 of WrestleMania 39, April 2, 2023. Snoop Dogg then pinned The Miz."),
        dict(
            q="Is Shane McMahon in AEW?",
            a="No. He met AEW owner Tony Khan at an airport in Arlington, Texas in late July 2024 "
              "and called it &ldquo;a great meeting.&rdquo; Neither side announced a deal, and he "
              "has not appeared for AEW as of November 9, 2026.",
            q_ld="Has Shane McMahon joined AEW?",
            a_ld="No. Shane McMahon met AEW owner Tony Khan in July 2024 and described the meeting "
                 "as friendly, but no deal was announced and he had not appeared for AEW as of "
                 "November 9, 2026."),
        dict(
            q="Is Shane McMahon still with WWE?",
            a="No. WWE released him on February 2, 2022, he was reported off contract in June 2024, "
              "and Fightful Select reported on May 8, 2026 that he had not been added back to the "
              "active roster. His last match was at WrestleMania 39 on April 2, 2023.",
            q_ld="Is Shane McMahon still with WWE in 2026?",
            a_ld="No. Shane McMahon was released by WWE on February 2, 2022. As of November 9, 2026 "
                 "no return had been reported; Fightful Select said on May 8, 2026 that he had not "
                 "been moved to WWE's active roster."),
        dict(
            q="What championships has Shane McMahon won?",
            a="The WWF European Championship (1999), the WWF Hardcore Championship (2000) and the "
              "SmackDown Tag Team Championship with The Miz (2019). He also won the 2018 WWE World "
              "Cup. He never held a world title.",
            q_ld="What championships has Shane McMahon won?",
            a_ld="Shane McMahon won the WWF European Championship in 1999, the WWF Hardcore "
                 "Championship in 2000, and the WWE SmackDown Tag Team Championship with The Miz "
                 "in 2019, plus the 2018 WWE World Cup."),
        dict(
            q="What did Shane McMahon do after leaving WWE in 2009?",
            a="He became CEO of China Broadband in 2010, later YOU On Demand, then served as vice "
              "chairman and, from 2021, executive chairman of the company that became Ideanomics. "
              "He resigned in 2025 after its bankruptcy. Before leaving he was WWE's Executive "
              "Vice President of Global Media.",
            q_ld="What did Shane McMahon do after leaving WWE in 2009?",
            a_ld="Shane McMahon became CEO of China Broadband in 2010, later renamed YOU On Demand, "
                 "and later served as executive chairman of its successor, Ideanomics, until "
                 "resigning in 2025."),
        dict(
            q="Why did Shane McMahon call himself the Best in the World?",
            a="It was his 2019 heel character, launched after he won the WWE World Cup at Crown "
              "Jewel in November 2018 as The Miz's replacement. He used it through feuds with The "
              "Miz, Roman Reigns and Kevin Owens.",
            q_ld="Why did Shane McMahon call himself the Best in the World?",
            a_ld="Shane McMahon proclaimed himself the Best in the World in 2019 as a heel, after "
                 "winning the 2018 WWE World Cup at Crown Jewel."),
        dict(
            q="Is Shane McMahon in the WWE Hall of Fame?",
            a="No. His sister Stephanie was inducted on April 17, 2026 in Las Vegas. Shane has not "
              "been inducted.",
            q_ld="Is Shane McMahon in the WWE Hall of Fame?",
            a_ld="No. As of November 9, 2026 Shane McMahon has not been inducted into the WWE Hall "
                 "of Fame. His sister Stephanie McMahon was inducted in the Class of 2026."),
        dict(
            q="What are Shane McMahon's signature moves?",
            a="The Coast to Coast, a dropkick from the top rope across the ring, often into a trash "
              "can held to the opponent's face, and the Leap of Faith, a diving elbow drop from "
              "something high. He modeled his punches on Muhammad Ali.",
            q_ld="What are Shane McMahon's signature moves?",
            a_ld="Shane McMahon's signature moves are the Coast to Coast, a top-rope dropkick across "
                 "the ring, and the Leap of Faith, a diving elbow drop from a high point."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Shane Brandon McMahon"),
        dict(label="Born", value="January 15, 1970", sub="Gaithersburg, Maryland &middot; age 56"),
        dict(label="Billed from", value="Greenwich, Connecticut", sub="also New York City"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm &middot; as billed"),
        dict(label="Weight", value="230 lb", sub="104 kg &middot; as billed"),
        dict(label="Trained by", value="Tom Prichard &middot; Al Snow &middot; Phil Nurse",
             sub="also Sgt. Slaughter, Randy Savage; BJJ with Renzo Gracie"),
        dict(label="Debut", value="1988", sub="as referee Shane Stevens, Royal Rumble, January 24"),
        dict(label="Last match", value="April 2, 2023", sub="WrestleMania 39, torn quad"),
        dict(label="Signature", value="Coast to Coast", sub="and the Leap of Faith"),
        dict(label="Theme", value="Here Comes the Money", sub="since Backlash, April 29, 2001"),
        dict(label="Family", value="Son of Vince &amp; Linda McMahon", sub="brother of Stephanie McMahon"),
        dict(label="Also known as", value="Shane O&rsquo;Mac &middot; Shane Stevens &middot; Best in the World"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1970-01-15",
    bornplace="Gaithersburg, Maryland, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=104,
    ld=dict(
        alternateName=["Shane O'Mac", "Shane Stevens", "Shane Brandon McMahon"],
        award=["WWF European Championship (1 reign, 1999)",
               "WWF Hardcore Championship (1 reign, 2000)",
               "WWE SmackDown Tag Team Championship (1 reign, with The Miz, 2019)",
               "WWE World Cup (2018)",
               "PWI Feud of the Year (2001, vs Vince McMahon)"],
        knowsAbout=["Professional wrestling", "WWE", "Media executive", "Television distribution"],
        description="Shane McMahon is an American professional wrestler and businessman, the son "
                    "of WWE founder Vince McMahon and Linda McMahon. He refereed the first Royal "
                    "Rumble in 1988, won the WWF European and Hardcore Championships, beat his "
                    "father at WrestleMania X-Seven in 2001, led The Alliance in the 2001 Invasion "
                    "storyline, and lost a Hell in a Cell match to The Undertaker at WrestleMania 32 "
                    "in 2016. He was WWE's Executive Vice President of Global Media and later CEO of "
                    "China Broadband and YOU On Demand. WWE released him in 2022.",
        sameAs=["https://en.wikipedia.org/wiki/Shane_McMahon"],
    ),
)
