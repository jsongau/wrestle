# -*- coding: utf-8 -*-
"""Magnum T.A. - dossier data.

Compiled November 16, 2026, FROM data/magnum-ta.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: Wikipedia says he lives in Charlotte and
works as a manager at a network-solutions company. He was shown in the AEW
Revolution crowd on March 3, 2024. An undated Fightful early-access post that
surfaced in a 2026 search says he gave an interview on the Crockett Cup.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Magnum match was confirmed in an
    opened source.
  * No walk-out band: no entrance theme was verified.
  * No x_url / ig_url: handles not verified.
  * Finisher (belly-to-belly suplex) is from a Fightful headline only, so it
    sits in the rail with that caveat and is not in the overview.
  * Best-of-seven matches one to five have no confirmed dates, so only the
    August 2 and August 17, 1986 bouts are rows.
  * No career win-loss total. record.total is the honest row count.
  * Nikita Koloff's page is built in the same wave (/wrestlers/nikita-koloff/);
    the generator auto-links his first prose mention.
"""

ROWS = [
    # ---- Mid-South
    dict(result="W", date="1983-07-24", promo="MS", type="tag",
         event="Mid-South, Tulsa, Oklahoma", opponent="Ted DiBiase & Mr. Olympia",
         stip="With Hacksaw Jim Duggan; title change (opponents implied by the lineage)",
         title="Mid-South Tag Team Championship"),
    dict(result="L", date="1983-10-12", promo="MS", type="tag",
         event="Mid-South, Shreveport, Louisiana", opponent="Butch Reed & Jim Neidhart",
         stip="With Duggan; reign ends after 80 days", title="Mid-South Tag Team Championship"),
    dict(result="W", date="1983-12-25", promo="MS", type="tag", landmark=True,
         event="Mid-South, New Orleans", opponent="Butch Reed & Jim Neidhart",
         stip="With Mr. Wrestling II; Magnum pins a distracted Neidhart",
         title="Mid-South Tag Team Championship"),
    dict(result="L", date="1984-03-13", promo="MS", type="tag",
         event="Mid-South, Lafayette, Louisiana", opponent="The Midnight Express",
         stip="No-DQ steel cage, with Mr. Wrestling II; his mask was on the line",
         title="Mid-South Tag Team Championship"),
    dict(result="W", date="1984-05-13", promo="MS", landmark=True,
         event="Mid-South Wrestling", opponent="Mr. Wrestling II",
         stip="Beats his former partner", title="Mid-South North American Heavyweight Championship"),
    dict(result="L", date="1984-10-27", promo="MS",
         event="Mid-South Wrestling", opponent="Ernie Ladd",
         stip="Title change", title="Mid-South North American Heavyweight Championship"),
    # ---- Jim Crockett Promotions
    dict(result="W", date="1985-03-23", promo="JCP", landmark=True,
         event="Jim Crockett Promotions", opponent="Wahoo McDaniel",
         stip="First US title", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1985-07-06", promo="JCP",
         event="Great American Bash 1985, Charlotte Memorial Stadium", opponent="Kamala",
         stip="Title defense", title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1985-07-21", promo="JCP",
         event="Jim Crockett Promotions", opponent="Tully Blanchard",
         stip="Title change", title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1985-09-28", promo="JCP",
         event="Jim Crockett Promotions", opponent="Ric Flair",
         stip="Close to 30 minutes", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1985-11-28", promo="JCP", landmark=True,
         event="Starrcade '85, Greensboro", opponent="Tully Blanchard",
         stip="I Quit steel cage match; Blanchard quits after the chair splinter",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1986-02-15", promo="JCP",
         event="House show, Norfolk Scope", opponent="Nikita Koloff",
         stip="Lumberjack match", title=""),
    dict(result="W", date="1986-03-07", promo="JCP",
         event="House show, Norfolk Scope", opponent="Nikita Koloff",
         stip="Steel cage match", title=""),
    dict(result="W", date="1986-07-03", promo="JCP", type="tag",
         event="Great American Bash tour, Washington, D.C.", opponent="Ivan Koloff, Nikita Koloff & Krusher Khruschev",
         stip="Steel cage six-man, with Road Warrior Hawk and Road Warrior Animal", title=""),
    dict(result="W", date="1986-07-04", promo="JCP", type="tag",
         event="Great American Bash tour, Memphis", opponent="The Midnight Express & Jim Cornette",
         stip="With Dusty Rhodes and Baby Doll", title=""),
    dict(result="W", date="1986-07-12", promo="JCP",
         event="Great American Bash tour, Jacksonville", opponent="Arn Anderson",
         stip="Bunkhouse match", title=""),
    dict(result="L", date="1986-07-25", promo="JCP",
         event="Great American Bash tour, Norfolk", opponent="Ric Flair",
         stip="World title match", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1986-08-02", promo="JCP",
         event="Great American Bash tour, Atlanta", opponent="Nikita Koloff",
         stip="Best-of-seven; Koloff led 3&ndash;2 going in, per WWE.com",
         title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1986-08-17", promo="JCP", landmark=True,
         event="Charlotte, North Carolina", opponent="Nikita Koloff",
         stip="Seventh match of the best-of-seven; chain shot behind the referee's back",
         title="NWA United States Heavyweight Championship"),
]

DATA = dict(
    slug="magnum-ta",
    name="Magnum T.A.",
    realname="Terry Wayne Allen",
    epithet="The American Heart Throb",
    hook="I Quit, Best of Seven &amp; October 14",
    art="magnum-ta",

    meta_desc=("Magnum T.A.: Mid-South tag gold with Mr. Wrestling II, two NWA United States "
               "title reigns, the Starrcade '85 I Quit cage match with Tully Blanchard, the 1986 "
               "best-of-seven with Nikita Koloff and the October 14, 1986 crash that ended his "
               "career. Full sourced record."),
    og_desc=("The I Quit match, the best-of-seven with Nikita Koloff and the rainy night on Sardis "
             "Road. Magnum T.A.'s career, sourced row by row."),
    tw_desc="Magnum T.A.: two US titles, the original I Quit cage match and a career cut short at 27.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1981",
    height_imp="6&#8242;1&#8243;",
    weight_lb="245",
    vitals_tagline="The American Heart Throb",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Magnum_T._A."),
        dict(ic="S85", title="Starrcade '85", sub="The I Quit cage match", tag="Read",
             href="https://en.wikipedia.org/wiki/Starrcade_1985"),
        dict(ic="PW", title="Best of seven, game seven", sub="PWInsider", tag="Read", charity=True,
             href="https://pwinsider.com/article/26041/this-day-in-history-nikita-koloff-and-magnum-ta-conclude-their-famous-best-of-seven-series.html?p=1"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; NWA United States Champion &middot; Mid-South North American Champion &middot; Pro Wrestling Hall of Fame 2020",
    hero_tag="Chesapeake, Virginia &middot; billed from Virginia Beach &middot; <em>Florida "
             "&middot; Mid-South &middot; Jim Crockett Promotions &middot; 1981&ndash;1986</em>",
    now_label="NOW",
    now_bold="Retired, Charlotte",
    now_tail=(" &middot; a network-solutions manager, per Wikipedia; in the AEW Revolution crowd "
              "for Sting's last match in March 2024"),
    hstats=[
        dict(value="2",    x=True,  label="US Title Reigns"),
        dict(value="1985", x=False, label="Starrcade I Quit"),
        dict(value="7",    x=False, label="Match Series, 1986"),
        dict(value="2020", x=False, label="Pro Wrestling HOF"),
    ],
    ghost_link="From the I Quit cage to a telephone pole on Sardis Road",
    vlabel="Est. 1981 &middot; Chesapeake, Virginia",
    mono="TA",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Terry Allen</b> was a state amateur champion at 167 pounds before he "
        "debuted in 1981. He won five Florida Global Tag titles, three with Scott McGhee. In "
        "Bill Watts's Mid-South Wrestling he became Magnum T.A., the American Heart Throb. He "
        "and Hacksaw Jim Duggan won the Mid-South Tag Team title in Tulsa on July 24, 1983. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">12.25.83</span>'
        '<span class="pull-cap">Magnum and Mr. Wrestling II win the Mid-South tag belts in New Orleans</span></span>'
        "On Christmas night 1983 in New Orleans, he and Mr. Wrestling II took those belts from "
        "Butch Reed and Jim Neidhart. The Midnight Express beat them in a cage on March 13, "
        "1984, with Mr. Wrestling II's mask at stake. Two months later Magnum beat his old "
        "partner for the North American title.",

        "Jim Crockett Promotions made him a headliner. He beat Wahoo McDaniel for the NWA "
        "United States Heavyweight Championship on March 23, 1985, and lost it to Tully "
        "Blanchard on July 21. At Starrcade '85 on November 28 they met again in a steel cage, "
        "and the only way to lose was to say &ldquo;I quit.&rdquo; "
        '<span class="pull pull--q" aria-hidden="true"><span class="pull-quote">Baby Doll threw a '
        'wooden chair into the cage. Magnum ended up with the splintered leg.</span></span>'
        "Baby Doll threw a wooden chair in after the referee went down. Blanchard went for a "
        "sharp piece of it, Magnum took it away, and Blanchard quit. Wikipedia calls it one of "
        "the best matches ever and credits it with popularizing the I Quit match.",

        "In May 1986 Nikita Koloff insulted Magnum's mother at a contract signing. Magnum "
        "punched NWA President Bob Geigel during the fallout and was stripped of the title on "
        "May 29. The vacant belt went into a best-of-seven series. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&ndash;3</span>'
        '<span class="pull-cap">Koloff won the first three, Magnum the next three</span></span>'
        "Koloff won the first three. Magnum won the next three, the last of them in Atlanta on "
        "August 2. In the seventh, in Charlotte on August 17, Ivan Koloff distracted the "
        "referee and Nikita hit Magnum with a chain to take the title.",

        "On October 14, 1986, in heavy rain, Magnum's Porsche hydroplaned into a telephone pole "
        "on Sardis Road in Charlotte. He was trapped about two hours before a witness called "
        "911. The crash damaged his C-4 and C-5 vertebrae and left his right side paralyzed for "
        "months. Forensic reports showed he was within the speed limit. Ten days later Dusty "
        "Rhodes brought out Nikita Koloff as his partner in the cage match Magnum was booked "
        "for. Magnum called matches for the NWA, the UWF and WCW, managed Rhodes and Koloff, "
        "and entered the Professional Wrestling Hall of Fame in 2020. He lives in Charlotte.",

        "Two sources disagree on details. Wikipedia's Magnum article puts Blanchard's TV attack "
        "on him in March 1988, while its Starrcade '87 article says April. Wikipedia's Koloff "
        "article says the series was tied after six matches &ldquo;with one no contest,&rdquo; "
        "which would mean more than seven bouts. The page follows PWInsider: three wins each, "
        "then the seventh. Dates for the first five matches were not found, so they are not "
        "rows.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MS", "JCP"],
        promo_labels={"MS": "Mid-South", "JCP": "Jim Crockett / NWA"},
        stats=[
            ("2&times;", "US title reigns"),
            ("2&times;", "Mid-South Tag reigns"),
            ("1&times;", "North American title"),
            ("5&times;", "Florida Global Tag"),
            ("1985",     "I Quit match"),
            ("1986",     "Best of seven"),
        ],
        lead=("Nineteen documented bouts and title changes from 1983 to 1986, a highlight set and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",    "US Heavyweight reigns"),
            ("1",    "North American reign"),
            ("2",    "Mid-South Tag reigns"),
            ("2020", "Pro Wrestling HOF"),
        ],
        lead="Five years in the ring. Every belt here came before he turned 28.",
        rows=[
            dict(ic="US", name="NWA United States Heavyweight Championship", count="2",
                 sub="March 23, 1985, from Wahoo McDaniel &middot; lost to Tully Blanchard July 21, 1985 "
                     "&middot; November 28, 1985, Starrcade, I Quit cage over Blanchard &middot; "
                     "stripped May 29, 1986"),
            dict(ic="NA", name="Mid-South North American Heavyweight Championship", count="1",
                 sub="May 13, 1984, from Mr. Wrestling II &middot; lost to Ernie Ladd October 27, 1984"),
            dict(ic="MT", name="Mid-South Tag Team Championship", count="2",
                 sub="With Hacksaw Jim Duggan, July 24, 1983, 80 days &middot; with Mr. Wrestling II, "
                     "December 25, 1983, over Butch Reed and Jim Neidhart, 79 days"),
            dict(ic="FG", name="NWA Florida Global Tag Team Championship", count="5",
                 sub="Three with Scott McGhee, one with Dusty Rhodes, one with Brad Armstrong"),
            dict(ic="HOF", name="Honors", count="3",
                 sub="Professional Wrestling Hall of Fame, 2020 &middot; the Lou Thesz award "
                     "of the George Tragos/Lou Thesz Hall of Fame, 2017 &middot; No. 73 in the PWI Years top 500, 2003"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Partners, not stables. His 1986 opponent has his own dossier: '
              '<a class="opp-link" href="/wrestlers/nikita-koloff/">Nikita Koloff</a>.'),
        cards=[
            dict(era="Mid-South &middot; 1983&ndash;1984",
                 name="Magnum T.A. and Mr. Wrestling II",
                 members="Magnum T.A., Mr. Wrestling II",
                 desc="Won the Mid-South tag belts on Christmas night 1983 and lost them in the "
                      "March 13, 1984 cage match. Magnum then beat his partner for the North "
                      "American title on May 13, 1984."),
            dict(era="Mid-South &middot; 1983",
                 name="Magnum T.A. and Hacksaw Jim Duggan",
                 members="Magnum T.A., Jim Duggan",
                 desc="Mid-South Tag Team Champions from July 24 to October 12, 1983."),
            dict(era="JCP &middot; 1986",
                 name="With Dusty Rhodes and Baby Doll",
                 members="Magnum T.A., Dusty Rhodes, Baby Doll",
                 desc="Beat the Midnight Express and Jim Cornette on the 1986 Bash tour. Magnum "
                      "was booked to team with Rhodes in the October 24 cage match before his crash."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names in five years, then a headset.",
        cards=[
            dict(mono="TA", era="1981", name="Terry Allen",
                 desc="His own name, used early in Florida."),
            dict(mono="JJ", era="Early career", name="Jesse James",
                 desc="A ring name Wikipedia lists for him."),
            dict(mono="MT", era="1983&ndash;1986", name="Magnum T.A.",
                 desc="The American Heart Throb, first in Mid-South, then a Crockett headliner."),
            dict(mono="CM", era="1987&ndash;1993", name="Commentator and manager",
                 desc="Called matches for the NWA, UWF and WCW and managed Dusty Rhodes and Nikita "
                      "Koloff; sporadic appearances through Slamboree 1993."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Norfolk, Florida, Louisiana and Charlotte.",
        rows=[
            dict(year="1981", title="Debut",
                 desc="A former state amateur champion at 167 pounds, trained by Pete Robinson; five "
                      "Florida Global Tag reigns follow."),
            dict(year="1983", title="Mid-South tag gold",
                 desc="With Duggan from July 24; with Mr. Wrestling II from Christmas night."),
            dict(year="1984", title="North American Champion",
                 desc="Loses the tag belts in the March 13 cage; beats Mr. Wrestling II May 13; loses to "
                      "Ernie Ladd October 27."),
            dict(year="1985", title="US Champion",
                 desc="Beats Wahoo McDaniel March 23; loses to Blanchard July 21; goes nearly 30 minutes "
                      "with Flair September 28; wins the I Quit cage November 28."),
            dict(year="1986", title="Best of seven",
                 desc="Stripped May 29; trails Koloff 0&ndash;3, ties it 3&ndash;3, loses game seven "
                      "August 17 in Charlotte."),
            dict(year="1986", title="October 14",
                 desc="Hydroplanes into a telephone pole on Sardis Road. The neck injury ends his career."),
            dict(year="1988", title="Last angle",
                 desc="Blanchard attacks him on TV, his last WCW storyline."),
            dict(year="2007", title="Vengeance",
                 desc="Appears at WWE Vengeance: Night of Champions on June 24."),
            dict(year="2017", title="Lou Thesz Award",
                 desc="George Tragos/Lou Thesz Professional Wrestling Hall of Fame."),
            dict(year="2020", title="Hall of Fame",
                 desc="Professional Wrestling Hall of Fame and Museum, class of 2020."),
            dict(year="2024", title="Sting's last match",
                 desc="In the AEW Revolution crowd March 3 with Nikita Koloff."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of his biggest nights.",
        cards=[
            dict(name="Tully Blanchard",
                 desc="Took the US title July 21, 1985. Quit in the Starrcade '85 cage. Attacked "
                      "Magnum on TV in 1988, his final angle."),
            dict(name="Nikita Koloff",
                 desc="The 1986 best-of-seven. Koloff won the first three and the seventh. Ten days "
                      "after Magnum's crash, Koloff turned and teamed with Dusty Rhodes."),
            dict(name="Ric Flair",
                 desc="NWA World title matches September 28, 1985 and July 25, 1986 in Norfolk."),
            dict(name="Mr. Wrestling II",
                 desc="Partner first: Mid-South tag champions in 1983. Then opponent: Magnum took "
                      "his North American title May 13, 1984."),
            dict(name="The Midnight Express",
                 desc="Won the Mid-South tag belts from Magnum and Mr. Wrestling II in the March 13, "
                      "1984 cage. Lost to Magnum, Rhodes and Baby Doll on the 1986 Bash tour."),
            dict(name="Ernie Ladd",
                 desc="Took the North American title October 27, 1984."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Broadcast &amp; Interviews",
        lead="After the crash he stayed on camera, first at ringside and later in long interviews.",
        rows=[
            dict(when="1987&ndash;1993", title="NWA, UWF and WCW commentary", kind="TV",
                 desc="Color and interviews; managed Dusty Rhodes and Nikita Koloff."),
            dict(when="2007", title="WWE Vengeance: Night of Champions", kind="TV",
                 desc="Appearance on June 24."),
            dict(when="2019", title="Fightful shoot interview", kind="Interview",
                 desc="On the Crockett Cup and the NWA (headline only)."),
            dict(when="2024", title="AEW Revolution", kind="TV",
                 desc="Shown in the crowd for Sting's retirement match, March 3."),
            dict(when="Undated", title="Making A Finisher", kind="Interview",
                 desc="Fightful episode on his belly-to-belly suplex (headline only)."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1985", "The I Quit match"),
            ("7",    "Best-of-seven, 1986"),
            ("No. 73", "PWI Years top 500"),
        ],
        rows=[
            dict(name="Starrcade '85 I Quit cage",
                 sub="Wikipedia credits it with popularizing the I Quit match."),
            dict(name="The best-of-seven",
                 sub="PWInsider says the format was copied many times after this series."),
            dict(name="Two US title reigns before age 27",
                 sub="March 23, 1985 and November 28, 1985."),
            dict(name="Gold in three territories",
                 sub="Florida, Mid-South and the Crockett NWA."),
            dict(name="Professional Wrestling Hall of Fame",
                 sub="Class of 2020."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Mid-South tag "
                  "reigns follow the title lineage, which Wikipedia's Magnum article does not list."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Magnum T. A.", href="https://en.wikipedia.org/wiki/Magnum_T._A."),
        dict(k="Wikipedia", v="Starrcade 1985", href="https://en.wikipedia.org/wiki/Starrcade_1985"),
        dict(k="PWInsider", v="Best-of-seven, August 17, 1986",
             href="https://pwinsider.com/article/26041/this-day-in-history-nikita-koloff-and-magnum-ta-conclude-their-famous-best-of-seven-series.html?p=1"),
        dict(k="WWE.com", v="Great American Bash results, 1985&ndash;1992",
             href="https://www.wwe.com/shows/thebash/wcwera/results"),
        dict(k="Wikipedia", v="Mid-South / UWF Tag Team title lineage",
             href="https://en.wikipedia.org/wiki/UWF_World_Tag_Team_Championship"),
        dict(k="Wikipedia", v="The Super Powers", href="https://en.wikipedia.org/wiki/The_Super_Powers"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/magnum-ta.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What does T.A. stand for in Magnum T.A.?",
            a="His initials. His real name is Terry Wayne Allen, and he wrestled as Terry Allen before "
              "Mid-South renamed him.",
            q_ld="What is Magnum T.A.'s real name?",
            a_ld="Magnum T.A.'s real name is Terry Wayne Allen. He was born June 11, 1959 in "
                 "Chesapeake, Virginia."),
        dict(
            q="Who won the Magnum T.A. vs Tully Blanchard I Quit match?",
            a="Magnum. At Starrcade '85 on November 28, 1985, Blanchard tried to use a splintered "
              "piece of a wooden chair. Magnum took it from him and Blanchard quit. Magnum won back "
              "the NWA United States title.",
            q_ld="Who won the I Quit match at Starrcade 1985?",
            a_ld="Magnum T.A. defeated Tully Blanchard in an I Quit steel cage match at Starrcade '85 "
                 "on November 28, 1985 to win the NWA United States Heavyweight Championship."),
        dict(
            q="Who won the Magnum T.A. vs Nikita Koloff best-of-seven?",
            a="Nikita Koloff. He won the first three, Magnum won the next three, and Koloff won the "
              "seventh in Charlotte on August 17, 1986 after a chain shot while Ivan Koloff "
              "distracted the referee.",
            q_ld="Who won the 1986 best of seven series between Magnum T.A. and Nikita Koloff?",
            a_ld="Nikita Koloff won the series and the vacant NWA United States Heavyweight "
                 "Championship on August 17, 1986 in Charlotte, North Carolina."),
        dict(
            q="Why was Magnum T.A. stripped of the US title?",
            a="He punched NWA President Bob Geigel, who was reprimanding him for attacking Nikita "
              "Koloff after Koloff insulted his mother. He was stripped on May 29, 1986.",
            q_ld="Why was Magnum T.A. stripped of the NWA United States title in 1986?",
            a_ld="Magnum T.A. was stripped of the NWA United States Heavyweight Championship on May "
                 "29, 1986 after punching NWA President Bob Geigel during his feud with Nikita Koloff."),
        dict(
            q="What happened in Magnum T.A.'s car accident?",
            a="On October 14, 1986 his Porsche hydroplaned in heavy rain and hit a telephone pole on "
              "Sardis Road in Charlotte. The crash damaged his C-4 and C-5 vertebrae and ended his "
              "career. Forensic reports showed he was within the speed limit.",
            q_ld="How did Magnum T.A.'s wrestling career end?",
            a_ld="Magnum T.A.'s career ended after an October 14, 1986 car accident in Charlotte, "
                 "North Carolina, when his Porsche hydroplaned into a telephone pole and damaged his "
                 "C-4 and C-5 vertebrae."),
        dict(
            q="Was Magnum T.A. going to be NWA World Champion?",
            a="No opened source confirms that plan, so this page does not claim it. He did wrestle "
              "Ric Flair for the NWA World title on September 28, 1985 and July 25, 1986.",
            q_ld="Did Magnum T.A. ever wrestle for the NWA World Heavyweight Championship?",
            a_ld="Yes. Magnum T.A. challenged Ric Flair for the NWA World Heavyweight Championship on "
                 "September 28, 1985 and on July 25, 1986 in Norfolk, Virginia."),
        dict(
            q="Did Magnum T.A. team with Mr. Wrestling II?",
            a="Yes. They won the Mid-South Tag Team title in New Orleans on December 25, 1983 and "
              "lost it to the Midnight Express in a cage on March 13, 1984.",
            q_ld="When were Magnum T.A. and Mr. Wrestling II Mid-South Tag Team Champions?",
            a_ld="Magnum T.A. and Mr. Wrestling II held the Mid-South Tag Team Championship from "
                 "December 25, 1983 to March 13, 1984, when they lost to the Midnight Express."),
        dict(
            q="How many times was Magnum T.A. United States Champion?",
            a="Twice. March 23 to July 21, 1985, and November 28, 1985 until he was stripped on May "
              "29, 1986.",
            q_ld="How many times did Magnum T.A. hold the NWA United States Heavyweight Championship?",
            a_ld="Magnum T.A. held the NWA United States Heavyweight Championship twice: March to July "
                 "1985, and November 1985 to May 1986."),
        dict(
            q="Is Magnum T.A. in the Hall of Fame?",
            a="He is in the Professional Wrestling Hall of Fame (class of 2020). He is not in the WWE "
              "Hall of Fame.",
            q_ld="Is Magnum T.A. a Hall of Famer?",
            a_ld="Magnum T.A. was inducted into the Professional Wrestling Hall of Fame and Museum in "
                 "2020 and received the Lou Thesz World Heavyweight Championship Award in 2017."),
        dict(
            q="Is Magnum T.A. still alive, and what is he doing now?",
            a="Yes. He lives in Charlotte and works as a manager at a network-solutions company, per "
              "Wikipedia. He was in the AEW Revolution crowd for Sting's last match in March 2024 "
              "and still gives interviews. He is Tessa Blanchard's stepfather.",
            q_ld="What is Magnum T.A. doing now?",
            a_ld="As of 2026 Magnum T.A. lives in Charlotte, North Carolina, works as a manager at a "
                 "network-solutions company and makes occasional wrestling appearances and interviews."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Terry Wayne Allen"),
        dict(label="Born", value="June 11, 1959", sub="Chesapeake, Virginia &middot; age 67"),
        dict(label="Billed from", value="Virginia Beach, Virginia"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="245 lb", sub="111 kg &middot; as billed"),
        dict(label="Trained by", value="Pete Robinson"),
        dict(label="Debut", value="1981"),
        dict(label="Retired", value="1986", sub="car accident, October 14"),
        dict(label="Finisher", value="Belly-to-belly suplex", sub="per a Fightful headline"),
        dict(label="Also known as", value="Terry Allen &middot; Jesse James"),
        dict(label="Hall of Fame", value="Pro Wrestling HOF, 2020"),
        dict(label="Now", value="Retired", sub="lives in Charlotte"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-06-11",
    bornplace="Chesapeake, Virginia, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=111,
    ld=dict(
        alternateName=["Terry Wayne Allen", "Terry Allen", "Magnum TA", "Jesse James"],
        award=["NWA United States Heavyweight Championship (2 reigns)",
               "Mid-South North American Heavyweight Championship (1 reign)",
               "Mid-South Tag Team Championship (2 reigns)",
               "NWA Florida Global Tag Team Championship (5 reigns)",
               "Professional Wrestling Hall of Fame (2020)",
               "Lou Thesz World Heavyweight Championship Award (2017)"],
        knowsAbout=["Professional wrestling", "Mid-South Wrestling", "Jim Crockett Promotions",
                    "National Wrestling Alliance"],
        description="Magnum T.A. (Terry Wayne Allen) is a retired American professional wrestler. "
                    "He held the NWA United States Heavyweight Championship twice, beat Tully "
                    "Blanchard in the I Quit cage match at Starrcade 1985 and lost a 1986 "
                    "best-of-seven series to Nikita Koloff. An October 14, 1986 car accident ended "
                    "his career. He entered the Professional Wrestling Hall of Fame in 2020.",
        sameAs=["https://en.wikipedia.org/wiki/Magnum_T._A."],
    ),
)
