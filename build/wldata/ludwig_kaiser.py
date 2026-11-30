# -*- coding: utf-8 -*-
"""Ludwig Kaiser - dossier data.

Compiled November 30, 2026, FROM data/ludwig-kaiser.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: per Khel Now (October 27, 2026) he performs
as El Grande Americano on WWE programming. A pending May 2026 misdemeanor case is
kept off the page (site rule: legal matters only when career-defining; it is
unresolved). Mike removed it at assembly.

Sections and deliberate omissions:
  * Slot 5 is "factions": Hot & Spicy, Imperium in NXT, Imperium on the main
    roster. The Imperium faction page is being built in parallel and is not on
    disk yet, so it is named in plain text; Mike adds the link.
  * Slot 10 is "feats".
  * No Signature section: no star rating was found in an opened source.
  * No walk-out theme band, no finisher, no x_url / ig_url: not verified.
  * No 2026 match rows. The shared search budget ran out before 2026 results
    as El Grande Americano could be searched (flagged in the .md). The Rey de
    Reyes 2026 four-way was won by "El Grande Americano," but which man was
    under that mask is an inference, so it is text only.
  * WWE Speed Championship: the Wikipedia copy (August 2025) lists him as
    champion with no dates. It is in the titles list without dates.
  * No world_titles in the identity bar: he has held no world title in WWE.
  * Media is retitled "Games & Appearances": no film or TV credit verified.
  * No career win-loss total. record.total is the honest row count.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- wXw and Progress, as Axel Dieter Jr. (2008-2017)
    dict(result="D", date="2008-03-01", promo="IND", landmark=True,
         event="NFC New Years Fight Night II", opponent="Da Mack",
         stip="Debut. Time-limit draw", title=""),
    dict(result="W", date="2013-11-16", promo="wXw", type="tag", landmark=True,
         event="wXw", opponent="WALTER & Robert Dreissker",
         stip="Tag, with Da Mack, over The AUTsiders. Seven defenses followed",
         title="wXw World Tag Team Championship"),
    dict(result="L", date="2014-04-06", promo="wXw",
         event="wXw", opponent="Axel Tischer",
         stip="Singles", title="wXw Shotgun Championship"),
    dict(result="L", date="2014-10-18", promo="wXw", type="tag",
         event="wXw", opponent="Lucas Di Leo & Peter Fischer",
         stip="Tag, with Da Mack, to French Flavour. Second reign ends",
         title="wXw World Tag Team Championship"),
    dict(result="L", date="2014-11-22", promo="wXw",
         event="wXw", opponent="WALTER",
         stip="Singles", title="wXw Unified World Wrestling Championship"),
    dict(result="W", date="2016-12-10", promo="wXw", landmark=True,
         event="wXw", opponent="Marty Scurll",
         stip="Singles. Top title of the German promotion",
         title="wXw Unified World Wrestling Championship"),
    dict(result="W", date="2017-01-15", promo="IND", type="tag",
         event="Progress Wrestling", opponent="The London Riots",
         stip="Tag, with WALTER. Progress debut", title=""),
    # ---- NXT and NXT UK, as Marcel Barthel (2018-2022)
    dict(result="L", date="2018-08-08", promo="NXT",
         event="NXT", opponent="Keith Lee",
         stip="Singles. NXT TV debut", title=""),
    dict(result="W", date="2020-05-13", promo="NXT", type="tag", landmark=True,
         event="NXT", opponent="Matt Riddle & Timothy Thatcher",
         stip="Tag, with Fabian Aichner. First reign", title="NXT Tag Team Championship"),
    dict(result="L", date="2020-08-26", promo="NXT", type="tag",
         event="NXT", opponent="Tyler Breeze & Fandango",
         stip="Tag, with Aichner. Ended a 105-day reign", title="NXT Tag Team Championship"),
    dict(result="W", date="2021-10-26", promo="NXT", type="tag", landmark=True,
         event="NXT Halloween Havoc", opponent="MSK",
         stip="Lumberjack match, with Aichner. Second reign", title="NXT Tag Team Championship"),
    dict(result="W", date="2021-12-05", promo="NXT", type="tag",
         event="NXT WarGames", opponent="Kyle O'Reilly & Von Wagner",
         stip="Tag, with Aichner. Retained", title="NXT Tag Team Championship"),
    dict(result="L", date="2022-04-02", promo="NXT", type="tag", landmark=True,
         event="NXT Stand & Deliver", opponent="The Creed Brothers, MSK",
         stip="Triple threat. Creed Brothers won. Ended a 158-day reign",
         title="NXT Tag Team Championship"),
    dict(result="L", date="2022-04-05", promo="NXT", type="tag",
         event="NXT", opponent="The Creed Brothers",
         stip="Tag. Aichner walked out; the team's last NXT match", title=""),
    # ---- WWE main roster, as Ludwig Kaiser (2023-2025)
    dict(result="W", date="2023-05-27", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Drew Gulak & Ricochet",
         stip="Tag, with Gunther. First main-roster match (date as reported)", title=""),
    dict(result="L", date="2024-08-30", promo="WWE",
         event="SmackDown, Berlin", opponent="LA Knight",
         stip="Open challenge in his home country", title="WWE United States Championship"),
    dict(result="L", date="2024-11-30", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames", opponent="Bron Breakker & Sheamus",
         stip="Triple threat. Breakker retained", title="Intercontinental Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 Rumble field",
         stip="Eliminated by Penta in six seconds", title=""),
    dict(result="W", date="2025-02-24", promo="WWE", type="tag",
         event="Raw", opponent="Penta & Pete Dunne",
         stip="Triple threat", title=""),
    dict(result="L", date="2025-03-17", promo="WWE",
         event="Raw", opponent="Penta",
         stip="No-holds-barred. Off Raw for three months after", title=""),
    # ---- El Grande Americano (2025-present)
    dict(result="W", date="2025-07-07", promo="WWE", landmark=True,
         event="Raw", opponent="Dragon Lee",
         stip="Singles. First match as El Grande Americano (date derived: the week after June 30)",
         title=""),
    dict(result="W", date="2025-07-25", promo="AAA", landmark=True,
         event="AAA Alianzas", opponent="Octagon Jr.",
         stip="Singles. AAA debut as El Grande Americano; most recent dated match in this file",
         title=""),
]

DATA = dict(
    slug="ludwig-kaiser",
    name="Ludwig Kaiser",
    realname="Marcel Barthel",
    epithet="The Kaiser",
    hook="Imperium, NXT Tag Gold & El Grande Americano",
    art="ludwig-kaiser",

    meta_desc=("Ludwig Kaiser: Axel Dieter Jr. in wXw, Marcel Barthel in NXT, two NXT Tag Team "
               "title reigns with Imperium, Gunther's partner on Raw and SmackDown, and El Grande "
               "Americano since 2025. The sourced record."),
    og_desc=("He beat WALTER for tag gold in Germany in 2013, then stood beside him for a decade. "
             "Now he wrestles under the El Grande Americano mask."),
    tw_desc="Ludwig Kaiser: wXw, Imperium, NXT Tag Champion, El Grande Americano. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2008",
    height_imp="6&#8242;3&#8243;",
    weight_lb="220",
    vitals_tagline="Imperium",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/ludwig-kaiser"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Ludwig_Kaiser"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Axel Dieter Jr. in wXw &middot; Marcel Barthel in NXT &middot; Two NXT Tag Team "
              "reigns &middot; Imperium &middot; El Grande Americano",
    hero_tag="Pinneberg, Germany &middot; <em>wXw 2009&ndash;2017, NXT 2018&ndash;2022, WWE "
             "main roster 2023&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE, under the El Grande Americano mask",
    now_tail=(" &middot; took over the role on the June 30, 2025 Raw and debuted it in AAA on "
              "July 25, 2025"),
    hstats=[
        dict(value="2",    x=True,  label="NXT Tag Team Reigns"),
        dict(value="263",  x=False, label="Days As NXT Tag Champion"),
        dict(value="4",    x=False, label="Ring Names"),
        dict(value="2008", x=False, label="Debut Year"),
    ],
    ghost_link="From Axel Dieter Jr. to El Grande Americano",
    vlabel="Est. 2008 &middot; Pinneberg, Germany",
    mono="LK",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Ludwig Kaiser</b> is Marcel Barthel, born July 8, 1990 in Pinneberg, Germany. His "
        "father, Axel Dieter, was a wXw World Tag Team Champion and one of his trainers. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2008</span>'
        '<span class="pull-cap">debut year, a time-limit draw with Da Mack, his future tag partner</span></span>'
        "He debuted on March 1, 2008 as Axel Dieter Jr. The opponent was Da Mack, and the match "
        "went to a time-limit draw. The two became the team Hot &amp; Spicy.",

        "In wXw, Hot &amp; Spicy beat The AUTsiders, WALTER and Robert Dreissker, for the World "
        "Tag Team titles on November 16, 2013. They made seven defenses. WALTER beat him for the "
        "Unified World title in November 2014. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2016</span>'
        '<span class="pull-cap">beat Marty Scurll for the wXw Unified World Wrestling Championship</span></span>'
        "He won that title from Marty Scurll on December 10, 2016, won the 2015 Four Nations Cup, "
        "and reached two 16 Carat Gold finals. He said goodbye to wXw on April 30, 2017.",

        "WWE signed him in 2017 under his real name. He debuted on NXT TV against Keith Lee on "
        "August 8, 2018. That December he formed a team with Fabian Aichner, and with WALTER and "
        "Alexander Wolfe they became Imperium across NXT and NXT UK. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">263</span>'
        '<span class="pull-cap">days as NXT Tag Team Champion over two reigns, 105 and 158</span></span>'
        "Barthel and Aichner beat Matt Riddle and Timothy Thatcher for the NXT Tag Team titles on "
        "May 13, 2020 and held them 105 days. They took them back from MSK at Halloween Havoc on "
        "October 26, 2021 and lost them at Stand &amp; Deliver on April 2, 2022, after 158 days.",

        "On April 8, 2023 he appeared on SmackDown as Ludwig Kaiser at Gunther's side, with "
        "Giovanni Vinci, Aichner's new name. Imperium moved to Raw in the 2023 Draft. Kaiser threw "
        "Vinci out of the group after a loss to The New Day in April 2024. He lost a US title open "
        "challenge to LA Knight in Berlin in August 2024 and an Intercontinental title three-way at "
        "Survivor Series: WarGames. Penta eliminated him from the 2025 Royal Rumble in six seconds. "
        "Wikipedia says Imperium quietly disbanded that spring.",

        "The mask needs a careful read. Chad Gable created El Grande Americano. When Gable was "
        "injured, Kaiser took over the role on the June 30, 2025 Raw and beat Dragon Lee the next "
        "week.",

        "As El Grande Americano he debuted in AAA on July 25, 2025, beating Octagon Jr. at "
        "Alianzas. The August 2025 Wikipedia text lists him as WWE Speed Champion under the mask. "
        "Reports in October 2026 say he still works WWE television in the role.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "wXw", "NXT", "WWE", "AAA"],
        promo_labels={"IND": "Indies", "wXw": "wXw", "NXT": "NXT", "WWE": "WWE", "AAA": "AAA"},
        stats=[
            ("2&times;", "NXT Tag Team title"),
            ("2&times;", "wXw World Tag title"),
            ("1&times;", "wXw Unified World"),
            ("263",      "NXT tag days"),
            ("2008",     "Debut"),
            ("2025",     "Mask on"),
        ],
        lead=("Every row is sourced in the research file, from the 2008 debut to his AAA debut as El "
              "Grande Americano in July 2025. It is a documented subset, not a career count. 2026 "
              "results under the mask were not verified, so none are listed, and no career "
              "win&ndash;loss total is printed. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "NXT Tag Team reigns"),
            ("105", "First reign (days)"),
            ("158", "Second reign (days)"),
            ("3",   "wXw title reigns"),
        ],
        lead=("Tag gold in NXT and wXw, the top wXw singles title, and a Speed title run under the "
              "mask. The Speed reign has no verified dates."),
        rows=[
            dict(ic="NXT", name="NXT Tag Team Championship", count="2",
                 sub="With Fabian Aichner &middot; May 13, 2020, beat Matt Riddle and Timothy "
                     "Thatcher, lost to Tyler Breeze and Fandango August 26, <b>105 days</b> "
                     "&middot; October 26, 2021, beat MSK at Halloween Havoc, lost at Stand &amp; "
                     "Deliver April 2, 2022, <b>158 days</b>"),
            dict(ic="S", name="WWE Speed Championship", count="1",
                 sub="As El Grande Americano, listed as reigning in Wikipedia's August 2025 text "
                     "&middot; win and loss dates not verified"),
            dict(ic="W", name="wXw Unified World Wrestling Championship", count="1",
                 sub="December 10, 2016, beat Marty Scurll &middot; lost to Jurn Simmons, March 2017"),
            dict(ic="TT", name="wXw World Tag Team Championship", count="2",
                 sub="With Da Mack &middot; November 16, 2013, beat WALTER and Robert Dreissker "
                     "&middot; lost and regained in March 2014 &middot; lost to French Flavour "
                     "October 18, 2014"),
            dict(ic="T", name="Other European tag titles", count="2",
                 sub="EWP and GSW Tag Team titles, both with Da Mack"),
            dict(ic="G", name="Other European singles titles", count="2",
                 sub="Great Bear Grand Championship &middot; PWF North-European Championship"),
            dict(ic="&#9733;", name="Tournaments", count="2",
                 sub="Four Nations Cup 2015, beat Timothy Thatcher in the final &middot; "
                     "Mitteldeutschland Cup 2014 &middot; 16 Carat Gold finalist in 2015 and 2016"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Almost his whole career has been spent in a unit, and most of it next to WALTER, "
              "later Gunther."),
        cards=[
            dict(era="wXw &middot; c. 2009&ndash;2016",
                 name="Hot & Spicy",
                 members="Axel Dieter Jr., Da Mack",
                 desc="Two wXw World Tag Team reigns, plus EWP and GSW tag titles. Da Mack was also "
                      "his debut opponent."),
            dict(era="NXT &middot; NXT UK &middot; 2018&ndash;2022",
                 name="Imperium",
                 members="WALTER, Marcel Barthel, Fabian Aichner, Alexander Wolfe",
                 desc="Barthel and Aichner held the NXT Tag Team titles twice. Aichner walked out "
                      "on April 5, 2022."),
            dict(era="WWE &middot; 2023&ndash;2025",
                 name="Imperium",
                 members="Gunther, Ludwig Kaiser, Giovanni Vinci",
                 desc="Debuted on SmackDown on April 8, 2023 and moved to Raw in the Draft. Kaiser "
                      "threw Vinci out in April 2024. Wikipedia says the group quietly disbanded "
                      "in 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names. Two came from family, one from WWE, and one from Chad Gable.",
        cards=[
            dict(mono="AD", era="wXw &middot; 2008&ndash;2017", name="Axel Dieter Jr.",
                 desc="Named for his father. Hot &amp; Spicy with Da Mack and the wXw Unified World "
                      "title."),
            dict(mono="MB", era="NXT &middot; 2017&ndash;2023", name="Marcel Barthel",
                 desc="His real name, used through both NXT Tag Team reigns with Fabian Aichner."),
            dict(mono="LK", era="WWE &middot; 2023&ndash;present", name="Ludwig Kaiser",
                 desc="The surname came from Gustl Kaiser, a promoter from his father's era. Known "
                      "for shouting \"nein\" at opponents."),
            dict(mono="GA", era="WWE &middot; AAA &middot; 2025&ndash;present", name="El Grande Americano",
                 desc="Chad Gable's masked character. Kaiser took over the role on Raw on June 30, "
                      "2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Germany, wXw, Progress, NXT, Raw and SmackDown, and AAA.",
        rows=[
            dict(year="2008", title="Debut",
                 desc="A time-limit draw with Da Mack on March 1, as Axel Dieter Jr."),
            dict(year="2013", title="wXw tag champions",
                 desc="Hot & Spicy beat WALTER and Robert Dreissker on November 16 and made seven "
                      "defenses."),
            dict(year="2014", title="Losses to WALTER and French Flavour",
                 desc="The tag titles go in October. WALTER beats him for the Unified World title "
                      "in November."),
            dict(year="2015", title="Four Nations Cup",
                 desc="Beats Timothy Thatcher in the final and loses the 16 Carat Gold final to "
                      "Tommy End."),
            dict(year="2016", title="wXw Unified World Champion",
                 desc="Beats Marty Scurll on December 10 after a second 16 Carat Gold final."),
            dict(year="2017", title="Progress, then WWE",
                 desc="Debuts in Progress beside WALTER in January, leaves wXw on April 30 and "
                      "signs with WWE."),
            dict(year="2018", title="NXT debut and Imperium",
                 desc="Loses to Keith Lee on NXT TV in August and teams with Fabian Aichner from "
                      "December."),
            dict(year="2020", title="NXT Tag Team Champion",
                 desc="Wins the titles from Matt Riddle and Timothy Thatcher on May 13 and holds "
                      "them 105 days."),
            dict(year="2021", title="Second reign",
                 desc="Beats MSK at Halloween Havoc on October 26 and retains at NXT WarGames."),
            dict(year="2022", title="Titles lost, team ends",
                 desc="Loses at Stand & Deliver on April 2. Aichner walks out three days later."),
            dict(year="2023", title="Ludwig Kaiser",
                 desc="Appears beside Gunther on SmackDown on April 8 and moves to Raw in the "
                      "Draft."),
            dict(year="2024", title="Vinci out, title shots",
                 desc="Throws Vinci out of Imperium, then loses US and Intercontinental title "
                      "matches."),
            dict(year="2025", title="El Grande Americano",
                 desc="Feuds with Penta, takes over the Americano mask on June 30 and debuts in AAA "
                      "on July 25."),
            dict(year="2026", title="Under the mask",
                 desc="Keeps working as El Grande Americano."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Opponents first, partners after, and some were both.",
        cards=[
            dict(name="Gunther",
                 desc="As WALTER he lost the wXw tag titles to Hot & Spicy in 2013 and beat Kaiser "
                      "for the Unified World title in 2014. Then a decade as partners in Progress, "
                      "NXT and WWE."),
            dict(name="Penta",
                 desc="Eliminated Kaiser from the 2025 Royal Rumble in six seconds. Kaiser won a "
                      "triple threat in February and lost a no-holds-barred match in March."),
            dict(name="Giovanni Vinci",
                 desc="As Fabian Aichner, his partner for both NXT Tag reigns. Kaiser threw him out "
                      "of Imperium in April 2024."),
            dict(name="MSK",
                 desc="Lost the NXT Tag titles to Imperium at Halloween Havoc 2021 and were in the "
                      "Stand & Deliver three-way that ended the reign."),
            dict(name="LA Knight",
                 desc="Beat Kaiser in a US title open challenge in Berlin on August 30, 2024."),
            dict(name="Bron Breakker",
                 desc="Retained the Intercontinental title over Kaiser and Sheamus at Survivor "
                      "Series: WarGames in 2024."),
            dict(name="Dragon Lee",
                 desc="El Grande Americano's first opponent under Kaiser, on Raw in July 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Games &amp; Appearances",
        lead="No film or TV credit was verified. These are the sourced game and crossover credits.",
        rows=[
            dict(when="2021", title="WWE 2K22", kind="Video game",
                 desc="Playable as Marcel Barthel."),
            dict(when="2023&ndash;25", title="WWE 2K23, 2K24, 2K25", kind="Video game",
                 desc="Playable as Ludwig Kaiser."),
            dict(when="2024", title="wXw Broken Rules", kind="Appearance",
                 desc="Back in wXw on November 23, 2024 as Ludwig Kaiser to confront champion "
                      "Peter Tihanyi. No match."),
            dict(when="2025", title="AAA Alianzas", kind="Crossover",
                 desc="Debut in AAA as El Grande Americano, a win over Octagon Jr."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("263", "Days as NXT tag champion"),
            ("7", "wXw tag title defenses"),
            ("2", "16 Carat Gold finals"),
        ],
        rows=[
            dict(name="Two NXT Tag Team reigns",
                 sub="105 days in 2020 and 158 days in 2021 and 2022, both with Fabian Aichner."),
            dict(name="Beat WALTER for gold before joining him",
                 sub="Hot & Spicy took the wXw tag titles from The AUTsiders, WALTER and Robert "
                     "Dreissker, in 2013."),
            dict(name="Top wXw singles champion",
                 sub="Beat Marty Scurll for the Unified World Wrestling Championship on December "
                     "10, 2016."),
            dict(name="Four Nations Cup winner",
                 sub="Beat Timothy Thatcher in the 2015 final."),
            dict(name="The second El Grande Americano",
                 sub="Took over Chad Gable's masked role on Raw on June 30, 2025 and debuted in AAA "
                     "that July."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ludwig_Kaiser"),
        dict(k="WWE.com", v="Profile", href="https://www.wwe.com/superstars/ludwig-kaiser"),
        dict(k="WWE.com", v="NXT, May 13, 2020: Imperium win the tag titles",
             href="https://www.wwe.com/shows/wwenxt/2020-05-13/article/wwe-nxt-results-may-13-2020"),
        dict(k="WWE.com", v="NXT WarGames 2021: Imperium retain",
             href="https://www.wwe.com/shows/nxttakeover/nxt-wargames/kyle-oreilly-von-wagner-imperium-results"),
        dict(k="Last Word on Sports", v="Second NXT Tag title, October 26, 2021",
             href="https://lastwordonsports.com/prowrestling/2021/10/26/imperium-second-nxt-tag-team-championship/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ludwig-kaiser.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Ludwig Kaiser El Grande Americano?",
            a="Yes, since June 30, 2025. Chad Gable created the masked character. When Gable was "
              "injured, Kaiser took over the role on Raw and beat Dragon Lee the next week. Reports "
              "in October 2026 say he still works WWE TV as <b>El Grande Americano</b>.",
            q_ld="Is Ludwig Kaiser El Grande Americano?",
            a_ld="Yes. Ludwig Kaiser took over the El Grande Americano role from an injured Chad "
                 "Gable on WWE Raw on June 30, 2025, and was still performing as the character in "
                 "October 2026."),
        dict(
            q="What is Ludwig Kaiser's real name?",
            a="Marcel Barthel. He wrestled under that name in NXT. He was born July 8, 1990 in "
              "Pinneberg, Germany. WWE bills him from Hamburg.",
            q_ld="What is Ludwig Kaiser's real name?",
            a_ld="Ludwig Kaiser's real name is Marcel Barthel. He was born on July 8, 1990 in "
                 "Pinneberg, Germany."),
        dict(
            q="What ring names has Ludwig Kaiser used?",
            a="Four. Axel Dieter Jr. in wXw, after his father. Marcel Barthel in NXT. Ludwig Kaiser "
              "on the WWE main roster from 2023. El Grande Americano from 2025.",
            q_ld="What ring names has Ludwig Kaiser used?",
            a_ld="Ludwig Kaiser has wrestled as Axel Dieter Jr., Marcel Barthel, Ludwig Kaiser and "
                 "El Grande Americano."),
        dict(
            q="Was Ludwig Kaiser in Imperium?",
            a="Yes, twice. In NXT and NXT UK it was WALTER, Marcel Barthel, Fabian Aichner and "
              "Alexander Wolfe. On the main roster it was Gunther, Kaiser and Giovanni Vinci. Kaiser "
              "threw Vinci out in April 2024.",
            q_ld="Was Ludwig Kaiser in Imperium?",
            a_ld="Yes. Ludwig Kaiser was in Imperium in NXT with WALTER, Fabian Aichner and "
                 "Alexander Wolfe, and on the WWE main roster with Gunther and Giovanni Vinci."),
        dict(
            q="How many times was Ludwig Kaiser NXT Tag Team Champion?",
            a="Twice, both with Fabian Aichner. They beat Matt Riddle and Timothy Thatcher on May "
              "13, 2020 and held the titles 105 days. They beat MSK at Halloween Havoc on October "
              "26, 2021 and held them 158 days.",
            q_ld="How many times was Ludwig Kaiser NXT Tag Team Champion?",
            a_ld="Ludwig Kaiser, as Marcel Barthel, was NXT Tag Team Champion twice with Fabian "
                 "Aichner: 105 days from May 13, 2020 and 158 days from October 26, 2021."),
        dict(
            q="Was Ludwig Kaiser ever Axel Tischer's tag partner?",
            a="No. His wXw partner was Da Mack, as Hot &amp; Spicy. His NXT partner was Fabian "
              "Aichner. Axel Tischer, Alexander Wolfe in WWE, beat him in a wXw Shotgun "
              "Championship match in 2014 and later stood with him in Imperium.",
            q_ld="Was Ludwig Kaiser Axel Tischer's tag partner?",
            a_ld="No. Ludwig Kaiser's wXw tag partner was Da Mack and his NXT partner was Fabian "
                 "Aichner. Axel Tischer was an opponent in wXw and an Imperium stablemate in NXT."),
        dict(
            q="Did Ludwig Kaiser wrestle WALTER before they were partners?",
            a="Yes. With Da Mack he beat WALTER and Robert Dreissker for the wXw World Tag Team "
              "titles on November 16, 2013. WALTER beat him for the wXw Unified World title on "
              "November 22, 2014.",
            q_ld="Did Ludwig Kaiser wrestle Gunther before they were partners?",
            a_ld="Yes. In wXw, Ludwig Kaiser and Da Mack beat WALTER and Robert Dreissker for the "
                 "World Tag Team titles in 2013, and WALTER beat Kaiser for the Unified World title "
                 "in 2014."),
        dict(
            q="Who is Ludwig Kaiser's father?",
            a="Axel Dieter, a German wrestler and wXw World Tag Team Champion who died in 2015. He "
              "helped train his son, who first wrestled as Axel Dieter Jr.",
            q_ld="Who is Ludwig Kaiser's father?",
            a_ld="Ludwig Kaiser's father was Axel Dieter (1933 to 2015), a German professional "
                 "wrestler and wXw World Tag Team Champion who helped train him."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Marcel Barthel"),
        dict(label="Born", value="July 8, 1990", sub="Pinneberg, Germany &middot; age 36"),
        dict(label="Billed from", value="Hamburg, Germany", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; billed, per WWE.com"),
        dict(label="Weight", value="220 lb", sub="100 kg &middot; billed, per WWE.com"),
        dict(label="Debut", value="March 1, 2008", sub="draw with Da Mack, as Axel Dieter Jr."),
        dict(label="Trained by", value="Axel Dieter &middot; Karsten Kretschmer"),
        dict(label="Factions", value="Imperium &middot; Hot &amp; Spicy"),
        dict(label="Also known as", value="Axel Dieter Jr. &middot; Marcel Barthel &middot; El Grande Americano"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-07-08",
    bornplace="Pinneberg, Germany",
    nationality="Germany",
    height_cm=191,
    weight_kg=100,
    ld=dict(
        alternateName=["Marcel Barthel", "Axel Dieter Jr.", "El Grande Americano"],
        award=["NXT Tag Team Championship (2 reigns, with Fabian Aichner)",
               "WWE Speed Championship (1 reign)",
               "wXw Unified World Wrestling Championship (1 reign)",
               "wXw World Tag Team Championship (2 reigns, with Da Mack)",
               "Four Nations Cup (2015)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Westside Xtreme Wrestling"],
        description="Ludwig Kaiser is a German professional wrestler, born Marcel Barthel. He "
                    "wrestled in wXw as Axel Dieter Jr., held the NXT Tag Team Championship twice "
                    "with Fabian Aichner in Imperium, partnered Gunther on the WWE main roster, and "
                    "has performed as El Grande Americano since June 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Ludwig_Kaiser",
                "https://www.wwe.com/superstars/ludwig-kaiser"],
    ),
)
