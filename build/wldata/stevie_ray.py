# -*- coding: utf-8 -*-
"""Stevie Ray - dossier data.

Compiled November 16, 2026, FROM data/stevie-ray.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: no 2026 news about Stevie Ray himself turned
up. The newest items are a May 2, 2025 Ringside News recap of why he skipped
WWE and a June 14, 2026 Wrestling Inc. piece where Booker T said WWE approached
Stevie once. His last match was August 12, 2017. Status: retired, WWE Hall of
Famer.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Stevie Ray match was confirmed.
  * No walk-out band: no opened source names Stevie Ray's own entrance theme.
    "Rap Sheet" is credited to Booker T.
  * No finisher line: no source lists one. The slapjack is mentioned in prose.
  * No billed height/weight: WWE.com gives only "about 6 feet 5 inches and
    near 300 pounds," so the rail says "about" and the identity bar shows no
    height. Birthplace not verified, so not printed.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Bash at the Beach 1995 ("retained" per a Harlem Heat summary while the
    title list has Slater and Buck as champions), Clash XXX (no date) and
    Spring Stampede 1997 (stakes unclear) are not rows. WWA 2001-2002 bouts
    have no dates, so they are prose.
  * The 1998 TV title was claimed, not won in a match, so it is in titles and
    career, not a row. The loss to Chris Jericho is a row.
  * "Kane" (his 1993 WCW name) would auto-link to WWE's Kane. In visible prose
    it is written with an invisible U+2060 word joiner inside it so the linker skips it.
  * Chris Benoit: the June 1998 reunion loss is omitted (not career-defining).
"""

KANE = "Ka\u2060ne"  # 1993 name; word joiner keeps the auto-linker off WWE's Kane

ROWS = [
    # ---- GWF (Ebony Experience, with Booker T)
    dict(result="W", date="1992-07-31", promo="GWF", type="tag",
         event="Global Wrestling Federation", opponent="The Goodfellows",
         stip="As the Ebony Experience, with Booker T; first GWF Tag reign", title="GWF Tag Team Championship"),
    dict(result="L", date="1992-10-23", promo="GWF", type="tag",
         event="Global Wrestling Federation", opponent="The Rough Riders",
         stip="Title lost after Booker's knee injury", title="GWF Tag Team Championship"),
    dict(result="L", date="1993-05-07", promo="GWF", type="tag",
         event="Global Wrestling Federation", opponent="The Sicilian Stallions",
         stip="End of the third reign; they left for WCW", title="GWF Tag Team Championship"),
    # ---- WCW
    dict(result="W", date="1993-08-14", promo="WCW", type="tag", landmark=True,
         event="WCW WorldWide", opponent="Dave Hart & Mike Thor",
         stip="First WCW TV win, as Kole and Ka\u2060ne", title=""),
    dict(result="L", date="1993-09-19", promo="WCW", type="tag",
         event="Fall Brawl 1993, Houston", opponent="Team WCW with The Shockmaster",
         stip="WarGames, on Col. Parker and Harley Race's team; Kole submits to The Shockmaster",
         title=""),
    dict(result="W", date="1994-12-08", promo="WCW", type="tag", landmark=True,
         event="Saturday Night taping, Atlanta (aired January 14, 1995)", opponent="Stars and Stripes",
         stip="Reign 1 of 10, 164 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1994-12-27", promo="WCW", type="tag",
         event="Starrcade 1994, Nashville", opponent="The Nasty Boys",
         stip="Disqualification", title=""),
    dict(result="W", date="1995-02-19", promo="WCW", type="tag",
         event="SuperBrawl V, Baltimore", opponent="The Nasty Boys",
         stip="Won by disqualification, titles retained", title="WCW World Tag Team Championship"),
    dict(result="L", date="1995-03-19", promo="WCW", type="tag",
         event="Uncensored 1995, Tupelo", opponent="The Nasty Boys",
         stip="Non-title falls count anywhere", title=""),
    dict(result="W", date="1995-05-03", promo="WCW", type="tag",
         event="WorldWide taping, Orlando (aired June 24, 1995)", opponent="The Nasty Boys",
         stip="Reign 2, 28 days; Blue Bloods interfere", title="WCW World Tag Team Championship"),
    dict(result="L", date="1995-05-21", promo="WCW", type="tag",
         event="Slamboree 1995, St. Petersburg", opponent="The Nasty Boys",
         stip="Reign 1 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1995-06-18", promo="WCW", type="tag",
         event="Great American Bash 1995, Dayton", opponent="Dick Slater & Bunkhouse Buck",
         stip="", title=""),
    dict(result="L", date="1995-06-21", promo="WCW", type="tag",
         event="Saturday Night", opponent="Dick Slater & Bunkhouse Buck",
         stip="Reign 2 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1995-09-17", promo="WCW", type="tag",
         event="Fall Brawl 1995, Asheville", opponent="Dick Slater & Bunkhouse Buck",
         stip="Reign 3, 1 day; the Nasty Boys help", title="WCW World Tag Team Championship"),
    dict(result="L", date="1995-09-18", promo="WCW", type="tag",
         event="Monday Nitro", opponent="The American Males",
         stip="Reign 3 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1995-09-27", promo="WCW", type="tag",
         event="Saturday Night taping, Atlanta (aired October 28, 1995)", opponent="The American Males",
         stip="Reign 4, 117 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-01-22", promo="WCW", type="tag",
         event="Monday Nitro", opponent="Sting & Lex Luger",
         stip="Reign 4 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1996-06-24", promo="WCW", type="tag",
         event="Monday Nitro, Charlotte", opponent="Sting & Lex Luger and The Steiner Brothers",
         stip="Triangle match; reign 5, 30 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-07-24", promo="WCW", type="tag",
         event="House show", opponent="The Steiner Brothers",
         stip="Reign 5 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1996-07-27", promo="WCW", type="tag",
         event="House show, Dayton", opponent="The Steiner Brothers",
         stip="Reign 6, 58 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-09-23", promo="WCW", type="tag",
         event="Monday Nitro", opponent="The Public Enemy",
         stip="Reign 6 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1996-10-01", promo="WCW", type="tag",
         event="Saturday Night taping, Canton (aired October 5, 1996)", opponent="The Public Enemy",
         stip="Reign 7, 26 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-10-27", promo="WCW", type="tag", landmark=True,
         event="Halloween Havoc 1996, Las Vegas", opponent="The Outsiders",
         stip="Reign 7 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1997-03-16", promo="WCW", type="tag",
         event="Uncensored 1997, North Charleston", opponent="The Public Enemy",
         stip="Texas Tornado match", title=""),
    dict(result="W", date="1997-06-15", promo="WCW", type="tag",
         event="Great American Bash 1997, Moline", opponent="The Steiner Brothers",
         stip="Disqualification", title=""),
    dict(result="L", date="1997-09-14", promo="WCW", type="tag",
         event="Fall Brawl 1997, Winston-Salem", opponent="The Steiner Brothers",
         stip="", title=""),
    dict(result="L", date="1998-08-10", promo="WCW", landmark=True,
         event="Monday Nitro, Rapid City", opponent="Chris Jericho",
         stip="Ends his 28-day reign, held by Booker's power of attorney",
         title="WCW World Television Championship"),
    dict(result="L", date="1998-09-13", promo="WCW", type="tag",
         event="Fall Brawl 1998, Winston-Salem", opponent="Team WCW and nWo Wolfpac",
         stip="WarGames, nWo Hollywood with Hollywood Hogan and Bret Hart; Team WCW wins", title=""),
    dict(result="W", date="1999-04-05", promo="WCW",
         event="Monday Nitro", opponent="Horace Hogan, Brian Adams & Vincent",
         stip="Four-man battle royal for leadership of nWo Black and White", title=""),
    dict(result="W", date="1999-08-14", promo="WCW", type="tag", landmark=True,
         event="Road Wild 1999, Sturgis", opponent="Bam Bam Bigelow & Chris Kanyon",
         stip="Reunited; reign 8, 9 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-08-23", promo="WCW", type="tag",
         event="Monday Nitro", opponent="Barry Windham & Kendall Windham",
         stip="The West Texas Rednecks; reign 8 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1999-09-12", promo="WCW", type="tag",
         event="Fall Brawl 1999, Winston-Salem", opponent="Barry Windham & Kendall Windham",
         stip="Reign 9, 36 days", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-10-18", promo="WCW", type="tag",
         event="Monday Nitro", opponent="The Filthy Animals",
         stip="Reign 9 ends", title="WCW World Tag Team Championship"),
    dict(result="W", date="1999-10-24", promo="WCW", type="tag", landmark=True,
         event="Halloween Havoc 1999, Las Vegas", opponent="Konnan & Billy Kidman and Brian Knobbs & Hugh Morrus",
         stip="Triple threat street fight; reign 10, the record", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-10-25", promo="WCW", type="tag",
         event="Monday Nitro", opponent="Konnan & Billy Kidman",
         stip="Reign 10 ends after 1 day", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-01-16", promo="WCW", landmark=True,
         event="Souled Out 2000, Cincinnati", opponent="Booker T",
         stip="Brother vs brother, by disqualification; Big T debuts", title=""),
    dict(result="L", date="2000-03-19", promo="WCW", type="tag",
         event="Uncensored 2000, Miami", opponent="Booker T & Billy Kidman",
         stip="Harlem Heat 2000, with Big T", title=""),
    dict(result="W", date="2000-07-19", promo="WCW", type="tag",
         event="WCW Thunder", opponent="Jeff Jarrett & Rick Steiner",
         stip="Harlem Heat back together for one night, with Booker T", title=""),
    dict(result="L", date="2000-11-27", promo="WCW", landmark=True,
         event="Monday Nitro, Rockford", opponent="Scott Steiner",
         stip="Title vs career; Steiner Recliner; last WCW match",
         title="WCW World Heavyweight Championship"),
    # ---- Independents
    dict(result="W", date="2015-02-21", promo="IND", type="tag", landmark=True,
         event="Reality of Wrestling, The Final Heat", opponent="The Heavenly Bodies",
         stip="With Booker T; vacated March 14, 2015", title="ROW Tag Team Championship"),
    dict(result="W", date="2015-05-16", promo="IND",
         event="WildKat Pro Wrestling", opponent="Shane Taylor",
         stip="", title="WildKat Heavyweight Championship"),
    dict(result="L", date="2015-11-14", promo="IND",
         event="WildKat Pro Wrestling", opponent="Shane Taylor",
         stip="", title="WildKat Heavyweight Championship"),
    dict(result="L", date="2017-08-12", promo="IND", type="tag", landmark=True,
         event="Reality of Wrestling", opponent="Ernest Miller & Ryan Davidson",
         stip="With Abel Andrew Jackson; his last match", title=""),
]

DATA = dict(
    slug="stevie-ray",
    name="Stevie Ray",
    realname="Laslon Huffman",
    epithet="Harlem Heat",
    hook="Ten Tag Titles &amp; Suckas Gots to Know",
    art="stevie-ray",

    meta_desc=("Stevie Ray (Lash Huffman): Booker T's older brother and half of Harlem Heat. "
               "The Ebony Experience in the GWF, Kole and Kane, Sister Sherri, a record 10 WCW "
               "World Tag Team reigns, the nWo, Harlem Heat 2000, WCW Thunder commentary and the "
               "2019 WWE Hall of Fame. Full sourced record."),
    og_desc=("Ten WCW World Tag Team reigns with his brother Booker T, the 1998 power-of-attorney "
             "TV title, nWo Black and White, the Thunder booth and the 2019 Hall of Fame. Sourced."),
    tw_desc="Stevie Ray: the big brother in Harlem Heat, ten-time WCW World Tag Team Champion and Thunder's straight shooter.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    vitals_tagline="Suckas gots to know!",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE Hall of Fame", sub="Harlem Heat, 2019", tag="Read",
             href="https://wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/harlem-heat-recap"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Stevie_Ray_(wrestler)"),
        dict(ic="WA", title="Where Are They Now?", sub="WWE.com, 2015", tag="Read", charity=True,
             href="https://www.wwe.com/classics/wherearetheynow/where-are-they-now-stevie-ray"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="10&times; WCW World Tag Team Champion &middot; WCW TV Champion 1998 &middot; WWE Hall of Fame 2019",
    hero_tag="Houston, Texas &middot; billed from Harlem, New York &middot; <em>WWA &middot; GWF "
             "&middot; WCW &middot; WWA &middot; ROW &middot; 1989&ndash;2017</em>",
    now_label="NOW",
    now_bold="Retired",
    now_tail=(" &middot; WWE Hall of Famer since 2019; last match August 12, 2017; turned down WWE "
              "after WCW closed"),
    hstats=[
        dict(value="10",   x=True,  label="WCW World Tag Reigns"),
        dict(value="470",  x=False, label="Days as Champions"),
        dict(value="3",    x=True,  label="GWF Tag Reigns"),
        dict(value="2019", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Ebony Experience to ten WCW tag titles to the Thunder booth",
    vlabel="Est. 1989 &middot; Houston, Texas",
    mono="SR",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Stevie Ray</b> is Laslon &ldquo;Lash&rdquo; Huffman, born August 22, 1958, the older "
        "brother of Booker T. Booker moved in with him in Houston at 17. Lash started wrestling in "
        "1989 as Super Collider on the Texas independent circuit. He took the name Stevie Ray from "
        "Stevie Wonder and Ray Charles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10&times;</span>'
        '<span class="pull-cap">WCW World Tag Team title reigns with Booker T, the record for a team</span></span>'
        "The brothers trained at Ivan Putski's school and teamed as the Huffman Brothers in his "
        "Western Wrestling Alliance. In 1992 the Global Wrestling Federation in Dallas made them "
        "the Ebony Experience. They held the GWF Tag Team title three times, the only team to do it.",

        "WCW signed them in 1993 as Harlem Heat, billed from Harlem. Booker was Kole and Lash was "
        + KANE + ", managed by Col. Robert Parker. They won their first WCW TV match on August 14, "
        "1993 and lost a WarGames match at Fall Brawl in Houston that September. Sensuous Sherri "
        "took over in 1994 and became Sister Sherri. By July 1994 they were Booker T and Stevie Ray. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">470</span>'
        '<span class="pull-cap">Combined days Harlem Heat held the WCW World Tag Team title, 1994&ndash;1999</span></span>'
        "Their first WCW World Tag Team title came on December 8, 1994 over Stars and Stripes. They "
        "traded it with the Nasty Boys, Dick Slater and Bunkhouse Buck, the American Males, the "
        "Steiner Brothers and the Public Enemy. The Outsiders took reign seven at Halloween Havoc "
        "1996. PWI named them Tag Team of the Year in 1995 and 1996.",

        "In 1998 Booker was hurt while holding the WCW World Television Championship. On July 13 "
        "Stevie claimed the belt on Nitro, saying Booker had given him power of attorney. Chris "
        "Jericho beat him for it on August 10. That August Stevie joined nWo Black and White and "
        "carried a slapjack. He was on the nWo Hollywood side of WarGames at Fall Brawl 1998. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1998</span>'
        '<span class="pull-cap">WCW World Television Champion for 28 days, by power of attorney</span></span>'
        "The brothers reunited in the summer of 1999 and won three more tag titles: Road Wild, "
        "Fall Brawl and Halloween Havoc. The tenth lasted one day.",

        "In January 2000 Stevie turned on Booker and formed Harlem Heat 2000 with Big T, managed "
        "by J. Biggs. At SuperBrawl on February 20 Big T beat Booker for the Harlem Heat name. In "
        "May Stevie retired from the ring and became the color commentator on WCW Thunder, the "
        "&ldquo;Straightshootin&rsquo;&rdquo; voice of &ldquo;Suckas gots to know!&rdquo; His last "
        "WCW match was a title vs career match with Scott Steiner on November 27, 2000. He lost. "
        "When the WWF bought WCW in 2001 he chose not to go. He worked World Wrestling All-Stars "
        "into 2002, won the Reality of Wrestling tag title with Booker in 2015 and wrestled his "
        "last match in 2017. WWE inducted Harlem Heat into its Hall of Fame on April 6, 2019.",

        "Some details need care. Sources split on the WCW debut: June 22, 1993 in the Harlem Heat "
        "article, August 1993 in his own article and on WWE.com. Several title changes were taped "
        "weeks before they aired, so this page uses taping dates from the title list. One summary "
        "has Harlem Heat keeping the belts at Bash at the Beach 1995, when Slater and Buck held "
        "them, so that match is left out. No source gives his billed height or birthplace.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["GWF", "WCW", "IND"],
        promo_labels={"GWF": "GWF", "WCW": "WCW", "IND": "Independents"},
        stats=[
            ("10&times;", "WCW World Tag titles"),
            ("470",       "Days as tag champions"),
            ("1&times;",  "WCW TV title"),
            ("3&times;",  "GWF Tag titles"),
            ("1993",      "WCW debut"),
            ("2017",      "Last match"),
        ],
        lead=("Forty-three documented bouts and title changes from 1992 to 2017, including every "
              "WCW World Tag Team title win and loss. A highlight set, not a career count. No "
              "career win&ndash;loss total is published because none was verified. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("10",   "WCW World Tag reigns"),
            ("1",    "WCW TV reign"),
            ("3",    "GWF Tag reigns"),
            ("2019", "WWE Hall of Fame"),
        ],
        lead="Nearly all of it won next to his brother.",
        rows=[
            dict(ic="T", name="WCW World Tag Team Championship", count="10",
                 sub="With Booker T, the team record, 470 days &middot; Dec 8, 1994 over Stars and Stripes "
                     "&middot; May 3, 1995 over the Nasty Boys &middot; Sep 17, 1995 over Slater and Buck "
                     "&middot; Sep 27, 1995 over the American Males &middot; Jun 24, 1996 triangle match "
                     "&middot; Jul 27, 1996 over the Steiners &middot; Oct 1, 1996 over the Public Enemy "
                     "&middot; Aug 14, 1999, Road Wild &middot; Sep 12, 1999, Fall Brawl &middot; Oct 24, "
                     "1999, Halloween Havoc"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="Claimed July 13, 1998 on Nitro under Booker T's power of attorney &middot; lost to "
                     "Chris Jericho August 10, 1998 &middot; 28 days"),
            dict(ic="G", name="GWF Tag Team Championship", count="3",
                 sub="With Booker T as the Ebony Experience &middot; first won July 31, 1992 from the "
                     "Goodfellows &middot; third reign February 26, 1993 &middot; the only team to hold it three times"),
            dict(ic="NA", name="GWF North American Heavyweight Championship", count="1",
                 sub="1993"),
            dict(ic="RW", name="ROW Tag Team Championship", count="1",
                 sub="With Booker T, February 21, 2015, The Final Heat &middot; vacated March 14, 2015"),
            dict(ic="WK", name="WildKat Heavyweight Championship", count="1",
                 sub="May 16, 2015 from Shane Taylor &middot; lost back November 14, 2015"),
            dict(ic="HOF", name="WWE Hall of Fame", count="2019",
                 sub="With Booker T as Harlem Heat &middot; April 6, 2019, Barclays Center, Brooklyn"),
            dict(ic="PWI", name="PWI Tag Team of the Year", count="2",
                 sub="1995 and 1996, with Booker T"),
            dict(ic="CAC", name="Cauliflower Alley Club Tag Team Award", count="1",
                 sub="2018, with Booker T"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His career is his brother\'s career too. The team has its own page, '
              '<a class="opp-link" href="/tag-teams/harlem-heat/">Harlem Heat</a>, and so does '
              '<a class="opp-link" href="/wrestlers/booker-t/">Booker T</a>. His 1998 heel run '
              'was with the <a class="opp-link" href="/factions/nwo/">nWo</a>.'),
        cards=[
            dict(era="Texas &middot; early 1990s",
                 name="The Huffman Brothers",
                 members="Stevie Ray, Booker T",
                 desc="The brothers' first team, in Ivan Putski's Western Wrestling Alliance. Stevie "
                      "also feuded with Booker there as Jive Soul Bro."),
            dict(era="GWF &middot; 1992&ndash;1993",
                 name="The Ebony Experience",
                 members="Stevie Ray, Booker T",
                 desc="Signed by Skandor Akbar and repackaged under Gary Hart on ESPN's Global "
                      "Wrestling Federation. Three GWF Tag Team title reigns, July 1992 to May 1993."),
            dict(era="WCW &middot; 1993&ndash;2000",
                 name="Harlem Heat",
                 members="Stevie Ray, Booker T &middot; managers Col. Robert Parker, Sister Sherri, Jacqueline",
                 desc="Debuted as Kole and " + KANE + ". Ten WCW World Tag Team title reigns from "
                      "December 1994 to October 1999. Sherri managed them from 1994 until July 7, "
                      "1997; Parker was fired in November 1996."),
            dict(era="WCW &middot; 1998&ndash;1999",
                 name="nWo Black and White",
                 members="Stevie Ray with Hollywood Hogan, Bret Hart, Horace Hogan, Brian Adams, Vincent",
                 desc="Joined in August 1998 and turned heel. Won an April 5, 1999 battle royal on "
                      "Nitro for leadership of the group."),
            dict(era="WCW &middot; 2000",
                 name="Harlem Heat 2000",
                 members="Stevie Ray, Big T, Kash &middot; manager J. Biggs",
                 desc="Formed when Stevie turned on Booker in January 2000. Big T took the Harlem "
                      "Heat name from Booker at SuperBrawl. WCW released Big T in June 2000."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A particle accelerator, a soul brother, a Harlem enforcer, then a straight shooter.",
        cards=[
            dict(mono="SC", era="Texas &middot; 1989", name="Super Collider",
                 desc="His first ring name on the Texas independents, after a particle accelerator."),
            dict(mono="JB", era="WWA", name="Jive Soul Bro",
                 desc="Used in the Western Wrestling Alliance while feuding with Booker, then G.I. Bro."),
            dict(mono="KA", era="WCW &middot; 1993", name=KANE,
                 desc="His first WCW name, with Booker as Kole, under Col. Robert Parker."),
            dict(mono="SR", era="1992&ndash;2017", name="Stevie Ray",
                 desc="Named for Stevie Wonder and Ray Charles. Used in the GWF and in WCW from 1994."),
            dict(mono="SS", era="WCW Thunder &middot; 2000", name="&ldquo;Straightshootin&rsquo;&rdquo; Stevie Ray",
                 desc="The color commentator on Thunder from May 2000, with the line "
                      "&ldquo;Suckas gots to know!&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Houston gyms, Dallas TV, Atlanta, Las Vegas and back to Houston.",
        rows=[
            dict(year="1989", title="Super Collider",
                 desc="Starts on the Texas independent circuit."),
            dict(year="1992", title="The Ebony Experience",
                 desc="GWF Tag Team Champions with Booker for the first time on July 31."),
            dict(year="1993", title="Harlem Heat",
                 desc="Third GWF tag reign ends May 7. Debuts in WCW as " + KANE + "; WarGames at "
                      "Fall Brawl in Houston September 19."),
            dict(year="1994", title="First WCW gold",
                 desc="Sherri takes over; back to Booker T and Stevie Ray in July; first WCW World Tag "
                      "title December 8."),
            dict(year="1995", title="Three more reigns",
                 desc="Title trades with the Nasty Boys, Slater and Buck and the American Males. PWI Tag "
                      "Team of the Year."),
            dict(year="1996", title="Reigns five to seven",
                 desc="Trades with the Steiners and the Public Enemy; the Outsiders win the belts at "
                      "Halloween Havoc October 27. Parker fired November 9."),
            dict(year="1997", title="Sherri out",
                 desc="Beat the Public Enemy at Uncensored; Sherri fired July 7; Jacqueline joins."),
            dict(year="1998", title="TV title and the nWo",
                 desc="Claims the TV title July 13; loses it to Chris Jericho August 10; joins nWo Black "
                      "and White in August."),
            dict(year="1999", title="Ten",
                 desc="Reunites with Booker; three tag reigns in August, September and October."),
            dict(year="2000", title="The booth",
                 desc="Harlem Heat 2000 with Big T; Thunder commentator from May; loses the career "
                      "match to Scott Steiner November 27."),
            dict(year="2001", title="No to WWF",
                 desc="Turns down the move after the buyout; wrestles for World Wrestling All-Stars."),
            dict(year="2005", title="The academy",
                 desc="Opens the Booker T and Stevie Ray Pro Wrestling Academy in Houston."),
            dict(year="2013", title="Inducts Booker",
                 desc="Inducts his brother into the WWE Hall of Fame in April."),
            dict(year="2015", title="The Final Heat",
                 desc="ROW Tag Team title with Booker February 21; WildKat Heavyweight title May 16."),
            dict(year="2016", title="On the radio",
                 desc="Straight Shooting with Stevie Ray starts March 30 on KCOH."),
            dict(year="2017", title="Last match",
                 desc="August 12 at Reality of Wrestling."),
            dict(year="2019", title="Hall of Fame",
                 desc="Harlem Heat inducted April 6 in Brooklyn."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that took the belts from Harlem Heat, and the brother he turned on.",
        cards=[
            dict(name="The Nasty Boys",
                 desc="Starrcade 1994, SuperBrawl V, Uncensored 1995 and the Slamboree title loss. "
                      "Harlem Heat won the belts back from them on May 3, 1995."),
            dict(name="The Steiner Brothers",
                 desc="Traded the titles in July 1996, three days apart. Lost to Harlem Heat by DQ "
                      "at the 1997 Bash, then beat them at Fall Brawl 1997."),
            dict(name="The Outsiders",
                 desc="Took reign seven at Halloween Havoc on October 27, 1996."),
            dict(name="Booker T",
                 desc="The 1998 power-of-attorney TV title, then the 2000 split: Stevie beat him by DQ "
                      "at Souled Out and Big T took the Harlem Heat name at SuperBrawl."),
            dict(name="Scott Steiner",
                 desc="Beat Stevie in a title vs career match on November 27, 2000, his last WCW match."),
            dict(name="Chris Jericho",
                 desc="Took the WCW World Television Championship from him on August 10, 1998."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Broadcast, Radio &amp; Screen",
        lead="After the ring came the headset, then the radio.",
        rows=[
            dict(when="2000", title="WCW Thunder", kind="TV",
                 desc="Color commentator from May 2000. Vince Russo moved him to the booth."),
            dict(when="2013", title="WWE Hall of Fame", kind="TV",
                 desc="Inducted Booker T at Madison Square Garden."),
            dict(when="2015", title="Streets of New York", kind="Film",
                 desc="Appeared in the independent film, per WWE.com."),
            dict(when="2015", title="WWE 2K16", kind="Game",
                 desc="Added as a downloadable character."),
            dict(when="2016", title="Straight Shooting with Stevie Ray", kind="Radio",
                 desc="Weekly show from March 30 on KCOH 92.9 FM HD2."),
            dict(when="2019", title="Hall of Fame speech", kind="TV",
                 desc="Thanked Eddie Gilbert, Hulk Hogan and Ole Anderson and passed on Arn "
                      "Anderson's advice."),
            dict(when="Podcast", title="Stand Up for Greatness", kind="Podcast",
                 desc="His podcast, listed by Wikipedia."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("10",   "WCW World Tag reigns"),
            ("2",    "PWI Tag Team of the Year"),
            ("3",    "GWF Tag reigns"),
        ],
        rows=[
            dict(name="Most WCW World Tag Team title reigns by a team",
                 sub="Ten with Booker T, December 1994 to October 1999, 470 days in all."),
            dict(name="Only three-time GWF Tag Team Champions",
                 sub="As the Ebony Experience, 1992&ndash;1993."),
            dict(name="PWI Tag Team of the Year 1995 and 1996",
                 sub="With Booker T. PWI Years ranks the team No. 62 among tag teams."),
            dict(name="Champion by power of attorney",
                 sub="Claimed the WCW World Television Championship for his injured brother on July 13, 1998."),
            dict(name="WWE Hall of Fame without a WWE match",
                 sub="Harlem Heat entered in 2019; SI notes they never competed under the WWE banner."),
            dict(name="Cauliflower Alley Club Tag Team Award",
                 sub="2018, with Booker T."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Tag reign dates "
                  "follow Wikipedia's WCW title list, which uses taping dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Stevie Ray", href="https://en.wikipedia.org/wiki/Stevie_Ray_(wrestler)"),
        dict(k="Wikipedia", v="Harlem Heat", href="https://en.wikipedia.org/wiki/Harlem_Heat"),
        dict(k="Wikipedia", v="WCW World Tag Team Champions", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="WCW World Television Champions", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Television_Champions"),
        dict(k="WWE.com", v="Where Are They Now? Stevie Ray, 2015",
             href="https://www.wwe.com/classics/wherearetheynow/where-are-they-now-stevie-ray"),
        dict(k="WWE.com", v="Harlem Heat Hall of Fame recap, 2019",
             href="https://wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/harlem-heat-recap"),
        dict(k="Sports Illustrated", v="Harlem Heat join the 2019 class",
             href="https://www.si.com/wrestling/2019/03/11/wwe-hall-fame-class-harlem-heat-booker-t-stevie-ray"),
        dict(k="Ringside News", v="Why he didn't join WWE, 2025",
             href="https://www.ringsidenews.com/why-stevie-ray-didnt-join-booker-t-wwe-wcw-folded/"),
        dict(k="Wrestling Inc.", v="Booker T on Harlem Heat and WWE, June 2026",
             href="https://www.wrestlinginc.com/2191699/wwe-booker-t-harlem-heat-never-having-run/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/stevie-ray.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Stevie Ray Booker T's brother?",
            a="Yes. Stevie Ray is Lash Huffman, Booker T's older brother. Booker moved in with him "
              "in Houston at 17, and they teamed as Harlem Heat.",
            q_ld="Are Stevie Ray and Booker T brothers?",
            a_ld="Yes. Stevie Ray (Laslon Huffman, born 1958) is the older brother of Booker T "
                 "(Booker T. Huffman Jr., born 1965). They teamed as Harlem Heat."),
        dict(
            q="How many times did Harlem Heat win the WCW World Tag Team title?",
            a="Ten, the record for a team. The first came December 8, 1994 over Stars and Stripes and "
              "the last October 24, 1999 at Halloween Havoc. They held it 470 days in all.",
            q_ld="How many WCW World Tag Team Championships did Harlem Heat win?",
            a_ld="Harlem Heat (Booker T and Stevie Ray) won the WCW World Tag Team Championship 10 "
                 "times between December 8, 1994 and October 24, 1999, a record for a team, holding "
                 "it for 470 combined days."),
        dict(
            q="What were Harlem Heat called before WCW?",
            a="The Huffman Brothers in Ivan Putski's Western Wrestling Alliance, then the Ebony "
              "Experience in the Global Wrestling Federation, where they won the tag title three times.",
            q_ld="What was Harlem Heat's name in the GWF?",
            a_ld="Before WCW, Booker T and Stevie Ray teamed as the Huffman Brothers in the Western "
                 "Wrestling Alliance and as the Ebony Experience in the Global Wrestling Federation, "
                 "where they held the GWF Tag Team Championship three times."),
        dict(
            q="Was Stevie Ray called Kane in WCW?",
            a="Yes, in 1993. Harlem Heat debuted with Booker as Kole and Stevie as " + KANE + ", managed "
              "by Col. Robert Parker. They went back to their own names in July 1994.",
            q_ld="What were Harlem Heat's original WCW names?",
            a_ld="Harlem Heat debuted in WCW in 1993 as Kole (Booker T) and Kane (Stevie Ray), managed "
                 "by Col. Robert Parker. They became Booker T and Stevie Ray in July 1994."),
        dict(
            q="Did Stevie Ray hold the WCW Television Championship?",
            a="Once. On July 13, 1998 he claimed it on Nitro, saying the injured Booker T gave him "
              "power of attorney. Chris Jericho beat him for it on August 10, 1998.",
            q_ld="How did Stevie Ray become WCW Television Champion?",
            a_ld="Stevie Ray claimed the WCW World Television Championship on July 13, 1998, saying "
                 "his injured brother Booker T had given him power of attorney. He held it 28 days "
                 "before losing to Chris Jericho."),
        dict(
            q="Was Stevie Ray in the nWo?",
            a="Yes. He joined nWo Black and White in August 1998 and turned heel. He was on the nWo "
              "Hollywood team in WarGames at Fall Brawl 1998.",
            q_ld="When did Stevie Ray join the nWo?",
            a_ld="Stevie Ray joined nWo Black and White (nWo Hollywood) in August 1998 and teamed "
                 "with Hollywood Hogan and Bret Hart in WarGames at Fall Brawl 1998."),
        dict(
            q="What was Harlem Heat 2000?",
            a="Stevie's team with Big T, managed by J. Biggs, after he turned on Booker in January "
              "2000. Big T beat Booker for the Harlem Heat name at SuperBrawl. It ended in June 2000.",
            q_ld="Who was in Harlem Heat 2000?",
            a_ld="Harlem Heat 2000 was Stevie Ray and Big T, managed by J. Biggs, formed in January "
                 "2000 after Stevie turned on Booker T. It ended in June 2000 when WCW released Big T."),
        dict(
            q="Did Stevie Ray do commentary?",
            a="Yes. In May 2000 he retired from the ring and became the color commentator on WCW "
              "Thunder. His line was &ldquo;Suckas gots to know!&rdquo;",
            q_ld="Was Stevie Ray a WCW commentator?",
            a_ld="Yes. Stevie Ray became the color commentator on WCW Thunder in May 2000, known as "
                 "Straightshootin' Stevie Ray and for the catchphrase Suckas gots to know."),
        dict(
            q="Why didn't Stevie Ray go to WWE?",
            a="He saw the WWF as the competition and did not want Harlem Heat changed into something "
              "else. He also wanted to stay home with his daughter. Booker T said WWE asked him once.",
            q_ld="Why did Stevie Ray never wrestle in WWE?",
            a_ld="After WCW was sold in 2001, Stevie Ray declined to join WWE. He said he saw the WWF "
                 "as the competition, did not want Harlem Heat repackaged and wanted to be home with "
                 "his daughter."),
        dict(
            q="When was Harlem Heat inducted into the WWE Hall of Fame?",
            a="April 6, 2019, at the Barclays Center in Brooklyn. It was Booker's second induction. "
              "Stevie had inducted him in 2013.",
            q_ld="When did Harlem Heat enter the WWE Hall of Fame?",
            a_ld="Harlem Heat (Booker T and Stevie Ray) were inducted into the WWE Hall of Fame on "
                 "April 6, 2019 in Brooklyn, New York."),
        dict(
            q="Is Stevie Ray still wrestling?",
            a="No. His last match was August 12, 2017 at Reality of Wrestling. He has teased one more "
              "match on social media, but none has happened.",
            q_ld="When was Stevie Ray's last match?",
            a_ld="Stevie Ray's last match was on August 12, 2017 at Reality of Wrestling, a tag team "
                 "loss to Ernest Miller and Ryan Davidson."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Laslon &ldquo;Lash&rdquo; Huffman"),
        dict(label="Born", value="August 22, 1958", sub="age 68"),
        dict(label="Billed from", value="Harlem, New York"),
        dict(label="Size", value="About 6&#8242;5&#8243;", sub="near 300 lb, per WWE.com &middot; not an official billing"),
        dict(label="Trained at", value="Ivan Putski's school"),
        dict(label="Debut", value="1989", sub="as Super Collider, Texas"),
        dict(label="Brother", value="Booker T", sub="partner in Harlem Heat"),
        dict(label="Managers", value="Col. Robert Parker &middot; Sister Sherri &middot; Jacqueline"),
        dict(label="Also known as", value="Super Collider &middot; Jive Soul Bro"),
        dict(label="Last match", value="August 12, 2017", sub="Reality of Wrestling"),
        dict(label="Hall of Fame", value="WWE, 2019", sub="with Booker T"),
        dict(label="Now", value="Retired", sub="Houston"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-08-22",
    bornplace="United States",  # city not verified; see data/stevie-ray.md
    nationality="United States",
    ld=dict(
        alternateName=["Laslon Huffman", "Lash Huffman", "Super Collider", "Jive Soul Bro", "Kane"],
        award=["WCW World Tag Team Championship (10 reigns, with Booker T)",
               "WCW World Television Championship (1 reign, 1998)",
               "GWF Tag Team Championship (3 reigns, with Booker T)",
               "GWF North American Heavyweight Championship (1 reign, 1993)",
               "ROW Tag Team Championship (1 reign, with Booker T)",
               "PWI Tag Team of the Year (1995, 1996)",
               "WWE Hall of Fame (2019, Harlem Heat)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "World Championship Wrestling",
                    "Wrestling commentary"],
        description="Stevie Ray (Laslon Huffman) is an American retired professional wrestler and "
                    "the older brother of Booker T. As Harlem Heat they won the WCW World Tag Team "
                    "Championship a record 10 times between 1994 and 1999. He held the WCW World "
                    "Television Championship in 1998, joined nWo Black and White, and called WCW "
                    "Thunder as a color commentator in 2000. Harlem Heat entered the WWE Hall of "
                    "Fame in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/Stevie_Ray_(wrestler)"],
    ),
)
