# -*- coding: utf-8 -*-
"""Stan Lane - dossier data.

Compiled November 16, 2026, FROM data/stan-lane.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: Lane is living and has been retired from
the ring since December 6, 2008 (Wikipedia). Searches on November 16, 2026
found no 2026 public activity. The latest wrestling appearance found is the
announced TMPT Con 3 Midnight Express reunion, May 18, 2019 (Wrestling Inc.).
A 2025 Ring the Damn Bell profile says he spent about 20 years as the voice of
motorboat racing; single source, so it is attributed on the page.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Lane match was confirmed.
  * No walk-out band: the Fabulous Ones' 1982 music videos used "Sharp
    Dressed Man" and "Everybody Wants You," but no source confirms either as
    ring entrance music. Covered in media instead.
  * No finisher line, no x_url / ig_url: not verified.
  * The Wikipedia personal-life paternity matter (DNA tests excluded him in
    1990 and 2023) involves third parties and stays out of the page.
  * Southern Tag Team title count: Wikipedia's Fabulous Ones article says 15
    but its own numbering conflicts, so the page says "about 15" and flags it.
  * Rows whose result or date is not in an opened source (1987 Sheepherders
    cage, GWF and AWF bouts, 1995 Best of Memphis final) are prose only.
  * No career win-loss total. record.total is the honest row count.
  * Factions slot links /tag-teams/the-midnight-express/. There is no
    Fabulous Ones, Heavenly Bodies, Robert Gibson or Jim Cornette page on
    disk. Ricky Morton and the Rock 'n' Roll Express are auto-linked.
"""

ROWS = [
    # ---- Memphis: the Fabulous Ones
    dict(result="W", date="1982-06-14", promo="CWA", type="tag",
         event="CWA, Mid-South Coliseum", opponent="Dennis Condrey & Norvell Austin",
         stip="Three falls, with Steve Keirn, against the Original Midnight Express", title=""),
    dict(result="W", date="1982-10-25", promo="CWA", type="tag", landmark=True,
         event="CWA, Memphis", opponent="Bobby Eaton & Sweet Brown Sugar",
         stip="With Keirn; first Southern Tag title", title="Southern Tag Team Championship"),
    dict(result="L", date="1982-11-22", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Bobby Eaton & The Dream Machine",
         stip="With Keirn; title change", title="Southern Tag Team Championship"),
    dict(result="W", date="1982-11-29", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Bobby Eaton & The Dream Machine",
         stip="With Keirn; regained a week later", title="Southern Tag Team Championship"),
    dict(result="L", date="1983-04-04", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="The Moondogs",
         stip="With Keirn; regained about three weeks later", title="Southern Tag Team Championship"),
    dict(result="W", date="1983-11-29", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Troy Graham & Porkchop Cash",
         stip="With Keirn, over the Bruise Brothers", title="Southern Tag Team Championship"),
    dict(result="L", date="1984-03-04", promo="SWCW", type="tag",
         event="Southwest Championship Wrestling", opponent="The Sheepherders",
         stip="With Keirn; title change", title="SWCW World Tag Team Championship"),
    dict(result="W", date="1984-10-22", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Rick Rude & King Kong Bundy",
         stip="With Keirn, two weeks after a DQ loss in the vacant-title tournament",
         title="Southern Tag Team Championship"),
    dict(result="W", date="1985-02-17", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Don Bass & Roger Smith",
         stip="With Keirn, over the Interns", title="Southern Tag Team Championship"),
    dict(result="L", date="1985-04-15", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Koko Ware & Norvell Austin",
         stip="With Keirn, to the PYT Express", title="Southern Tag Team Championship"),
    dict(result="L", date="1985-06-17", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Rip Morgan & Jonathan Boyd",
         stip="With Keirn, to the Kiwi Sheepherders", title="Southern Tag Team Championship"),
    dict(result="L", date="1985-11-11", promo="CWA", type="tag",
         event="CWA, Memphis", opponent="Bill Dundee & Dutch Mantel",
         stip="With Keirn; their last Southern reign ends", title="Southern Tag Team Championship"),
    dict(result="L", date="1986-04-19", promo="NWA", type="tag",
         event="Crockett Cup 1986", opponent="The Fantastics",
         stip="First round, with Keirn", title=""),
    dict(result="L", date="1986-04-20", promo="AWA", type="tag",
         event="AWA WrestleRock", opponent="Mike Rotunda & Barry Windham",
         stip="With Keirn", title=""),
    dict(result="L", date="1986-10-07", promo="FL", type="tag",
         event="Championship Wrestling from Florida", opponent="The Sheepherders",
         stip="With Keirn; title change", title="NWA Florida United States Tag Team Championship"),
    dict(result="W", date="1986-11-30", promo="FL", type="tag",
         event="Championship Wrestling from Florida", opponent="The Sheepherders",
         stip="With Keirn; second reign", title="NWA Florida United States Tag Team Championship"),
    # ---- the Midnight Express
    dict(result="W", date="1987-05-16", promo="NWA", type="tag", landmark=True,
         event="World Championship Wrestling taping, Atlanta", opponent="Barry Windham & Ron Garvin",
         stip="With Bobby Eaton; tournament final for the vacant title, held 346 days",
         title="NWA United States Tag Team Championship"),
    dict(result="L", date="1987-11-26", promo="NWA", type="tag", landmark=True,
         event="Starrcade '87, Chicago", opponent="Rock 'n' Roll Express",
         stip="Non-title scaffold match, with Eaton (one source says the Express won)", title=""),
    dict(result="L", date="1988-04-26", promo="NWA", type="tag",
         event="World Wide Wrestling taping, Chattanooga", opponent="The Fantastics",
         stip="With Eaton; aired May 14, 1988", title="NWA United States Tag Team Championship"),
    dict(result="W", date="1988-07-10", promo="NWA", type="tag",
         event="The Great American Bash 1988, Baltimore", opponent="The Fantastics",
         stip="With Eaton; second US Tag reign", title="NWA United States Tag Team Championship"),
    dict(result="W", date="1988-09-10", promo="NWA", type="tag", landmark=True,
         event="House show, Philadelphia", opponent="Arn Anderson & Tully Blanchard",
         stip="With Eaton; the US Tag title was vacated the same day", title="NWA World Tag Team Championship"),
    dict(result="L", date="1988-10-29", promo="NWA", type="tag",
         event="New Orleans", opponent="The Road Warriors",
         stip="With Eaton; reign ends after 49 days", title="NWA World Tag Team Championship"),
    dict(result="W", date="1988-12-26", promo="NWA", type="tag", landmark=True,
         event="Starrcade '88, Norfolk Scope", opponent="Dennis Condrey & Randy Rose",
         stip="With Eaton, against the Original Midnight Express; Lane pinned Rose", title=""),
    dict(result="W", date="1989-07-23", promo="NWA", type="tag",
         event="The Great American Bash 1989", opponent="The Fabulous Freebirds & Samoan SWAT Team",
         stip="WarGames, with Eaton, the Road Warriors and Steve Williams, 22:18", title=""),
    dict(result="W", date="1990-05-19", promo="NWA", type="tag", landmark=True,
         event="Capital Combat, Washington, D.C.", opponent="Brian Pillman & Tom Zenk",
         stip="With Eaton; third US Tag reign", title="NWA United States Tag Team Championship"),
    dict(result="L", date="1990-08-24", promo="NWA", type="tag",
         event="House show, East Rutherford, NJ", opponent="The Steiner Brothers",
         stip="With Eaton; reign ends after 97 days", title="NWA United States Tag Team Championship"),
    dict(result="L", date="1990-10-27", promo="NWA", type="tag",
         event="Halloween Havoc 1990, Chicago", opponent="Tommy Rich & Ricky Morton",
         stip="With Eaton; Lane and Cornette left WCW afterward", title=""),
    # ---- USWA reunion
    dict(result="W", date="1991-01-07", promo="CWA", type="tag",
         event="USWA, Memphis", opponent="Tony Anthony & Doug Gilbert",
         stip="Fabulous Ones reunion, with Keirn and Jim Cornette", title="USWA World Tag Team Championship"),
    dict(result="L", date="1991-02-04", promo="CWA", type="tag",
         event="USWA, Memphis", opponent="Jerry Lawler & Jeff Jarrett",
         stip="With Keirn; rematch after a disputed bout", title="USWA World Tag Team Championship"),
    # ---- SMW: the Heavenly Bodies
    dict(result="W", date="1992-04-23", promo="SMW", type="tag", landmark=True,
         event="SMW, Harrogate, TN", opponent="The Fantastics",
         stip="With Tom Prichard; tournament final, first SMW Tag champions", title="SMW Tag Team Championship"),
    dict(result="L", date="1992-08-08", promo="SMW", type="tag",
         event="SMW, Johnson City, TN", opponent="The Fantastics",
         stip="With Prichard; reign ends after 107 days", title="SMW Tag Team Championship"),
    dict(result="W", date="1992-08-10", promo="SMW", type="tag",
         event="SMW, Benton, TN", opponent="The Fantastics",
         stip="With Prichard; second reign, 85 days", title="SMW Tag Team Championship"),
    dict(result="L", date="1992-11-13", promo="SMW", type="tag",
         event="SMW, Harlan, KY", opponent="Rock 'n' Roll Express",
         stip="Hospital elimination match, with Prichard", title="SMW Tag Team Championship"),
    dict(result="W", date="1992-11-26", promo="SMW", type="tag",
         event="SMW, Hazard, KY", opponent="Rock 'n' Roll Express",
         stip="Falls Count Anywhere, with Prichard", title="SMW Tag Team Championship"),
    dict(result="L", date="1992-11-27", promo="SMW", type="tag",
         event="SMW, Welch, WV", opponent="Rock 'n' Roll Express",
         stip="Texas Death match, with Prichard", title="SMW Tag Team Championship"),
    dict(result="W", date="1992-11-28", promo="SMW", type="tag",
         event="SMW, Johnson City, TN", opponent="Rock 'n' Roll Express",
         stip="Street Fight, with Prichard", title="SMW Tag Team Championship"),
    dict(result="L", date="1992-11-29", promo="SMW", type="tag",
         event="SMW, Knoxville, TN", opponent="Rock 'n' Roll Express",
         stip="Barbed wire steel cage, with Prichard", title="SMW Tag Team Championship"),
    dict(result="W", date="1993-01-18", promo="SMW", type="tag",
         event="SMW, Newton, NC", opponent="Rock 'n' Roll Express",
         stip="With Prichard; fifth reign, 117 days", title="SMW Tag Team Championship"),
    dict(result="L", date="1993-02-21", promo="NWA", type="tag",
         event="WCW SuperBrawl III", opponent="Rock 'n' Roll Express",
         stip="As the Heavenly Bodies, with Prichard", title=""),
    dict(result="L", date="1993-05-15", promo="SMW", type="tag", landmark=True,
         event="SMW, Johnson City, TN", opponent="Rock 'n' Roll Express",
         stip="Loser of the fall leaves SMW; Lane took the fall", title="SMW Tag Team Championship"),
    # ---- last match
    dict(result="L", date="2008-12-06", promo="IND", type="tag", landmark=True,
         event="Independent show, Charlotte, NC", opponent="Rock 'n' Roll Express",
         stip="Final match, with Bobby Eaton", title=""),
]

DATA = dict(
    slug="stan-lane",
    name="Stan Lane",
    realname="Wallace Stanfield Lane",
    epithet="Sweet Stan",
    hook="Fabulous One, Midnight Express, Heavenly Body",
    art="stan-lane",

    meta_desc=("\"Sweet\" Stan Lane: the Fabulous Ones with Steve Keirn in Memphis, the Midnight "
               "Express with Bobby Eaton and Jim Cornette (NWA World Tag and three US Tag reigns), "
               "the Heavenly Bodies in Smoky Mountain, the Rock 'n' Roll Express war and WWF "
               "commentary. Every reign dated and sourced."),
    og_desc=("Three great tag teams, one man: the Fabulous Ones, the Midnight Express and the "
             "Heavenly Bodies. Every Stan Lane title reign, dated and sourced."),
    tw_desc="Stan Lane: Fabulous One, Midnight Express, Heavenly Body. A tag team career, reign by reign.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1978",
    height_imp="6&#8242;1&#8243;",
    weight_lb="224",
    vitals_tagline="Sweet Stan",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Stan_Lane"),
        dict(ic="ME", title="The Midnight Express", sub="Team history", tag="Read",
             href="https://en.wikipedia.org/wiki/The_Midnight_Express_(professional_wrestling)"),
        dict(ic="FO", title="The Fabulous Ones", sub="Team history", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Fabulous_Ones"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NWA World Tag Team Champion 1988 &middot; 3&times; NWA US Tag &middot; 5&times; SMW Tag &middot; Observer Hall of Fame 2009",
    hero_tag="Greensboro, North Carolina &middot; billed from Pensacola, Florida &middot; <em>CWA "
             "&middot; AWA &middot; Florida &middot; NWA / WCW &middot; SMW &middot; WWF &middot; 1978&ndash;2008</em>",
    now_label="NOW",
    now_bold="Retired",
    now_tail=(" &middot; last match December 6, 2008, against the Rock 'n' Roll Express; "
              "no 2026 public activity found"),
    hstats=[
        dict(value="1",  x=True,  label="NWA World Tag Reign"),
        dict(value="3",  x=True,  label="NWA US Tag Reigns"),
        dict(value="5",  x=True,  label="SMW Tag Reigns"),
        dict(value="2009", x=False, label="Observer Hall of Fame"),
    ],
    ghost_link="Three tag teams, three managers' dreams, one smooth talker in the middle",
    vlabel="Est. 1978 &middot; Greensboro, North Carolina",
    mono="SL",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Stan Lane</b> was a bouncer in Myrtle Beach when he met Ric Flair. Flair became his "
        "idol and his trainer. Lane debuted in 1978 and worked mostly in Championship Wrestling "
        "from Florida at first. He spent the next 15 years in tag teams, and three of them made "
        "his name: the Fabulous Ones, the Midnight Express and the Heavenly Bodies.",

        "In early 1982 Jerry Lawler and Jerry Jarrett paired Lane with Steve Keirn in Memphis. "
        "Jackie Fargo vouched for them, so fans called them Fargo's Fabulous Ones. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1982</span>'
        '<span class="pull-cap">The Fabulous Ones&rsquo; music videos, set to ZZ Top and Billy Squier, were among the first used to sell wrestlers</span></span>'
        "They won the Southern Tag Team title from Bobby Eaton and Sweet Brown Sugar on October "
        "25, 1982. They traded it with the Sheepherders, the Moondogs and the Bruise Brothers "
        "until November 11, 1985. They also worked the AWA in 1984 and Florida in 1986.",

        "When Dennis Condrey left Jim Crockett Promotions in March 1987, Jim Cornette brought "
        "Lane in beside Bobby Eaton as the new Midnight Express. On May 16, 1987 they won a "
        "tournament for the vacant NWA United States Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">NWA US Tag Team title reigns with Bobby Eaton, 1987, 1988 and 1990</span></span>'
        "On September 10, 1988 they beat Arn Anderson and Tully Blanchard for the NWA World Tag "
        "Team Championship and held it 49 days. They fought the Rock 'n' Roll Express on a "
        "scaffold at Starrcade '87. They beat the Original Midnight Express at Starrcade '88. "
        "Lane and Cornette quit WCW after Halloween Havoc 1990.",

        "In 1992 Lane and Tom Prichard became the Heavenly Bodies in Smoky Mountain Wrestling, "
        "with Cornette managing. They were the first SMW Tag Team Champions and held the belts "
        "five times. Their war with the Rock 'n' Roll Express ran through hospital, Texas Death "
        "and barbed wire cage matches. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">title changes with the Rock &rsquo;n&rsquo; Roll Express in four nights, November 26&ndash;29, 1992</span></span>'
        "Lane lost a loser-leaves match to them on May 15, 1993. He then called WWF Superstars "
        "and Wrestling Challenge until late 1995. His last match came on December 6, 2008 in "
        "Charlotte, with Eaton, against the Rock 'n' Roll Express.",

        "Some records disagree. Wikipedia's Fabulous Ones article credits the team with 15 "
        "Southern Tag Team titles, but its own numbering does not add up, so this page says "
        "about 15. The Starrcade '87 event article says the Rock 'n' Roll Express won the "
        "scaffold match, while the team article says the Midnight Express won. Wikipedia also "
        "calls Lane and Eaton the first team to hold the NWA World and US tag titles at once. "
        "The title table shows that overlap lasted one day, September 10, 1988.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["CWA", "SWCW", "AWA", "FL", "NWA", "SMW", "IND"],
        promo_labels={"CWA": "Memphis (CWA / USWA)", "SWCW": "Southwest", "AWA": "AWA",
                      "FL": "Florida", "NWA": "NWA / WCW", "SMW": "Smoky Mountain",
                      "IND": "Independents"},
        stats=[
            ("1&times;", "NWA World Tag"),
            ("3&times;", "NWA US Tag"),
            ("5&times;", "SMW Tag"),
            ("~15",      "Southern Tag"),
            ("1987",     "Midnight Express"),
            ("2008",     "Last match"),
        ],
        lead=("Forty-one dated bouts and title changes from 1982 to 2008, a highlight set and "
              "not a career count. Almost every row is a tag match. No career win&ndash;loss "
              "total is published because none was verified. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",    "NWA World Tag reign"),
            ("3",    "NWA US Tag reigns"),
            ("5",    "SMW Tag reigns"),
            ("2009", "Observer Hall of Fame"),
        ],
        lead="Every belt he held, he held with a partner.",
        rows=[
            dict(ic="T", name="NWA World Tag Team Championship", count="1",
                 sub="With Bobby Eaton &middot; September 10, 1988, Philadelphia, from Arn Anderson and "
                     "Tully Blanchard &middot; lost to the Road Warriors October 29, 1988, New Orleans "
                     "&middot; 49 days"),
            dict(ic="UT", name="NWA United States Tag Team Championship", count="3",
                 sub="With Eaton &middot; May 16, 1987, tournament final over Barry Windham and Ron Garvin, "
                     "346 days &middot; July 10, 1988, Great American Bash, 62 days, vacated September 10 "
                     "&middot; May 19, 1990, Capital Combat, from Brian Pillman and Tom Zenk, 97 days"),
            dict(ic="SM", name="SMW Tag Team Championship", count="5",
                 sub="With Tom Prichard &middot; April 23, 1992, first champions &middot; August 10, 1992 "
                     "&middot; November 26, 1992 &middot; November 28, 1992 &middot; January 18, 1993, "
                     "117 days, ended by the May 15, 1993 loser-leaves match"),
            dict(ic="ST", name="Southern Tag Team Championship (CWA)", count="~15",
                 sub="With Steve Keirn &middot; first won October 25, 1982 from Bobby Eaton and Sweet "
                     "Brown Sugar &middot; last reign ended November 11, 1985 &middot; count per "
                     "Wikipedia's team article, which is inconsistent"),
            dict(ic="FL", name="NWA Florida United States Tag Team Championship", count="2",
                 sub="With Keirn &middot; lost to the Sheepherders October 7, 1986 &middot; regained "
                     "November 30, 1986"),
            dict(ic="UW", name="USWA World Tag Team Championship", count="1",
                 sub="With Keirn &middot; January 7, 1991, from Tony Anthony and Doug Gilbert &middot; "
                     "lost to Jerry Lawler and Jeff Jarrett February 4, 1991"),
            dict(ic="FT", name="NWA Florida Tag Team Championship", count="3",
                 sub="With Bryan St. John"),
            dict(ic="SW", name="SWCW World Tag Team Championship", count="1",
                 sub="With Keirn &middot; lost to the Sheepherders March 4, 1984"),
            dict(ic="+", name="Other titles", count="2",
                 sub="AWF Heavyweight Championship &middot; VWA Tag Team Championship with Jeff Collette"),
            dict(ic="HOF", name="Halls of Fame", count="2",
                 sub="Wrestling Observer, 2009, with the Midnight Express &middot; Memphis Wrestling, 2017"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His best-known team has its own page: '
              '<a class="opp-link" href="/tag-teams/the-midnight-express/">The Midnight Express</a>. '
              'His partner there was <a class="opp-link" href="/wrestlers/bobby-eaton/">Bobby Eaton</a>.'),
        cards=[
            dict(era="1982&ndash;1987 &middot; 1990&ndash;1991",
                 name="The Fabulous Ones",
                 members="Stan Lane, Steve Keirn",
                 desc="Built in Memphis in early 1982 and sold with music videos. About 15 Southern "
                      "Tag Team reigns, plus runs in Southwest, the AWA and Florida. Reunited in the "
                      "USWA with Jim Cornette in December 1990."),
            dict(era="1987&ndash;1990",
                 name="The Midnight Express",
                 members="Stan Lane, Bobby Eaton; managed by Jim Cornette",
                 desc="Lane replaced Dennis Condrey in March 1987. One NWA World Tag reign, three US "
                      "Tag reigns, and the Observer's Tag Team of the Year in 1987 and 1988."),
            dict(era="SMW &middot; 1992&ndash;1993",
                 name="The Heavenly Bodies",
                 members="Stan Lane, Tom Prichard; managed by Jim Cornette",
                 desc="The first SMW Tag Team Champions and five-time holders. Cornette registered "
                      "them as a corporation so any two of three could defend. Jimmy Del Ray "
                      "replaced Lane in May 1993."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A pretty-boy babyface, a smooth-talking heel, then the man with the headset.",
        cards=[
            dict(mono="FO", era="1982&ndash;1987", name="Fabulous One",
                 desc="Fargo's Fabulous Ones in Memphis: bow ties, music videos and a teen fan base."),
            dict(mono="SS", era="1987&ndash;1993", name="&ldquo;Sweet&rdquo; Stan Lane",
                 desc="The Midnight Express and the Heavenly Bodies under Jim Cornette. Wikipedia notes "
                      "the radio DJ voice he used in their promos."),
            dict(mono="SF", era="Listed name", name="Stan Flair",
                 desc="A ring name Wikipedia lists for him, after his trainer Ric Flair."),
            dict(mono="WW", era="WWF &middot; 1993&ndash;1995", name="Commentator",
                 desc="WWF Superstars beside Vince McMahon, then Wrestling Challenge with Gorilla "
                      "Monsoon and Ted DiBiase."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Myrtle Beach, Florida, Memphis, Charlotte, Knoxville and Stamford.",
        rows=[
            dict(year="1978", title="Debut",
                 desc="Trained by Ric Flair; starts in Championship Wrestling from Florida."),
            dict(year="1982", title="The Fabulous Ones",
                 desc="Teams with Steve Keirn in Memphis. First Southern Tag title October 25."),
            dict(year="1983", title="Memphis wars",
                 desc="Trades the Southern belts with the Sheepherders, the Moondogs and the Bruise "
                      "Brothers."),
            dict(year="1984", title="Southwest and the AWA",
                 desc="Loses the SWCW tag title March 4; works the AWA against the Road Warriors."),
            dict(year="1985", title="Last Southern reign",
                 desc="Four wins over the Kiwi Sheepherders in five weeks; the belts go to Bill Dundee "
                      "and Dutch Mantel November 11."),
            dict(year="1986", title="Florida",
                 desc="Crockett Cup and WrestleRock in April; two Florida US Tag reigns."),
            dict(year="1987", title="The Midnight Express",
                 desc="Replaces Dennis Condrey in March; US Tag champion May 16; Starrcade scaffold "
                      "match November 26."),
            dict(year="1988", title="World Tag champion",
                 desc="Beats Anderson and Blanchard September 10; loses to the Road Warriors October 29; "
                      "beats the Original Midnight Express at Starrcade."),
            dict(year="1989", title="WarGames",
                 desc="Wins WarGames at the Great American Bash July 23."),
            dict(year="1990", title="Third US Tag reign, then out",
                 desc="Capital Combat May 19; Steiners August 24; quits WCW with Cornette after "
                      "Halloween Havoc."),
            dict(year="1991", title="USWA reunion",
                 desc="Fabulous Ones win the USWA tag title January 7 and lose it February 4."),
            dict(year="1992", title="The Heavenly Bodies",
                 desc="First SMW Tag champions April 23; four title changes in four nights in "
                      "November."),
            dict(year="1993", title="Leaves the ring",
                 desc="Loser-leaves match May 15; joins the WWF broadcast team."),
            dict(year="1995", title="Leaves the WWF",
                 desc="Out in late 1995; calls Ted DiBiase's WXO."),
            dict(year="2008", title="Last match",
                 desc="December 6 in Charlotte, with Bobby Eaton, against the Rock 'n' Roll Express."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Lane's career is a list of tag teams who would not go away.",
        cards=[
            dict(name="Rock 'n' Roll Express",
                 desc="Ricky Morton and Robert Gibson. The 1987 Great American Bash and the "
                      "Starrcade '87 scaffold. Six SMW title "
                      "changes in 1992 and 1993, the loser-leaves match, and his last match in 2008."),
            dict(name="The Sheepherders",
                 desc="Five years of feuding from 1982 to 1987 over Southern, SWCW and Florida tag "
                      "titles, ending in a barbed wire cage."),
            dict(name="The Fantastics",
                 desc="Beat the Fabulous Ones in the 1986 Crockett Cup, traded the US Tag title with "
                      "the Midnight Express in 1988, and lost the first SMW final in 1992."),
            dict(name="Dennis Condrey",
                 desc="Fought the Fabulous Ones in Memphis in 1982, then led the Original Midnight "
                      "Express against Lane's version in 1988. Lane pinned Randy Rose at Starrcade '88."),
            dict(name="The Road Warriors",
                 desc="AWA opponents in 1984, then took the NWA World Tag titles from Lane and Eaton on "
                      "October 29, 1988. Partners in the 1989 WarGames."),
            dict(name="The Steiner Brothers",
                 desc="Ended the last US Tag reign on August 24, 1990."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Music Videos &amp; Broadcast",
        lead="He was selling tag teams on TV before most wrestlers had a promo package.",
        rows=[
            dict(when="1982", title="Fabulous Ones music videos", kind="Video",
                 desc="Set to ZZ Top's &ldquo;Sharp Dressed Man&rdquo; and Billy Squier's "
                      "&ldquo;Everybody Wants You.&rdquo;"),
            dict(when="1993", title="WWF Superstars", kind="TV",
                 desc="Color commentary beside Vince McMahon, his first broadcast job."),
            dict(when="1994", title="WWF Wrestling Challenge", kind="TV",
                 desc="Hosted with Gorilla Monsoon and Ted DiBiase."),
            dict(when="1993&ndash;1995", title="Coliseum Video", kind="Voiceover",
                 desc="Voiceover work on WWF home video releases."),
            dict(when="Late 1990s", title="WXO", kind="TV",
                 desc="Commentary for Ted DiBiase's short-lived promotion."),
            dict(when="Later", title="Motorboat racing", kind="Broadcast",
                 desc="A 2025 Ring the Damn Bell profile says he was the voice of motorboat racing for "
                      "about 20 years."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2&times;", "Observer Tag Team of the Year"),
            ("1987", "PWI Tag Team of the Year"),
            ("1st", "SMW Tag Team Champions"),
        ],
        rows=[
            dict(name="Wrestling Observer Tag Team of the Year, 1987 and 1988",
                 sub="With Bobby Eaton as the Midnight Express."),
            dict(name="PWI Tag Team of the Year, 1987",
                 sub="With Eaton."),
            dict(name="World and US tag champion at once",
                 sub="Wikipedia calls Lane and Eaton the first team to do it. The overlap was September 10, 1988."),
            dict(name="First SMW Tag Team Champions",
                 sub="With Tom Prichard, April 23, 1992."),
            dict(name="Music videos in 1982",
                 sub="The Fabulous Ones were among the first wrestlers sold with music videos."),
            dict(name="Halls of Fame",
                 sub="Wrestling Observer, 2009, with the Midnight Express; Memphis Wrestling, 2017."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The Southern "
                  "Tag count follows Wikipedia's Fabulous Ones article and is marked approximate."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Stan Lane", href="https://en.wikipedia.org/wiki/Stan_Lane"),
        dict(k="Wikipedia", v="The Fabulous Ones", href="https://en.wikipedia.org/wiki/Fabulous_Ones"),
        dict(k="Wikipedia", v="The Heavenly Bodies (1990s)",
             href="https://en.wikipedia.org/wiki/Heavenly_Bodies_(1990s_tag_team)"),
        dict(k="Wikipedia", v="SMW Tag Team Championship",
             href="https://en.wikipedia.org/wiki/SMW_Tag_Team_Championship"),
        dict(k="Wikipedia", v="WCW United States Tag Team Championship",
             href="https://en.wikipedia.org/wiki/WCW_United_States_Tag_Team_Championship"),
        dict(k="Wikipedia", v="The Midnight Express",
             href="https://en.wikipedia.org/wiki/The_Midnight_Express_(professional_wrestling)"),
        dict(k="Ring the Damn Bell", v="Lane's WWF career, July 9, 2025", href="https://ringthedamnbell.com/?p=1143"),
        dict(k="Fightful", v="Lane on breaking in under Ric Flair, 2019",
             href="https://www.fightful.com/wrestling/stan-lane-discusses-breaking-wrestling-under-ric-flair"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/stan-lane.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who were the Fabulous Ones?",
            a="Stan Lane and Steve Keirn, paired in Memphis in early 1982. Jackie Fargo endorsed them, "
              "so they were called Fargo's Fabulous Ones. They held the Southern Tag Team title many "
              "times from 1982 to 1985.",
            q_ld="Who were the members of the Fabulous Ones?",
            a_ld="The Fabulous Ones were Stan Lane and Steve Keirn, a tag team formed in the Memphis "
                 "Continental Wrestling Association in early 1982."),
        dict(
            q="When did Stan Lane join the Midnight Express?",
            a="In 1987, after Dennis Condrey left Jim Crockett Promotions in March. Jim Cornette paired "
              "Lane with Bobby Eaton, and they stayed together until October 1990.",
            q_ld="When did Stan Lane replace Dennis Condrey in the Midnight Express?",
            a_ld="Stan Lane replaced Dennis Condrey in the Midnight Express in 1987, teaming with Bobby "
                 "Eaton under manager Jim Cornette until 1990."),
        dict(
            q="Did Stan Lane win the NWA World Tag Team title?",
            a="Once. He and Bobby Eaton beat Arn Anderson and Tully Blanchard in Philadelphia on "
              "September 10, 1988. The Road Warriors took the belts on October 29, 1988.",
            q_ld="How many times was Stan Lane NWA World Tag Team Champion?",
            a_ld="Stan Lane held the NWA World Tag Team Championship once, with Bobby Eaton, from "
                 "September 10, 1988 to October 29, 1988."),
        dict(
            q="How many times did the Midnight Express with Stan Lane win the US Tag title?",
            a="Three. They won a tournament on May 16, 1987, regained it at the Great American Bash on "
              "July 10, 1988, and beat Brian Pillman and Tom Zenk at Capital Combat on May 19, 1990.",
            q_ld="How many NWA United States Tag Team titles did Stan Lane win?",
            a_ld="Stan Lane won the NWA United States Tag Team Championship three times with Bobby "
                 "Eaton: May 16, 1987, July 10, 1988 and May 19, 1990."),
        dict(
            q="Why did Stan Lane leave WCW?",
            a="After Halloween Havoc 1990, Lane and Jim Cornette left over conflicts with Jim Herd and "
              "booker Ole Anderson. That ended the Midnight Express. Bobby Eaton stayed.",
            q_ld="Why did Stan Lane and Jim Cornette leave WCW in 1990?",
            a_ld="Stan Lane and Jim Cornette left WCW after Halloween Havoc 1990 over conflicts with Jim "
                 "Herd and booker Ole Anderson, ending the Midnight Express."),
        dict(
            q="Who were the Heavenly Bodies?",
            a="In Smoky Mountain Wrestling, Stan Lane and Tom Prichard, managed by Jim Cornette. They "
              "were the first SMW Tag Team Champions and won the belts five times. Jimmy Del Ray "
              "replaced Lane in 1993.",
            q_ld="Who were the Heavenly Bodies in Smoky Mountain Wrestling?",
            a_ld="The Heavenly Bodies were Stan Lane and Tom Prichard, managed by Jim Cornette. They "
                 "were the first SMW Tag Team Champions and held the title five times in 1992 and 1993."),
        dict(
            q="How did Stan Lane's Smoky Mountain run end?",
            a="On May 15, 1993 in Johnson City, Tennessee, the Heavenly Bodies lost the SMW tag titles "
              "to the Rock 'n' Roll Express in a loser-of-the-fall-leaves match. Lane took the fall.",
            q_ld="When did Stan Lane leave Smoky Mountain Wrestling?",
            a_ld="Stan Lane left Smoky Mountain Wrestling after losing a loser-leaves match to the Rock "
                 "'n' Roll Express on May 15, 1993."),
        dict(
            q="Was Stan Lane a WWF announcer?",
            a="Yes, from 1993 to late 1995. He started on WWF Superstars beside Vince McMahon and then "
              "hosted Wrestling Challenge with Gorilla Monsoon and Ted DiBiase.",
            q_ld="Did Stan Lane commentate for the WWF?",
            a_ld="Stan Lane was a WWF commentator from 1993 to 1995, on WWF Superstars with Vince "
                 "McMahon and WWF Wrestling Challenge with Gorilla Monsoon and Ted DiBiase."),
        dict(
            q="When was Stan Lane's last match?",
            a="December 6, 2008 in Charlotte, North Carolina. He and Bobby Eaton lost to the Rock 'n' "
              "Roll Express.",
            q_ld="When did Stan Lane wrestle his final match?",
            a_ld="Stan Lane's final match was on December 6, 2008 in Charlotte, North Carolina, where he "
                 "and Bobby Eaton lost to the Rock 'n' Roll Express."),
        dict(
            q="What is Stan Lane doing now?",
            a="He is retired. No 2026 public activity was found. His last reported wrestling appearance "
              "was a 2019 Midnight Express reunion event in Richmond. A 2025 profile says he spent about "
              "20 years calling motorboat races.",
            q_ld="Is Stan Lane still alive?",
            a_ld="Yes. Stan Lane, born August 5, 1953, is living and retired from wrestling. His Midnight "
                 "Express partners Bobby Eaton and Dennis Condrey died in 2021 and 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Wallace Stanfield Lane"),
        dict(label="Born", value="August 5, 1953", sub="Greensboro, North Carolina &middot; age 73"),
        dict(label="Billed from", value="Pensacola, Florida"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="224 lb", sub="102 kg &middot; as billed"),
        dict(label="Trained by", value="Ric Flair"),
        dict(label="Debut", value="1978", sub="Florida"),
        dict(label="Teams", value="Fabulous Ones &middot; Midnight Express &middot; Heavenly Bodies"),
        dict(label="Managed by", value="Jim Cornette", sub="1987&ndash;1993"),
        dict(label="Also known as", value="Sweet Stan &middot; Stan Flair"),
        dict(label="Hall of Fame", value="Wrestling Observer, 2009", sub="with the Midnight Express"),
        dict(label="Last match", value="December 6, 2008", sub="Charlotte, North Carolina"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1953-08-05",
    bornplace="Greensboro, North Carolina, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=102,
    ld=dict(
        alternateName=["Wallace Stanfield Lane", "Sweet Stan Lane", "Stan Flair"],
        award=["NWA World Tag Team Championship (1 reign, with Bobby Eaton)",
               "NWA United States Tag Team Championship (3 reigns, with Bobby Eaton)",
               "SMW Tag Team Championship (5 reigns, with Tom Prichard)",
               "USWA World Tag Team Championship (1 reign, with Steve Keirn)",
               "NWA Florida United States Tag Team Championship (2 reigns, with Steve Keirn)",
               "NWA Florida Tag Team Championship (3 reigns, with Bryan St. John)",
               "PWI Tag Team of the Year (1987)",
               "Wrestling Observer Newsletter Tag Team of the Year (1987, 1988)",
               "Wrestling Observer Newsletter Hall of Fame (2009, Midnight Express)",
               "Memphis Wrestling Hall of Fame (2017)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Jim Crockett Promotions",
                    "Smoky Mountain Wrestling", "Wrestling commentary"],
        description="Stan Lane (Wallace Stanfield Lane) is a retired American professional wrestler "
                    "and commentator. He teamed with Steve Keirn as the Fabulous Ones, with Bobby "
                    "Eaton as the Midnight Express, winning the NWA World Tag Team Championship and "
                    "three NWA US Tag titles, and with Tom Prichard as the Heavenly Bodies, the first "
                    "SMW Tag Team Champions. He called WWF television from 1993 to 1995.",
        sameAs=["https://en.wikipedia.org/wiki/Stan_Lane"],
    ),
)
