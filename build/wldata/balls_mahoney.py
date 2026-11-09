# -*- coding: utf-8 -*-
"""Balls Mahoney - dossier data.

Built FROM data/balls-mahoney.md (compiled November 9, 2026). Every fact below
traces to a source listed in that file: Wikipedia's Balls Mahoney, Chris
Candido, SMW personnel, Heat Wave 1997 and Terry Funk's WrestleFest pages,
wrestling-titles.com's SMW TV title history, PWTorch, Wrestling Inc, and the
ECW tag title dates already cited in data/ecw.md and the Dudley/Tanaka files.

Status, as of November 9, 2026: legacy. Jonathan Rechner died April 12, 2016,
at 44, at home in Spring Lake Heights, New Jersey. The Monmouth County
Prosecutor's Office listed heart disease (a heart attack) as the cause. The
page states that once, briefly, under the legends rule. Other details in the
Wikipedia account stay in the .md only.

New page: there was no earlier /wrestlers/balls-mahoney/ to harvest.

Brief premise checks:
  * "Xavier in SMW": no source carries that name. His SMW names were Boo
    Bradley and Abuddah Singh. Not printed.
  * "The Terry Funk alliance" in ECW: no source documents one. The page uses
    the two documented links: Funk's 50 Years of Funk card in Amarillo
    (September 11, 1997) and the 2009 Gathering of the Juggalos, where Funk as
    guest referee joined Mahoney's attack.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and no verified total exists.
  * No star ratings on the signature cards. No Observer figure was verified.
  * No walk-out theme band. AC/DC's "Big Balls" rests on one source that does
    not say where it was used. It is mentioned in Media instead.
  * No finisher. None was named in any source read.
  * No social links and no Right Now pulse: he died in 2016.
  * WWE release date is printed as "2008" only (April vs August conflict).
"""

ROWS = [
    # ------------------------------------------------------------ SMW / early
    dict(result="W", date="1994-09-05", promo="IND", landmark=True,
         event="SMW, Cumberland, Kentucky", opponent="Lance Storm",
         stip="As Boo Bradley. First title of his career",
         title="SMW Beat the Champ Television Championship"),
    dict(result="L", date="1994-12-28", promo="IND", landmark=True, type="tag",
         event="SMW Christmas Chaos", opponent="Tracy Smothers & Cactus Jack",
         stip="Tag, with Chris Candido, who attacked him afterward and set up the turn", title=""),
    dict(result="W", date="1995-02-06", promo="IND",
         event="SMW, Lenoir, North Carolina", opponent="The Wolfman",
         stip="Wins the TV title a second time", title="SMW Beat the Champ Television Championship"),
    dict(result="L", date="1995-02-06", promo="IND",
         event="SMW, Lenoir, North Carolina", opponent="Killer Kyle",
         stip="Loses it the same night", title="SMW Beat the Champ Television Championship"),
    dict(result="W", date="1995-02-26", promo="IND", landmark=True,
         event="SMW Sunday Bloody Sunday II", opponent="Chris Candido",
         stip="Loser-leaves-town dog collar match. Candido's last SMW appearance", title=""),
    # ------------------------------------------------------------ ECW
    dict(result="W", date="1996-12-07", promo="ECW", landmark=True,
         event="Holiday Hell", opponent="Devon Storm",
         stip="ECW debut as Balls Mahoney", title=""),
    dict(result="L", date="1997-01-11", promo="ECW",
         event="House Party", opponent="Mike Awesome", stip="Singles", title=""),
    dict(result="L", date="1997-02-01", promo="ECW",
         event="Crossing the Line Again", opponent="Lance Storm",
         stip="Singles. Storm's ECW debut", title=""),
    dict(result="L", date="1997-02-22", promo="ECW",
         event="CyberSlam", opponent="Stevie Richards", stip="Singles", title=""),
    dict(result="L", date="1997-03-15", promo="ECW",
         event="Hostile City Showdown", opponent="The Sandman", stip="Singles", title=""),
    dict(result="L", date="1997-07-06", promo="ECW", type="tag",
         event="Wrestlepalooza", opponent="The Dudley Boyz",
         stip="Tag, with The Sandman", title=""),
    dict(result="L", date="1997-07-19", promo="ECW", type="tag",
         event="Heat Wave", opponent="Chris Candido & Bam Bam Bigelow",
         stip="Tag, with Chris Chetti, 13:51", title=""),
    dict(result="W", date="1997-08-02", promo="ECW", landmark=True, type="tag",
         event="ECW, August 2, 1997", opponent="The F.B.I.",
         stip="Tag, with Axl Rotten. The chair-swinging team begins", title=""),
    dict(result="W", date="1997-09-11", promo="IND",
         event="Terry Funk's WrestleFest, Amarillo", opponent="Buh Buh Ray Dudley",
         stip="No disqualification, 6:49. Replaced the Sandman match after Buh Buh Ray's attack",
         title=""),
    dict(result="L", date="1997-09-20", promo="ECW", type="tag",
         event="As Good as It Gets", opponent="The F.B.I.",
         stip="Tag rematch, with Axl Rotten", title=""),
    dict(result="L", date="1997-11-30", promo="ECW", type="tag",
         event="November to Remember", opponent="The F.B.I. and two other teams",
         stip="Four-way, with Axl Rotten. The F.B.I. retained", title="ECW World Tag Team Championship"),
    dict(result="L", date="1997-12-06", promo="ECW", type="tag",
         event="Better Than Ever", opponent="Chris Candido & Lance Storm; The Can-Am Express",
         stip="Three-way, with Axl Rotten. Candido and Storm won the titles",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="1998-01-10", promo="ECW", type="tag",
         event="House Party", opponent="The F.B.I. & Tommy Rich",
         stip="Six-man, with Tommy Dreamer", title=""),
    dict(result="L", date="1998-05-03", promo="ECW", type="tag",
         event="Wrestlepalooza", opponent="Chris Candido & Lance Storm",
         stip="Tag title challenge", title="ECW World Tag Team Championship"),
    dict(result="W", date="1998-11-01", promo="ECW", landmark=True, type="tag",
         event="November to Remember", opponent="The Dudley Boyz",
         stip="Tag, with Masato Tanaka. First ECW tag title", title="ECW World Tag Team Championship"),
    dict(result="L", date="1998-11-06", promo="ECW", type="tag",
         event="Hardcore TV taping, New York", opponent="The Dudley Boyz",
         stip="Tag, with Masato Tanaka. The reign lasts five days", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-01-10", promo="ECW", type="tag",
         event="Guilty as Charged", opponent="The F.B.I.; Danny Doring & Roadkill",
         stip="Three-way, with Axl Rotten", title=""),
    dict(result="W", date="1999-03-21", promo="ECW",
         event="Living Dangerously", opponent="Steve Corino", stip="Singles", title=""),
    dict(result="L", date="1999-04-03", promo="ECW", type="tag",
         event="CyberSlam", opponent="The Dudley Boyz & Mustafa",
         stip="Ultimate Jeopardy, with Axl Rotten and New Jack", title=""),
    dict(result="L", date="1999-05-16", promo="ECW", type="tag",
         event="Hardcore Heaven", opponent="The Dudley Boyz",
         stip="Tag, with Spike Dudley", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-07-18", promo="ECW", landmark=True, type="tag",
         event="Heat Wave", opponent="The Dudley Boyz",
         stip="Street fight, with Spike Dudley", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-08-13", promo="ECW", type="tag",
         event="Hardcore TV taping, Cleveland", opponent="The Dudley Boyz",
         stip="Tag, with Spike Dudley", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-08-14", promo="ECW", landmark=True, type="tag",
         event="TV taping, Toledo", opponent="The Dudley Boyz",
         stip="Rematch, with Spike Dudley. Third ECW tag reign", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-08-26", promo="ECW", type="tag",
         event="The Last Show at the Madhouse", opponent="The Dudley Boyz",
         stip="Tag, with Spike Dudley", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-09-19", promo="ECW",
         event="Anarchy Rulz", opponent="Rob Van Dam",
         stip="Singles title shot after helping take out Johnny Smith",
         title="ECW World Television Championship"),
    dict(result="L", date="1999-11-07", promo="ECW", type="tag",
         event="November to Remember", opponent="Da Baldies",
         stip="Four-on-two handicap, with Axl Rotten", title=""),
    dict(result="L", date="2000-05-14", promo="ECW",
         event="Hardcore Heaven", opponent="Masato Tanaka", stip="Singles", title=""),
    dict(result="L", date="2000-07-16", promo="ECW",
         event="Heat Wave", opponent="Sal E. Graziano", stip="Singles", title=""),
    dict(result="L", date="2000-10-01", promo="ECW", type="tag",
         event="Anarchy Rulz", opponent="Da Baldies",
         stip="Tag, with Chilly Willy", title=""),
    dict(result="W", date="2000-11-05", promo="ECW", type="tag",
         event="November to Remember", opponent="Da Baldies",
         stip="Flaming Tables match, with Chilly Willy", title=""),
    dict(result="L", date="2000-12-03", promo="ECW",
         event="Massacre on 34th Street", opponent="EZ Money", stip="Singles", title=""),
    dict(result="NC", date="2001-01-07", promo="ECW", landmark=True, type="tag",
         event="Guilty as Charged", opponent="Simon Diamond & Johnny Swinger",
         stip="Tag, with Chilly Willy. ECW's last pay-per-view and his last ECW match", title=""),
    # ------------------------------------------------------------ independents / TNA
    dict(result="L", date="2004-01-09", promo="IND",
         event="JAPW/ROH Collision Course", opponent="Samoa Joe", stip="Singles", title=""),
    dict(result="L", date="2004-01-21", promo="TNA", type="tag",
         event="TNA weekly pay-per-view", opponent="The Gathering",
         stip="Tag, with The Sandman", title=""),
    dict(result="W", date="2004-11-13", promo="IND",
         event="IWC Accept No Limitations", opponent="Shirley Doe",
         stip="Singles", title="IWC Heavyweight Championship"),
    dict(result="L", date="2004-12-11", promo="IND",
         event="IWC A Call to Arms 2", opponent="Shirley Doe",
         stip="Street fight", title="IWC Heavyweight Championship"),
    # ------------------------------------------------------------ WWE ECW
    dict(result="W", date="2006-06-11", promo="WWE", landmark=True,
         event="ECW One Night Stand", opponent="Masato Tanaka",
         stip="Extreme Rules. A chair shot to his old partner's head", title=""),
    dict(result="W", date="2006-12-03", promo="WWE", landmark=True,
         event="December to Dismember", opponent="Matt Striker",
         stip="Striker's Rules match", title=""),
    dict(result="L", date="2007-06-05", promo="WWE", landmark=True, type="tag",
         event="ECW on Sci Fi", opponent="Bobby Lashley",
         stip="Three-on-one handicap, with Tommy Dreamer and The Sandman",
         title="ECW World Championship"),
    dict(result="L", date="2007-08-07", promo="WWE",
         event="ECW on Sci Fi", opponent="The Miz",
         stip="Singles. Kelly Kelly's concern starts their storyline", title=""),
    dict(result="NC", date="2008-02-29", promo="WWE",
         event="SmackDown", opponent="Big Daddy V",
         stip="No contest after The Undertaker chokeslammed him", title=""),
    # ------------------------------------------------------------ after WWE
    dict(result="L", date="2008-05-17", promo="IND",
         event="IWS", opponent="Abyss", stip="No disqualification", title=""),
    dict(result="L", date="2008-12-13", promo="IND",
         event="WWC Lockout, Bayamon, Puerto Rico", opponent="Abdullah the Butcher",
         stip="By disqualification. Abdullah's last WWC match", title=""),
    dict(result="L", date="2010-08-08", promo="TNA", landmark=True, type="tag",
         event="Hardcore Justice", opponent="Team 3D",
         stip="South Philadelphia Street Fight, as Kahoneys with Axl Rotten", title=""),
    dict(result="L", date="2010-09-11", promo="ROH", type="tag",
         event="Glory By Honor IX", opponent="Erick Stevens & Necro Butcher",
         stip="Tag, as Ballz Mahoney with Grizzly Redwood", title=""),
    dict(result="L", date="2014-10-18", promo="IND",
         event="WWL Insurrection", opponent="Sabu",
         stip="Sabu becomes the first WWL Extreme Champion", title="WWL Extreme Championship"),
    dict(result="W", date="2015-12-06", promo="IND", landmark=True,
         event="DFC A Very Deathproof Christmas, Toronto", opponent="Shaunymo",
         stip="Flaming Tables match. His last match", title=""),
]

DATA = dict(
    slug="balls-mahoney",
    art="balls-mahoney",
    name="Balls Mahoney",
    realname="Jonathan Rechner",
    epithet="The Chair Swinging Freak",
    hook="Record & Titles",

    meta_desc=("Balls Mahoney, ECW Original: Boo Bradley in Smoky Mountain, three ECW tag title "
               "reigns with Masato Tanaka and Spike Dudley, the chair, and WWE's ECW brand."),
    og_desc=("Jon Rechner from the Jersey Shore was Boo Bradley in SMW, swung the chair in ECW, "
             "won the tag titles three times, and came back for WWE's ECW in 2006."),
    tw_desc="Balls Mahoney: Boo Bradley, ECW tag champion three times, and the man with the chair.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1987",
    height_imp="6&#8242;2&#8243;",
    weight_lb="305",
    vitals_tagline="Steel chair",
    support_note="Read &middot; Remember",
    sp_items=[
        dict(ic="WI", title="Wrestling Inc", sub="WWE and wrestlers remember him, 2016",
             tag="Read", href="https://www.wrestlinginc.com/news/2016/04/wwe-609684/"),
        dict(ic="PWT", title="PWTorch", sub="Terry Funk's WrestleFest, 1997",
             tag="Read", href="https://www.pwtorch.com/artman2/publish/Torch_Flashbacks_19/article_87437.shtml"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Balls_Mahoney"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Boo Bradley &middot; Xanta Klaus &middot; one of the Hardcore Chair Swingin' Freaks",
    hero_tag="Spring Lake Heights, New Jersey &middot; <em>SMW &middot; ECW &middot; WWE &middot; "
             "TNA &middot; independents &middot; 1987&ndash;2015</em>",
    now_label="1972&ndash;2016",
    now_bold="Died April 12, 2016, at 44",
    now_tail=(" &middot; at home in Spring Lake Heights, New Jersey &middot; WWE called him "
              "&ldquo;best known for competing in ECW as Balls Mahoney&rdquo;"),
    hstats=[
        dict(value="3", x=False, label="ECW Tag Title Reigns"),
        dict(value="2", x=False, label="SMW TV Title Reigns"),
        dict(value="305", x=False, label="Pounds, Billed"),
        dict(value="28", x=False, label="Years in the Ring"),
    ],
    ghost_link="From Boo Bradley to the last ECW pay-per-view and back again",
    vlabel="Est. 1987 &middot; Spring Lake Heights, New Jersey",
    mono="BM",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Balls Mahoney</b> (Jonathan Rechner, April 11, 1972 &ndash; April 12, 2016) came from "
        "Spring Lake Heights, New Jersey, and was billed at 6 feet 2 and 305 pounds. He trained "
        "at Larry Sharpe's Monster Factory with his childhood friend Chris Candido and debuted in "
        "1987, at 15. In "
        '<a href="/promotions/ecw/">ECW</a> he was the big brawler with the steel chair, and he '
        "won the ECW World Tag Team Championship three times. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">ECW tag title reigns, with Masato Tanaka once and Spike Dudley twice</span></span>'
        "His chairs often had writing on them. He and Axl Rotten were called the Hardcore Chair "
        "Swingin' Freaks.",

        "Before ECW he was Boo Bradley in Smoky Mountain Wrestling, named for Boo Radley in "
        "To Kill a Mockingbird. He started as Candido's partner under Tammy Fytch, who mistreated "
        "him for months. After a loss on December 28, 1994, Candido turned on him. In the "
        "storyline, Fytch kidnapped his cat and Candido leg-dropped the bag. Bradley beat Candido "
        "in a loser-leaves-town dog collar match on February 26, 1995. He also held the SMW Beat "
        "the Champ Television Championship twice. In December 1995 he made a short WWF run as "
        "Xanta Klaus, an evil Santa brought in by Ted DiBiase.",

        "He debuted in ECW on December 7, 1996, and stayed until the last pay-per-view on January "
        "7, 2001. He won the tag titles from the Dudley Boyz with Masato Tanaka on November 1, "
        "1998, then twice with Spike Dudley in the summer of 1999. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">43</span>'
        '<span class="pull-cap">combined days as ECW tag champion, computed from the title history</span></span>'
        "He worked Terry Funk's 50 Years of Funk card in Amarillo in 1997. In 2009 Funk, as a "
        "guest referee, joined him in an attack at the Gathering of the Juggalos.",

        "WWE brought ECW back in 2006, and he was one of the first men signed. He beat Tanaka at "
        "One Night Stand on June 11, 2006, beat Matt Striker at December to Dismember, and in "
        "late 2007 had an on-screen romance with Kelly Kelly. WWE released him in 2008. He kept "
        "working independents and TNA, and his last match was on December 6, 2015, in Toronto. "
        "He died at home on April 12, 2016, a day after his 44th birthday. The Monmouth County "
        "Prosecutor's Office later listed the cause as a heart attack.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["IND", "ECW", "WWE", "TNA", "ROH"],
        promo_labels={"IND": "SMW &amp; indies", "ECW": "ECW", "WWE": "WWE",
                      "TNA": "TNA", "ROH": "ROH"},
        stats=[
            ("3",  "ECW tag reigns"),
            ("2",  "SMW TV reigns"),
            ("1",  "IWC Heavyweight"),
            ("9",  "Rows vs. the Dudley Boyz"),
            ("2",  "vs. Masato Tanaka"),
            ("2015", "Last match"),
        ],
        lead=("Fifty-two documented bouts: the Boo Bradley run, every ECW tag title change, his "
              "ECW pay-per-view nights, the WWE ECW years and his last match. Smoky Mountain and "
              "independent shows share one filter. No win&ndash;loss total is given because no "
              "verified one exists. Taped television is dated by the taping."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The nights that defined him. Star ratings are left off on purpose: no "
                    "Observer figure was verified for this page."),
    signature=[
        dict(rating="&mdash;", event="Sunday Bloody Sunday II 1995", opponent="Chris Candido",
             stip="Loser-leaves-town dog collar match, as Boo Bradley"),
        dict(rating="&mdash;", event="November to Remember 1998", opponent="The Dudley Boyz",
             stip="First ECW tag title, with Masato Tanaka"),
        dict(rating="&mdash;", event="Heat Wave 1999", opponent="The Dudley Boyz",
             stip="Street fight for the tag titles, with Spike Dudley"),
        dict(rating="&mdash;", event="November to Remember 2000", opponent="Da Baldies",
             stip="Flaming Tables match, with Chilly Willy"),
        dict(rating="&mdash;", event="ECW One Night Stand 2006", opponent="Masato Tanaka",
             stip="Extreme Rules, against his old partner"),
    ],
    signature_count_word="five",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",  "ECW tag reigns"),
            ("43", "Days as ECW tag champion"),
            ("2",  "SMW TV reigns"),
            ("2",  "ECW tag partners"),
        ],
        lead=("ECW dates follow the Wikipedia tag title history. The day counts are computed from "
              "those dates, and the Wikipedia biography is a day off on two of them."),
        rows=[
            dict(ic="E", name="ECW World Tag Team Championship, with Masato Tanaka", count="1",
                 sub="November to Remember, November 1, 1998, from the Dudley Boyz &middot; lost "
                     "back to them on November 6, 1998"),
            dict(ic="E", name="ECW World Tag Team Championship, with Spike Dudley", count="2",
                 sub="Heat Wave, July 18, 1999, from the Dudley Boyz &middot; regained in Toledo on "
                     "August 14, 1999 &middot; lost at The Last Show at the Madhouse on August 26"),
            dict(ic="S", name="SMW Beat the Champ Television Championship", count="2",
                 sub="As Boo Bradley &middot; September 5, 1994, from Lance Storm &middot; "
                     "February 6, 1995, from The Wolfman, lost the same night to Killer Kyle"),
            dict(ic="I", name="IWC Heavyweight Championship", count="1",
                 sub="November 13, 2004, from Shirley Doe &middot; lost back to Doe in a street "
                     "fight on December 11, 2004"),
            dict(ic="M", name="MEWF Mid-Atlantic Championship", count="1",
                 sub="As Boo Bradley, in the Mid Eastern Wrestling Federation"),
            dict(ic="+", name="Other independent titles", count="13",
                 sub="UXW Heavyweight (7) &middot; FTW World Heavyweight (2) &middot; AWWL "
                     "Heavyweight &middot; PWX World Heavyweight &middot; NWS Hardcore &middot; "
                     "NWS Six Man Tag"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Teams &amp; Partners",
        lead="The friend who turned on him, the partner with the other chair, and the men he won gold with.",
        cards=[
            dict(era="SMW &middot; 1994",
                 name="Chris Candido &amp; Boo Bradley",
                 members="Chris Candido, Boo Bradley, with Tammy Fytch",
                 desc="His childhood friend from the Monster Factory, as his tag partner. Candido "
                      "turned on him after the December 28, 1994 loss to Tracy Smothers and Cactus Jack."),
            dict(era="ECW &middot; 1997&ndash;2010",
                 name="The Hardcore Chair Swingin' Freaks",
                 members="Balls Mahoney, Axl Rotten",
                 desc="Teamed from August 1997. They chased the tag titles in 1997 and 1998 and "
                      "reunited in TNA in 2010, where Mahoney said he was done teaming with Rotten."),
            dict(era="ECW &middot; 1998",
                 name="Balls Mahoney &amp; Masato Tanaka",
                 members="Balls Mahoney, Masato Tanaka",
                 desc="Took the tag titles from the Dudley Boyz at November to Remember 1998 and "
                      "held them five days."),
            dict(era="ECW &middot; 1999",
                 name="Balls Mahoney &amp; Spike Dudley",
                 members="Balls Mahoney, Spike Dudley",
                 desc="Two tag title reigns in the summer of 1999, both won from the Dudley Boyz."),
            dict(era="ECW &middot; 2000&ndash;2001",
                 name="Balls Mahoney &amp; Chilly Willy",
                 members="Balls Mahoney, Chilly Willy",
                 desc="Beat Da Baldies in a Flaming Tables match and worked ECW's final pay-per-view."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names, one big man from the Jersey Shore.",
        cards=[
            dict(mono="AS", era="New Jersey &middot; late 1980s", name="Abbudah Singh",
                 desc="A fireball thrower on the local circuit. He once scorched Abdullah the "
                      "Butcher's chest by accident."),
            dict(mono="JR", era="WWF &middot; 1992&ndash;1993", name="Jon Rechner",
                 desc="Enhancement matches on Superstars and Wrestling Challenge against Papa "
                      "Shango, Marty Jannetty and Virgil."),
            dict(mono="BB", era="SMW &middot; 1994&ndash;1995", name="Boo Bradley",
                 desc="The Boo Radley parody. Abused by Candido and Tammy Fytch, then the fan "
                      "favorite who ran Candido out of town."),
            dict(mono="XK", era="WWF &middot; December 1995", name="Xanta Klaus",
                 desc="An evil Santa from the South Pole who stole presents. Ted DiBiase introduced "
                      "him at In Your House 5. Three appearances, then gone."),
            dict(mono="BM", era="ECW &middot; WWE &middot; 1996&ndash;2015", name="Balls Mahoney",
                 desc="The chair swinger. Fans chanted &ldquo;Balls!&rdquo; on his punches and "
                      "&ldquo;Nuts!&rdquo; when opponents hit back."),
            dict(mono="KM", era="TNA &middot; 2010", name="Kahoneys",
                 desc="The name TNA used at Hardcore Justice, against Team 3D."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From setting up rings as a teenager to the last ECW pay-per-view.",
        rows=[
            dict(year="1987", title="Monster Factory",
                 desc="Trains under Larry Sharpe with Chris Candido and debuts at 15."),
            dict(year="1992", title="WWF enhancement work",
                 desc="Loses on WWF television as Jon Rechner from September 1992 to July 1993."),
            dict(year="1994", title="Boo Bradley",
                 desc="Wins the SMW Beat the Champ TV title on September 5. Teams with Candido "
                      "until Candido turns on him on December 28."),
            dict(year="1995", title="Dog collar, then Xanta Klaus",
                 desc="Beats Candido in a loser-leaves-town dog collar match on February 26. "
                      "Appears in the WWF as Xanta Klaus on December 17."),
            dict(year="1996", title="ECW",
                 desc="Debuts as Balls Mahoney at Holiday Hell on December 7, beating Devon Storm."),
            dict(year="1997", title="The chair and Axl Rotten",
                 desc="Teams with Axl Rotten from August. Wins on Terry Funk's 50 Years of Funk "
                      "card in Amarillo on September 11."),
            dict(year="1998", title="Tag champion with Tanaka",
                 desc="Wins the ECW tag titles from the Dudley Boyz on November 1. Loses them five "
                      "days later."),
            dict(year="1999", title="Two more reigns",
                 desc="Wins the tag titles with Spike Dudley at Heat Wave on July 18 and again in "
                      "Toledo on August 14. Challenges Rob Van Dam for the TV title in September."),
            dict(year="2001", title="The last ECW show",
                 desc="Works ECW's final pay-per-view, Guilty as Charged, on January 7."),
            dict(year="2005", title="One Night Stand",
                 desc="No match at the June 12 reunion, but brawls with Axl Rotten and then with "
                      "the Raw and SmackDown invaders."),
            dict(year="2006", title="WWE's ECW",
                 desc="Among the first signings. Beats Tanaka at One Night Stand on June 11 and "
                      "Matt Striker at December to Dismember on December 3."),
            dict(year="2007", title="Kelly Kelly",
                 desc="Loses a front tooth in a match with Kevin Thorn in January. Kelly Kelly asks "
                      "him out on October 17."),
            dict(year="2008", title="Released",
                 desc="Last WWE match on the February 29 SmackDown. WWE releases him later in 2008."),
            dict(year="2009", title="Funk as referee",
                 desc="Terry Funk, guest referee at the Gathering of the Juggalos, joins his attack "
                      "on 2 Tuff Tony on August 8."),
            dict(year="2010", title="Kahoneys",
                 desc="Loses a street fight to Team 3D with Axl Rotten at TNA Hardcore Justice on "
                      "August 8. Works ROH in May and September."),
            dict(year="2015", title="Last match",
                 desc="Wins a Flaming Tables match in Toronto on December 6."),
            dict(year="2016", title="Died",
                 desc="Dies at home on April 12, at 44. WWE, Tommy Dreamer and Mick Foley pay "
                      "tribute."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The friend, the brothers, and the old partner.",
        cards=[
            dict(name="Chris Candido",
                 desc="Childhood friend and SMW partner who turned on him in 1994. Bradley ran him "
                      "out of SMW in a dog collar match. Rechner later named his son after him."),
            dict(name="The Dudley Boyz",
                 desc="He won the ECW tag titles from them three times and lost them back three "
                      "times, then faced them again in 2005 and as Team 3D in 2010."),
            dict(name="The F.B.I.",
                 desc="The 1997 and 1998 tag feud with Axl Rotten, including a win, a rematch loss "
                      "and a title four-way."),
            dict(name="Masato Tanaka", slug="masato-tanaka",
                 desc="Partner for the 1998 tag title win. Opponent at Hardcore Heaven 2000 and at "
                      "One Night Stand 2006, where Mahoney won."),
            dict(name="Kevin Thorn",
                 desc="The 2006 to 2007 feud on WWE's ECW. Thorn and Ariel cost him a match, and he "
                      "lost a real front tooth in one of their bouts."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="What people remember besides the matches.",
        rows=[
            dict(when="1990s", title="&ldquo;Big Balls&rdquo;", kind="Entrance",
                 desc="He came out to AC/DC's &ldquo;Big Balls&rdquo; and led the crowd in the chorus."),
            dict(when="1995", title="Xanta Klaus", kind="Character",
                 desc="A one-month WWF Christmas gimmick at In Your House 5: Seasons Beatings."),
            dict(when="2006", title="&ldquo;Balls!&rdquo; and &ldquo;Nuts!&rdquo;", kind="Crowd",
                 desc="The chant on WWE's ECW: one word for his punch, the other for the reply."),
            dict(when="2007", title="Kelly Kelly", kind="Storyline",
                 desc="An on-screen romance on ECW after she asked him out on October 17, 2007."),
            dict(when="2016", title="Tributes", kind="Legacy",
                 desc="WWE issued a statement. Tommy Dreamer called him &ldquo;my friend ECW "
                      "Original Balls Mahoney.&rdquo; Mick Foley thought of &ldquo;his little boy he "
                      "loved so dearly.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The marks, with the caveats stated plainly.",
        stats=[
            ("3",  "ECW tag reigns"),
            ("2",  "Tag partners"),
            ("28", "Years in the ring"),
        ],
        rows=[
            dict(name="Three ECW tag title reigns, all won from the Dudley Boyz",
                 sub="With Masato Tanaka in 1998 and with Spike Dudley twice in 1999."),
            dict(name="On the card for ECW's last pay-per-view",
                 sub="Guilty as Charged, January 7, 2001, with Chilly Willy."),
            dict(name="One of the first signings of WWE's ECW",
                 sub="Part of the 2006 relaunch, and a winner at One Night Stand that June."),
            dict(name="Ran Chris Candido out of Smoky Mountain",
                 sub="Loser-leaves-town dog collar match, February 26, 1995."),
            dict(name="Wrestled from age 15 to 43",
                 sub="Debut in 1987, last match December 6, 2015."),
        ],
        footnote=("Not published: a career win-loss total, star ratings, a finisher and an "
                  "entrance-theme band. None could be verified well enough."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Balls_Mahoney"),
        dict(k="Wikipedia", v="Chris Candido and the Boo Bradley storyline",
             href="https://en.wikipedia.org/wiki/Chris_Candido"),
        dict(k="Wrestling-Titles", v="SMW Beat the Champ TV title history",
             href="https://www.wrestling-titles.com/us/tn/e/smw/smw-tv.html"),
        dict(k="Wikipedia", v="ECW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="Terry Funk's WrestleFest",
             href="https://en.wikipedia.org/wiki/Terry_Funk%27s_WrestleFest"),
        dict(k="WWE", v="One Night Stand all-time results",
             href="https://www.wwe.com/shows/onenightstand/history/alltimeresults"),
        dict(k="Wrestling Inc", v="WWE and wrestlers on his death",
             href="https://www.wrestlinginc.com/news/2016/04/wwe-609684/"),
        dict(k="Wrestling Inc", v="Cause of death announced",
             href="https://www.wrestlinginc.com/news/2016/08/cause-of-death-for-balls-mahoney-announced-616561"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was Balls Mahoney?",
            a="Jonathan Rechner, a wrestler from Spring Lake Heights, New Jersey, best known for "
              "swinging steel chairs in ECW from 1996 to 2001. He won the ECW tag titles three "
              "times and returned for WWE's ECW brand from 2006 to 2008.",
            q_ld="Who was Balls Mahoney?",
            a_ld="Balls Mahoney was the ring name of Jonathan Rechner, an American professional "
                 "wrestler from Spring Lake Heights, New Jersey. He wrestled for ECW from 1996 to "
                 "2001, won the ECW World Tag Team Championship three times, and worked for WWE's "
                 "ECW brand from 2006 to 2008."),
        dict(
            q="When did Balls Mahoney die?",
            a="On April 12, 2016, at his home in Spring Lake Heights, a day after his 44th "
              "birthday. In August 2016 the Monmouth County Prosecutor's Office listed the cause "
              "as heart disease, a heart attack.",
            q_ld="When and how did Balls Mahoney die?",
            a_ld="Balls Mahoney (Jonathan Rechner) died on April 12, 2016, at 44, at his home in "
                 "Spring Lake Heights, New Jersey. The Monmouth County Prosecutor's Office listed "
                 "the cause as hypertensive and atherosclerotic cardiovascular disease, a heart "
                 "attack."),
        dict(
            q="Was Balls Mahoney Boo Bradley?",
            a="Yes. He was Boo Bradley in Smoky Mountain Wrestling in 1994 and 1995, a parody of "
              "Boo Radley from To Kill a Mockingbird. He held the SMW Beat the Champ TV title "
              "twice under that name.",
            q_ld="Was Balls Mahoney the same wrestler as Boo Bradley?",
            a_ld="Yes. Jonathan Rechner wrestled as Boo Bradley in Smoky Mountain Wrestling in 1994 "
                 "and 1995 before becoming Balls Mahoney in ECW in December 1996."),
        dict(
            q="What happened between Boo Bradley and Chris Candido?",
            a="They started as partners. After a loss on December 28, 1994, Candido turned on him, "
              "and in the storyline Tammy Fytch took his cat. Bradley beat Candido in a "
              "loser-leaves-town dog collar match on February 26, 1995.",
            q_ld="What was the Boo Bradley and Chris Candido storyline in SMW?",
            a_ld="In Smoky Mountain Wrestling, Chris Candido and Tammy Fytch used Boo Bradley as a "
                 "partner and turned on him in December 1994, with a storyline in which they "
                 "kidnapped his cat. Bradley beat Candido in a loser-leaves-town dog collar match "
                 "at Sunday Bloody Sunday II on February 26, 1995."),
        dict(
            q="How many times was Balls Mahoney ECW tag team champion?",
            a="Three. Once with Masato Tanaka, from November 1, 1998, and twice with Spike Dudley, "
              "from July 18 and August 14, 1999. All three were won from the Dudley Boyz.",
            q_ld="How many times did Balls Mahoney win the ECW World Tag Team Championship?",
            a_ld="Balls Mahoney won the ECW World Tag Team Championship three times: with Masato "
                 "Tanaka on November 1, 1998, and with Spike Dudley on July 18, 1999 and August 14, "
                 "1999. Each time he beat the Dudley Boyz."),
        dict(
            q="Who was Axl Rotten to Balls Mahoney?",
            a="His regular ECW partner from August 1997. The two chair swingers were called the "
              "Hardcore Chair Swingin' Freaks. They teamed again in TNA in 2010.",
            q_ld="Who was Balls Mahoney's tag team partner Axl Rotten?",
            a_ld="Axl Rotten was Balls Mahoney's regular ECW tag team partner from August 1997. The "
                 "pair were known as the Hardcore Chair Swingin' Freaks and teamed again at TNA "
                 "Hardcore Justice in 2010."),
        dict(
            q="Did Balls Mahoney work with Terry Funk?",
            a="On the same cards, yes. He won on Funk's 50 Years of Funk show in Amarillo on "
              "September 11, 1997. At the 2009 Gathering of the Juggalos, Funk was guest referee "
              "and joined Mahoney in attacking 2 Tuff Tony.",
            q_ld="What was Balls Mahoney's connection to Terry Funk?",
            a_ld="Balls Mahoney wrestled on Terry Funk's WrestleFest card in Amarillo, Texas, on "
                 "September 11, 1997, and at the 2009 Gathering of the Juggalos Funk, as guest "
                 "referee, joined Mahoney and Viscera in attacking 2 Tuff Tony."),
        dict(
            q="Did Balls Mahoney wrestle at ECW One Night Stand?",
            a="At the 2005 reunion he had no match but brawled with Axl Rotten and the WWE "
              "invaders. At One Night Stand 2006 he beat Masato Tanaka in an Extreme Rules match.",
            q_ld="Did Balls Mahoney appear at ECW One Night Stand?",
            a_ld="Yes. Balls Mahoney brawled at ECW One Night Stand on June 12, 2005 without a "
                 "match, and beat Masato Tanaka in an Extreme Rules match at ECW One Night Stand on "
                 "June 11, 2006."),
        dict(
            q="What was the Kelly Kelly storyline?",
            a="On WWE's ECW in 2007, Kelly Kelly showed concern for him after a loss to The Miz on "
              "August 7. She asked him out on October 17, and they became an on-screen couple.",
            q_ld="Was Balls Mahoney in a storyline with Kelly Kelly?",
            a_ld="Yes. On WWE's ECW brand in 2007, Kelly Kelly began an on-screen romance with Balls "
                 "Mahoney after asking him out on the October 17, 2007 episode."),
        dict(
            q="Was Balls Mahoney Xanta Klaus?",
            a="Yes. He played Xanta Klaus, an evil Santa introduced by Ted DiBiase, at the WWF's "
              "In Your House 5 on December 17, 1995. The character made three appearances.",
            q_ld="Did Balls Mahoney play Xanta Klaus in the WWF?",
            a_ld="Yes. Jonathan Rechner, later Balls Mahoney, played Xanta Klaus, an evil Santa "
                 "character introduced by Ted DiBiase at WWF In Your House 5 on December 17, 1995."),
        dict(
            q="When was Balls Mahoney's last match?",
            a="December 6, 2015, at A Very Deathproof Christmas in Toronto. He beat Shaunymo in a "
              "Flaming Tables match.",
            q_ld="When was Balls Mahoney's final match?",
            a_ld="Balls Mahoney's final match was on December 6, 2015, in Toronto, Ontario, where he "
                 "beat Shaunymo in a Flaming Tables match."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jonathan Rechner"),
        dict(label="Born", value="April 11, 1972", sub="Spring Lake Heights, New Jersey"),
        dict(label="Died", value="April 12, 2016", sub="Spring Lake Heights, New Jersey &middot; age 44"),
        dict(label="Billed from", value="Nutley, New Jersey"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm (billed)"),
        dict(label="Weight", value="305 lb", sub="138 kg (billed)"),
        dict(label="Debut", value="1987", sub="at 15; ECW debut December 7, 1996"),
        dict(label="Trained by", value="Larry Sharpe", sub="Monster Factory"),
        dict(label="Signature", value="Steel chair"),
        dict(label="Also known as", value="Boo Bradley &middot; Xanta Klaus &middot; Abbudah Singh"),
        dict(label="Status", value="Legacy", sub="ECW Original; died 2016"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1972-04-11",
    bornplace="Spring Lake Heights, New Jersey, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=138,
    ld=dict(
        alternateName=["Jonathan Rechner", "Jon Rechner", "Boo Bradley", "Xanta Klaus",
                       "Abbudah Singh", "Ballz Mahoney", "Kahoneys Mahoney"],
        award=["ECW World Tag Team Championship (3 reigns: 1 with Masato Tanaka, 2 with Spike Dudley)",
               "SMW Beat the Champ Television Championship (2 reigns)",
               "IWC Heavyweight Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "ECW", "Smoky Mountain Wrestling",
                    "WWE"],
        description="Balls Mahoney, born Jonathan Rechner in Spring Lake Heights, New Jersey "
                    "(1972-2016), was an American professional wrestler. He wrestled as Boo Bradley "
                    "in Smoky Mountain Wrestling, won the ECW World Tag Team Championship three "
                    "times with Masato Tanaka and Spike Dudley, and worked for WWE's ECW brand from "
                    "2006 to 2008. He died on April 12, 2016.",
        sameAs=["https://en.wikipedia.org/wiki/Balls_Mahoney"],
    ),
)
