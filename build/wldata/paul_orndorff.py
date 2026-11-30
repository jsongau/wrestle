# -*- coding: utf-8 -*-
"""Paul Orndorff - dossier data.

Compiled November 30, 2026, from data/paul-orndorff.md (every fact there carries a
URL). New page, nothing harvested. He died in Atlanta on July 12, 2021, at 71
(Wikipedia; WWE.com confirmed his death at 71 the same day). The "now" fields
describe legacy only.

Deliberate omissions:
  * Cause of death is not printed. Wikipedia's infobox gives dementia, and its
    text says his son believed CTE was behind it, which is unconfirmed. WWE's
    article states no cause, and no official family statement was opened.
  * No career win-loss total. The table is a highlight set of dated bouts whose
    result an opened source states.
  * Left out of the table for lack of a day or a result: The Big Event with Hulk
    Hogan (August 28, 1986, result not in the opened text), the SNME IX cage match
    (aired 1987, no day), the 1980 New Japan win over Fujinami, the 1990 Great
    American Bash six-man, the Fall Brawl 2000 match that ended his career, and
    his last match in 2017 (opponents not named). All are in prose.
  * No Signature section. No star rating was verified.
  * No walk-out band. Wikipedia says he used Hogan's Real American as his entrance
    music during their storyline; no listening link was verified.
  * Media: no video games in the opened source. The media slot carries his
    post-career appearances and training work instead.
  * Slot 5 is "factions": Heenan Family, Pretty Wonderful, Dudes with Attitudes,
    Old Age Outlaws.
"""

ROWS = [
    # ---- territories
    dict(result="W", date="1977-06-07", promo="NWA", landmark=True,
         event="Memphis", opponent="Jerry Lawler",
         stip="Pinfall, title change", title="NWA Southern Heavyweight Championship"),
    dict(result="W", date="1978-05-29", promo="NWA",
         event="Tri-State", opponent="Ernie Ladd",
         stip="Title change, first of two short reigns", title="NWA Tri-State North American"),
    dict(result="L", date="1979-04-16", promo="NWA", type="tag",
         event="Mid-Atlantic", opponent="Baron von Raschke & Paul Jones",
         stip="Title change, with Jimmy Snuka", title="NWA World Tag Team (Mid-Atlantic)"),
    dict(result="W", date="1981-07-04", promo="NWA", landmark=True,
         event="Mid-South, New Orleans", opponent="Jake Roberts",
         stip="Title change, after his heel turn", title="North American Heavyweight"),
    dict(result="L", date="1981-11-01", promo="NWA",
         event="Mid-South, New Orleans", opponent="Ted DiBiase",
         stip="Title change", title="North American Heavyweight"),
    dict(result="W", date="1982-06-20", promo="NWA",
         event="Georgia Championship Wrestling", opponent="Buzz Sawyer",
         stip="Title change", title="NWA National Heavyweight Championship"),
    dict(result="W", date="1983-08-04", promo="NJPW",
         event="Summer Fight Series", opponent="Ryuma Go", stip="Singles", title=""),
    dict(result="W", date="1983-11-03", promo="NJPW",
         event="Toukon Series", opponent="Masanobu Kurisu",
         stip="His last New Japan match", title=""),
    # ---- WWF
    dict(result="L", date="1985-03-31", promo="WWF", type="tag", landmark=True,
         event="WrestleMania I", opponent="Hulk Hogan & Mr. T",
         stip="Main event, with Roddy Piper; Bob Orton's cast hit him, 13:34; PWI Match of the Year",
         title=""),
    dict(result="NC", date="1985-07-08", promo="WWF",
         event="King of the Ring", opponent="Bob Orton",
         stip="Double disqualification, after Orton and Piper turned on him", title=""),
    dict(result="NC", date="1986-04-07", promo="WWF",
         event="WrestleMania 2", opponent="Don Muraco",
         stip="Double countout, 4:10, the Nassau Coliseum opener", title=""),
    dict(result="L", date="1987-11-24", promo="WWF",
         event="Madison Square Garden", opponent="Rick Rude", stip="Singles", title=""),
    dict(result="L", date="1987-11-26", promo="WWF", type="tag",
         event="Survivor Series", opponent="Andre the Giant's team",
         stip="5-on-5 elimination; rolled up early by Rick Rude", title=""),
    dict(result="L", date="1988-01-04", promo="WWF", landmark=True,
         event="House show, Augusta, Georgia", opponent="Rick Rude",
         stip="His last WWF match, before an arm injury retired him", title=""),
    # ---- WCW 1990, UWF, AWF
    dict(result="W", date="1990-06-09", promo="WCW",
         event="Main Event taping, Beckley, WV", opponent="Ned Brady",
         stip="WCW in-ring debut, after two years away", title=""),
    dict(result="W", date="1990-06-13", promo="WCW", landmark=True,
         event="Clash of the Champions XI", opponent="Arn Anderson", stip="Singles", title=""),
    dict(result="L", date="1990-08-26", promo="WCW", type="tag",
         event="Chicago", opponent="Doom",
         stip="Tag, with Junkyard Dog; his last WCW match of 1990", title=""),
    dict(result="W", date="1991-06-09", promo="IND",
         event="UWF Beach Brawl", opponent="Colonel DeBeers", stip="Strap match", title=""),
    dict(result="W", date="1991-12-16", promo="IND",
         event="AWF", opponent="Stan Lane",
         stip="Title change", title="AWF Heavyweight Championship"),
    dict(result="W", date="1992-06-22", promo="IND",
         event="UWF", opponent="Bob Orton",
         stip="Title change, three days into Orton's reign", title="UWF Southern States Championship"),
    # ---- WCW 1993-1999
    dict(result="L", date="1993-02-21", promo="WCW",
         event="SuperBrawl III", opponent="Cactus Jack",
         stip="Falls count anywhere", title=""),
    dict(result="W", date="1993-03-02", promo="WCW", landmark=True,
         event="TV title tournament final", opponent="Erik Watts",
         stip="Wins the vacant title, his first major WCW championship",
         title="WCW World Television Championship"),
    dict(result="W", date="1993-05-01", promo="WCW",
         event="Computer Contenders Challenge", opponent="Shane Douglas", stip="Singles", title=""),
    dict(result="L", date="1993-06-05", promo="WCW", type="tag",
         event="WCW", opponent="Jim Neidhart & Junkyard Dog",
         stip="Disqualification, with Dick Slater", title=""),
    dict(result="W", date="1993-07-18", promo="WCW",
         event="Beach Blast", opponent="Ron Simmons",
         stip="Title defense", title="WCW World Television Championship"),
    dict(result="L", date="1993-08-18", promo="WCW", landmark=True,
         event="Clash of the Champions XXIV", opponent="Ricky Steamboat",
         stip="Title change, Daytona Beach", title="WCW World Television Championship"),
    dict(result="L", date="1994-02-20", promo="WCW", type="tag",
         event="SuperBrawl IV", opponent="Dustin Rhodes, Sting & Brian Pillman",
         stip="Thundercage, with Steve Austin and Rick Rude", title=""),
    dict(result="W", date="1994-07-17", promo="WCW", type="tag", landmark=True,
         event="Bash at the Beach", opponent="Cactus Jack & Kevin Sullivan",
         stip="Title change, Pretty Wonderful with Paul Roma", title="WCW World Tag Team Championship"),
    dict(result="L", date="1994-09-18", promo="WCW", type="tag",
         event="Fall Brawl", opponent="Stars and Stripes",
         stip="Title change, with Paul Roma", title="WCW World Tag Team Championship"),
    dict(result="W", date="1994-10-23", promo="WCW", type="tag",
         event="Halloween Havoc", opponent="Stars and Stripes",
         stip="Title change, Roma hit Marcus Bagwell with a belt", title="WCW World Tag Team Championship"),
    dict(result="L", date="1995-02-05", promo="WCW", type="tag",
         event="WCW WorldWide", opponent="Hulk Hogan & Randy Savage",
         stip="Tag; the only time he faced Hogan in WCW", title=""),
    dict(result="L", date="1995-05-21", promo="WCW",
         event="Slamboree", opponent="The Great Muta",
         stip="Title match", title="IWGP Heavyweight Championship"),
    dict(result="L", date="1995-07-16", promo="WCW",
         event="Bash at the Beach", opponent="The Renegade",
         stip="TV title shot won in a May tournament", title="WCW World Television Championship"),
    dict(result="L", date="1999-12-13", promo="WCW", type="tag",
         event="Monday Nitro", opponent="The Harris Twins",
         stip="Handicap match", title=""),
]

DATA = dict(
    slug="paul-orndorff",
    name="Paul Orndorff",
    realname="Paul Parlette Orndorff Jr.",
    epithet="Mr. Wonderful",
    hook="Record, Titles & the Main Event",
    art="paul-orndorff",

    meta_desc=("Paul Orndorff, Mr. Wonderful: University of Tampa fullback and Saints draft pick, "
               "territory champion, Roddy Piper's partner in the WrestleMania I main event, Hulk "
               "Hogan's 1986 rival, WCW TV and tag champion, WWE Hall of Fame 2005. Full sourced "
               "record and career."),
    og_desc=("Mr. Wonderful: WrestleMania I, the Heenan bounty, the 1986 Hogan feud, Pretty "
             "Wonderful with Paul Roma and the WCW Power Plant, all sourced."),
    tw_desc="Paul Orndorff: the fullback who main-evented the first WrestleMania and gave Hulk Hogan his feud of the year.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1976",
    height_imp="6&#8242;0&#8243;",
    weight_lb="252",
    vitals_tagline="Mr. Wonderful",
    support_note="Legacy &middot; Hall of Fame &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE remembers him", sub="WWE.com, July 12, 2021", tag="Read",
             href="https://www.wwe.com/article/mr-wonderful-paul-orndorff-passes-away"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Paul_Orndorff"),
        dict(ic="$", title="Legends merch", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2005 &middot; WrestleMania I main event &middot; inducted by Bobby Heenan",
    hero_tag="Winchester, Virginia &middot; billed from Brandon, Florida &middot; <em>Memphis &middot; "
             "Mid-South &middot; Georgia &middot; New Japan &middot; WWF &middot; WCW &middot; "
             "1976&ndash;2000 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died July 12, 2021, in Atlanta, age 71",
    now_tail=(" &middot; WWE Hall of Fame 2005; Professional Wrestling Hall of Fame 2009; "
              "Wrestling Observer Hall of Fame 2024"),
    hstats=[
        dict(value="2",    x=True,  label="WCW Tag Titles"),
        dict(value="1985", x=False, label="WrestleMania I Main Event"),
        dict(value="289",  x=False, label="Pick, 1973 NFL Draft"),
        dict(value="2005", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Tampa backfield to the first WrestleMania",
    vlabel="Est. 1976 &middot; Winchester, Virginia",
    mono="PO",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Paul Orndorff</b> wrestled in the main event of the first WrestleMania. On March 31, "
        "1985, at Madison Square Garden, he and Roddy Piper faced Hulk Hogan and Mr. T. Bob "
        "Orton swung his cast from the corner, hit Orndorff by mistake, and Hogan pinned him in "
        "13:34. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1985</span>'
        '<span class="pull-cap">PWI Match of the Year: Piper and Orndorff vs Hogan and Mr. T, WrestleMania I</span></span>'
        "Piper had become his manager in January 1984 and gave him the name <b>Mr. "
        "Wonderful</b>. Orndorff challenged Hogan for the WWF title less than a month after his "
        "debut.",

        "He came to wrestling from football. He was born in Winchester, Virginia, on October 29, "
        "1949, and played fullback at the University of Tampa, where he scored 21 touchdowns. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">289th</span>'
        '<span class="pull-cap">pick of the 1973 NFL Draft, by the New Orleans Saints, as a fullback</span></span>'
        "The Saints drafted him in the 12th round in 1973. He left their camp, tried the Chicago "
        "Bears in 1974 and the World Football League in 1975, then debuted in Memphis in 1976. "
        "He pinned Jerry Lawler for the Southern title in 1977, held tag gold with Jimmy Snuka, "
        "and won singles titles in Mid-South and Georgia before the WWF signed him in 1983.",

        "After WrestleMania, Piper and Orton turned on him, and he fired Bobby Heenan. Heenan "
        "put a bounty on him. In 1986 he turned on Hogan instead, and their feud won Feud of the "
        "Year from both Pro Wrestling Illustrated and the Wrestling Observer. They wrestled "
        "outdoors at The Big Event in Toronto on August 28, 1986, and in a steel cage on "
        "Saturday Night's Main Event, which Hogan won after a restart. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1986</span>'
        '<span class="pull-cap">Feud of the Year, PWI and the Wrestling Observer, against Hulk Hogan</span></span>'
        "That year he hurt his right arm lifting weights and skipped surgery. The arm wasted. "
        "He lost his last WWF match to Rick Rude on January 4, 1988, in Augusta, Georgia, and "
        "retired to run a bowling alley.",

        "He came back in 1990. In WCW he won the vacant World Television Championship by "
        "beating Erik Watts on March 2, 1993, and lost it to Ricky Steamboat that August. With "
        "Paul Roma as Pretty Wonderful he won the WCW World Tag Team Championship twice in "
        "1994. On December 11, 1995, a storyline piledriver from Brian Pillman, Ric Flair and "
        "Arn Anderson wrote him off TV. In fact the atrophy in his arm had forced him to stop. "
        "He spent the next years training wrestlers and running the WCW Power Plant.",

        "WWE inducted him into its Hall of Fame on April 2, 2005, in Los Angeles. Bobby Heenan, "
        "the manager he fired twice, inducted him. He stood beside Piper at WrestleMania XXX in "
        "2014 to interrupt Hogan, and wrestled one last six-man tag in Manitoba in 2017, at 67. "
        "Paul Orndorff died on July 12, 2021, in Atlanta. He was 71. He and his wife, Ronda, "
        "married in 1971, had two sons, Paul III and Travis.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "NJPW", "WWF", "WCW", "IND"],
        promo_labels={"NWA": "Territories", "NJPW": "New Japan", "WWF": "WWF", "WCW": "WCW",
                      "IND": "UWF &amp; indies"},
        stats=[
            ("1985",     "WrestleMania I"),
            ("1&times;", "WCW TV title"),
            ("2&times;", "WCW Tag titles"),
            ("2&times;", "NWA National (Ga.)"),
            ("1&times;", "N. American (Mid-South)"),
            ("1988",     "Last WWF match"),
        ],
        lead=("Thirty-four documented bouts and title changes from 1977 to 1999, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published "
              "because none was verified. Matches with no stated result or day, including The "
              "Big Event and the 1987 cage match with Hogan, are in the prose. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("2&times;", "WCW World Tag"),
            ("1&times;", "WCW Television"),
            ("2005",     "Hall of Fame"),
        ],
        lead=("He challenged Hogan for the WWF title and The Great Muta for the IWGP title and "
              "won neither. The belts he held run from Memphis in 1977 to WCW in 1994."),
        rows=[
            dict(ic="T", name="WCW World Tag Team Championship", count="2",
                 sub="With Paul Roma as Pretty Wonderful &middot; Bash at the Beach, July 17, 1994, from "
                     "Cactus Jack and Kevin Sullivan; lost to Stars and Stripes at Fall Brawl, September "
                     "18 &middot; regained at Halloween Havoc, October 23; lost to Stars and Stripes at "
                     "Clash of the Champions XXIX in November"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="Tournament final over Erik Watts, March 2, 1993 &middot; lost to Ricky Steamboat, "
                     "Clash of the Champions XXIV, August 18, 1993"),
            dict(ic="NT", name="NWA World Tag Team Championship (Mid-Atlantic)", count="1",
                 sub="With Jimmy Snuka &middot; December 1978 from Baron von Raschke and Greg Valentine "
                     "&middot; lost April 16, 1979"),
            dict(ic="NA", name="North American Heavyweight Championship (Mid-South)", count="1",
                 sub="July 4, 1981 from Jake Roberts, New Orleans &middot; lost to Ted DiBiase November 1, 1981"),
            dict(ic="NH", name="NWA National Heavyweight Championship (Georgia)", count="2+",
                 sub="June 20, 1982 from Buzz Sawyer &middot; August 19, 1982 &middot; traded later with "
                     "The Masked Superstar and Super Destroyer"),
            dict(ic="SO", name="NWA Southern Heavyweight Championship (Memphis)", count="1",
                 sub="June 7, 1977, pinned Jerry Lawler"),
            dict(ic="TS", name="NWA Tri-State North American Heavyweight Championship", count="2",
                 sub="May 29, 1978 and June 1978, both from Ernie Ladd"),
            dict(ic="SE", name="NWA Southeast Tag Team Championship", count="2",
                 sub="October 1979 with Dick Slater &middot; late 1979 with Norvell Austin"),
            dict(ic="AW", name="AWF Heavyweight Championship", count="1",
                 sub="December 16, 1991 from Stan Lane &middot; vacated February 1992"),
            dict(ic="US", name="UWF Southern States Championship", count="1",
                 sub="June 22, 1992 from Bob Orton"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2005 &middot; April 2, 2005, Universal Amphitheatre, Los Angeles "
                     "&middot; inducted by Bobby Heenan"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He changed sides often, and usually in public.",
        cards=[
            dict(era="WWF &middot; 1984&ndash;1985",
                 name="Roddy Piper's crew",
                 members="Roddy Piper, Paul Orndorff, Bob Orton",
                 desc="Piper managed him from January 1984 and named him Mr. Wonderful. The group "
                      "lost the WrestleMania I main event and broke up when Piper and Orton attacked "
                      "him at the first Saturday Night's Main Event."),
            dict(era="WWF &middot; 1985&ndash;1987",
                 name="The Heenan Family",
                 members="Managed by Bobby Heenan",
                 desc="He fired Heenan in 1985, rejoined him for the 1986 heel run against Hogan, and "
                      "fired him again in late 1987."),
            dict(era="WCW &middot; 1990",
                 name="Dudes with Attitudes",
                 members="Sting, Paul Orndorff, Junkyard Dog, El Gigante",
                 desc="His group in WCW in 1990, the year he returned from retirement."),
            dict(era="WCW &middot; 1993&ndash;1995",
                 name="Pretty Wonderful",
                 members="Paul Orndorff, Paul Roma",
                 desc="Formed when Roma turned on Erik Watts. Two WCW World Tag Team Championships in "
                      "1994, and both reigns ended against Stars and Stripes."),
            dict(era="WCW &middot; 2000",
                 name="Old Age Outlaws",
                 members="Terry Funk, Arn Anderson, Larry Zbyszko, Paul Orndorff",
                 desc="A brief onscreen role against the WCW version of the nWo while he ran the "
                      "Power Plant."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name, and the nickname Roddy Piper gave him.",
        cards=[
            dict(mono="BB", era="Tampa &middot; 1969&ndash;1975", name="The Brandon Bull",
                 desc="University of Tampa fullback, 1973 Saints draft pick, then the Bears camp and "
                      "the World Football League."),
            dict(mono="PO", era="Territories &middot; 1976&ndash;1983", name="Paul Orndorff",
                 desc="Memphis, the Mid-Atlantic, Mid-South and Georgia, plus New Japan tours. Titles "
                      "in Memphis, Tri-State, the Mid-Atlantic, Mid-South and Georgia."),
            dict(mono="MW", era="WWF &middot; 1984&ndash;1988", name="Mr. Wonderful",
                 desc="Piper's name for him. Heel at WrestleMania I, face after the Heenan split, heel "
                      "again for the 1986 Hogan feud."),
            dict(mono="PW", era="WCW &middot; 1993&ndash;1995", name="Pretty Wonderful",
                 desc="The tag team with Paul Roma, and a TV champion in 1993."),
            dict(mono="PP", era="WCW &middot; 1995&ndash;2001", name="The trainer",
                 desc="Road agent and trainer after his arm forced him out, and head of the WCW "
                      "Power Plant in 2000."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Fullback, territory champion, WrestleMania headliner, teacher.",
        rows=[
            dict(year="1973", title="Drafted by the Saints",
                 desc="12th round, 289th overall, as a fullback. He quits in training camp."),
            dict(year="1976", title="Memphis debut",
                 desc="Starts in Mid-Southern Wrestling and feuds with Jerry Lawler."),
            dict(year="1977", title="Pins Lawler",
                 desc="Wins the NWA Southern Heavyweight Championship on June 7."),
            dict(year="1978", title="Tag gold with Snuka",
                 desc="Two Tri-State title wins over Ernie Ladd; in December, the Mid-Atlantic version "
                      "of the NWA World Tag titles with Jimmy Snuka."),
            dict(year="1981", title="Mid-South champion",
                 desc="Takes the North American title from Jake Roberts on July 4 and loses it to Ted "
                      "DiBiase on November 1."),
            dict(year="1982", title="Georgia",
                 desc="Wins the NWA National title from Buzz Sawyer on June 20 and chases Ric Flair."),
            dict(year="1983", title="New Japan, then the WWF",
                 desc="Three New Japan tours, the last match on November 3; WWF return in November."),
            dict(year="1984", title="Mr. Wonderful",
                 desc="Roddy Piper becomes his manager in January and names him. He challenges Hogan."),
            dict(year="1985", title="WrestleMania I",
                 desc="Loses the main event with Piper to Hogan and Mr. T on March 31; turns face and "
                      "fires Heenan, who puts a bounty on him."),
            dict(year="1986", title="Feud of the Year",
                 desc="Turns on Hogan; The Big Event in Toronto on August 28; a steel cage match on "
                      "Saturday Night's Main Event. A weightlifting accident hurts his right arm."),
            dict(year="1988", title="First retirement",
                 desc="Loses to Rick Rude in Augusta on January 4, his last WWF match, and leaves to "
                      "run a bowling alley."),
            dict(year="1990", title="WCW debut",
                 desc="Beats Ned Brady June 9 and Arn Anderson at Clash XI on June 13; Dudes with "
                      "Attitudes; leaves in the fall for the UWF."),
            dict(year="1992", title="Back to WCW",
                 desc="Wins the UWF Southern States title from Bob Orton on June 22; returns to WCW "
                      "late in the year and feuds with Cactus Jack."),
            dict(year="1993", title="TV champion",
                 desc="Wins the vacant title over Erik Watts on March 2; loses it to Ricky Steamboat "
                      "August 18."),
            dict(year="1994", title="Pretty Wonderful",
                 desc="Two WCW World Tag Team Championships with Paul Roma, July 17 and October 23."),
            dict(year="1995", title="Written off",
                 desc="Loses to The Great Muta for the IWGP title at Slamboree; a storyline piledriver "
                      "on December 11 covers his real retirement."),
            dict(year="2000", title="The Power Plant",
                 desc="Runs WCW's training school; a piledriver at Fall Brawl hurts his neck and ends "
                      "his career."),
            dict(year="2005", title="Hall of Fame",
                 desc="Inducted April 2 in Los Angeles by Bobby Heenan."),
            dict(year="2017", title="One more match",
                 desc="Wins a six-man tag in Brandon, Manitoba, on May 3, at 67."),
            dict(year="2021", title="His death",
                 desc="Dies July 12 in Atlanta, at 71."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The partners who became targets.",
        cards=[
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Opponent at WrestleMania I, briefly an ally, then the 1986 Feud of the Year: The "
                      "Big Event in Toronto and a Saturday Night's Main Event cage match. They met once "
                      "more in WCW, in a 1995 tag match."),
            dict(name="Roddy Piper", slug="roddy-piper",
                 desc="Manager and WrestleMania I partner who turned on him in 1985. They stood side by "
                      "side again at WrestleMania XXX in 2014."),
            dict(name="Bobby Heenan", slug="bobby-heenan",
                 desc="Fired twice, the bounty in between, and the man who inducted him into the Hall "
                      "of Fame in 2005."),
            dict(name="Rick Rude", slug="rick-rude",
                 desc="The 1987 feud. Rude beat him at MSG on November 24, rolled him up at Survivor "
                      "Series and beat him in his last WWF match."),
            dict(name="Cactus Jack", slug="mick-foley",
                 desc="A 1993 WCW feud with a Thunderdome match and a falls count anywhere loss at "
                      "SuperBrawl III. Orndorff and Roma took the tag titles from Jack and Kevin "
                      "Sullivan in 1994."),
            dict(name="Jerry Lawler", slug="jerry-lawler",
                 desc="His first feud, in Memphis. He pinned Lawler for the Southern title on June 7, "
                      "1977."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="After the Ring",
        lead="He kept teaching and kept showing up for his old friends.",
        rows=[
            dict(when="1995&ndash;2001", title="WCW trainer and road agent", kind="Coaching",
                 desc="Ran the Power Plant in 2000 and trained the Natural Born Thrillers."),
            dict(when="2005", title="WWE Hall of Fame", kind="Honor",
                 desc="Inducted by Bobby Heenan in the same class as Hogan and Piper."),
            dict(when="2014", title="WrestleMania XXX", kind="TV",
                 desc="With Roddy Piper, interrupted Hogan's interview with Gene Okerlund on April 6."),
            dict(when="2014", title="Raw, Hogan's birthday", kind="TV",
                 desc="Appeared at Hogan's birthday celebration on August 11."),
            dict(when="2016&ndash;24", title="Later honors", kind="Honor",
                 desc="Cauliflower Alley Club award (2016), George Tragos/Lou Thesz Hall of Fame (2017), "
                      "Wrestling Observer Hall of Fame (2024)."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1985", "WrestleMania I main event"),
            ("1986", "Feud of the Year"),
            ("6",    "Halls of fame"),
        ],
        rows=[
            dict(name="Main event of the first WrestleMania",
                 sub="March 31, 1985, Madison Square Garden, with Roddy Piper against Hulk Hogan and Mr. T. "
                     "PWI Match of the Year."),
            dict(name="Feud of the Year from two publications",
                 sub="PWI and the Wrestling Observer both picked Orndorff vs Hogan for 1986."),
            dict(name="PWI Most Hated Wrestler of 1986",
                 sub="The year he turned on Hogan."),
            dict(name="Six halls of fame",
                 sub="University of Tampa (1986), WWE (2005), NWA (2009), Professional Wrestling (2009), "
                     "Tragos/Thesz (2017), Wrestling Observer (2024)."),
            dict(name="Titles in four territories and two national promotions",
                 sub="Memphis, Tri-State, the Mid-Atlantic, Mid-South and Georgia, then WCW TV and tag gold."),
            dict(name="A 12th-round NFL draft pick",
                 sub="New Orleans Saints, 1973, 289th overall."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Paul_Orndorff"),
        dict(k="WWE.com", v="Mr. Wonderful Paul Orndorff passes away, July 12, 2021",
             href="https://www.wwe.com/article/mr-wonderful-paul-orndorff-passes-away"),
        dict(k="Wikipedia", v="WrestleMania I", href="https://en.wikipedia.org/wiki/WrestleMania_I"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/paul-orndorff.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who did Paul Orndorff team with at WrestleMania I?",
            a="Roddy Piper, with Bob Orton in their corner. They lost the main event to Hulk Hogan and "
              "Mr. T on March 31, 1985, when Orton's cast hit Orndorff and Hogan pinned him.",
            q_ld="Who did Paul Orndorff team with at WrestleMania I?",
            a_ld="Paul Orndorff teamed with Roddy Piper in the main event of WrestleMania I on March 31, "
                 "1985. They lost to Hulk Hogan and Mr. T when Bob Orton's cast accidentally hit "
                 "Orndorff and Hogan pinned him."),
        dict(
            q="Why was Paul Orndorff called Mr. Wonderful?",
            a="Roddy Piper gave him the nickname when he became Orndorff's manager in January 1984.",
            q_ld="Why was Paul Orndorff called Mr. Wonderful?",
            a_ld="Paul Orndorff was nicknamed Mr. Wonderful by Roddy Piper, who became his manager in "
                 "the WWF in January 1984."),
        dict(
            q="When did Paul Orndorff die?",
            a="July 12, 2021, in Atlanta. He was 71.",
            q_ld="When did Paul Orndorff die?",
            a_ld="Paul Orndorff died on July 12, 2021, in Atlanta, Georgia, at the age of 71."),
        dict(
            q="Did Paul Orndorff play in the NFL?",
            a="He was drafted but never played a regular-season game. The New Orleans Saints took him "
              "in the 12th round of the 1973 draft, 289th overall, and he quit in camp. He also tried "
              "out with the Chicago Bears in 1974 and played for the World Football League's "
              "Jacksonville Express in 1975.",
            q_ld="Did Paul Orndorff play in the NFL?",
            a_ld="Paul Orndorff was drafted by the New Orleans Saints in the 12th round of the 1973 NFL "
                 "Draft but left training camp. He later attended Chicago Bears camp in 1974 and played "
                 "for the Jacksonville Express of the World Football League in 1975."),
        dict(
            q="Why did Paul Orndorff feud with Hulk Hogan in 1986?",
            a="Orndorff turned on Hogan and went back to Bobby Heenan. The feud ran through The Big "
              "Event in Toronto and a cage match on Saturday Night's Main Event, and won Feud of the "
              "Year from PWI and the Wrestling Observer.",
            q_ld="What was the Paul Orndorff and Hulk Hogan feud?",
            a_ld="In 1986 Paul Orndorff turned on Hulk Hogan and rejoined manager Bobby Heenan. They "
                 "wrestled at The Big Event in Toronto on August 28, 1986, and in a steel cage on "
                 "Saturday Night's Main Event. PWI and the Wrestling Observer named it the 1986 Feud of "
                 "the Year."),
        dict(
            q="When was Paul Orndorff inducted into the WWE Hall of Fame?",
            a="Class of 2005. Bobby Heenan inducted him on April 2, 2005, at the Universal "
              "Amphitheatre in Los Angeles.",
            q_ld="When was Paul Orndorff inducted into the WWE Hall of Fame?",
            a_ld="Paul Orndorff was inducted into the WWE Hall of Fame on April 2, 2005, in Los Angeles, "
                 "by his former manager Bobby Heenan."),
        dict(
            q="What titles did Paul Orndorff win in WCW?",
            a="The WCW World Television Championship, won over Erik Watts on March 2, 1993, and the WCW "
              "World Tag Team Championship twice in 1994 with Paul Roma as Pretty Wonderful.",
            q_ld="What titles did Paul Orndorff win in WCW?",
            a_ld="In WCW Paul Orndorff won the World Television Championship in March 1993 and the World "
                 "Tag Team Championship twice in 1994 with Paul Roma."),
        dict(
            q="Why did Paul Orndorff retire?",
            a="An arm injury. He hurt his right arm lifting weights in 1986, skipped surgery, and the "
              "muscle wasted. It ended his WWF run in 1988 and his WCW career in 1995. A neck injury "
              "at Fall Brawl 2000 ended his last comeback.",
            q_ld="Why did Paul Orndorff retire from wrestling?",
            a_ld="Paul Orndorff injured his right arm in a 1986 weightlifting accident and did not have "
                 "surgery. Atrophy from the injury ended his WWF run in 1988 and forced him to stop "
                 "wrestling in WCW in 1995. A neck injury at Fall Brawl in 2000 ended his career."),
        dict(
            q="Did Paul Orndorff train wrestlers?",
            a="Yes. After 1995 he was a WCW trainer and road agent, and in 2000 he ran the WCW Power "
              "Plant. He trained the Natural Born Thrillers there.",
            q_ld="Did Paul Orndorff train wrestlers?",
            a_ld="Yes. Paul Orndorff worked as a trainer and road agent for WCW and ran its Power Plant "
                 "training school in 2000, where he trained the Natural Born Thrillers."),
        dict(
            q="What was Paul Orndorff's finishing move?",
            a="The piledriver.",
            q_ld="What was Paul Orndorff's finishing move?",
            a_ld="Paul Orndorff's finishing move was the piledriver."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Paul Parlette Orndorff Jr."),
        dict(label="Born", value="October 29, 1949", sub="Winchester, Virginia"),
        dict(label="Died", value="July 12, 2021", sub="Atlanta, Georgia &middot; age 71"),
        dict(label="Billed from", value="Brandon, Florida"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="Weight", value="252 lb", sub="114 kg &middot; as billed"),
        dict(label="Trained by", value="Bob Backlund &middot; Jack Brisco &middot; Eddie Graham &middot; Hiro Matsuda"),
        dict(label="Debut", value="1976", sub="Mid-Southern Wrestling, Memphis"),
        dict(label="Last match", value="May 3, 2017",
             sub="six-man tag win, Brandon, Manitoba"),
        dict(label="Finisher", value="Piledriver"),
        dict(label="Hall of Fame", value="Class of 2005", sub="inducted by Bobby Heenan"),
        dict(label="Also known as", value="Mr. Wonderful &middot; The Brandon Bull"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1949-10-29",
    bornplace="Winchester, Virginia, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=114,
    ld=dict(
        alternateName=["Mr. Wonderful", "Paul Parlette Orndorff Jr.", "The Brandon Bull"],
        award=["WCW World Tag Team Championship (2 reigns, with Paul Roma, 1994)",
               "WCW World Television Championship (1 reign, 1993)",
               "NWA World Tag Team Championship, Mid-Atlantic version (1 reign, with Jimmy Snuka)",
               "Mid-South North American Heavyweight Championship (1 reign, 1981)",
               "NWA National Heavyweight Championship",
               "NWA Southern Heavyweight Championship (1977)",
               "WWE Hall of Fame (Class of 2005)",
               "Professional Wrestling Hall of Fame (2009)",
               "Wrestling Observer Newsletter Hall of Fame (2024)",
               "PWI Match of the Year (1985)",
               "PWI and Wrestling Observer Feud of the Year (1986)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "American football"],
        description="Paul Orndorff, known as Mr. Wonderful, was an American professional wrestler and "
                    "former University of Tampa fullback drafted by the New Orleans Saints in 1973. He "
                    "teamed with Roddy Piper in the main event of WrestleMania I in 1985, feuded with "
                    "Hulk Hogan in 1986, and in WCW won the World Television Championship and two World "
                    "Tag Team Championships with Paul Roma. He was inducted into the WWE Hall of Fame "
                    "in 2005 and died on July 12, 2021.",
        deathDate="2021-07-12",
        sameAs=["https://en.wikipedia.org/wiki/Paul_Orndorff"],
    ),
)
