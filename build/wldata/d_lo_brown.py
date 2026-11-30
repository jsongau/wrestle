# -*- coding: utf-8 -*-
"""D'Lo Brown (Accie Julius Connor) - dossier data.

Compiled November 30, 2026, from data/d-lo-brown.md (every fact there carries a
URL). New page, nothing harvested. His last recorded match was October 7, 2023,
for Border City Wrestling. He left Impact Wrestling in September 2022 after
stints as producer, color commentator and talent relations. The "now" fields
say that and nothing more: on 2026-11-30 searches found a February 2026 podcast
interview and no match, contract or WWE role.

Deliberate omissions:
  * No career win-loss total. None was verified. record.total is the row count.
  * No Signature section. No sourced star rating for any of his matches.
  * No walk-out band. Entrance theme title and credits were not confirmed.
  * No social links. No official account verified.
  * Undated or result-less bouts stay in prose: the 1994 WWF enhancement match
    against Earthquake, the 1995 SMW Gangstas matches (month only), the 2009 ROH
    debut loss to Nigel McGuinness, the 2014 tag win with Bull Buchanan
    (promotion not named), and the July 13, 2007 tag with The Godfather.
  * The October 5, 1999 SmackDown taping where Droz was badly hurt is stated once,
    plainly, in the career section. It is not a record row.
  * The brief said "later producer". The verified producer and agent roles are
    TNA (2009) and Impact (2019-2022). No WWE producer job was found.
  * The Nation of Domination faction page was not on disk at build time, so the
    faction card is unlinked (cards take no href); the overview links
    /factions/nation-of-domination/, which was on disk at final build.
"""

ROWS = [
    # ---- WWF, the Nation
    dict(result="W", date="1997-04-26", promo="WWF", type="tag", landmark=True,
         event="Shotgun Saturday Night", opponent="Aldo Montoya, Steve Corino & Freddie Joe Floyd",
         stip="With Crush and Savio Vega, first televised Nation match", title=""),
    dict(result="W", date="1997-05-26", promo="WWF",
         event="Raw Is War", opponent="Bob Holly",
         stip="His first Raw match, against Spark Plugg", title=""),
    dict(result="L", date="1998-01-18", promo="WWF",
         event="Royal Rumble 1998", opponent="The 1998 Rumble field",
         stip="Eliminated by Faarooq", title=""),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV", opponent="Tag team battle royal field",
         stip="With Mark Henry", title=""),
    dict(result="W", date="1998-07-14", promo="WWF", landmark=True,
         event="Raw, Binghamton (aired July 20)", opponent="Triple H",
         stip="Title change, first of four European reigns", title="WWF European Championship"),
    dict(result="W", date="1998-07-26", promo="WWF",
         event="Fully Loaded 1998", opponent="X-Pac",
         stip="Singles", title=""),
    dict(result="L", date="1998-09-15", promo="WWF",
         event="Raw, Sacramento (aired September 21)", opponent="X-Pac",
         stip="Title change", title="WWF European Championship"),
    dict(result="W", date="1998-09-29", promo="WWF",
         event="Raw, East Lansing (aired October 5)", opponent="X-Pac",
         stip="Title change, second reign", title="WWF European Championship"),
    dict(result="L", date="1998-10-18", promo="WWF",
         event="Judgment Day 1998, Rosemont", opponent="X-Pac",
         stip="Title change", title="WWF European Championship"),
    dict(result="L", date="1999-03-28", promo="WWF", type="tag", landmark=True,
         event="WrestleMania XV", opponent="Owen Hart & Jeff Jarrett",
         stip="With Test, title match", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-05-23", promo="WWF", type="tag",
         event="Over the Edge 1999", opponent="Kane & X-Pac",
         stip="With Mark Henry, title match", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-07-25", promo="WWF",
         event="Fully Loaded 1999, Buffalo", opponent="Mideon",
         stip="Title change, third reign", title="WWF European Championship"),
    dict(result="W", date="1999-07-27", promo="WWF", landmark=True,
         event="Raw, Columbus", opponent="Jeff Jarrett",
         stip="Winner take all, holds both titles at once",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-08-22", promo="WWF", landmark=True,
         event="SummerSlam 1999, Minneapolis", opponent="Jeff Jarrett",
         stip="Loses both belts; Mark Henry turns on him",
         title="WWF Intercontinental and European Championships"),
    dict(result="W", date="1999-09-26", promo="WWF", landmark=True,
         event="Unforgiven 1999, Charlotte", opponent="Mark Henry",
         stip="Title change, fourth reign", title="WWF European Championship"),
    dict(result="L", date="1999-10-26", promo="WWF",
         event="SmackDown taping, Springfield (aired October 28)", opponent="The British Bulldog",
         stip="Title change", title="WWF European Championship"),
    dict(result="L", date="1999-12-12", promo="WWF", type="multi",
         event="Armageddon 1999", opponent="The British Bulldog & Val Venis",
         stip="Triple threat, Val Venis won", title="WWF European Championship"),
    # ---- WWE, 2002-2003
    dict(result="L", date="2002-04-28", promo="WWE",
         event="Sunday Night Heat", opponent="Eddie Guerrero",
         stip="TV return", title=""),
    dict(result="L", date="2002-10-21", promo="WWE",
         event="Raw", opponent="Test",
         stip="Stacy Keibler as referee", title=""),
    dict(result="L", date="2003-02-10", promo="WWE",
         event="Raw", opponent="Booker T",
         stip="Four days before his release", title=""),
    # ---- NWA TNA
    dict(result="W", date="2003-03-19", promo="TNA", type="tag",
         event="NWA TNA weekly PPV", opponent="Erik Watts, Brian Lawler & David Flair",
         stip="With Dusty Rhodes and Jeff Jarrett", title=""),
    dict(result="L", date="2003-04-02", promo="TNA",
         event="NWA TNA weekly PPV", opponent="Jeff Jarrett",
         stip="Title match", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2004-04-14", promo="TNA", type="tag", landmark=True,
         event="NWA TNA weekly PPV", opponent="Kid Kash & Dallas",
         stip="With Gran Apolo, title change", title="NWA World Tag Team Championship"),
    # ---- WWE return, ROH, indies
    dict(result="W", date="2008-07-21", promo="WWE", landmark=True,
         event="Raw", opponent="Santino Marella",
         stip="WWE return after re-signing", title=""),
    dict(result="W", date="2009-03-21", promo="ROH",
         event="ROH 7th Anniversary Show", opponent="Jay Briscoe",
         stip="Singles", title=""),
    dict(result="W", date="2010-06-12", promo="IND",
         event="TCW, Pine Bluff, Arkansas", opponent="Mr. Anderson",
         stip="His last match before a three-year break", title=""),
    # ---- TNA, Aces & Eights
    dict(result="L", date="2013-05-02", promo="TNA", landmark=True,
         event="Impact Wrestling", opponent="Kurt Angle",
         stip="I Quit match, as Aces & Eights Vice President", title=""),
    # ---- later indies
    dict(result="L", date="2017-07-29", promo="IND",
         event="XICW Bodyslams Childhood Cancer", opponent="Sabu",
         stip="Singles", title=""),
    dict(result="W", date="2018-10-27", promo="IND",
         event="HLW, Fort Wayne, Indiana", opponent="Dru Skillz",
         stip="For the vacant title", title="HLW Legends Title"),
    dict(result="L", date="2019-04-20", promo="IND",
         event="HLW", opponent="Tracy Smothers",
         stip="Title change", title="HLW Legends Title"),
    dict(result="W", date="2023-10-07", promo="IND", type="tag", landmark=True,
         event="Border City Wrestling", opponent="Johnny Swinger, N8 Mattson & Tyler Tirva",
         stip="With Scott D'Amore and Tommy Dreamer, his last recorded match", title=""),
]

DATA = dict(
    slug="d-lo-brown",
    name="D'Lo Brown",
    realname="Accie Julius Connor",
    epithet="The Nation · Eurocontinental",
    hook="Record, Titles & Two Belts at Once",
    art="d-lo-brown",

    meta_desc=("D'Lo Brown (Accie Connor): Nation of Domination member, four-time WWF "
               "European Champion, 1999 Intercontinental Champion holding both belts at once, "
               "NWA tag champion in TNA, GHC tag champion in NOAH, Aces & Eights. Full "
               "sourced record."),
    og_desc=("The CPA who joined the Nation, traded the European title with X-Pac, held the "
             "European and Intercontinental belts together in 1999, and later ran Aces & "
             "Eights. All sourced."),
    tw_desc="D'Lo Brown: the Nation, four European reigns, both belts in 1999, TNA and NOAH tag gold.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1994",
    height_imp="6&#8242;3&#8243;",
    weight_lb="268",
    vitals_tagline="Two belts at once",
    support_note="Merch &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="IC", title="Intercontinental lineage", sub="Wrestle Lore title page",
             tag="Visit", href="/titles/intercontinental-championship/"),
        dict(ic="POD", title="The Fade Route, Feb 2026", sub="Podcast interview",
             tag="Listen", href="https://faderoutewithdandz.podbean.com/e/the-in-route-with-dlo-brown"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="European Champion &times;4 &middot; Intercontinental Champion 1999 &middot; Nation of Domination",
    hero_tag="Burlington, New Jersey &middot; <em>SMW &middot; WWF &middot; TNA &middot; NOAH &middot; 1994&ndash;2023</em>",
    now_label="NOW",
    now_bold="Retired from regular matches",
    now_tail=(" &middot; last recorded match October 7, 2023; left Impact in 2022 after work as "
              "producer, commentator and talent relations; no 2026 match or role found"),
    hstats=[
        dict(value="4", x=True,  label="European Titles"),
        dict(value="1", x=True,  label="Intercontinental Title"),
        dict(value="1", x=True,  label="NWA World Tag Title"),
        dict(value="1", x=True,  label="GHC Tag Title"),
    ],
    ghost_link="From accountant to the Nation to two belts at once",
    vlabel="Est. 1994 &middot; Burlington, New Jersey",
    mono="DLO",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>D'Lo Brown</b> is Accie Julius Connor, born in Burlington, New Jersey, on October 22, "
        "1973. He earned an accounting degree at the University of Maine, played on the football "
        "team, and worked as a Certified Public Accountant before he wrestled. Al Snow and Larry "
        "Sharpe trained him, and he debuted in 1994. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">CPA</span>'
        '<span class="pull-cap">his job before wrestling, with a University of Maine accounting degree</span></span>'
        "In Smoky Mountain Wrestling he became &ldquo;Downtown&rdquo; D'Lo Brown, head of security "
        "for the Gangstas, Mustapha Saed and New Jack.",

        "The WWF brought him back in April 1997 as a member of Faarooq's "
        '<a href="/factions/nation-of-domination/">Nation of Domination</a>. '
        "After King of the Ring 1997 Faarooq fired everyone in the group except him. He stayed "
        "when The Rock took over in 1998 and later teamed with Mark Henry. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">WWF European Championship reigns, 1998&ndash;1999</span></span>'
        "He won the WWF European Championship four times between July 1998 and September 1999. "
        "Three of those title changes came against X-Pac in 1998.",

        "On July 27, 1999, on Raw in Columbus, he beat Jeff Jarrett in a winner-take-all match and "
        "held the European and Intercontinental titles together. Jarrett took both back at "
        "SummerSlam on August 22, the night Mark Henry turned on him. D'Lo beat Henry for the "
        "European title at Unforgiven that September. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7.27.99</span>'
        '<span class="pull-cap">the winner-take-all win over Jeff Jarrett that gave him both belts</span></span>'
        "In 2000 he formed Lo Down with Chaz. WWE released him on February 14, 2003.",

        "One detail gets repeated loosely. His producer career was in TNA and Impact, not WWE. TNA "
        "hired him as a lead agent in September 2009, and Impact brought him back as a producer in "
        "July 2019. He called matches with Matt Striker from January 2021 and then moved to talent "
        "relations. Impact and D'Lo Brown parted ways in September 2022. No WWE producer job was "
        "found in any source.",

        "In between he won the NWA World Tag Team Championship in TNA with Gran Apolo in 2004 and "
        "the GHC Tag Team Championship in NOAH with Barry Buchanan. WWE re-signed him in 2008 and "
        "released him in January 2009. In March 2013 he attacked Kurt Angle on Impact and revealed "
        "himself as Vice President of Aces &amp; Eights. His last recorded match was a six-man win "
        "for Border City Wrestling on October 7, 2023.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WWE", "TNA", "ROH", "IND"],
        promo_labels={"WWF": "WWF", "WWE": "WWE", "TNA": "TNA", "ROH": "ROH", "IND": "Indies"},
        stats=[
            ("4&times;", "European title reigns"),
            ("140",      "Combined European days"),
            ("1&times;", "Intercontinental title"),
            ("26",       "Day IC reign"),
            ("1994",     "Debut"),
            ("2023",     "Last recorded match"),
        ],
        lead=("Thirty-one documented bouts from the Nation's first TV match in 1997 to his last "
              "recorded match in 2023. This is a highlight set, not a career count. No career "
              "win&ndash;loss total is published because none was verified. Bouts without an "
              "exact date or result in a source, such as his 1995 Smoky Mountain matches with the "
              "Gangstas, are told in the career section instead. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4&times;", "WWF European"),
            ("1&times;", "Intercontinental"),
            ("1&times;", "NWA World Tag"),
            ("1&times;", "GHC Tag"),
        ],
        lead=("Five WWF singles reigns, two major tag titles outside WWE, and a run of "
              "independent belts. Reign lengths come from the published title lists unless "
              "marked as computed."),
        rows=[
            dict(ic="EU", name="WWF European Championship", count="4",
                 sub="July 14, 1998, Raw, Binghamton, from Triple H &middot; September 29, 1998, "
                     "Raw, East Lansing, from X-Pac &middot; July 25, 1999, Fully Loaded, Buffalo, "
                     "from Mideon &middot; September 26, 1999, Unforgiven, Charlotte, from Mark "
                     "Henry &middot; 140 combined days, 126 by WWE&rsquo;s count"),
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="Won July 27, 1999, Raw, Columbus, from Jeff Jarrett in a winner-take-all "
                     "match &middot; lost to Jarrett at SummerSlam, August 22, 1999 &middot; 26 "
                     "days, computed"),
            dict(ic="T", name="NWA World Tag Team Championship", count="1",
                 sub="With Gran Apolo in NWA TNA &middot; won April 14, 2004, from Kid Kash and "
                     "Dallas &middot; lost seven days later"),
            dict(ic="G", name="GHC Tag Team Championship", count="1",
                 sub="With Barry Buchanan in Pro Wrestling NOAH, after winning the 2007 title "
                     "tournament &middot; Global Tag League Technique Prize, 2008 and 2009"),
            dict(ic="HLW", name="HLW Legends Title", count="1",
                 sub="Won October 27, 2018, Fort Wayne, over Dru Skillz &middot; lost to Tracy "
                     "Smothers April 20, 2019"),
            dict(ic="IND", name="Independent titles", count="11",
                 sub="NEPW Heavyweight &times;6, CAPW North American &times;2, IWP Heavyweight, "
                     "SCW Florida Southern Heavyweight, UXW Heavyweight, plus the final MXPW "
                     "Heavyweight title and IWA tag gold with Glamour Boy Shane"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups, from Southern security man to biker vice president.",
        cards=[
            dict(era="SMW &middot; 1994&ndash;1995",
                 name="The Gangstas",
                 members="Mustapha Saed, New Jack, \"Downtown\" D'Lo Brown",
                 desc="He was head of security for the team. They lost to the Heavenly Bodies and "
                      "Jim Cornette at Sunday Bloody Sunday II in February 1995."),
            dict(era="WWF &middot; 1997&ndash;1998",
                 name="The Nation of Domination",
                 members="Faarooq, Crush, Savio Vega, The Rock, D'Lo Brown, Kama Mustafa, Mark Henry, Owen Hart",
                 desc="Reintroduced as a Nation recruit in April 1997. Faarooq kept only him after "
                      "King of the Ring 1997. He stayed when The Rock took over in 1998."),
            dict(era="WWF &middot; 2000&ndash;2001",
                 name="Lo Down",
                 members="D'Lo Brown, Chaz, managed by Tiger Ali Singh",
                 desc="Formed in July 2000. They were taken off TV in January 2001 after Singh was "
                      "hurt. He called it the lowest point of his career."),
            dict(era="TNA &middot; 2013",
                 name="Aces & Eights",
                 members="Revealed as Vice President on March 7, 2013",
                 desc="He attacked Kurt Angle to reveal himself, then lost to Angle in an I Quit "
                      "match on May 2. He announced his TNA release that July."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name stuck. These are the others.",
        cards=[
            dict(mono="AA", era="New Jersey &middot; 1994", name="Ace the Animal",
                 desc="His first ring name, on New Jersey shows in 1994. He also worked a WWF "
                      "enhancement match against Earthquake under his real name that year."),
            dict(mono="AC", era="SMW &middot; 1994", name="A.C. Conner",
                 desc="His Smoky Mountain debut name in September 1994, also written A.C. Connor."),
            dict(mono="DB", era="SMW &middot; 1994&ndash;1995", name="\"Downtown\" D'Lo Brown",
                 desc="Renamed in October 1994 as head of security for the Gangstas."),
            dict(mono="DLO", era="WWF &middot; WWE &middot; TNA &middot; 1997&ndash;2023", name="D'Lo Brown",
                 desc="The Nation member, four-time European Champion and Intercontinental "
                      "Champion. Also spelled D-Lo Brown. He kept the name in Japan and TNA."),
            dict(mono="VP", era="TNA &middot; 2013", name="Aces & Eights Vice President",
                 desc="The masked group's second in command, revealed on Impact on March 7, 2013."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Accountant, security man, Nation soldier, double champion, agent, commentator.",
        rows=[
            dict(year="1994", title="Debut",
                 desc="Works as Ace the Animal in New Jersey. Debuts in Smoky Mountain Wrestling in "
                      "September and becomes the Gangstas' head of security in October."),
            dict(year="1995", title="Smoky Mountain",
                 desc="Gangstas losses at Sunday Bloody Sunday II in February and Bluegrass Brawl "
                      "III in April. Last SMW match in October, then a WWF contract."),
            dict(year="1996", title="Developmental",
                 desc="Trains in the Heartland Wrestling Association and spends most of the year in "
                      "Puerto Rico with the WWC."),
            dict(year="1997", title="The Nation",
                 desc="First televised Nation match on April 26. First Raw match on May 26. Faarooq "
                      "fires everyone but him after King of the Ring."),
            dict(year="1998", title="European Champion",
                 desc="The Rock takes over the Nation. Wins the European title July 14 and trades it "
                      "with X-Pac twice by October 18. Teams with Mark Henry."),
            dict(year="1999", title="Two belts at once",
                 desc="Loses a tag title match at WrestleMania XV. Wins the European title July 25 "
                      "and the Intercontinental title July 27. Loses both at SummerSlam. Regains "
                      "the European title at Unforgiven."),
            dict(year="1999", title="October 5",
                 desc="A running powerbomb goes wrong at a SmackDown taping and Darren Drozdov is "
                      "left quadriplegic. The match never aired."),
            dict(year="2000", title="Lo Down",
                 desc="Forms Lo Down with Chaz in July, managed by Tiger Ali Singh."),
            dict(year="2002", title="TV return",
                 desc="Back on Heat April 28 against Eddie Guerrero. Teams with Theodore Long late "
                      "in the year."),
            dict(year="2003", title="To TNA",
                 desc="Released by WWE February 14. Joins NWA TNA in March and challenges Jeff "
                      "Jarrett for the NWA World title on April 2."),
            dict(year="2004", title="Tag champion",
                 desc="Wins the NWA World Tag Team title with Gran Apolo on April 14. Leaves TNA "
                      "that summer."),
            dict(year="2006", title="All Japan",
                 desc="Turns on RO&D on September 17 to join the Voodoo Murders."),
            dict(year="2007", title="NOAH",
                 desc="Wins the GHC Tag Team title tournament with Barry Buchanan."),
            dict(year="2008", title="WWE again",
                 desc="Signs June 5 and beats Santino Marella on Raw July 21."),
            dict(year="2009", title="Agent",
                 desc="Released by WWE January 9. Beats Jay Briscoe at the ROH 7th Anniversary Show "
                      "March 21. Joins TNA as a lead agent in September."),
            dict(year="2013", title="Aces & Eights",
                 desc="Revealed as Vice President March 7. Loses an I Quit match to Kurt Angle May "
                      "2. Leaves TNA in July. Forms Dark Kingdom in All Japan in November."),
            dict(year="2019", title="Impact producer",
                 desc="Loses the HLW Legends Title April 20. Announces a multi-year return to "
                      "Impact as a producer July 3."),
            dict(year="2021", title="Commentary",
                 desc="Joins Impact's announce team with Matt Striker at Hard to Kill."),
            dict(year="2022", title="Exit",
                 desc="Leaves commentary early in the year for talent relations. Reported gone "
                      "from Impact September 6."),
            dict(year="2023", title="Last match",
                 desc="Wins a six-man with Scott D'Amore and Tommy Dreamer for Border City "
                      "Wrestling on October 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he traded belts with, and the ones he stood beside.",
        cards=[
            dict(name="X-Pac", slug="x-pac",
                 desc="Three European title changes in 1998, a Fully Loaded singles match, and the "
                      "Over the Edge 1999 tag title match."),
            dict(name="Jeff Jarrett", slug="jeff-jarrett",
                 desc="The July 27, 1999 winner-take-all win and the SummerSlam loss of both belts. "
                      "Later his TNA partner and NWA title opponent in 2003."),
            dict(name="Mark Henry", slug="mark-henry",
                 desc="Nation brother and tag partner. Turned on him at SummerSlam 1999, then lost "
                      "the European title to him at Unforgiven."),
            dict(name="Ron Simmons", slug="ron-simmons",
                 desc="As Faarooq he brought D'Lo into the Nation and kept him after firing the rest."),
            dict(name="The Rock", slug="the-rock",
                 desc="Took over the Nation in 1998. D'Lo later feuded with him."),
            dict(name="The British Bulldog", slug="british-bulldog",
                 desc="Took the European title from him on October 26, 1999, and kept it in a triple "
                      "threat at Armageddon."),
            dict(name="Kurt Angle", slug="kurt-angle",
                 desc="The Aces & Eights reveal attack and the May 2, 2013 I Quit match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="TV, Commentary &amp; Interviews",
        lead="He trained celebrities, called matches, and now talks about the old days.",
        rows=[
            dict(when="2005", title="Celebrity Wrestling (ITV)", kind="TV",
                 desc="Lead trainer on the British series, from April 2005."),
            dict(when="2021", title="Impact Wrestling commentary", kind="TV",
                 desc="Color commentator with Matt Striker from Hard to Kill in January 2021."),
            dict(when="2022", title="Looking back at Impact", kind="Interview",
                 desc="POST Wrestling, December 13, 2022, on his talent relations and commentary "
                      "roles."),
            dict(when="2026", title="The Fade Route with D and Z", kind="Podcast",
                 desc="Part two of an interview, February 2, 2026, on Liverpool and the Chicago "
                      "Bears."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4", "European reigns"),
            ("2", "WWF belts at once"),
            ("3", "Countries with tag gold"),
        ],
        rows=[
            dict(name="Four-time European Champion",
                 sub="July 1998 to October 1999, 140 combined days by the title list."),
            dict(name="European and Intercontinental at once",
                 sub="July 27 to August 22, 1999. Wikipedia names only Jeff Jarrett, Kurt Angle and "
                     "Rob Van Dam as doing it since."),
            dict(name="Faarooq's last man standing",
                 sub="The only Nation member Faarooq kept after King of the Ring 1997."),
            dict(name="Tag champion in the US, Japan and Puerto Rico",
                 sub="NWA World Tag with Gran Apolo (2004), GHC Tag with Barry Buchanan, IWA tag "
                     "titles with Glamour Boy Shane."),
            dict(name="Ring, booth and office",
                 sub="TNA lead agent (2009), Impact producer (2019), commentator (2021), talent "
                     "relations (2022)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Billed "
                  "height and weight are WWE figures."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/D%27Lo_Brown"),
        dict(k="Wikipedia", v="WWE European Champions list",
             href="https://en.wikipedia.org/wiki/List_of_WWE_European_Champions"),
        dict(k="Wikipedia", v="WWE Intercontinental Champions list",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="WWE.com", v="2008 signing note", href="https://www.wwe.com/inside/news/7254616"),
        dict(k="POST Wrestling", v="D'Lo Brown archive", href="https://www.postwrestling.com/tag/dlo-brown/"),
        dict(k="F4W", v="No longer with Impact (2022)",
             href="https://www.f4wonline.com/news/impact-wrestling/dlo-brown-no-longer-with-impact-wrestling"),
        dict(k="Podbean", v="The Fade Route, February 2, 2026",
             href="https://faderoutewithdandz.podbean.com/e/the-in-route-with-dlo-brown"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/d-lo-brown.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is D'Lo Brown's real name?",
            a="Accie Julius Connor. He was born October 22, 1973, in Burlington, New Jersey.",
            q_ld="What is D'Lo Brown's real name?",
            a_ld="D'Lo Brown's real name is Accie Julius Connor. He was born on October 22, 1973, "
                 "in Burlington, New Jersey."),
        dict(
            q="Was D'Lo Brown really an accountant?",
            a="Yes. He earned an accounting degree at the University of Maine and worked as a "
              "Certified Public Accountant before he started wrestling in 1994.",
            q_ld="Was D'Lo Brown a CPA?",
            a_ld="Yes. D'Lo Brown earned an accounting degree from the University of Maine and was "
                 "a Certified Public Accountant before his wrestling career."),
        dict(
            q="Was D'Lo Brown in the Nation of Domination?",
            a="Yes. He joined Faarooq's Nation in April 1997. After King of the Ring 1997 Faarooq "
              "fired every member except him. He stayed when The Rock took over in 1998.",
            q_ld="Was D'Lo Brown a member of the Nation of Domination?",
            a_ld="Yes. D'Lo Brown joined the Nation of Domination in April 1997 under Faarooq and "
                 "stayed after The Rock took over in 1998."),
        dict(
            q="How many times was D'Lo Brown European Champion?",
            a="Four. He won it July 14, 1998, September 29, 1998, July 25, 1999 and September 26, "
              "1999. The reigns total 140 days, or 126 by WWE's count.",
            q_ld="How many times did D'Lo Brown win the WWF European Championship?",
            a_ld="D'Lo Brown won the WWF European Championship four times, in 1998 and 1999."),
        dict(
            q="Was D'Lo Brown Intercontinental Champion?",
            a="Yes, once. He beat Jeff Jarrett on Raw in Columbus on July 27, 1999, in a "
              "winner-take-all match, and lost to Jarrett at SummerSlam on August 22, 1999.",
            q_ld="When was D'Lo Brown Intercontinental Champion?",
            a_ld="D'Lo Brown won the WWF Intercontinental Championship from Jeff Jarrett on July 27, "
                 "1999, and lost it to Jarrett at SummerSlam on August 22, 1999."),
        dict(
            q="Did D'Lo Brown hold the European and Intercontinental titles at the same time?",
            a="Yes. From July 27 to August 22, 1999, he held both. Jeff Jarrett took both belts from "
              "him at SummerSlam 1999.",
            q_ld="Did D'Lo Brown hold two WWF titles at once?",
            a_ld="Yes. D'Lo Brown held the WWF European and Intercontinental Championships at the "
                 "same time from July 27 to August 22, 1999."),
        dict(
            q="Who was the Vice President of Aces & Eights?",
            a="D'Lo Brown. He attacked Kurt Angle on Impact on March 7, 2013, and revealed himself. "
              "Angle beat him in an I Quit match on May 2, 2013.",
            q_ld="Who was revealed as the Aces & Eights Vice President in TNA?",
            a_ld="D'Lo Brown was revealed as the Vice President of Aces & Eights on Impact Wrestling "
                 "on March 7, 2013."),
        dict(
            q="Did D'Lo Brown work as a producer?",
            a="Yes, in TNA and Impact. TNA hired him as a lead agent in September 2009, and Impact "
              "brought him back as a producer in July 2019. He also called matches from 2021 and "
              "worked in talent relations until September 2022. No WWE producer role was found.",
            q_ld="Was D'Lo Brown a producer in TNA?",
            a_ld="Yes. D'Lo Brown was a TNA lead agent from 2009 and an Impact Wrestling producer "
                 "from 2019, later moving to commentary and talent relations before leaving in 2022."),
        dict(
            q="What titles did D'Lo Brown win outside WWE?",
            a="The NWA World Tag Team Championship in TNA with Gran Apolo in 2004, the GHC Tag Team "
              "Championship in NOAH with Barry Buchanan, IWA tag titles in Puerto Rico, the HLW "
              "Legends Title in 2018, and several independent heavyweight titles.",
            q_ld="What championships did D'Lo Brown win outside WWE?",
            a_ld="Outside WWE, D'Lo Brown won the NWA World Tag Team Championship with Gran Apolo, "
                 "the GHC Tag Team Championship with Barry Buchanan, and several independent titles."),
        dict(
            q="What is D'Lo Brown doing in 2026?",
            a="His last recorded match was October 7, 2023. He left Impact in 2022. In February "
              "2026 he was a podcast guest. No 2026 match, contract or WWE role was found as of "
              "November 30, 2026.",
            q_ld="What is D'Lo Brown doing in 2026?",
            a_ld="As of November 30, 2026, D'Lo Brown has no reported match, contract or WWE role. "
                 "His last recorded match was on October 7, 2023."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Accie Julius Connor"),
        dict(label="Born", value="October 22, 1973", sub="Burlington, New Jersey &middot; age 53"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm, as billed"),
        dict(label="Weight", value="268 lb", sub="122 kg &middot; as billed"),
        dict(label="Billed from", value="Chicago, Illinois"),
        dict(label="College", value="Maine", sub="accounting degree, football"),
        dict(label="Trained by", value="Al Snow &middot; Larry Sharpe"),
        dict(label="Debut", value="1994"),
        dict(label="Finisher", value="Lo Down"),
        dict(label="Last recorded match", value="October 7, 2023", sub="Border City Wrestling six-man"),
        dict(label="Also known as",
             value="D-Lo Brown &middot; Downtown D'Lo Brown &middot; A.C. Conner &middot; Ace the Animal"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-10-22",
    bornplace="Burlington, New Jersey, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=122,
    ld=dict(
        alternateName=["Accie Julius Connor", "Accie Connor", "D-Lo Brown", "Downtown D'Lo Brown",
                       "A.C. Conner", "A.C. Connor", "Ace the Animal"],
        award=["WWF European Championship (4 reigns, 1998-1999)",
               "WWF Intercontinental Championship (1 reign, 1999)",
               "NWA World Tag Team Championship (1 reign, with Gran Apolo, 2004)",
               "GHC Tag Team Championship (1 reign, with Barry Buchanan)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA", "Pro Wrestling NOAH", "Accounting"],
        description="D'Lo Brown is Accie Julius Connor, an American professional wrestler and "
                    "former accountant. A member of the Nation of Domination, he won the WWF "
                    "European Championship four times and held it together with the "
                    "Intercontinental Championship in 1999. He later won tag titles in TNA and "
                    "Pro Wrestling NOAH and worked as a TNA and Impact Wrestling producer and "
                    "commentator.",
        sameAs=["https://en.wikipedia.org/wiki/D%27Lo_Brown"],
    ),
)
