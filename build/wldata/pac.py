# -*- coding: utf-8 -*-
"""PAC (Adrian Neville / Neville in WWE) - dossier data.

Compiled November 9, 2026, FROM data/pac.md (every claim is sourced there). New
page; no old page existed to harvest.

Status was searched, not recalled. The queue note said he died in 2026 and came
from an unverified feed. Searches on 2026-11-09 confirmed it through the AP wire
(ABC News), ABC30, the Gray Television stations and TMZ: Benjamin Satterley died
on September 27, 2026 in Des Plaines, Illinois, at 40, the day after he wrestled
the opening match of AEW All Out. The Cook County Medical Examiner later gave the
cause as bronchial asthma, manner natural (reported by the New York Post and FOX 5
Atlanta, October 16-17, 2026). The page states the death plainly and does not
speculate past that.

Sections and deliberate omissions:
  * Slot 5 is "factions": Death Triangle and the Blackpool Combat Club / Death
    Riders. Neither has a faction page on disk, so both are plain cards.
  * Slot 10 is "feats": record reigns and firsts, each sourced in the .md.
  * No Signature section: no star rating for any of his matches was verified.
  * No walk-out theme band: no entrance-theme credit was confirmed.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Undated bouts (Fastlane 2017, Payback 2017, Extreme Rules 2017, the 2023 ROH
    title challenge, the January 2026 "Maximum Carnage" match) stay in prose or
    are left out; the table only carries dated, sourced rows.
  * world_titles="1" counts Open the Dream Gate, Dragon Gate's top singles
    title. The NXT and Cruiserweight titles are not counted as world titles.
"""

ROWS = [
    # ---- Indies and Dragon Gate
    dict(result="L", date="2004-03-27", promo="IND", landmark=True,
         event="IWF (England)", opponent="Assassin",
         stip="Singles. Professional debut", title=""),
    dict(result="W", date="2010-08-29", promo="IND", landmark=True,
         event="Dragon Gate", opponent="Susumu Yokosuka",
         stip="Tournament final", title="Open the Brave Gate Championship"),
    dict(result="L", date="2011-11-19", promo="IND",
         event="Dragon Gate", opponent="Ricochet",
         stip="Singles. Ended a record 447-day reign", title="Open the Brave Gate Championship"),
    # ---- WWE / NXT as Adrian Neville, then Neville
    dict(result="W", date="2013-01-16", promo="WWE", landmark=True,
         event="NXT", opponent="Sakamoto",
         stip="Singles. NXT debut as Adrian Neville", title=""),
    dict(result="W", date="2013-02-13", promo="WWE", type="tag", landmark=True,
         event="NXT", opponent="The Wyatt Family",
         stip="Tag, with Oliver Grey. Inaugural champions", title="NXT Tag Team Championship"),
    dict(result="W", date="2014-02-27", promo="WWE", landmark=True,
         event="NXT Arrival", opponent="Bo Dallas",
         stip="Ladder match", title="NXT Championship"),
    dict(result="W", date="2014-09-11", promo="WWE", type="tag",
         event="NXT TakeOver: Fatal 4-Way", opponent="Tyson Kidd, Tyler Breeze & Sami Zayn",
         stip="Fatal four-way. Pinned Kidd with the Red Arrow", title="NXT Championship"),
    dict(result="L", date="2014-12-11", promo="WWE", landmark=True,
         event="NXT TakeOver: R Evolution", opponent="Sami Zayn",
         stip="Singles. Ended a 287-day reign", title="NXT Championship"),
    dict(result="W", date="2015-03-30", promo="WWE", landmark=True,
         event="Raw", opponent="Curtis Axel",
         stip="Singles. Main roster debut as Neville", title=""),
    dict(result="L", date="2016-01-24", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2016 Rumble field",
         stip="Entered at No. 16; eliminated by Luke Harper", title=""),
    dict(result="W", date="2017-01-29", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="Rich Swann",
         stip="Singles. First reign as King of the Cruiserweights", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2017-04-02", promo="WWE",
         event="WrestleMania 33 Kickoff", opponent="Austin Aries",
         stip="Singles. Retained", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2017-06-06", promo="WWE",
         event="205 Live", opponent="T.J. Perkins",
         stip="Singles. Retained", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2017-08-14", promo="WWE",
         event="Raw", opponent="Akira Tozawa",
         stip="Singles. Ended a 197-day reign", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2017-08-20", promo="WWE", landmark=True,
         event="SummerSlam Kickoff", opponent="Akira Tozawa",
         stip="Rematch clause. First two-time champion with that belt", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2017-09-24", promo="WWE",
         event="No Mercy", opponent="Enzo Amore",
         stip="Singles. Low blow. His last WWE title match", title="WWE Cruiserweight Championship"),
    # ---- Dragon Gate return
    dict(result="W", date="2018-12-04", promo="IND", landmark=True,
         event="Dragon Gate", opponent="Masato Yoshino",
         stip="Singles. Dragon Gate's top title", title="Open the Dream Gate Championship"),
    dict(result="L", date="2019-07-21", promo="IND",
         event="Dragon Gate", opponent="Ben-K",
         stip="Singles. Ended a 229-day reign", title="Open the Dream Gate Championship"),
    # ---- AEW
    dict(result="W", date="2019-08-31", promo="AEW", landmark=True,
         event="All Out", opponent="Kenny Omega",
         stip="Singles. Replaced the injured Jon Moxley; won with the Rings of Saturn", title=""),
    dict(result="L", date="2019-11-09", promo="AEW",
         event="Full Gear", opponent="Adam Page",
         stip="Singles", title=""),
    dict(result="W", date="2019-11-13", promo="AEW",
         event="Dynamite", opponent="Adam Page",
         stip="Singles. Rematch", title=""),
    dict(result="W", date="2021-03-07", promo="AEW", type="tag",
         event="Revolution", opponent="The Casino Tag Team Royale field",
         stip="With Rey Fenix. Earned a tag title shot", title=""),
    dict(result="L", date="2021-04-14", promo="AEW", type="tag",
         event="Dynamite", opponent="The Young Bucks",
         stip="Tag, with Rey Fenix", title="AEW World Tag Team Championship"),
    dict(result="W", date="2022-06-26", promo="AEW", type="tag", landmark=True,
         event="Forbidden Door, Chicago", opponent="Clark Connors, Miro & Malakai Black",
         stip="Four-way. Connors tapped to the Brutalizer. Inaugural champion",
         title="AEW All-Atlantic Championship"),
    dict(result="W", date="2022-09-07", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Best Friends",
         stip="Trios, as Death Triangle with Penta & Rey Fenix. Vacant titles; AEW's first double champion",
         title="AEW World Trios Championship"),
    dict(result="L", date="2022-10-12", promo="AEW",
         event="Dynamite", opponent="Orange Cassidy",
         stip="Singles. Ended a 108-day reign", title="AEW All-Atlantic Championship"),
    dict(result="L", date="2023-01-11", promo="AEW", type="tag",
         event="Dynamite", opponent="The Elite",
         stip="Ladder match, the decider of a best-of-seven series", title="AEW World Trios Championship"),
    dict(result="L", date="2024-05-26", promo="AEW", type="tag",
         event="Double or Nothing", opponent="The Bang Bang Gang",
         stip="Trios, as Death Triangle. AEW and ROH trios titles at stake",
         title="AEW World Trios Championship"),
    dict(result="W", date="2024-08-25", promo="AEW", type="tag", landmark=True,
         event="All In, London", opponent="The London Ladder Match field",
         stip="With Claudio Castagnoli & Wheeler Yuta. Second trios reign",
         title="AEW World Trios Championship"),
    dict(result="L", date="2024-09-07", promo="AEW",
         event="All Out", opponent="Will Ospreay",
         stip="Singles. Joined the Blackpool Combat Club that night",
         title="AEW International Championship"),
    dict(result="L", date="2026-05-09", promo="AEW", landmark=True,
         event="Collision: Fairway to Hell", opponent="Darby Allin",
         stip="No count-outs. Belt shot, then the Coffin Drop", title="AEW World Championship"),
    dict(result="L", date="2026-09-26", promo="AEW", landmark=True,
         event="All Out, Hoffman Estates", opponent="Andrade El Idolo",
         stip="Opening match. His last match; he died the next day", title="AEW National Championship"),
]

DATA = dict(
    slug="pac",
    name="PAC",
    realname="Benjamin Satterley",
    epithet="The Man That Gravity Forgot",
    hook="Record, Titles & Legacy",
    art="pac",

    meta_desc=("PAC (Benjamin Satterley, Adrian Neville in WWE): NXT Champion, two-time WWE "
               "Cruiserweight Champion, Dragon Gate's Dream Gate champion, inaugural AEW "
               "All-Atlantic Champion. Sourced record, titles and his 2026 death."),
    og_desc=("Newcastle's flier: 287 days as NXT Champion, King of the Cruiserweights, Death "
             "Triangle and the Death Riders in AEW. 1986 to 2026."),
    tw_desc="PAC / Adrian Neville: NXT Champion, Cruiserweight Champion, AEW's first All-Atlantic Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2004",
    height_imp="5&#8242;8&#8243;",
    weight_lb="194",
    world_titles="1",
    vitals_tagline="Newcastle upon Tyne",
    support_note="Watch &middot; Read &middot; Remember",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="Neville on WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/neville"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Pac_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NXT Champion &middot; King of the Cruiserweights &middot; Dragon Gate Dream Gate &middot; AEW's first All-Atlantic Champion",
    hero_tag="Newcastle upon Tyne, England &middot; <em>Dragon Gate 2007&ndash;2012 and 2018&ndash;2019, "
             "WWE 2012&ndash;2018 as Adrian Neville, AEW 2019&ndash;2026</em>",
    now_label="1986&ndash;2026",
    now_bold="Died September 27, 2026, at 40",
    now_tail=(" &middot; in Des Plaines, Illinois, the day after he opened AEW All Out. The Cook "
              "County Medical Examiner gave the cause as bronchial asthma"),
    hstats=[
        dict(value="287", x=False, label="Day NXT Title Reign"),
        dict(value="447", x=False, label="Day Brave Gate Reign"),
        dict(value="2",   x=True,  label="Cruiserweight Titles"),
        dict(value="2",   x=True,  label="AEW Trios Titles"),
    ],
    ghost_link="From a Gateshead church hall to NXT, Dragon Gate and AEW",
    vlabel="Est. 2004 &middot; Newcastle upon Tyne",
    mono="PAC",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>PAC</b> was Benjamin Satterley, from Newcastle upon Tyne. He trained "
        "under Mark Sloan at St Joseph's Hall in Gateshead and wrestled his first match on March "
        "27, 2004. By 2007 he was flying for PWG in California, ROH and Dragon Gate in Japan. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">447</span>'
        '<span class="pull-cap">days as Open the Brave Gate Champion, 2010&ndash;2011, a record reign</span></span>'
        "In Dragon Gate he held the Open the Brave Gate title for 447 days, from August 2010 to "
        "November 2011, and won trios and tag gold with Masato Yoshino, Naruki Doi and Dragon Kid.",

        "WWE signed him in 2012 and renamed him Adrian Neville. He and Oliver Grey were the first "
        "NXT Tag Team Champions in February 2013, and he won the belts again that June with Corey "
        "Graves. On February 27, 2014 he beat Bo Dallas in a ladder match at NXT Arrival for the "
        "NXT Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">287</span>'
        '<span class="pull-cap">days as NXT Champion, February 27 to December 11, 2014</span></span>'
        "He held it 287 days, through the first TakeOver specials, until Sami Zayn beat him at "
        "TakeOver: R Evolution on December 11, 2014.",

        "His death came suddenly, and the facts are short. Satterley died on September 27, 2026 "
        "in Des Plaines, Illinois, at 40, as reported by the Associated Press, ABC30 and the Gray "
        "Television stations. The Cook County Medical Examiner later gave the cause as bronchial "
        "asthma and the manner as natural. The night before, he had wrestled Andrade El Idolo for "
        "the AEW National Championship in the opening match of All Out.",

        "On the main roster he was just Neville, a Raw winner over Curtis Axel in his March 30, 2015 "
        "debut and the 2015 Slammy breakout star. A March 2016 ankle injury against Chris Jericho "
        "cost him WrestleMania 32. He came back angry at Roadblock in December 2016, called himself "
        "the King of the Cruiserweights, and took the WWE Cruiserweight title from Rich Swann at the "
        "2017 Royal Rumble. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWE Cruiserweight Champion, 2017; first to hold that belt twice</span></span>'
        "He held it 197 days, lost it to Akira Tozawa, won it back at SummerSlam, and lost it to "
        "Enzo Amore at No Mercy. On October 9, 2017 he walked out of Raw before a scheduled loss to "
        "Amore. He was reported out of his contract in August 2018.",

        "He went back to Dragon Gate as PAC and won the Open the Dream Gate title from Masato "
        "Yoshino in December 2018. AEW announced him as one of its first signings on January 8, "
        "2019, and he beat Kenny Omega at All Out that August in place of the injured Jon Moxley. "
        "With Penta and Rey Fenix he formed Death Triangle in March 2020. At Forbidden Door in 2022 "
        "he became the first AEW All-Atlantic Champion, and that September the trio won the vacant "
        "AEW World Trios titles, which made him AEW's first double champion.",

        "Injuries took big pieces of his AEW years. He was out for most of 2023, and an injury on "
        "Dynamite in April 2025 cost him a share of the trios titles he had won at All In 2024 with "
        "Claudio Castagnoli and Wheeler Yuta. He came back that September as part of the Death "
        "Riders, Moxley's version of the Blackpool Combat Club. He challenged Darby Allin for the "
        "AEW World Championship on May 9, 2026 and lost. AEW's statement after his death read: "
        '"The very best of us. Truly one of a kind."',
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "WWE", "AEW"],
        promo_labels={"IND": "Indies &amp; Dragon Gate", "WWE": "NXT / WWE", "AEW": "AEW"},
        stats=[
            ("287",  "Day NXT title reign"),
            ("2&times;", "Cruiserweight titles"),
            ("2&times;", "AEW trios titles"),
            ("108",  "Day All-Atlantic reign"),
            ("229",  "Day Dream Gate reign"),
            ("2026", "Last match"),
        ],
        lead=("Every row is sourced in the research file, from his 2004 debut in England to the "
              "All Out opener on September 26, 2026, the night before he died. It is a documented "
              "subset, not a career count, and no win&ndash;loss total is printed because none was "
              "verified. Dragon Gate and the British indies share the first filter. Turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("287", "Longest reign in WWE (NXT, days)"),
            ("447", "Brave Gate reign (days)"),
            ("3",   "Countries with gold"),
            ("1st", "AEW double champion"),
        ],
        lead=("Gold in England, the United States and Japan. Only the Dream Gate is counted as a "
              "world title on this page."),
        rows=[
            dict(ic="NXT", name="NXT Championship", count="1",
                 sub="February 27, 2014, beat Bo Dallas in a ladder match at NXT Arrival &middot; "
                     "<b>287 days</b>, lost to Sami Zayn at TakeOver: R Evolution on December 11, "
                     "2014. WWE.com called it the longest NXT title reign at the time"),
            dict(ic="CW", name="WWE Cruiserweight Championship", count="2",
                 sub="January 29, 2017, beat Rich Swann at the Royal Rumble &middot; <b>197 days</b>, "
                     "lost to Akira Tozawa on Raw on August 14, 2017 &middot; regained at the "
                     "SummerSlam 2017 Kickoff &middot; lost to Enzo Amore at No Mercy on September 24, 2017"),
            dict(ic="TT", name="NXT Tag Team Championship", count="2",
                 sub="With Oliver Grey, inaugural champions, February 13, 2013 &middot; with Corey "
                     "Graves, June 20, 2013, lost to The Ascension that September"),
            dict(ic="AA", name="AEW All-Atlantic Championship", count="1",
                 sub="Inaugural champion, Forbidden Door, June 26, 2022 &middot; <b>108 days</b>, "
                     "lost to Orange Cassidy on October 12, 2022. The title is now the AEW "
                     "International Championship"),
            dict(ic="T3", name="AEW World Trios Championship", count="2",
                 sub="With Penta and Rey Fenix as Death Triangle, September 7, 2022 to January 11, "
                     "2023 &middot; with Claudio Castagnoli and Wheeler Yuta, All In, August 25, "
                     "2024, <b>234 days</b>, lost while he was injured on April 16, 2025"),
            dict(ic="DG", name="Open the Dream Gate Championship (Dragon Gate)", count="1",
                 sub="December 4, 2018, beat Masato Yoshino &middot; 229 days, lost to Ben-K on "
                     "July 21, 2019. Dragon Gate's top singles title"),
            dict(ic="BG", name="Open the Brave Gate Championship (Dragon Gate)", count="1",
                 sub="August 29, 2010, beat Susumu Yokosuka in a tournament final &middot; "
                     "<b>447 days</b>, a record, lost to Ricochet on November 19, 2011"),
            dict(ic="3G", name="Dragon Gate trios and tag titles", count="5",
                 sub="Open the Triangle Gate three times, including May 6, 2012 with Masato "
                     "Yoshino and Naruki Doi &middot; Open the Twin Gate with Dragon Kid, June 2011 "
                     "&middot; Open the United Gate with Yoshino, January to September 2011"),
            dict(ic="UK", name="British and European titles", count="5",
                 sub="3CW North East and Triple Crown titles &middot; first One Pro Wrestling "
                     "Openweight Champion, November 26, 2006 &middot; wXw World Lightweight, "
                     "September 15, 2007 &middot; PWG World Tag Team titles with Roderick Strong, 2007"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Two AEW groups, both built around violence and both with trios gold.",
        cards=[
            dict(era="AEW &middot; 2020&ndash;2024",
                 name="Death Triangle",
                 members="PAC, Penta, Rey Fenix",
                 desc="Formed on Dynamite on March 4, 2020. COVID-19 travel limits kept PAC away "
                      "for most of that year, and the trio reunited in November 2020. They won the "
                      "vacant AEW World Trios titles from Best Friends on September 7, 2022 and lost "
                      "them to The Elite in a ladder match on January 11, 2023. The group quietly "
                      "ended after Double or Nothing 2024."),
            dict(era="AEW &middot; 2024&ndash;2026",
                 name="Blackpool Combat Club / Death Riders",
                 members="Jon Moxley, Claudio Castagnoli, Wheeler Yuta, Marina Shafir, PAC",
                 desc="PAC won the trios titles with Castagnoli and Yuta at All In 2024 and sided "
                      "with the group at All Out that September. It was renamed the Death Riders in "
                      "November 2024. Moxley took his spot in the trios defense he missed in April "
                      "2025, and PAC returned to help Moxley at All Out 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one style: the corkscrew shooting star press.",
        cards=[
            dict(mono="P", era="2004&ndash;2012, 2018&ndash;2026", name="PAC",
                 desc="The British and Dragon Gate flier, Jungle Pac in Italy's NWE. In AEW the "
                      "Red Arrow became the Black Arrow and the Rings of Saturn became the Brutalizer."),
            dict(mono="AN", era="NXT &middot; 2013&ndash;2015", name="Adrian Neville",
                 desc="The Man That Gravity Forgot. Two tag titles and a 287-day NXT title reign, "
                      "won with the imploding 450 and the Red Arrow. The name was partly a nod to "
                      "Neville Staple of The Specials."),
            dict(mono="N", era="WWE &middot; 2015&ndash;2017", name="Neville, King of the Cruiserweights",
                 desc="A main roster babyface first, then the heel who took over the cruiserweight "
                      "division in December 2016 and held its title twice in 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Gateshead, Japan, NXT, Raw, 205 Live, Dragon Gate again, and AEW.",
        rows=[
            dict(year="2004", title="Debut",
                 desc="Trains under Mark Sloan in Gateshead and loses his first match to Assassin "
                      "for IWF on March 27."),
            dict(year="2006&ndash;07", title="Abroad",
                 desc="Wins 3CW and One Pro titles at home, debuts for PWG in November 2006, ROH in "
                      "March 2007 and Dragon Gate that September."),
            dict(year="2010&ndash;11", title="Brave Gate record",
                 desc="Holds the Open the Brave Gate title for 447 days and adds Twin Gate and "
                      "United Gate tag gold."),
            dict(year="2012", title="WWE signing",
                 desc="Wins a third Triangle Gate title in May, then signs with WWE, reported in July."),
            dict(year="2013", title="Adrian Neville",
                 desc="Debuts on NXT on January 16 and wins the inaugural NXT tag titles with "
                      "Oliver Grey, then again with Corey Graves."),
            dict(year="2014", title="NXT Champion",
                 desc="Beats Bo Dallas at NXT Arrival on February 27 and holds the title 287 days "
                      "until Sami Zayn wins it on December 11."),
            dict(year="2015", title="Raw debut",
                 desc="Beats Curtis Axel on March 30 and wins the Slammy for Breakout Star of the Year."),
            dict(year="2016", title="Injury and the turn",
                 desc="Hurts his ankle in March and misses WrestleMania 32. Returns at Roadblock in "
                      "December as the King of the Cruiserweights."),
            dict(year="2017", title="Cruiserweight Champion, then the walkout",
                 desc="Wins the title at the Royal Rumble, keeps it at WrestleMania 33, loses and "
                      "regains it in August, loses it to Enzo Amore, and walks out of Raw on October 9."),
            dict(year="2018", title="Dream Gate",
                 desc="Reported free of WWE in August. Wins Dragon Gate's top title from Masato "
                      "Yoshino on December 4."),
            dict(year="2019", title="AEW",
                 desc="Announced as an early signing on January 8, beats Kenny Omega at All Out, "
                      "and splits two matches with Adam Page."),
            dict(year="2020&ndash;21", title="Death Triangle",
                 desc="Forms the trio in March 2020, is kept away by travel limits, returns in "
                      "November, and wins the 2021 Casino Tag Team Royale with Rey Fenix."),
            dict(year="2022", title="Two belts at once",
                 desc="Inaugural All-Atlantic Champion in June, AEW World Trios Champion in "
                      "September, and loses the All-Atlantic title to Orange Cassidy in October."),
            dict(year="2023", title="Injuries",
                 desc="Loses the trios titles in January, returns in July, and is hurt again in a "
                      "July 26 match."),
            dict(year="2024", title="Trios gold again",
                 desc="Wins the London Ladder Match at All In with Castagnoli and Yuta and joins "
                      "the Blackpool Combat Club, soon renamed the Death Riders."),
            dict(year="2025", title="Out, then back",
                 desc="Injured on Dynamite on April 9. Returns at All Out in September to help Jon "
                      "Moxley beat Darby Allin."),
            dict(year="2026", title="World title shot and his death",
                 desc="Challenges Darby Allin for the AEW World Championship on May 9. Loses to "
                      "Andrade El Idolo at All Out on September 26 and dies the next day, at 40."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Sami Zayn",
                 desc="Zayn was one of the challengers Neville beat at TakeOver: Fatal 4-Way in "
                      "September 2014, and the man who ended his 287-day NXT title reign three "
                      "months later at TakeOver: R Evolution."),
            dict(name="Austin Aries",
                 desc="The 2017 cruiserweight feud. Neville beat Aries at the WrestleMania 33 "
                      "Kickoff, lost to him by disqualification at Payback and kept the belt, then "
                      "beat him in a submission match at Extreme Rules."),
            dict(name="Akira Tozawa",
                 desc="Tozawa took the Cruiserweight title on Raw on August 14, 2017. Neville took "
                      "it back six days later at SummerSlam."),
            dict(name="Adam Page",
                 desc="PAC confronted Page at AEW's first rally in January 2019. Page won at Full "
                      "Gear that November and PAC won the rematch on Dynamite four days later."),
            dict(name="The Elite",
                 desc="Death Triangle and The Elite fought a best-of-seven series for the AEW World "
                      "Trios titles. The Elite won the deciding ladder match on January 11, 2023."),
            dict(name="Darby Allin",
                 desc="PAC helped Moxley beat Allin in a coffin match at All Out 2025. Allin beat "
                      "PAC for the AEW World Championship on May 9, 2026, after the referee threw "
                      "the Death Riders out."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Four WWE games as Neville and AEW's first console game as PAC.",
        rows=[
            dict(when="2014", title="WWE 2K15", kind="Game",
                 desc="His video game debut as Adrian Neville, with a path in the Who Got NXT mode."),
            dict(when="2015&ndash;17", title="WWE 2K16, 2K17 and 2K18", kind="Game",
                 desc="Playable as Neville."),
            dict(when="2023", title="AEW: Fight Forever", kind="Game",
                 desc="Playable as PAC."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records and firsts, each sourced in the research file.",
        stats=[
            ("447", "Brave Gate days, a record"),
            ("287", "NXT title days"),
            ("1st", "NXT tag champions"),
            ("1st", "All-Atlantic Champion"),
        ],
        rows=[
            dict(name="Record Open the Brave Gate reign",
                 sub="447 days, August 29, 2010 to November 19, 2011, per Wikipedia."),
            dict(name="Inaugural NXT Tag Team Champions",
                 sub="With Oliver Grey, February 13, 2013."),
            dict(name="Longest NXT Championship reign at the time",
                 sub="287 days in 2014. WWE.com calls it the longest in NXT history without a date."),
            dict(name="First two-time champion with the 2016 Cruiserweight belt",
                 sub="Regained the title from Akira Tozawa at SummerSlam 2017."),
            dict(name="Inaugural AEW All-Atlantic Champion",
                 sub="Forbidden Door, June 26, 2022. The title is now the AEW International Championship."),
            dict(name="AEW's first double champion",
                 sub="Held the All-Atlantic and World Trios titles at once from September 7, 2022."),
            dict(name="PWI 500, No. 11",
                 sub="2017, his highest placing on Pro Wrestling Illustrated's list."),
        ],
        footnote="No star ratings are printed. None were verified for any of his matches.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Pac_(wrestler)"),
        dict(k="WWE.com", v="Neville alumni profile", href="https://www.wwe.com/superstars/neville"),
        dict(k="Wikipedia", v="Death Triangle", href="https://en.wikipedia.org/wiki/Death_Triangle"),
        dict(k="ABC30", v="His death, September 27, 2026",
             href="https://abc30.com/post/benjamin-satterley-death-wrestler-known-pac-dies-day-aew-competition-chicago/19883443/"),
        dict(k="FOX 5 Atlanta", v="Medical examiner's cause of death",
             href="https://www.fox5atlanta.com/news/benjamin-satterleys-bronchial-asthma-cause-death"),
        dict(k="Wrestling Inc.", v="All Out 2026, his last match",
             href="https://www.wrestlinginc.com/2269917/aew-all-out-2026-andrade-el-idolo-defeats-pac-national-title/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/pac.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did PAC die?",
            a="Yes. Benjamin Satterley died on <b>September 27, 2026</b> in Des Plaines, Illinois, "
              "at 40. The Cook County Medical Examiner gave the cause as bronchial asthma and the "
              "manner as natural. He had wrestled the opening match of AEW All Out the night before.",
            q_ld="Did PAC die?",
            a_ld="Yes. PAC, whose real name was Benjamin Satterley, died on September 27, 2026 in Des "
                 "Plaines, Illinois, at age 40. The Cook County Medical Examiner gave the cause as "
                 "bronchial asthma and the manner as natural. He wrestled the opening match of AEW All "
                 "Out the night before."),
        dict(
            q="What was PAC's last match?",
            a="He lost to Andrade El Idolo for the AEW National Championship in the opening match of "
              "All Out on September 26, 2026, at NOW Arena in Hoffman Estates, Illinois.",
            q_ld="What was PAC's last match?",
            a_ld="PAC's last match was a loss to Andrade El Idolo for the AEW National Championship in "
                 "the opening match of AEW All Out on September 26, 2026, at NOW Arena in Hoffman "
                 "Estates, Illinois."),
        dict(
            q="Is PAC the same person as Neville?",
            a="Yes. He wrestled in WWE from 2012 to 2018 as <b>Adrian Neville</b> in NXT and as "
              "<b>Neville</b> on the main roster. He used PAC before and after WWE.",
            q_ld="Is PAC the same wrestler as Adrian Neville?",
            a_ld="Yes. Benjamin Satterley wrestled as Adrian Neville in NXT and as Neville on WWE's "
                 "main roster from 2012 to 2018, and as PAC in Dragon Gate, AEW and elsewhere."),
        dict(
            q="How long was Neville NXT Champion?",
            a="<b>287 days.</b> He beat Bo Dallas in a ladder match at NXT Arrival on February 27, "
              "2014 and lost to Sami Zayn at TakeOver: R Evolution on December 11, 2014.",
            q_ld="How long was Adrian Neville NXT Champion?",
            a_ld="Adrian Neville held the NXT Championship for 287 days, from February 27, 2014, when "
                 "he beat Bo Dallas at NXT Arrival, to December 11, 2014, when Sami Zayn beat him at "
                 "NXT TakeOver: R Evolution."),
        dict(
            q="Why was Neville called the King of the Cruiserweights?",
            a="He gave himself the name after turning heel at Roadblock in December 2016. He then won "
              "the WWE Cruiserweight Championship twice in 2017, from Rich Swann at the Royal Rumble "
              "and from Akira Tozawa at SummerSlam.",
            q_ld="Why was Neville called the King of the Cruiserweights?",
            a_ld="Neville named himself the King of the Cruiserweights after turning heel at Roadblock: "
                 "End of the Line in December 2016. He won the WWE Cruiserweight Championship from Rich "
                 "Swann at the 2017 Royal Rumble and again from Akira Tozawa at SummerSlam 2017."),
        dict(
            q="Why did Neville leave WWE?",
            a="He walked out of Raw on October 9, 2017, before a scheduled loss to Enzo Amore. WWE "
              "froze his contract in January 2018 and he was reported out of it in August 2018. "
              "Neither side gave an official reason.",
            q_ld="Why did Neville leave WWE?",
            a_ld="Neville walked out of WWE Raw on October 9, 2017 before a scheduled loss to Enzo Amore. "
                 "His contract was frozen in January 2018 and he was reported no longer under contract "
                 "in August 2018. No official reason was given."),
        dict(
            q="What titles did PAC win in AEW?",
            a="The <b>AEW All-Atlantic Championship</b> once, as its first champion at Forbidden Door "
              "in 2022, and the <b>AEW World Trios Championship</b> twice: with Penta and Rey Fenix in "
              "2022 and with Claudio Castagnoli and Wheeler Yuta from 2024 to 2025.",
            q_ld="What titles did PAC win in AEW?",
            a_ld="In AEW, PAC was the inaugural AEW All-Atlantic Champion, winning at Forbidden Door on "
                 "June 26, 2022, and a two-time AEW World Trios Champion, with Penta and Rey Fenix in "
                 "2022 and with Claudio Castagnoli and Wheeler Yuta from August 2024 to April 2025."),
        dict(
            q="What was Death Triangle?",
            a="PAC's AEW trio with Penta and Rey Fenix, formed on March 4, 2020. They won the vacant "
              "AEW World Trios titles on September 7, 2022 and lost them to The Elite on January 11, "
              "2023.",
            q_ld="What was Death Triangle in AEW?",
            a_ld="Death Triangle was an AEW trio of PAC, Penta and Rey Fenix, formed on March 4, 2020. "
                 "They won the vacant AEW World Trios Championship on September 7, 2022 and lost it to "
                 "The Elite on January 11, 2023."),
        dict(
            q="Was PAC in the Blackpool Combat Club?",
            a="Yes. He won the trios titles with Claudio Castagnoli and Wheeler Yuta at All In 2024 and "
              "joined the group at All Out in September 2024. It became the Death Riders that November.",
            q_ld="Was PAC a member of the Blackpool Combat Club?",
            a_ld="Yes. PAC aligned with the Blackpool Combat Club at AEW All Out in September 2024, after "
                 "winning the AEW World Trios titles with Claudio Castagnoli and Wheeler Yuta at All In. "
                 "The group was renamed the Death Riders in November 2024."),
        dict(
            q="Did PAC ever wrestle for the AEW World Championship?",
            a="Yes. He lost to Darby Allin for the AEW World Championship on May 9, 2026 at Collision: "
              "Fairway to Hell. Allin won with a belt shot and the Coffin Drop.",
            q_ld="Did PAC wrestle for the AEW World Championship?",
            a_ld="Yes. PAC challenged Darby Allin for the AEW World Championship on May 9, 2026 at AEW "
                 "Collision: Fairway to Hell and lost."),
        dict(
            q="What injuries did PAC have?",
            a="An ankle injury in March 2016 cost him WrestleMania 32. He missed most of 2023 with "
              "injuries. An injury on Dynamite on April 9, 2025, which AEW did not specify, kept him "
              "out until All Out that September.",
            q_ld="What injuries did PAC suffer?",
            a_ld="PAC hurt his ankle in March 2016 and missed WrestleMania 32, was out for most of 2023 "
                 "with injuries, and suffered an unspecified injury on AEW Dynamite on April 9, 2025 "
                 "that kept him out until All Out in September 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Benjamin Satterley"),
        dict(label="Born", value="August 22, 1986", sub="Newcastle upon Tyne, England"),
        dict(label="Died", value="September 27, 2026", sub="Des Plaines, Illinois &middot; age 40"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm &middot; as billed"),
        dict(label="Weight", value="194 lb", sub="WWE.com billing &middot; later billed 217 lb"),
        dict(label="Trained by", value="Mark Sloan", sub="St Joseph's Hall, Gateshead"),
        dict(label="Debut", value="March 27, 2004", sub="IWF, lost to Assassin"),
        dict(label="Last match", value="September 26, 2026",
             sub="L Andrade El Idolo, AEW All Out"),
        dict(label="Finishers", value="Red Arrow / Black Arrow &middot; Brutalizer",
             sub="corkscrew shooting star press; the Rings of Saturn renamed"),
        dict(label="World titles", value="1", sub="Open the Dream Gate, Dragon Gate"),
        dict(label="Also known as", value="Adrian Neville &middot; Neville &middot; Jungle Pac"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1986-08-22",
    bornplace="Newcastle upon Tyne, England",
    nationality="United Kingdom",
    height_cm=173,
    weight_kg=88,
    ld=dict(
        alternateName=["Benjamin Satterley", "Adrian Neville", "Neville", "Pac", "Jungle Pac",
                       "The Man That Gravity Forgot", "King of the Cruiserweights"],
        award=["NXT Championship (1 reign, 2014)",
               "WWE Cruiserweight Championship (2 reigns, 2017)",
               "NXT Tag Team Championship (2 reigns, with Oliver Grey and Corey Graves, 2013)",
               "AEW All-Atlantic Championship (1 reign, inaugural, 2022)",
               "AEW World Trios Championship (2 reigns, 2022-2023 and 2024-2025)",
               "Open the Dream Gate Championship (1 reign, 2018-2019)",
               "Open the Brave Gate Championship (1 reign, 2010-2011)",
               "Open the Triangle Gate Championship (3 reigns)",
               "Slammy Award, Breakout Star of the Year (2015)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Dragon Gate", "All Elite Wrestling"],
        description="PAC (Benjamin Satterley, 1986-2026) was an English professional wrestler. As "
                    "Adrian Neville and Neville in WWE he was NXT Champion for 287 days and a two-time "
                    "WWE Cruiserweight Champion. In Dragon Gate he held the Open the Dream Gate title, "
                    "and in AEW he was the inaugural All-Atlantic Champion and a two-time World Trios "
                    "Champion. He died on September 27, 2026 at age 40.",
        sameAs=["https://en.wikipedia.org/wiki/Pac_(wrestler)",
                "https://www.wwe.com/superstars/neville"],
    ),
)
