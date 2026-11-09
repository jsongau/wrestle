# -*- coding: utf-8 -*-
"""Andre the Giant - dossier data.

Built from data/andre-the-giant.md (web-verified November 9, 2026). Sources: Wikipedia (Andre
the Giant; WrestleMania III, IV, V; The Main Event I; Survivor Series 1987; SummerSlam 1988; the
1971-2010 World Tag Team title list; the memorial battle royal; MSG Series; the original IWGP
title; The Princess Bride), WWE.com (superstar profile, WWE Championship title history,
WrestleMania 31 battle royal), andrethegiant.com (the estate's official biography),
Wrestlenomics, wrestling-titles.com, puroresu.com, Legacy of Wrestling, Wrestling Inc, F4W,
eWrestlingNews and PDR Wrestling. Every record row carries a day-precision date.

Memorial page. Andre Rene Roussimoff died in his sleep in a Paris hotel room in January 1993,
aged 46. The reported cause (congestive heart failure) is stated once, plainly. The status line
describes legacy only. Sources split on the date: WWE.com and Wikipedia give January 28, the
estate site and Legacy of Wrestling give January 27. Wikipedia's account (back in his room about
1 a.m., found about twelve hours later) explains the split, so the page prints both and flags it.
The display name stays "Andre the Giant" (no accent) because every other dossier on the site
writes it that way and the autolinker matches on this page's Person name.

Harvest audit: the old page carried a fabricated 612-97-24 record with an 83% win rate and a
finish-method breakdown, an Intercontinental Championship "claim" that has no source, "multiple"
tag title reigns (there was one, with Haku), a 1989 heel turn "with DiBiase" (the turn was 1987
with Bobby Heenan), the claim that Hogan broke the streak at The Main Event (WrestleMania III
came first, and The Main Event was an Andre win), and an unverifiable October 3, 1987 Saturday
Night's Main Event row against Jake Roberts. All dropped or corrected.

Deliberate omissions:
  * No walk-out theme band. No entrance theme with a verifiable streaming link was found.
  * No social links or pulse. He died in 1993.
  * No career win-loss total. None verified anywhere.
  * Signature cards carry no star rating: no Wrestling Observer grade was verified for any
    Andre match. The two PWI Match of the Year awards are cited instead.
  * The 1968 FFCP title, the Lawler, Kowalski and Don Leo Jonathan losses, the last WWF match
    (May 11, 1991) and the last match (December 4, 1992) have no record rows: sources give only
    the year or omit the result and opponents. They appear in prose and the timeline.
  * The 1986 Akira Maeda match is left out: sources disagree on its date.
"""

ROWS = [
    dict(result="W", date="1970-01-18", promo="IWE", type="tag", landmark=True,
         event="IWE, Fukuoka", opponent="Thunder Sugiyama & Great Kusatsu",
         stip="Tag, with Michael Nador, as Monster Roussimoff. His first title in Japan",
         title="IWA World Tag Team Championship"),
    dict(result="L", date="1970-02-03", promo="IWE", type="tag",
         event="IWE, Hiroshima", opponent="Thunder Sugiyama & Great Kusatsu",
         stip="Tag, with Michael Nador. The reign lasts 16 days",
         title="IWA World Tag Team Championship"),
    dict(result="W", date="1973-03-24", promo="WWF", type="tag",
         event="WWWF, Philadelphia", opponent="Frank Valois & Bull Pometti",
         stip="Handicap match, his WWWF debut", title=""),
    dict(result="W", date="1973-03-26", promo="WWF", landmark=True,
         event="WWWF, Madison Square Garden", opponent="Buddy Wolfe",
         stip="Singles, his Garden debut", title=""),
    dict(result="D", date="1974-12-15", promo="INT",
         event="São Paulo, Brazil", opponent="Antonio Inoki",
         stip="Singles, a draw", title=""),
    dict(result="W", date="1976-06-25", promo="WWF",
         event="Showdown at Shea", opponent="Chuck Wepner",
         stip="Wrestler vs boxer, won by count-out", title=""),
    dict(result="W", date="1980-08-09", promo="WWF", landmark=True,
         event="Showdown at Shea", opponent="Hulk Hogan",
         stip="Singles. Hogan slammed him and still lost, seven years before WrestleMania III",
         title=""),
    dict(result="W", date="1981-11-14", promo="WWF",
         event="Philadelphia", opponent="Killer Khan",
         stip="Mongolian stretcher match. PWI Match of the Year 1981", title=""),
    dict(result="W", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I, Madison Square Garden", opponent="Big John Studd",
         stip="$15,000 body slam challenge", title=""),
    dict(result="L", date="1985-06-11", promo="JPN",
         event="New Japan, IWGP title match", opponent="Antonio Inoki",
         stip="Singles, after winning the 1985 IWGP League final on June 7",
         title="Original IWGP title (1983–87)"),
    dict(result="W", date="1986-04-07", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 2, Rosemont Horizon", opponent="19 wrestlers and NFL players",
         stip="20-man battle royal, last eliminating Bret Hart", title=""),
    dict(result="L", date="1987-03-29", promo="WWF", landmark=True,
         event="WrestleMania III, Pontiac Silverdome", opponent="Hulk Hogan",
         stip="Singles, 12:01. The slam and leg drop, before a billed 93,173",
         title="WWF Championship"),
    dict(result="W", date="1987-11-26", promo="WWF", type="tag",
         event="Survivor Series, Richfield Coliseum", opponent="Team Hogan",
         stip="5-on-5 elimination. Sole survivor, last eliminating Bam Bam Bigelow", title=""),
    dict(result="W", date="1988-02-05", promo="WWF", landmark=True,
         event="The Main Event, Indianapolis", opponent="Hulk Hogan",
         stip="Singles, live on NBC. The twin-referee finish, then the belt goes to DiBiase",
         title="WWF Championship"),
    dict(result="D", date="1988-03-27", promo="WWF",
         event="WrestleMania IV, Atlantic City", opponent="Hulk Hogan",
         stip="Title tournament quarterfinal, double disqualification, 5:52",
         title="WWF Championship tournament"),
    dict(result="L", date="1988-07-31", promo="WWF",
         event="WrestleFest, Milwaukee", opponent="Hulk Hogan",
         stip="Steel cage", title=""),
    dict(result="L", date="1988-08-29", promo="WWF", type="tag",
         event="SummerSlam, Madison Square Garden", opponent="Hulk Hogan & Randy Savage",
         stip="Tag, with Ted DiBiase. Jesse Ventura refereed, 14:43", title=""),
    dict(result="L", date="1989-04-02", promo="WWF",
         event="WrestleMania V, Atlantic City", opponent="Jake Roberts",
         stip="Disqualification, 9:44. Big John Studd refereed", title=""),
    dict(result="L", date="1989-12-11", promo="WWF",
         event="WWF, Cape Girardeau", opponent="The Ultimate Warrior",
         stip="Singles, over in 20 seconds", title=""),
    dict(result="W", date="1989-12-13", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Huntsville", opponent="Demolition",
         stip="Tag, with Haku as the Colossal Connection. Aired December 30",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1990-04-01", promo="WWF", type="tag",
         event="WrestleMania VI, SkyDome", opponent="Demolition",
         stip="Tag, with Haku, who wrestled the whole match", title="WWF Tag Team Championship"),
]

DATA = dict(
    slug="andre-the-giant",
    name="Andre the Giant",
    realname="André René Roussimoff",
    epithet="The Eighth Wonder of the World",
    hook="Record & Legacy",
    art="andre-the-giant",

    meta_desc=("Andre the Giant: WWF Champion in 1988, the WrestleMania III main event against Hulk "
               "Hogan, the first WWF Hall of Famer, and the truth about the undefeated streak. "
               "Sourced record, titles, Japan, film and career."),
    og_desc=("The Eighth Wonder of the World: France, Japan, the WWF, a billed 93,173 at "
             "WrestleMania III, a WWF title he held for under a day, Fezzik, and the first Hall "
             "of Fame induction in 1993."),
    tw_desc="Andre the Giant: WrestleMania III, the 1988 title sale, Fezzik, and the first WWF Hall of Famer.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1966",
    height_imp="7&#8242;4&#8243;",
    weight_lb="520",
    world_titles="1",
    vitals_tagline="The Eighth Wonder of the World",
    support_note="Hall of Fame &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="HOF", title="WWE Hall of Fame", sub="Class of 1993 profile on WWE.com",
             tag="Read", href="https://www.wwe.com/superstars/andrethegiant"),
        dict(ic="AG", title="Official Andre the Giant site", sub="The estate's biography",
             tag="Read", href="https://andrethegiant.com/biography/"),
        dict(ic="PB", title="The Princess Bride", sub="Fezzik, 1987", tag="Watch",
             href="https://en.wikipedia.org/wiki/The_Princess_Bride_(film)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Géant Ferré &middot; Monster Roussimoff &middot; WWF Champion 1988 &middot; Hall of Fame 1993",
    hero_tag="Coulommiers, France &middot; billed from Grenoble &middot; "
             "<em>France &middot; Japan &middot; Montreal &middot; WWWF/WWF &middot; 1966&ndash;1992</em>",
    now_label="1946&ndash;1993",
    now_bold="Died January 1993, at 46",
    now_tail=(" &middot; in his sleep in Paris &middot; the first WWF Hall of Famer, 1993 &middot; "
              "WrestleMania III honored as the Immortal Moment, 2026"),
    hstats=[
        dict(value="1",    x=True,  label="WWF Championship"),
        dict(value="1",    x=True,  label="WWF Tag Title"),
        dict(value="6",    x=False, label="WrestleMania Cards"),
        dict(value="1993", x=False, label="First Hall of Famer"),
    ],
    ghost_link="From a farm in Molien to the first name in the Hall of Fame",
    vlabel="Est. 1966 &middot; via Paris",
    mono="AG",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Andre the Giant</b> was the one wrestler every territory wanted and none could keep. "
        "Born André René Roussimoff in France in 1946, he grew to a billed 7&#8242;4&#8243; and "
        "520 pounds because of gigantism, and promoters on four continents sold tickets on the "
        "sight of him. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1993</span>'
        '<span class="pull-cap">the year he became the first, and only, inductee of the new WWF Hall of Fame</span></span>'
        "The concrete record: one WWF Championship, held for under a day in 1988 and handed to "
        "Ted DiBiase; one WWF Tag Team Championship, with Haku; six WrestleMania cards, from the "
        "body slam challenge at the first one to the tag title loss at the sixth; and the main "
        "event of WrestleMania III against Hulk Hogan, the match that defined the 1980s boom. In "
        "1993 he became the first inductee of the WWF Hall of Fame, and in 2026 that WrestleMania "
        "III match was inducted on its own as the Immortal Moment.",

        "Two numbers attached to him need setting straight. The first is the streak. WWE.com "
        "still lists him as undefeated for nearly 15 years, and before WrestleMania III Gorilla "
        "Monsoon said he had not been pinned or submitted in that time. The accurate version is "
        "narrower: he took count-out and disqualification losses in the WWF, but no WWF opponent "
        "pinned him or made him submit before Hogan did. Outside the WWF he lost often. Don Leo "
        "Jonathan and Killer Kowalski pinned him in 1972, Strong Kobayashi and Antonio Inoki made "
        "him submit, Jerry Lawler beat him by knockout in Memphis in 1975, and Canek beat him in "
        "Mexico in 1984. Hogan had even slammed him before, at Shea Stadium in 1980, in a match "
        "Andre won. The second number is the crowd. The WWF announced 93,173 at the Pontiac "
        "Silverdome. Promoter Zane Bresloff's figure, printed by Dave Meltzer, is about 78,000, "
        "and a 2023 seat count by Wrestlenomics lands near 84,700. This page prints 93,173 only as "
        "the billed number.",

        "He grew up on his father's farm in Molien and left school at 14. At 18 he moved to "
        "Paris, where promoter Robert Lageat trained him at night while he worked as a mover by "
        "day. He debuted in 1966 as Géant Ferré, won the French FFCP heavyweight title in 1968, "
        "and wrestled in Britain in 1969. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1970</span>'
        '<span class="pull-cap">IWA World Tag Team Champion in Japan with Michael Nador, as Monster Roussimoff</span></span>'
        "In January 1970 he won the IWA World Tag Team Championship in Japan as Monster "
        "Roussimoff, and doctors there first told him he had acromegaly. Montreal followed in "
        "1971, then Vincent J. McMahon's WWWF in March 1973, where he was booked as a traveling "
        "attraction rather than a weekly regular. New Japan Pro-Wrestling made him a fixture for more than a "
        "decade: he won the 1981 MSG Tag League with René Goulet, the 1982 MSG League and the "
        "1985 IWGP League, and lost the title match that followed to Inoki on June 11, 1985.",

        "The late WWF run is the part most fans know. He won the body slam challenge at "
        "WrestleMania I and the battle royal at WrestleMania 2, then turned on Hogan in 1987 with "
        "Bobby Heenan in his corner. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">33M</span>'
        '<span class="pull-cap">viewers for The Main Event on NBC, February 5, 1988, a record for American televised wrestling</span></span>'
        "On The Main Event on February 5, 1988, before 33 million NBC viewers, he pinned Hogan "
        "with Earl Hebner standing in for his twin brother Dave, then handed the belt to Ted "
        "DiBiase. WWF President Jack Tunney ruled the sale invalid and vacated the title, and the "
        "WrestleMania IV tournament filled it. He won the tag titles with Haku as the Colossal "
        "Connection in December 1989 and lost them to Demolition at WrestleMania VI, a match his "
        "body would not let him work. He played Fezzik in The Princess Bride in 1987, toured All "
        "Japan with Giant Baba from 1990 to 1992, and wrestled his last match there on December "
        "4, 1992.",

        "He died in his sleep in a Paris hotel room in January 1993, aged 46, after traveling to "
        "France for his father's funeral. The reported cause was congestive heart failure. "
        "Sources split on the date: WWE.com gives January 28, while the estate's official site "
        "gives January 27, a gap explained by his being found about twelve hours after he "
        "returned to his room overnight. Weeks later the WWF made him the first inductee of its "
        "Hall of Fame. Since 2014 WWE has held the Andre the Giant Memorial Battle Royal every "
        "WrestleMania week except 2020; Big Show, presented in WCW in 1995 as his storyline son, "
        "won it in 2015.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "IWE", "JPN", "INT"],
        promo_labels={"WWF": "WWWF/WWF", "IWE": "IWE", "JPN": "New Japan", "INT": "Abroad"},
        stats=[
            ("1&times;", "WWF title, 1988"),
            ("1&times;", "WWF tag title"),
            ("6",        "WrestleMania cards"),
            ("12:01",    "WrestleMania III"),
            ("1966",     "Debut"),
            ("1992",     "Last match"),
        ],
        lead=("Twenty-one documented bouts across twenty years. This is a highlight subset, not a "
              "career count, and no career win&ndash;loss total is published because none was "
              "verified. The old page's 612&ndash;97 record had no source. France, Montreal and "
              "most of the Japan years sit outside this ledger because sources give only years "
              "for those matches. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Six nights the legend rests on. No Wrestling Observer star rating was "
                    "verified for any of them, so none is printed. Two won PWI Match of the Year: "
                    "the 1981 Killer Khan stretcher match and the 1988 Main Event."),
    signature=[
        dict(rating="&mdash;", event="WrestleMania III, 1987", opponent="Hulk Hogan",
             stip="WWF Championship. The slam, before a billed 93,173"),
        dict(rating="&mdash;", event="The Main Event, 1988", opponent="Hulk Hogan",
             stip="WWF Championship. The twin-referee finish and the sale to DiBiase"),
        dict(rating="&mdash;", event="Showdown at Shea, 1980", opponent="Hulk Hogan",
             stip="Hogan slams him seven years early, and Andre wins"),
        dict(rating="&mdash;", event="WrestleMania I, 1985", opponent="Big John Studd",
             stip="The $15,000 body slam challenge"),
        dict(rating="&mdash;", event="Philadelphia, 1981", opponent="Killer Khan",
             stip="Mongolian stretcher match. PWI Match of the Year"),
        dict(rating="&mdash;", event="Survivor Series, 1987", opponent="Team Hogan",
             stip="Sole survivor of the first Survivor Series main event"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Championship"),
            ("1&times;", "WWF Tag Team"),
            ("4",        "New Japan tournaments"),
            ("1993",     "Hall of Fame"),
        ],
        lead=("One world title, held for under a day, and a handful of tag and tournament "
              "honors spread across France, Japan and the United States. The French title is "
              "styled a world championship but is a national belt, so it is not counted as a "
              "world title here."),
        rows=[
            dict(ic="W", name="WWF Championship", count="1",
                 sub='1988, def. Hulk Hogan on The Main Event, February 5, Indianapolis. WWE.com '
                     'records the reign as under one day. He surrendered the belt to Ted DiBiase, '
                     'and Jack Tunney vacated it &middot; '
                     '<a href="/titles/undisputed-wwe-championship/">title lineage</a>'),
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Haku as the Colossal Connection &middot; won from Demolition at a "
                     "Superstars taping in Huntsville on December 13, 1989 (aired December 30) "
                     "&middot; lost to Demolition at WrestleMania VI on April 1, 1990 &middot; "
                     "109 days"),
            dict(ic="J", name="IWA World Tag Team Championship (IWE)", count="1",
                 sub="With Michael Nador, as Monster Roussimoff &middot; won January 18, 1970 in "
                     "Fukuoka from Thunder Sugiyama and Great Kusatsu &middot; lost to them "
                     "February 3, 1970 in Hiroshima"),
            dict(ic="F", name="FFCP World Heavyweight Championship (France)", count="1",
                 sub="1968, def. Franz van Buyten &middot; a national title despite the name"),
            dict(ic="U", name="NWA United States Tag Team Championship (Tri-State)", count="1",
                 sub="With Dusty Rhodes"),
            dict(ic="N", name="New Japan tournaments", count="4",
                 sub="MSG Tag League 1981, with René Goulet &middot; MSG League 1982 &middot; "
                     "IWGP League 1985 &middot; Sagawa Express Cup 1986 &middot; inducted into "
                     "the Greatest 18 Club"),
            dict(ic="H", name="WWF/WWE Hall of Fame", count="2",
                 sub='Inaugural and sole inductee, 1993 &middot; WrestleMania III with Hulk Hogan '
                     'inducted as the <a href="/hall-of-fame/2026/">2026 Immortal Moment</a>, '
                     'accepted by his daughter Robin and Nick Hogan'),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He spent most of his career alone. These are the four alliances that mattered.",
        cards=[
            dict(era="WWF &middot; 1987&ndash;1990",
                 name="The Heenan Family",
                 members="Bobby Heenan, Andre the Giant, and the manager's other clients",
                 desc="Bobby Heenan was in his corner for the 1987 turn on Hogan, WrestleMania "
                      "III, and the late WWF heel run. Heenan sat at ringside for WrestleMania "
                      "V against Jake Roberts."),
            dict(era="WWF &middot; 1988",
                 name="The Mega Bucks",
                 members="Ted DiBiase, Andre the Giant, with Virgil",
                 desc="The partnership built on the February 1988 title sale. Andre stood at "
                      "ringside for DiBiase through the WrestleMania IV tournament, and the pair "
                      "lost to the Mega Powers in the first SummerSlam main event on August 29, "
                      "1988."),
            dict(era="WWF &middot; 1989&ndash;1990",
                 name="The Colossal Connection",
                 members="Andre the Giant, Haku",
                 desc="His only WWF tag title: won from Demolition on December 13, 1989 and held "
                      "109 days. By WrestleMania VI his body would not let him work, and Haku "
                      "wrestled the whole title loss alone."),
            dict(era="All Japan &middot; 1990&ndash;1992",
                 name="With Giant Baba",
                 members="Giant Baba, Andre the Giant",
                 desc="His last regular partner. He toured All Japan three times a year with "
                      "Baba and shared a special award in the 1991 Real World Tag League. His "
                      "final match, on December 4, 1992, was a six-man with Baba and Rusher "
                      "Kimura."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One body, several names. The billing changed by country more than by character.",
        cards=[
            dict(mono="GF", era="France &amp; Montreal &middot; 1966&ndash;1972", name="Géant Ferré",
                 desc="Named for Grand Ferré, a giant of Picardy folklore, and later Jean Ferré in "
                      "Quebec. He sold out the Montreal Forum and won the French FFCP title in "
                      "1968."),
            dict(mono="MR", era="IWE, Japan &middot; 1970", name="Monster Roussimoff",
                 desc="The name on his first Japan tour, where he won the IWA tag titles with "
                      "Michael Nador and learned he had acromegaly."),
            dict(mono="AG", era="WWWF/WWF &middot; 1973&ndash;1987", name="The Eighth Wonder of the World",
                 desc="Vincent J. McMahon renamed him and booked him as a traveling attraction, "
                      "a few dates per city so the novelty never wore off. The WWF billed him as "
                      "unpinned for most of fifteen years."),
            dict(mono="HF", era="WWF &middot; 1987&ndash;1991", name="The Heenan heel",
                 desc="The turn on Hogan, a billed 93,173 at the Silverdome, the 1988 title "
                      "sale, and the Colossal Connection. Visible pain shaped every match, and a "
                      "brace sat under his singlet at WrestleMania III after back surgery."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Paris to the Pontiac Silverdome, with Tokyo, Montreal and Shea Stadium in between.",
        rows=[
            dict(year="1966", title="Debut in France",
                 desc="Debuts on January 25 as Géant Ferré after training at night under "
                      "Robert Lageat. One source puts the debut in 1964."),
            dict(year="1968", title="French champion",
                 desc="Beats Franz van Buyten for the FFCP World Heavyweight Championship."),
            dict(year="1970", title="Japan, as Monster Roussimoff",
                 desc="Tours for the IWE and holds the IWA World Tag Team Championship with "
                      "Michael Nador from January 18 to February 3."),
            dict(year="1971", title="Montreal",
                 desc="Settles in Montreal, sells out the Forum, and works the AWA as a special "
                      "attraction."),
            dict(year="1973", title="The WWWF",
                 desc="Debuts in Philadelphia on March 24 and at Madison Square Garden two days "
                      "later."),
            dict(year="1976", title="Shea Stadium",
                 desc="Beats heavyweight boxer Chuck Wepner by count-out on June 25 and plays "
                      "Sasquatch on The Six Million Dollar Man."),
            dict(year="1980", title="First match with Hogan",
                 desc="Beats Hulk Hogan at Showdown at Shea on August 9, a night Hogan slams "
                      "him."),
            dict(year="1985", title="WrestleMania I",
                 desc="Wins the body slam challenge against Big John Studd on March 31, and the "
                      "IWGP League in Japan in June."),
            dict(year="1986", title="WrestleMania 2",
                 desc="Wins the 20-man battle royal on April 7, last eliminating Bret Hart."),
            dict(year="1987", title="The Silverdome",
                 desc="Turns on Hogan with Bobby Heenan, loses to him at WrestleMania III on "
                      "March 29, plays Fezzik in The Princess Bride, and survives the first "
                      "Survivor Series main event."),
            dict(year="1988", title="Champion for a night",
                 desc="Beats Hogan on The Main Event on February 5 and hands the title to Ted "
                      "DiBiase. Double disqualification with Hogan at WrestleMania IV."),
            dict(year="1989", title="The Colossal Connection",
                 desc="Loses to Jake Roberts by disqualification at WrestleMania V, then wins "
                      "the tag titles with Haku on December 13."),
            dict(year="1990", title="WrestleMania VI and All Japan",
                 desc="Loses the tag titles to Demolition on April 1, then starts touring All "
                      "Japan with Giant Baba."),
            dict(year="1992", title="Last match",
                 desc="Appears briefly on WCW Clash of the Champions XX on September 2 and "
                      "wrestles his final match for All Japan on December 4."),
            dict(year="1993", title="Death, and the first Hall of Fame",
                 desc="Dies in his sleep in Paris in January, at 46. The WWF makes him the first "
                      "inductee of its new Hall of Fame."),
            dict(year="2014", title="The memorial battle royal",
                 desc="WWE stages the first Andre the Giant Memorial Battle Royal at "
                      "WrestleMania XXX on April 6. Cesaro wins."),
            dict(year="2026", title="The Immortal Moment",
                 desc="WrestleMania III is inducted into the Hall of Fame as the Immortal "
                      "Moment, and Royce Keys wins the twelfth memorial battle royal on April "
                      "17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who stood across from the giant.",
        cards=[
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Seven years and six documented bouts. Andre won at Shea Stadium in 1980 "
                      "even though Hogan slammed him. Hogan won the WrestleMania III main event "
                      "in 1987. Andre took the title on The Main Event in 1988, the WrestleMania "
                      "IV quarterfinal ended in a double disqualification, and Hogan won the "
                      "WrestleFest cage match and the first SummerSlam main event that summer. "
                      "In 2026 the Silverdome match entered the Hall of Fame on its own."),
            dict(name="Big John Studd",
                 desc="The other giant of the early WWF. Andre beat him for $15,000 in the "
                      "WrestleMania I body slam challenge, and Studd refereed Andre's "
                      "WrestleMania V loss to Jake Roberts."),
            dict(name="Killer Khan",
                 desc="The 1981 feud that won the Observer's Feud of the Year and ended in the "
                      "Philadelphia Mongolian stretcher match on November 14, PWI's Match of the "
                      "Year."),
            dict(name="Antonio Inoki",
                 desc="New Japan's founder and his most frequent opponent in Japan: a draw in "
                      "São Paulo in 1974, the IWGP title match Andre lost on June 11, 1985, and "
                      "a submission loss in 1986."),
            dict(name="Jake Roberts", slug="jake-roberts",
                 desc="The 1989 feud was built on Andre's storyline fear of snakes. Roberts won "
                      "by disqualification at WrestleMania V after Andre attacked the referee, "
                      "Big John Studd."),
            dict(name="Demolition",
                 desc="Andre threw the chair that cost them the titles in July 1989. He and Haku "
                      "beat them for the belts in December and lost them back at WrestleMania "
                      "VI."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film &amp; Legacy",
        lead="Hollywood used him sparingly. The one role that stuck is the one he liked best.",
        rows=[
            dict(when="1976", title="The Six Million Dollar Man", kind="TV",
                 desc="Played Sasquatch, his first major American screen role."),
            dict(when="1984", title="Conan the Destroyer", kind="Film",
                 desc="Played the creature Dagoth, uncredited. Also appeared in Micki &amp; "
                      "Maude the same year."),
            dict(when="1987", title="The Princess Bride", kind="Film",
                 desc="Fezzik, the gentle giant in Rob Reiner's film, and by Wikipedia's account "
                      "his favorite role."),
            dict(when="1994", title="Trading Mom", kind="Film",
                 desc="A circus giant, released after his death."),
            dict(when="2018", title="Andre the Giant (HBO)", kind="Doc",
                 desc="The HBO documentary on his life and career."),
            dict(when="Ongoing", title="OBEY and Hugo", kind="Culture",
                 desc="Shepard Fairey's OBEY sticker began as his face, and Street Fighter's "
                      "Hugo is modeled on him."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records the books can back up, and one the books cannot.",
        stats=[
            ("1st", "WWF Hall of Famer"),
            ("33M", "Main Event viewers"),
            ("2",   "PWI Matches of the Year"),
        ],
        rows=[
            dict(name="First inductee of the WWF Hall of Fame, 1993",
                 sub="The inaugural class had one name in it. WWE.com calls him the first "
                     "inductee of the newly founded Hall of Fame."),
            dict(name="Half of the Hall of Fame's 2026 Immortal Moment",
                 sub="WrestleMania III against Hulk Hogan, inducted by Jimmy Hart and accepted "
                     "by Andre's daughter Robin and Nick Hogan."),
            dict(name="Main event of The Main Event, February 5, 1988",
                 sub="A 15.2 Nielsen rating and 33 million viewers on NBC, records for American "
                     "televised wrestling."),
            dict(name="Sole survivor of the first Survivor Series main event",
                 sub="November 26, 1987, eliminating Bam Bam Bigelow last."),
            dict(name="Guinness: highest-paid wrestler, 1974",
                 sub="About $400,000 a year, per the 1974 Guinness Book of World Records."),
            dict(name="PWI Match of the Year, 1981 and 1988",
                 sub="The Killer Khan stretcher match and The Main Event against Hogan. PWI "
                     "readers also voted him Most Popular Wrestler in 1977 and 1982."),
            dict(name="The undefeated streak",
                 sub="Not a record. The WWF billed him as unbeaten for about fifteen years. He "
                     "was never pinned or made to submit in a WWF ring before WrestleMania III, "
                     "but he took count-out and disqualification losses there and lost by pin, "
                     "submission and knockout elsewhere."),
        ],
        footnote=("No career win-loss total appears on this page. None was verified, and the old "
                  "page's 612-97-24 record had no source. The WrestleMania III crowd is printed "
                  "as billed (93,173) with the 78,000 and 84,718 estimates beside it."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/andrethegiant"),
        dict(k="Official site", v="The estate's biography", href="https://andrethegiant.com/biography/"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Andr%C3%A9_the_Giant"),
        dict(k="Wrestlenomics", v="WrestleMania III attendance, seat by seat",
             href="https://wrestlenomics.com/2023/08/26/estimating-wrestlemania-iiis-true-attendance-seat-by-seat/"),
        dict(k="WWE.com", v="WWE Championship title history",
             href="https://www.wwe.com/classics/titlehistory/wwechampionship"),
        dict(k="Wikipedia", v="The memorial battle royal",
             href="https://en.wikipedia.org/wiki/Andr%C3%A9_the_Giant_Memorial_Battle_Royal"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/andre-the-giant.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How tall was Andre the Giant, really?",
            a="He was billed at <b>7&#8242;4&#8243; and 520 pounds</b>, and WWE.com still lists "
              "those figures. Wikipedia puts his real height at about 6&#8242;11&#8243; at his "
              "largest. His size came from gigantism, and doctors in Japan diagnosed acromegaly; "
              "WWE.com says he was already 6&#8242;3&#8243; and 200 pounds at 12.",
            q_ld="How tall was Andre the Giant?",
            a_ld="Andre the Giant was billed at 7 feet 4 inches and 520 pounds. Wikipedia "
                 "estimates his real height at about 6 feet 11 inches at his largest. His size "
                 "was caused by gigantism, and he was diagnosed with acromegaly."),
        dict(
            q="Was Andre the Giant really undefeated for 15 years?",
            a="No. The WWF billed him that way, and WWE.com still does. The accurate claim is "
              "that no WWF opponent <b>pinned him or made him submit</b> before Hulk Hogan at "
              "WrestleMania III. He took count-out and disqualification losses in the WWF, and "
              "elsewhere he was pinned by Don Leo Jonathan and Killer Kowalski in 1972, knocked "
              "out by Jerry Lawler in 1975, and made to submit by Antonio Inoki.",
            q_ld="Was Andre the Giant undefeated for 15 years?",
            a_ld="No. The WWF promoted Andre the Giant as undefeated for about 15 years, but he "
                 "lost by count-out and disqualification in the WWF and by pinfall, submission "
                 "and knockout in other promotions. He was not pinned or made to submit in a WWF "
                 "ring until Hulk Hogan beat him at WrestleMania III in 1987."),
        dict(
            q="Did 93,173 people really see WrestleMania III?",
            a="That is the billed figure. The WWF announced <b>93,173</b> at the Pontiac "
              "Silverdome on March 29, 1987. Promoter Zane Bresloff's figure, reported by Dave "
              "Meltzer, is about 78,000, and a 2023 seat-by-seat count by Wrestlenomics "
              "estimates about 84,700. Every version was the largest crowd in WWF history at the "
              "time.",
            q_ld="What was the real attendance at WrestleMania III?",
            a_ld="The WWF announced 93,173 at the Pontiac Silverdome for WrestleMania III on "
                 "March 29, 1987. Promoter Zane Bresloff's figure, reported by Dave Meltzer, is "
                 "about 78,000, and a 2023 Wrestlenomics seat count estimated about 84,700."),
        dict(
            q="Was the WrestleMania III slam the first time anyone slammed Andre?",
            a="No. Hulk Hogan himself slammed him at Showdown at Shea on <b>August 9, 1980</b>, "
              "and Andre won that match. Andre had also agreed to lose at WrestleMania III "
              "beforehand. What made the 1987 slam famous was the setting and the title, not a "
              "first.",
            q_ld="Was WrestleMania III the first time Andre the Giant was body slammed?",
            a_ld="No. Hulk Hogan body slammed Andre the Giant at Showdown at Shea on August 9, "
                 "1980, a match Andre won. The WrestleMania III slam in 1987 became famous "
                 "because of the setting and the championship at stake."),
        dict(
            q="How did Andre win the WWF Championship, and why was it taken away?",
            a="He pinned Hulk Hogan on <b>The Main Event</b>, live on NBC on February 5, 1988, "
              "with referee Earl Hebner standing in for his twin Dave and counting three over "
              "Hogan's raised shoulder. Andre then handed the belt to Ted DiBiase. WWF President "
              "Jack Tunney ruled that a title can change hands only by pinfall or submission and "
              "declared it vacant. WWE.com records Andre's reign as under one day, and the "
              "WrestleMania IV tournament crowned Randy Savage.",
            q_ld="How did Andre the Giant win and lose the WWF Championship?",
            a_ld="Andre the Giant beat Hulk Hogan for the WWF Championship on The Main Event on "
                 "NBC on February 5, 1988, with Earl Hebner impersonating his twin brother Dave "
                 "as referee. Andre surrendered the title to Ted DiBiase, and WWF President Jack "
                 "Tunney declared it vacant. WWE.com records the reign as under one day."),
        dict(
            q="Did Andre the Giant hold tag team gold?",
            a="Once in the WWF: the <b>WWF Tag Team Championship with Haku</b>, as the Colossal "
              "Connection. They beat Demolition at a Superstars taping on December 13, 1989 and "
              "lost to them at WrestleMania VI on April 1, 1990, after 109 days. Haku wrestled "
              "that whole match. In Japan he held the IWA World Tag Team Championship with "
              "Michael Nador in 1970.",
            q_ld="Did Andre the Giant win the WWF Tag Team Championship?",
            a_ld="Yes. Andre the Giant and Haku, the Colossal Connection, won the WWF Tag Team "
                 "Championship from Demolition on December 13, 1989 and lost it to Demolition at "
                 "WrestleMania VI on April 1, 1990, a 109-day reign."),
        dict(
            q="What did Andre do in Japan?",
            a="He first toured for the IWE in 1970 as Monster Roussimoff and won the IWA tag "
              "titles. New Japan then used him for more than a decade against Antonio Inoki: he "
              "won the 1981 MSG Tag League with René Goulet, the 1982 MSG League and the 1985 "
              "IWGP League, and lost the IWGP title match to Inoki on June 11, 1985. From 1990 "
              "to 1992 he toured All Japan with Giant Baba, and his final match was there on "
              "<b>December 4, 1992</b>.",
            q_ld="What was Andre the Giant's career in Japan?",
            a_ld="Andre the Giant wrestled in Japan for the IWE in 1970 as Monster Roussimoff, "
                 "for New Japan Pro-Wrestling from the 1970s into the 1980s, where he won the "
                 "1982 MSG League and 1985 IWGP League, and for All Japan Pro Wrestling with "
                 "Giant Baba from 1990 to 1992. His final match was in All Japan on December 4, "
                 "1992."),
        dict(
            q="Who did Andre the Giant play in The Princess Bride?",
            a="<b>Fezzik</b>, the giant in Rob Reiner's 1987 film, and by most accounts his "
              "favorite role. He also played Sasquatch on The Six Million Dollar Man in 1976 and "
              "appeared, uncredited, in Conan the Destroyer in 1984.",
            q_ld="Who did Andre the Giant play in The Princess Bride?",
            a_ld="Andre the Giant played Fezzik in The Princess Bride, the 1987 film directed by "
                 "Rob Reiner. It is reported to have been his favorite role."),
        dict(
            q="When and how did Andre the Giant die?",
            a="He died in his sleep in a Paris hotel room in <b>January 1993</b>, aged 46. He "
              "was in France for his father's funeral. The reported cause was congestive heart "
              "failure. WWE.com gives the date as January 28; the estate's official site gives "
              "January 27. He was found about twelve hours after returning to his room "
              "overnight, which accounts for the difference.",
            q_ld="When did Andre the Giant die?",
            a_ld="Andre the Giant died in his sleep in a Paris hotel room in January 1993, aged "
                 "46, of reported congestive heart failure. WWE.com gives the date as January "
                 "28, 1993, and his estate's official site gives January 27, 1993."),
        dict(
            q="Was Andre the first WWE Hall of Famer?",
            a="Yes. He was the <b>inaugural and only inductee of the WWF Hall of Fame in "
              "1993</b>, weeks after his death. In 2026 his WrestleMania III match with Hulk "
              "Hogan was inducted as the Immortal Moment, accepted by his daughter Robin and "
              "Nick Hogan.",
            q_ld="Was Andre the Giant the first WWE Hall of Fame inductee?",
            a_ld="Yes. Andre the Giant was the first and only inductee of the WWF Hall of Fame in "
                 "1993. In 2026 his WrestleMania III match with Hulk Hogan was also inducted as "
                 "the Immortal Moment."),
        dict(
            q="What is the Andre the Giant Memorial Battle Royal?",
            a="A battle royal WWE has staged every WrestleMania week since <b>2014</b>, except "
              "2020, with a trophy cast in his likeness. Hulk Hogan announced it on Raw on March "
              "10, 2014. Cesaro won the first at WrestleMania XXX, Big Show won in 2015, and "
              "since 2021 it has run on the WrestleMania week SmackDown. Royce Keys won the 2026 "
              "edition on April 17.",
            q_ld="What is the Andre the Giant Memorial Battle Royal?",
            a_ld="The Andre the Giant Memorial Battle Royal is an annual WWE match held during "
                 "WrestleMania week since 2014, except in 2020. The winner receives a trophy in "
                 "Andre's likeness. Cesaro won the first in 2014, Big Show won in 2015, and Royce "
                 "Keys won in 2026."),
        dict(
            q="Was Big Show really Andre the Giant's son?",
            a="No. When Paul Wight debuted in WCW in 1995 he was presented as Andre's son, but "
              "that was a storyline. Andre's only child was his daughter, Robin.",
            q_ld="Was Big Show Andre the Giant's son?",
            a_ld="No. Big Show, Paul Wight, was presented as Andre the Giant's son when he "
                 "debuted in WCW in 1995, but it was a storyline. Andre's only child was his "
                 "daughter Robin."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="André René Roussimoff"),
        dict(label="Born", value="May 19, 1946",
             sub="Coulommiers, France, per Wikipedia &middot; WWE.com and the estate site say Grenoble &#9873;"),
        dict(label="Billed from", value="Grenoble, France", sub="per WWE.com"),
        dict(label="Height", value="7&#8242;4&#8243;",
             sub="billed &middot; about 6&#8242;11&#8243; at his largest, per Wikipedia &#9873;"),
        dict(label="Weight", value="520 lb", sub="billed &middot; 525 lb for WrestleMania III"),
        dict(label="Debut", value="January 25, 1966",
             sub="France, as Géant Ferré &middot; one source says 1964 &#9873;"),
        dict(label="WWWF debut", value="March 24, 1973", sub="Philadelphia &middot; MSG on March 26"),
        dict(label="Trained by", value="Robert Lageat &middot; Michel Saulnier"),
        dict(label="Finishers", value="Sitdown Splash &middot; Double Underhook Suplex",
             sub="per WWE.com"),
        dict(label="Last match", value="December 4, 1992",
             sub="All Japan, with Giant Baba and Rusher Kimura"),
        dict(label="Died", value="January 27&ndash;28, 1993",
             sub="Paris, aged 46 &middot; sources split on the date &#9873;"),
        dict(label="Hall of Fame", value="Class of 1993",
             sub="the first inductee &middot; Immortal Moment, 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1946-05-19",
    bornplace="Coulommiers, Seine-et-Marne, France",
    nationality="France",
    ld=dict(
        alternateName=["André the Giant", "André René Roussimoff", "Andre Roussimoff",
                       "Géant Ferré", "Jean Ferré", "Monster Roussimoff", "Giant Machine",
                       "The Eighth Wonder of the World"],
        award=["WWF Championship (1 reign, 1988)",
               "WWF Tag Team Championship (1 reign, with Haku, 1989-1990)",
               "IWA World Tag Team Championship (1 reign, with Michael Nador, 1970)",
               "FFCP World Heavyweight Championship (France, 1968)",
               "WWF Hall of Fame (inaugural inductee, 1993)",
               "WWE Hall of Fame Immortal Moment (2026, WrestleMania III with Hulk Hogan)",
               "Wrestling Observer Newsletter Hall of Fame (1996)"],
        knowsAbout=["Professional wrestling", "WWF", "New Japan Pro-Wrestling",
                    "All Japan Pro Wrestling", "Acting"],
        description="Andre the Giant, born André René Roussimoff in France in 1946, was a "
                    "professional wrestler and actor billed at 7 feet 4 inches. He won the WWF "
                    "Championship from Hulk Hogan on February 5, 1988 and held it for under a "
                    "day, won the WWF Tag Team Championship with Haku, headlined WrestleMania "
                    "III against Hogan, and played Fezzik in The Princess Bride. He died in "
                    "Paris in January 1993, aged 46, and was the first inductee of the WWF Hall "
                    "of Fame.",
        sameAs=["https://en.wikipedia.org/wiki/Andr%C3%A9_the_Giant",
                "https://www.wwe.com/superstars/andrethegiant",
                "https://andrethegiant.com/"],
    ),
)
