# -*- coding: utf-8 -*-
"""Road Warrior Animal - dossier data.

Compiled November 16, 2026, from data/road-warrior-animal.md (every fact there
carries a URL). He died on September 22, 2020, at 60. The status fields describe
legacy only: WWE Hall of Fame 2011 and the posthumous honors listed in the .md.

Cause of death: Wikipedia says a heart attack; Wrestling Inc., citing TMZ, said he
"reportedly died of natural causes." No official medical statement was found, so
the page states the date and place and does not print a cause as fact.

Deliberate omissions:
  * No career win-loss total. None was verified. record.total is the row count.
  * No Signature section. No star rating from Meltzer or Cagematch was opened for
    any of his matches; a fan blog's ratings are not used.
  * No walk-out band. The WWF theme's title appears only in search headlines and
    its credits were not confirmed in an opened source.
  * No social links. His account was not verified as maintained after 2020.
  * The March 31, 2006 SmackDown singles loss is left out of the table under the
    standing site rule about that opponent. It was not career-defining.
  * The May 12, 2003 Raw challenge to Kane and Rob Van Dam is in the timeline but
    not the table, because no opened source printed the result.
  * WrestleWar '90 and Capital Combat 1990 are in prose only; dates and results
    were not confirmed in an opened source.
"""

ROWS = [
    # ---- AWA
    dict(result="W", date="1984-08-25", promo="AWA", type="tag", landmark=True,
         event="AWA, Las Vegas", opponent="The Crusher & Baron von Raschke",
         stip="Hawk pinned Raschke, 11:08", title="AWA World Tag Team Championship"),
    dict(result="L", date="1985-09-29", promo="AWA", type="tag",
         event="AWA", opponent="Jimmy Garvin & Steve Regal",
         stip="Title change after Freebirds interference", title="AWA World Tag Team Championship"),
    # ---- Jim Crockett Promotions / NWA
    dict(result="W", date="1986-04-19", promo="NWA", type="tag", landmark=True,
         event="Jim Crockett Sr. Memorial Cup", opponent="Ron Garvin & Magnum T.A.",
         stip="Tournament final; the first Crockett Cup", title=""),
    dict(result="W", date="1986-04-20", promo="AWA", type="tag",
         event="AWA WrestleRock", opponent="Jimmy Garvin & Michael Hayes",
         stip="Steel cage; last AWA appearance", title=""),
    dict(result="W", date="1986-11-27", promo="NWA", type="tag", landmark=True,
         event="Starrcade '86, Atlanta", opponent="Bobby Eaton & Dennis Condrey",
         stip="Scaffold match, 7:07; Cornette fell from the scaffold afterward", title=""),
    dict(result="W", date="1987-03-12", promo="AJPW", type="tag", landmark=True,
         event="All Japan", opponent="Jumbo Tsuruta & Genichiro Tenryu",
         stip="Title change; held about 15 months", title="NWA International Tag Team Championship"),
    dict(result="W", date="1987-07-04", promo="NWA", type="tag", landmark=True,
         event="Great American Bash, the Omni, Atlanta", opponent="The Four Horsemen & J.J. Dillon",
         stip="The first WarGames, with Dusty Rhodes, Nikita Koloff and Paul Ellering", title=""),
    dict(result="L", date="1987-11-26", promo="NWA", type="tag",
         event="Starrcade '87, Chicago", opponent="Arn Anderson & Tully Blanchard",
         stip="Reverse decision: Animal's pin at 13:24 overturned for a throw over the top rope",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1988-10-29", promo="NWA", type="tag", landmark=True,
         event="House show, New Orleans", opponent="The Midnight Express",
         stip="Animal clotheslined Eaton for the pin, 4:44", title="NWA World Tag Team Championship"),
    dict(result="L", date="1988-12-26", promo="NWA", type="tag",
         event="Starrcade '88, Norfolk", opponent="Sting & Dusty Rhodes",
         stip="Disqualification after Ellering stopped the count, 11:16; titles retained",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1989-04-02", promo="NWA", type="tag",
         event="NWA", opponent="The Varsity Club (Mike Rotunda & Steve Williams)",
         stip="Title change on referee Teddy Long's fast count", title="NWA World Tag Team Championship"),
    dict(result="W", date="1989-07-23", promo="WCW", type="tag",
         event="Great American Bash, Baltimore", opponent="The Freebirds & Samoan SWAT Team",
         stip="WarGames, with the Midnight Express and Steve Williams, 22:18", title=""),
    dict(result="W", date="1989-12-13", promo="WCW", type="tag",
         event="Starrcade '89, Atlanta", opponent="Doom",
         stip="Iron Team round robin; Animal pinned Butch Reed, 8:33", title=""),
    dict(result="L", date="1989-12-13", promo="WCW", type="tag",
         event="Starrcade '89, Atlanta", opponent="The Steiner Brothers",
         stip="Iron Team round robin, pinfall, 7:28", title=""),
    dict(result="W", date="1989-12-13", promo="WCW", type="tag", landmark=True,
         event="Starrcade '89, Atlanta", opponent="The Wild Samoans",
         stip="Iron Team round robin, 5:48; the Road Warriors win the tournament", title=""),
    # ---- WWF, first run
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Mr. Perfect & Demolition",
         stip="The Warriors, with Ultimate Warrior and Kerry Von Erich; Warrior sole survivor", title=""),
    dict(result="W", date="1991-03-24", promo="WWF", type="tag",
         event="WrestleMania VII, Los Angeles", opponent="Power & Glory",
         stip="Tag", title=""),
    dict(result="W", date="1991-08-26", promo="WWF", type="tag", landmark=True,
         event="SummerSlam, Madison Square Garden", opponent="The Nasty Boys",
         stip="No-DQ street fight, Doomsday Device on Sags, 7:45", title="WWF World Tag Team Championship"),
    dict(result="L", date="1992-02-07", promo="WWF", type="tag",
         event="House show, Denver", opponent="Money Inc.",
         stip="Title change after 165 days", title="WWF World Tag Team Championship"),
    dict(result="W", date="1992-08-29", promo="WWF", type="tag", landmark=True,
         event="SummerSlam, Wembley Stadium", opponent="Money Inc.",
         stip="Motorbikes to the ring; Animal pinned DiBiase; Hawk walked out afterward", title=""),
    dict(result="W", date="1992-10-16", promo="WWF",
         event="WWF, San Francisco", opponent="Papa Shango",
         stip="Singles; last WWF match before the back injury layoff", title=""),
    # ---- WWF, second run
    dict(result="W", date="1997-02-24", promo="WWF", type="tag",
         event="Raw", opponent="The Headbangers",
         stip="The return", title=""),
    dict(result="W", date="1997-03-23", promo="WWF", type="tag",
         event="WrestleMania 13, Chicago", opponent="The Nation of Domination",
         stip="Chicago Street Fight, with Ahmed Johnson", title=""),
    dict(result="W", date="1997-10-07", promo="WWF", type="tag", landmark=True,
         event="Raw Is War taping, Topeka", opponent="The Godwinns",
         stip="Second reign; aired October 13", title="WWF World Tag Team Championship"),
    dict(result="L", date="1997-11-24", promo="WWF", type="tag",
         event="Raw Is War, Fayetteville", opponent="The New Age Outlaws",
         stip="Title change", title="WWF World Tag Team Championship"),
    dict(result="L", date="1998-02-23", promo="WWF", type="tag",
         event="Raw", opponent="The New Age Outlaws",
         stip="Hawk's celebration distracted the referee after the Doomsday Device",
         title="WWF World Tag Team Championship"),
    dict(result="W", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV, Boston", opponent="Tag team battle royal field",
         stip="As LOD 2000; last eliminated the New Midnight Express", title=""),
    dict(result="L", date="1999-03-29", promo="WWF", type="tag",
         event="WWF", opponent="Owen Hart & Jeff Jarrett",
         stip="Last WWF appearance as a team", title="WWF Tag Team Championship"),
    # ---- Japan, Australia, indies, WCW cameo
    dict(result="W", date="1999-05-02", promo="AJPW", type="tag",
         event="Giant Baba Memorial Show", opponent="Jun Akiyama, Kenta Kobashi & Hakushi",
         stip="Six-man, with Hawk and Johnny Ace", title=""),
    dict(result="W", date="2000-06-30", promo="IND", type="tag",
         event="iGW, Australia", opponent="Public Enemy",
         stip="Title change", title="iGW Tag Team Championship"),
    dict(result="L", date="2001-01-14", promo="WCW",
         event="WCW Sin, Indianapolis", opponent="Scott Steiner, Sid Vicious & Jeff Jarrett",
         stip="Four corners main event; Steiner retained", title="WCW World Heavyweight Championship"),
    dict(result="W", date="2001-09-08", promo="IND", type="tag",
         event="Jersey Championship Wrestling, Lodi", opponent="The Moondogs 2000",
         stip="Reunion with Hawk", title=""),
    dict(result="W", date="2002-06-22", promo="IND", type="tag",
         event="IWS", opponent="The Headshrinkers",
         stip="Title change", title="IWS World Tag Team Championship"),
    dict(result="W", date="2003-03-01", promo="IND", type="tag",
         event="Fighting World of Japan", opponent="The Shane Twins",
         stip="Title change", title="World Japan Tag Team Championship"),
    dict(result="L", date="2003-06-29", promo="IND", type="tag",
         event="Fighting World of Japan", opponent="The Shane Twins",
         stip="Title change; last televised Road Warriors match", title="World Japan Tag Team Championship"),
    dict(result="W", date="2003-10-03", promo="IND", type="tag", landmark=True,
         event="Oshawa, Ontario", opponent="Greg Valentine & Buff Bagwell",
         stip="The Road Warriors' last match together; Hawk died 16 days later", title=""),
    # ---- WWE, LOD 2005
    dict(result="W", date="2005-07-24", promo="WWE", type="tag", landmark=True,
         event="The Great American Bash, Buffalo", opponent="MNM",
         stip="With Heidenreich; Animal dedicated the win to Hawk", title="WWE Tag Team Championship"),
    dict(result="L", date="2005-10-28", promo="WWE", type="tag",
         event="SmackDown", opponent="MNM, The Mexicools, William Regal & Paul Burchill",
         stip="Fatal four-way, title change; taped October 25", title="WWE Tag Team Championship"),
    dict(result="L", date="2006-03-17", promo="WWE",
         event="SmackDown", opponent="Matt Hardy",
         stip="Money in the Bank qualifier", title=""),
    dict(result="W", date="2006-05-06", promo="WWE",
         event="Velocity", opponent="Paul Burchill",
         stip="Last match of the 2005-2006 run", title=""),
    # ---- Hell Warriors and the last bouts
    dict(result="W", date="2007-09-01", promo="AJPW", type="tag",
         event="All Japan", opponent="YASSHI & Shuji Kondo",
         stip="Hell Warriors debut, with Kensuke Sasaki", title=""),
    dict(result="W", date="2008-05-11", promo="IND", type="tag",
         event="Toryumon Mexico Dragonmania III", opponent="Tag champions",
         stip="With Power Warrior (Sasaki)", title="UWA World Tag Team Championship"),
    dict(result="W", date="2012-07-20", promo="WWE",
         event="SmackDown", opponent="Heath Slater",
         stip="Singles", title=""),
    dict(result="W", date="2012-07-23", promo="WWE", landmark=True,
         event="Raw 1,000", opponent="Heath Slater",
         stip="Among the legends in Lita's win; counted as his last match", title=""),
]

DATA = dict(
    slug="road-warrior-animal",
    name="Road Warrior Animal",
    realname="Joseph Michael Laurinaitis",
    epithet="The Road Warrior",
    hook="Record, Titles & the Rush",
    art="road-warrior-animal",

    meta_desc=("Road Warrior Animal, Joe Laurinaitis: Hawk's partner in the Road Warriors and the "
               "Legion of Doom, AWA, NWA, WWF and All Japan tag champion, 2005 WWE Tag Team "
               "champion with Heidenreich, 2011 Hall of Famer. Full sourced record and career."),
    og_desc=("The Road Warriors from Georgia to Wembley: the AWA, NWA and WWF world tag titles, "
             "the first WarGames, the Doomsday Device, LOD 2000, the 2005 title with Heidenreich, "
             "all sourced."),
    tw_desc="Road Warrior Animal: the powerhouse half of the Road Warriors, tag champion on three continents.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1982",
    height_imp="6&#8242;1&#8243;",
    weight_lb="285",
    vitals_tagline="Oh, what a rush",
    support_note="Merch &middot; Book &middot; Watch",
    sp_items=[
        dict(ic="LOD", title="Legion of Doom Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="2005 Title Win", sub="WWE.com match page", tag="Watch", charity=True,
             href="https://www.wwe.com/shows/3401922/gabold/matches/4533964"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2011 &middot; AWA, NWA &amp; WWF world tag champion &middot; Hawk&rsquo;s partner",
    hero_tag="Philadelphia, Pennsylvania &middot; billed from Chicago &middot; <em>Georgia &middot; AWA "
             "&middot; NWA &middot; All Japan &middot; WWF &middot; WCW &middot; WWE &middot; 1982&ndash;2012</em>",
    now_label="1960&ndash;2020",
    now_bold="Died September 22, 2020, at 60",
    now_tail=(" &middot; at a resort in Osage Beach, Missouri &middot; WWE Hall of Famer with Hawk and "
              "Paul Ellering, Class of 2011"),
    hstats=[
        dict(value="5",    x=True,  label="World Tag Title Reigns"),
        dict(value="2011", x=False, label="Hall of Fame Class"),
        dict(value="1986", x=False, label="Crockett Cup Winners"),
        dict(value="44",   x=False, label="Age at His 2005 Title"),
    ],
    ghost_link="From a Minneapolis bouncer to the most copied tag team in wrestling",
    vlabel="Est. 1982 &middot; Philadelphia, Pennsylvania",
    mono="RW",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Road Warrior Animal</b> was the bigger, steadier half of the Road Warriors, the "
        "face-painted team that changed what a tag team was allowed to look like. He and Hawk "
        "won world tag titles in the AWA, the NWA and the WWF, plus the NWA International tag "
        "title in All Japan. In the WWF they were billed as the Legion of Doom, a name Animal "
        "said came from the Super Friends cartoon. Their finish was the Doomsday Device: Animal "
        "held the opponent on his shoulders and Hawk came off the top rope with a clothesline. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">promotions where the Road Warriors held the world tag title: AWA, NWA and WWF</span></span>'
        "Paul Ellering managed them from the start. Wrestling Observer readers named them "
        "Rookies of the Year in 1983, and PWI later ranked them the No. 1 tag team of its era.",

        "Joseph Michael Laurinaitis was born in Philadelphia on September 12, 1960, and grew up "
        "in Minnesota. Eddie Sharkey found him working the door at Grandma B's in the Twin "
        "Cities and trained him. He debuted in November 1982. In 1983 Ole Anderson put him "
        "with Mike Hegstrand in Georgia, and they joined Ellering's stable. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1987</span>'
        '<span class="pull-cap">the first WarGames, July 4, at the Omni in Atlanta, with Dusty Rhodes and Nikita Koloff</span></span>'
        "They took the AWA title from The Crusher and Baron von Raschke on August 25, 1984, won "
        "the first Jim Crockett Sr. Memorial Cup in 1986, beat the Midnight Express on a "
        "scaffold at Starrcade, and stood with Dusty Rhodes and Nikita Koloff in the first "
        "WarGames on July 4, 1987. On October 29, 1988 Animal clotheslined Bobby Eaton for the "
        "pin that made them NWA world tag champions.",

        "The WWF signed them in June 1990. They feuded with Demolition, beat Power &amp; Glory at "
        "WrestleMania VII, and won the WWF World Tag Team Championship from the Nasty Boys in a "
        "street fight at SummerSlam 1991. Money Inc. took the belts on February 7, 1992. After "
        "SummerSlam 1992 at Wembley, Hawk walked out, and a back injury in Japan that September "
        "kept Animal out until late 1995. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWF World Tag Team Championship reigns, 1991 and 1997</span></span>'
        "They came back to the WWF in February 1997, won the tag titles again from the Godwinns "
        "that October, lost them to the New Age Outlaws on November 24, and won the "
        "WrestleMania XIV tag battle royal as LOD 2000.",

        "One detail is often blurred: the 2005 WWE Tag Team Championship was not a Road "
        "Warriors title. Hawk died on October 19, 2003. Animal won the belts with Heidenreich "
        "as the Legion of Doom at The Great American Bash on July 24, 2005, beat MNM, and "
        "dedicated the win to Hawk. They lost the titles to MNM in a four-way that aired "
        "October 28, 2005. His last match with Hawk was on October 3, 2003 in Oshawa, Ontario.",

        "WWE inducted the Road Warriors and Ellering into the Hall of Fame on April 2, 2011, "
        "with Dusty Rhodes giving the speech. Animal's book, The Road Warriors: Danger, Death, "
        "and the Rush of Wrestling, came out that March. He wrestled his last match at Raw "
        "1,000 on July 23, 2012, formed the Hell Warriors with Kensuke Sasaki in All Japan, and "
        "helped create Zubaz workout pants. His brother John Laurinaitis wrestled as Johnny Ace "
        "and later worked as a WWE executive. His son James Laurinaitis played linebacker at "
        "Ohio State and was drafted by the St. Louis Rams in 2009. Animal died on September 22, "
        "2020, at 60, at a resort in Osage Beach, Missouri. WWE called him one of the most "
        "intense Superstars ever to step into the ring.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["AWA", "NWA", "WCW", "AJPW", "WWF", "WWE", "IND"],
        promo_labels={"AWA": "AWA", "NWA": "NWA &amp; Crockett", "WCW": "WCW",
                      "AJPW": "All Japan", "WWF": "WWF", "WWE": "WWE", "IND": "Indies &amp; abroad"},
        stats=[
            ("5&times;", "World tag reigns"),
            ("2&times;", "WWF Tag titles"),
            ("1987",     "First WarGames"),
            ("1986",     "Crockett Cup"),
            ("2005",     "WWE Tag title"),
            ("2012",     "Last match"),
        ],
        lead=("Forty-four documented bouts and title changes from 1984 to 2012, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Most rows are tag matches with Hawk; the 2005 rows are with Heidenreich. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5&times;", "World tag reigns"),
            ("2&times;", "WWF World Tag Team"),
            ("3&times;", "NWA Six-Man"),
            ("2011",     "Hall of Fame"),
        ],
        lead=("Every belt here is a tag or trios title. He never chased a singles championship for "
              "long. The five world tag reigns are AWA, NWA, two WWF, and the 2005 WWE title with "
              "Heidenreich."),
        rows=[
            dict(ic="AWA", name="AWA World Tag Team Championship", count="1",
                 sub="With Hawk &middot; won August 25, 1984 in Las Vegas from The Crusher and Baron "
                     "von Raschke &middot; lost September 29, 1985 to Jimmy Garvin and Steve Regal "
                     "after Freebirds interference"),
            dict(ic="NWA", name="NWA World Tag Team Championship", count="1",
                 sub="With Hawk &middot; won October 29, 1988 in New Orleans from the Midnight Express "
                     "&middot; lost April 2, 1989 to the Varsity Club on Teddy Long&rsquo;s fast count"),
            dict(ic="INT", name="NWA International Tag Team Championship (All Japan)", count="1",
                 sub="With Hawk &middot; won March 12, 1987 from Jumbo Tsuruta and Genichiro Tenryu "
                     "&middot; held about 15 months"),
            dict(ic="T", name="WWF World Tag Team Championship", count="2",
                 sub="With Hawk &middot; August 26, 1991, SummerSlam, from the Nasty Boys; lost "
                     "February 7, 1992 to Money Inc. &middot; October 7, 1997 taping (aired October "
                     "13), from the Godwinns; lost November 24, 1997 to the New Age Outlaws"),
            dict(ic="T", name="WWE Tag Team Championship", count="1",
                 sub="With Heidenreich &middot; July 24, 2005, The Great American Bash, from MNM "
                     "&middot; lost to MNM in a four-way aired October 28, 2005"),
            dict(ic="6", name="NWA World Six-Man Tag Team Championship", count="3",
                 sub="Twice with Hawk and Dusty Rhodes &middot; once with Hawk and Genichiro Tenryu"),
            dict(ic="GA", name="NWA National Tag Team Championship (Georgia)", count="3+",
                 sub="With Hawk &middot; won on debut in 1984 &middot; sources differ on three or four "
                     "reigns"),
            dict(ic="UWA", name="UWA World Tag Team Championship", count="1",
                 sub="With Power Warrior (Kensuke Sasaki) as the Hell Warriors &middot; May 11, 2008, "
                     "Toryumon Mexico"),
            dict(ic="WJ", name="World Japan Tag Team Championship", count="1",
                 sub="With Hawk &middot; March 1, 2003 from the Shane Twins; lost back to them June "
                     "29, 2003"),
            dict(ic="IND", name="Independent tag titles", count="4",
                 sub="iGW (June 30, 2000, from Public Enemy) &middot; IWS World (June 22, 2002, from "
                     "the Headshrinkers) &middot; IPW &middot; PCW"),
            dict(ic="CUP", name="Jim Crockett Sr. Memorial Cup", count="1",
                 sub="April 19, 1986, the first one, over Ron Garvin and Magnum T.A. in the final "
                     "&middot; also the 1989 Iron Team Tournament at Starrcade"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2011 with Hawk and Paul Ellering &middot; announced March 28, inducted "
                     "April 2, 2011 by Dusty Rhodes"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Two partners, one name. The team has its own page: '
              '<a class="opp-link" href="/tag-teams/legion-of-doom/">Legion of Doom</a>.'),
        cards=[
            dict(era="Georgia &middot; 1983&ndash;1984",
                 name="Paul Ellering's Legion of Doom",
                 members="Animal, Hawk, Paul Ellering, with other stablemates at first",
                 desc="Ole Anderson paired them in 1983 and they joined Ellering's stable. The "
                      "wider stable was short-lived. The name stuck to the team."),
            dict(era="AWA, NWA, All Japan, WWF &middot; 1983&ndash;2003",
                 name="The Road Warriors",
                 members="Animal, Hawk; managed by Paul Ellering",
                 desc="World tag champions in the AWA, NWA and WWF, International champions in "
                      "All Japan, and PWI's No. 1 team of its era. Billed in the WWF as the "
                      "Legion of Doom."),
            dict(era="JCP &middot; 1986&ndash;1988",
                 name="With Dusty Rhodes",
                 members="Animal, Hawk, Dusty Rhodes, Nikita Koloff, Paul Ellering",
                 desc="Two NWA Six-Man title reigns with Rhodes, the first WarGames on July 4, "
                      "1987, and the 1987 PWI Feud of the Year against the Four Horsemen."),
            dict(era="WWF &middot; 1998",
                 name="LOD 2000",
                 members="Animal, Hawk; Sunny, then Droz as Puke; Ellering",
                 desc="New look and armor. They won the WrestleMania XIV tag battle royal, then "
                      "the Hawk addiction storyline both men objected to was dropped."),
            dict(era="WWE &middot; 2005&ndash;2006",
                 name="LOD with Heidenreich",
                 members="Animal, Heidenreich; Christy Hemme briefly",
                 desc="WWE Tag Team champions from July 24, 2005 until a four-way loss to MNM. "
                      "The team ended when Heidenreich was released on January 17, 2006."),
            dict(era="All Japan &amp; Toryumon &middot; 2007&ndash;2014",
                 name="The Hell Warriors",
                 members="Animal, Kensuke Sasaki (Power Warrior)",
                 desc="Formed September 1, 2007; UWA World tag champions May 11, 2008. It ended "
                      "when Sasaki retired on February 13, 2014."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One look for thirty years. The partners changed around it.",
        cards=[
            dict(mono="RW", era="1982&ndash;1990", name="The Road Warrior",
                 desc="Face paint, spikes and a Mohawk, out of Minneapolis by way of Georgia. "
                      "In 1988 an eye injury became a storyline and he wore a hockey mask."),
            dict(mono="LOD", era="WWF &middot; 1990&ndash;1992, 1997", name="Legion of Doom",
                 desc="The WWF name for the same team, with Ellering back from WrestleMania VIII "
                      "and Rocco the dummy in 1992."),
            dict(mono="2K", era="WWF &middot; 1998&ndash;1999", name="LOD 2000",
                 desc="The armored update, with Sunny and later Droz as Puke."),
            dict(mono="AW", era="Japan &amp; Australia &middot; 2000&ndash;2002", name="Animal Warrior",
                 desc="The name he used in Battlearts with Alexander Otsuka and in All Japan with "
                      "Keiji Muto."),
            dict(mono="LD", era="WWE &middot; 2005&ndash;2006", name="Road Warrior Animal, with Heidenreich",
                 desc="A tag champion again at 44, two years after Hawk's death. A 2006 heel turn "
                      "on Matt Hardy closed the run."),
            dict(mono="HW", era="2007&ndash;2014", name="Hell Warrior",
                 desc="The pairing with Kensuke Sasaki, Hawk's old Hell Raisers partner."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bouncer in the Twin Cities to the Hall of Fame stage.",
        rows=[
            dict(year="1982", title="Debut",
                 desc="Trained by Eddie Sharkey, he debuts in November as The Road Warrior."),
            dict(year="1983", title="The Road Warriors",
                 desc="Ole Anderson pairs him with Hawk in Georgia; they join Paul Ellering's stable "
                      "and are named the Observer's Rookies of the Year."),
            dict(year="1984", title="AWA world tag champions",
                 desc="National tag champions in Georgia on debut, then AWA champions on August 25 "
                      "over The Crusher and Baron von Raschke."),
            dict(year="1985", title="All Japan",
                 desc="Lose the AWA title September 29 and start touring All Japan in March."),
            dict(year="1986", title="Crockett Cup and the scaffold",
                 desc="Win the first Crockett Cup on April 19 and beat the Midnight Express in the "
                      "Starrcade scaffold match on November 27."),
            dict(year="1987", title="The first WarGames",
                 desc="International tag champions in All Japan on March 12; win the first WarGames "
                      "on July 4 with Dusty Rhodes and Nikita Koloff."),
            dict(year="1988", title="NWA world tag champions",
                 desc="The masked return, the heel turn, the title from the Midnight Express on "
                      "October 29, and the spike attack on Dusty Rhodes."),
            dict(year="1989", title="Iron Team winners",
                 desc="Lose the NWA title April 2, win WarGames at the Great American Bash, and win "
                      "the Iron Team Tournament at Starrcade."),
            dict(year="1990", title="To the WWF",
                 desc="Leave WCW in June and debut on WWF TV on July 15 as the Legion of Doom."),
            dict(year="1991", title="WWF tag champions",
                 desc="Beat Power &amp; Glory at WrestleMania VII and the Nasty Boys at SummerSlam."),
            dict(year="1992", title="Wembley, then the injury",
                 desc="Beat Money Inc. at SummerSlam; Hawk leaves; Animal hurts his back in Japan "
                      "in September."),
            dict(year="1996", title="WCW",
                 desc="Return from injury and feud with the Steiner Brothers and Harlem Heat until "
                      "about June."),
            dict(year="1997", title="WWF tag champions again",
                 desc="Return February 24, win the titles from the Godwinns in October, lose them "
                      "to the New Age Outlaws on November 24."),
            dict(year="1998", title="LOD 2000",
                 desc="Win the WrestleMania XIV tag battle royal; the Droz era follows."),
            dict(year="2001", title="WCW Sin, and Hawk again",
                 desc="Enforcer for the Magnificent Seven; reunites with Hawk on the independents."),
            dict(year="2003", title="The last ride",
                 desc="One more Raw challenge on May 12, a last match together on October 3, and "
                      "Hawk's death on October 19."),
            dict(year="2005", title="Tag champion with Heidenreich",
                 desc="Win the WWE Tag Team Championship on July 24 and dedicate it to Hawk."),
            dict(year="2007", title="The Hell Warriors",
                 desc="Team with Kensuke Sasaki in All Japan and win the UWA title in 2008."),
            dict(year="2011", title="Hall of Fame and the book",
                 desc="Inducted April 2 with Hawk and Ellering; his autobiography comes out in March."),
            dict(year="2012", title="Last match",
                 desc="Beats Heath Slater on SmackDown July 20, then appears in Lita's win at Raw "
                      "1,000 on July 23."),
            dict(year="2020", title="Death",
                 desc="Dies September 22 at 60 in Osage Beach, Missouri."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Teams that had to stand across from them.",
        cards=[
            dict(name="The Midnight Express",
                 desc="Beaten on a scaffold at Starrcade '86, and again on October 29, 1988, when "
                      "Animal pinned Bobby Eaton for the NWA world tag title."),
            dict(name="The Four Horsemen",
                 desc="The first WarGames on July 4, 1987, the 1987 PWI Feud of the Year, and a "
                      "reversed title win over Arn Anderson and Tully Blanchard at Starrcade '87."),
            dict(name="Dusty Rhodes", slug="dusty-rhodes",
                 desc="Partner first, then the target of the 1988 shoulder-pad spike angle. Rhodes "
                      "and Sting beat them by DQ at Starrcade '88. Rhodes inducted them in 2011."),
            dict(name="Demolition",
                 desc="The WWF's other painted team. The feud ran through 1990 and 1991, including "
                      "the Survivor Series 1990 win."),
            dict(name="The New Age Outlaws",
                 desc="Took the WWF titles on November 24, 1997 and kept them on February 23, 1998 "
                      "after Hawk's celebration went wrong."),
            dict(name="MNM",
                 desc="Lost the WWE Tag Team Championship to Animal and Heidenreich on July 24, "
                      "2005, then took it back in an October four-way."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="The paint outlived the matches.",
        rows=[
            dict(when="1980s&ndash;1996", title="Zubaz", kind="Business",
                 desc="He helped come up with the workout pants and owned 25% of the company until "
                      "it closed in 1996."),
            dict(when="2011", title="The Road Warriors: Danger, Death, and the Rush of Wrestling", kind="Book",
                 desc="His autobiography, published March 1, 2011 by Medallion Press."),
            dict(when="2018", title="All In", kind="Appearance",
                 desc="Opened the September 1, 2018 show with a surprise appearance."),
            dict(when="2020", title="Dark Side of the Ring", kind="TV",
                 desc="Appeared as himself in the episode The Last Ride of The Road Warriors."),
            dict(when="2020&ndash;22", title="Posthumous honors", kind="Legacy",
                 desc="Cauliflower Alley Club Tag Team Award (2020), Hardcore Hall of Fame (2021) "
                      "and Memphis Wrestling Hall of Fame (2022), with Hawk."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3", "Promotions' world tag titles"),
            ("1", "PWI all-time team rank"),
            ("9", "Halls of fame"),
        ],
        rows=[
            dict(name="World tag champions in the AWA, NWA and WWF",
                 sub="AWA 1984, NWA 1988, WWF 1991; Wikipedia calls them the only team to do it."),
            dict(name="No. 1 of PWI's 100 best tag teams",
                 sub="The 2003 list of the PWI Years. PWI ranked Animal No. 64 as a singles wrestler."),
            dict(name="Winners of the first Crockett Cup",
                 sub="April 19, 1986, over Ron Garvin and Magnum T.A."),
            dict(name="On the winning side of the first WarGames",
                 sub="July 4, 1987, the Omni, Atlanta."),
            dict(name="Four PWI Tag Team of the Year awards",
                 sub="1983, 1984, 1985 and 1988."),
            dict(name="Observer Strongest Wrestler, twice",
                 sub="1985 and 1986, plus Rookies of the Year 1983 and Tag Team of the Year 1984."),
            dict(name="A world tag title 21 years after his debut",
                 sub="The 2005 WWE Tag Team Championship with Heidenreich; PWI Comeback of the Year."),
            dict(name="Halls of fame",
                 sub="Wrestling Observer (1996), Professional Wrestling (2011), WWE (2011), NWA (2012), "
                     "Quebec (2015), NWA Legends (2016), Minnesota (2019), Memphis (2022), George "
                     "Tragos/Lou Thesz."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Road Warrior Animal", href="https://en.wikipedia.org/wiki/Road_Warrior_Animal"),
        dict(k="Wikipedia", v="The Road Warriors", href="https://en.wikipedia.org/wiki/The_Road_Warriors"),
        dict(k="WWE.com", v="Animal & Heidenreich win the tag titles, 2005",
             href="https://www.wwe.com/shows/3401922/gabold/matches/4533964"),
        dict(k="Wrestling Inc", v="WWE statement on his death",
             href="https://www.wrestlinginc.com/news/2020/09/wwe-issues-statement-on-road-warrior-animal-passing-away-675082"),
        dict(k="History of WWE", v="Starrcade results",
             href="https://www.thehistoryofwwe.com/starrcade.htm"),
        dict(k="Fightful", v="All-time WrestleMania results",
             href="https://www.fightful.com/wrestling/all-time-wrestlemania-results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/road-warrior-animal.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Road Warrior Animal die?",
            a="On September 22, 2020, at 60, at a resort in Osage Beach, Missouri. WWE said it was "
              "saddened by his death and called him one of the most intense Superstars ever. Reports "
              "said he died of natural causes; no official cause was published in the sources used here.",
            q_ld="When did Road Warrior Animal die?",
            a_ld="Road Warrior Animal, Joe Laurinaitis, died on September 22, 2020, at age 60, at a "
                 "resort in Osage Beach, Missouri."),
        dict(
            q="Who was Road Warrior Animal's tag team partner?",
            a="Hawk, Mike Hegstrand, from 1983 until Hawk died on October 19, 2003. Paul Ellering "
              "managed them. Later partners were Heidenreich in WWE in 2005 and Kensuke Sasaki as the "
              "Hell Warriors from 2007.",
            q_ld="Who was Road Warrior Animal's tag team partner?",
            a_ld="Road Warrior Animal teamed with Hawk (Mike Hegstrand) as the Road Warriors, also "
                 "called the Legion of Doom, from 1983 until Hawk's death in 2003. He later teamed "
                 "with Heidenreich in WWE and with Kensuke Sasaki as the Hell Warriors."),
        dict(
            q="What tag titles did the Road Warriors win?",
            a="The AWA World Tag Team Championship (1984), the NWA International Tag Team "
              "Championship in All Japan (1987), the NWA World Tag Team Championship (1988), the WWF "
              "World Tag Team Championship twice (1991 and 1997), three NWA Six-Man reigns, and "
              "Georgia's NWA National tag title.",
            q_ld="What tag team championships did the Road Warriors win?",
            a_ld="The Road Warriors, Hawk and Animal, won the AWA World Tag Team Championship in 1984, "
                 "the NWA International Tag Team Championship in All Japan in 1987, the NWA World Tag "
                 "Team Championship in 1988, and the WWF World Tag Team Championship in 1991 and 1997."),
        dict(
            q="Did Animal win the WWE Tag Team Championship with Heidenreich?",
            a="Yes. Animal and Heidenreich, billed as the Legion of Doom, beat MNM at The Great "
              "American Bash in Buffalo on July 24, 2005. Animal dedicated the win to Hawk. MNM won "
              "the titles back in a four-way that aired October 28, 2005.",
            q_ld="Did Road Warrior Animal win the WWE Tag Team Championship with Heidenreich?",
            a_ld="Yes. Road Warrior Animal and Heidenreich won the WWE Tag Team Championship from MNM "
                 "at The Great American Bash on July 24, 2005, and lost it back to MNM in a four-way "
                 "match that aired on October 28, 2005."),
        dict(
            q="Why were they called the Legion of Doom?",
            a="Animal said the name came from the Super Friends cartoon. It began as the name of Paul "
              "Ellering's stable in Georgia in 1984. In the WWF the team was billed only as the "
              "Legion of Doom.",
            q_ld="Why were the Road Warriors called the Legion of Doom?",
            a_ld="According to Road Warrior Animal, the name Legion of Doom came from the Super Friends "
                 "cartoon. It began as Paul Ellering's stable name in Georgia, and the WWF billed the "
                 "team only as the Legion of Doom."),
        dict(
            q="What was the Doomsday Device?",
            a="The Road Warriors' finish. Animal held the opponent on his shoulders and Hawk hit a "
              "flying clothesline off the top rope. It won them the WWF title from the Nasty Boys at "
              "SummerSlam 1991.",
            q_ld="What was the Doomsday Device?",
            a_ld="The Doomsday Device was the Road Warriors' finishing move: Animal held the opponent "
                 "on his shoulders while Hawk hit a flying clothesline from the top rope."),
        dict(
            q="When were the Road Warriors inducted into the WWE Hall of Fame?",
            a="Class of 2011. WWE announced it on March 28, and Dusty Rhodes inducted Animal, Hawk "
              "and Paul Ellering on April 2, 2011.",
            q_ld="When were the Road Warriors inducted into the WWE Hall of Fame?",
            a_ld="The Road Warriors, Hawk and Animal, were inducted into the WWE Hall of Fame with "
                 "manager Paul Ellering on April 2, 2011, by Dusty Rhodes."),
        dict(
            q="Is John Laurinaitis related to Road Warrior Animal?",
            a="Yes, they were brothers. John Laurinaitis wrestled as Johnny Ace, teamed with the Road "
              "Warriors in All Japan in 1999, and later worked as a WWE executive.",
            q_ld="Is John Laurinaitis Road Warrior Animal's brother?",
            a_ld="Yes. John Laurinaitis, who wrestled as Johnny Ace and later worked as a WWE "
                 "executive, is the brother of Road Warrior Animal, Joe Laurinaitis."),
        dict(
            q="Is James Laurinaitis Road Warrior Animal's son?",
            a="Yes. James Laurinaitis, born in 1986, played linebacker at Ohio State and was drafted "
              "by the St. Louis Rams in 2009.",
            q_ld="Is James Laurinaitis the son of Road Warrior Animal?",
            a_ld="Yes. James Laurinaitis, a former Ohio State linebacker drafted by the St. Louis Rams "
                 "in 2009, is the son of Road Warrior Animal, Joe Laurinaitis."),
        dict(
            q="When was Road Warrior Animal's last match?",
            a="Wikipedia dates it to Raw 1,000 on July 23, 2012, when he was among the legends in "
              "Lita's win over Heath Slater. Three nights earlier he beat Slater on SmackDown.",
            q_ld="When was Road Warrior Animal's last match?",
            a_ld="Road Warrior Animal's last match is dated to Raw 1,000 on July 23, 2012, in which he "
                 "helped Lita defeat Heath Slater."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Joseph Michael Laurinaitis"),
        dict(label="Born", value="September 12, 1960", sub="Philadelphia, Pennsylvania"),
        dict(label="Died", value="September 22, 2020", sub="Osage Beach, Missouri &middot; age 60"),
        dict(label="Billed from", value="Chicago, Illinois"),
        dict(label="Height", value="6&#8242;1&#8243;",
             sub="185 cm as billed; WWE's 2020 coverage said 6&#8242;2&#8243;"),
        dict(label="Weight", value="285 lb", sub="129 kg as billed"),
        dict(label="Trained by", value="Eddie Sharkey"),
        dict(label="Debut", value="November 1982", sub="as The Road Warrior"),
        dict(label="Manager", value="Paul Ellering"),
        dict(label="Finisher", value="Doomsday Device", sub="with Hawk"),
        dict(label="Last match", value="July 23, 2012", sub="Raw 1,000"),
        dict(label="Hall of Fame", value="Class of 2011", sub="with Hawk and Ellering"),
        dict(label="Also known as", value="Animal &middot; Animal Warrior &middot; The Road Warrior"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1960-09-12",
    bornplace="Philadelphia, Pennsylvania, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=129,
    ld=dict(
        alternateName=["Animal", "Animal Warrior", "The Road Warrior", "Joe Laurinaitis",
                       "Joseph Michael Laurinaitis"],
        award=["AWA World Tag Team Championship (1 reign, with Hawk)",
               "NWA World Tag Team Championship (1 reign, with Hawk)",
               "NWA International Tag Team Championship (1 reign, with Hawk)",
               "WWF World Tag Team Championship (2 reigns, with Hawk)",
               "WWE Tag Team Championship (1 reign, with Heidenreich, 2005)",
               "NWA World Six-Man Tag Team Championship (3 reigns)",
               "UWA World Tag Team Championship (1 reign, with Kensuke Sasaki)",
               "Jim Crockett Sr. Memorial Cup (1986)",
               "WWE Hall of Fame (Class of 2011)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Professional Wrestling Hall of Fame (2011)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWE", "All Japan Pro Wrestling",
                    "American Wrestling Association", "National Wrestling Alliance"],
        description="Road Warrior Animal (Joseph Laurinaitis, 1960-2020) was an American professional "
                    "wrestler and one half of the Road Warriors, known in the WWF as the Legion of "
                    "Doom, with Hawk and manager Paul Ellering. The team held world tag team titles "
                    "in the AWA, NWA and WWF and the NWA International tag title in All Japan. In 2005 "
                    "Animal won the WWE Tag Team Championship with Heidenreich. He was inducted into "
                    "the WWE Hall of Fame in 2011 and died on September 22, 2020.",
        deathDate="2020-09-22",
        sameAs=["https://en.wikipedia.org/wiki/Road_Warrior_Animal"],
    ),
)
