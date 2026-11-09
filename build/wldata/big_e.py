# -*- coding: utf-8 -*-
"""Big E - dossier data.

Compiled November 9, 2026, FROM data/big-e.md (every claim is sourced there).
New page: no earlier Wrestle Lore page existed, so nothing was harvested.

Status was searched, not recalled: he broke his neck on March 11, 2022 and never
wrestled again. He said in April 2024 he was not medically cleared and was
unlikely to be. He confirmed his retirement in an interview and a February 6,
2026 statement (POST Wrestling, SI). Wikipedia dates a formal announcement to
October 9, 2025 instead; the conflict is flagged in the .md. Per a May 8, 2026
Wrestling Inc. report (Wrestlevotes via Fightful Select) he stayed with WWE as a
PLE kickoff-show panelist after Kofi Kingston and Xavier Woods left.

Sections and deliberate omissions:
  * Slot 5 is "factions": the Ziggler/AJ Lee unit and The New Day. The lead
    links /tag-teams/the-new-day/ directly.
  * Slot 10 is "feats": his USAPL raw powerlifting meets, all sourced.
  * No Signature section: no sourced star ratings exist for his matches.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * The March 11, 2022 injury match is NOT a record row because no opened
    source gives its result. It is told in prose.
  * "First Black NXT Champion" is not stated in any opened source. He was the
    second NXT Champion after Seth Rollins, so it is offered only as an
    inference in one FAQ, never as a headline fact.
  * No career win-loss total: none verified. record.total is the honest row count.
"""

ROWS = [
    # ---- NXT and the Ziggler / AJ Lee unit (2013-2014)
    dict(result="W", date="2013-01-09", promo="NXT", landmark=True,
         event="NXT", opponent="Seth Rollins",
         stip="No Disqualification. He became the second NXT Champion", title="NXT Championship"),
    dict(result="L", date="2013-04-07", promo="WWE", type="tag",
         event="WrestleMania 29", opponent="Team Hell No (Daniel Bryan & Kane)",
         stip="Tag, with Dolph Ziggler; AJ Lee in their corner", title=""),
    dict(result="L", date="2013-06-12", promo="NXT",
         event="NXT", opponent="Bo Dallas",
         stip="Singles. WWE recognizes 153 days because of tape delay", title="NXT Championship"),
    dict(result="W", date="2013-11-18", promo="WWE", landmark=True,
         event="Raw", opponent="Curtis Axel",
         stip="Singles. First Intercontinental title", title="WWE Intercontinental Championship"),
    dict(result="W", date="2013-11-24", promo="WWE",
         event="Survivor Series", opponent="Curtis Axel",
         stip="Singles. Retained", title="WWE Intercontinental Championship"),
    dict(result="W", date="2013-12-15", promo="WWE",
         event="TLC", opponent="Damien Sandow",
         stip="Singles. Retained", title="WWE Intercontinental Championship"),
    dict(result="W", date="2014-02-23", promo="WWE",
         event="Elimination Chamber", opponent="Jack Swagger",
         stip="Singles. Retained", title="WWE Intercontinental Championship"),
    dict(result="L", date="2014-05-04", promo="WWE",
         event="Extreme Rules", opponent="Bad News Barrett",
         stip="Singles. Ended a 167-day reign", title="WWE Intercontinental Championship"),
    # ---- The New Day (2015-2020)
    dict(result="L", date="2015-03-29", promo="WWE", type="tag",
         event="WrestleMania 31 Kickoff", opponent="The fatal four-way field",
         stip="Fatal four-way tag, with Kofi Kingston", title="WWE Tag Team Championship"),
    dict(result="W", date="2015-04-26", promo="WWE", type="tag", landmark=True,
         event="Extreme Rules", opponent="Tyson Kidd & Cesaro",
         stip="Tag, with Kofi Kingston; Xavier Woods by Freebird Rule. First tag title",
         title="WWE Tag Team Championship"),
    dict(result="L", date="2015-06-14", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The Prime Time Players",
         stip="Tag", title="WWE Tag Team Championship"),
    dict(result="W", date="2015-08-23", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="The fatal four-way field",
         stip="Fatal four-way tag. Start of the 483-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32", opponent="The League of Nations",
         stip="Six-man tag, non-title. The Booty-O's cereal-box entrance", title=""),
    dict(result="L", date="2016-12-18", promo="WWE", type="tag", landmark=True,
         event="Roadblock: End of the Line", opponent="Cesaro & Sheamus",
         stip="Tag. Ended the 483-day reign, the longest with any WWE tag title",
         title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2017-09-12", promo="WWE", type="tag",
         event="SmackDown, Las Vegas", opponent="The Usos",
         stip="Sin City Street Fight, with Kofi Kingston", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2017-10-08", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="The Usos",
         stip="Hell in a Cell", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-07-14", promo="WWE", type="tag",
         event="Extreme Rules", opponent="Triple threat, Heavy Machinery included",
         stip="Triple threat tag, with Xavier Woods, while Kingston was WWE Champion",
         title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-09-15", promo="WWE", type="tag",
         event="Clash of Champions", opponent="The Revival",
         stip="Tag", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-11-08", promo="WWE", type="tag",
         event="SmackDown, Manchester", opponent="The Revival",
         stip="Tag, with Kofi Kingston. Fifth reign, 111 days", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-02-27", promo="WWE", type="tag",
         event="Super ShowDown", opponent="The Miz & John Morrison",
         stip="Tag", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2020-04-17", promo="WWE", type="tag",
         event="SmackDown, Orlando", opponent="The Miz & Jey Uso",
         stip="Triple threat for the tag titles, one man per team. Big E pinned The Miz",
         title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-07-19", promo="WWE", type="tag",
         event="The Horror Show at Extreme Rules", opponent="Cesaro & Shinsuke Nakamura",
         stip="Tables match", title="SmackDown Tag Team Championship"),
    # ---- Singles run and the WWE title (2020-2022)
    dict(result="W", date="2020-12-22", promo="WWE", landmark=True,
         event="SmackDown (aired December 25)", opponent="Sami Zayn",
         stip="Lumberjack match. Second Intercontinental title", title="WWE Intercontinental Championship"),
    dict(result="L", date="2021-04-11", promo="WWE",
         event="WrestleMania 37 Night 2", opponent="Apollo Crews",
         stip="Nigerian Drum Fight. Dabba Kato helped Crews", title="WWE Intercontinental Championship"),
    dict(result="W", date="2021-07-18", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank", opponent="Drew McIntyre, John Morrison, Ricochet, Riddle, Kevin Owens, King Nakamura & Seth Rollins",
         stip="Eight-man ladder match. Big Ending on Rollins, then the briefcase; 17:40",
         title="Money in the Bank contract"),
    dict(result="W", date="2021-09-13", promo="WWE", landmark=True,
         event="Raw", opponent="Bobby Lashley",
         stip="Money in the Bank cash-in, right after Lashley beat Randy Orton. Big Ending",
         title="WWE Championship"),
    dict(result="W", date="2021-09-27", promo="WWE",
         event="Raw", opponent="Bobby Lashley",
         stip="Steel cage. Retained", title="WWE Championship"),
    dict(result="W", date="2021-10-21", promo="WWE",
         event="Crown Jewel", opponent="Drew McIntyre",
         stip="Singles. Retained", title="WWE Championship"),
    dict(result="L", date="2021-11-21", promo="WWE", landmark=True,
         event="Survivor Series", opponent="Roman Reigns",
         stip="Champion vs. champion, non-title", title=""),
    dict(result="L", date="2022-01-01", promo="WWE", type="tag", landmark=True,
         event="Day 1", opponent="Brock Lesnar, Seth Rollins, Kevin Owens & Bobby Lashley",
         stip="Fatal five-way. Lesnar won the title; ended a 110-day reign", title="WWE Championship"),
]

DATA = dict(
    slug="big-e",
    name="Big E",
    realname="Ettore Ewen",
    epithet="The New Day's Powerhouse",
    hook="Record, Titles & The New Day",
    art="big-e",

    meta_desc=("Big E (Ettore Ewen): Iowa Hawkeyes lineman, record-setting raw powerlifter, NXT "
               "Champion, two-time Intercontinental Champion, eight tag reigns with The New Day, "
               "and WWE Champion via his 2021 Money in the Bank cash-in. Full sourced record."),
    og_desc=("Iowa football, a 2,039 lb powerlifting total, The New Day's 483-day reign, and a "
             "WWE Championship cash-in on Bobby Lashley in 2021."),
    tw_desc="Big E: NXT Champion, 2x IC, 8 tag reigns, WWE Champion in 2021. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2009",
    height_imp="5&#8242;11&#8243;",
    weight_lb="285",
    world_titles="1",
    vitals_tagline="Feel the Power",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE.com", sub="Official site", tag="Visit",
             href="https://www.wwe.com/"),
        dict(ic="ND", title="Feel the Power", sub="The New Day podcast, 2019", tag="Read",
             href="https://www.wwe.com/article/the-new-day-feel-the-power-podcast-debuts-december-2-2019"),
        dict(ic="BK", title="How I Got Over", sub="Memoir, BenBella Books", tag="Read",
             href="https://benbellabooks.com/shop/how-i-got-over/"),
        dict(ic="2K", title="WWE 2K", sub="Playable from 2K14 to 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Iowa Hawkeyes lineman &middot; USAPL record lifter &middot; NXT, Intercontinental and WWE Champion &middot; The New Day",
    hero_tag="Tampa, Florida &middot; <em>FCW 2009, NXT 2012&ndash;2013, WWE main roster "
             "2012&ndash;2022, broadcast panel since</em>",
    now_label="NOW",
    now_bold="Retired from the ring, WWE kickoff panelist",
    now_tail=(" &middot; never cleared after the March 11, 2022 broken neck; confirmed his "
              "retirement in February 2026 and stayed with WWE after The New Day left"),
    hstats=[
        dict(value="1",   x=True,  label="WWE Championship"),
        dict(value="8",   x=True,  label="Tag Team Reigns"),
        dict(value="483", x=False, label="Day Tag Reign"),
        dict(value="2",   x=True,  label="Intercontinental Titles"),
    ],
    ghost_link="From the Iowa defensive line to a WWE Championship cash-in",
    vlabel="Est. 2009 &middot; Tampa, Florida",
    mono="BE",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Big E</b> was strong before he was famous. Ettore Ewen won a state wrestling title at "
        "Tampa Preparatory School, then moved to Wharton High School to play football and went on "
        "to the University of Iowa as a defensive lineman. He redshirted in 2004, missed 2005 with "
        "a preseason injury, and played one season in 2006. At his first USAPL meet in July 2010 he "
        "lifted a 1,850-pound raw total. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2,039</span>'
        '<span class="pull-cap">lb raw total, American record at 2011 USAPL Raw Nationals</span></span>'
        "A year later, at the 2011 Raw Nationals, he set American raw records with a 799-pound "
        "deadlift and a 2,039-pound total.",

        "WWE signed him in 2009 after a tryout in Florida Championship Wrestling, where he worked as "
        "Big E Langston and won the FCW Florida Tag Team Championship with Calvin Raines. On January "
        "9, 2013 he beat Seth Rollins in a No Disqualification match to become the second NXT "
        "Champion. By then he was already on Raw. He debuted on December 17, 2012 by attacking John "
        "Cena, as the muscle for Dolph Ziggler and AJ Lee. He won the Intercontinental title from "
        "Curtis Axel on November 18, 2013 and held it 167 days, until Bad News Barrett took it at "
        "Extreme Rules.",

        "The New Day made him a star. Kofi Kingston, Xavier Woods and Big E formed the group in "
        "2014 and debuted as a trio that November. They won the tag titles at Extreme Rules 2015, "
        "lost them, and won them back at SummerSlam. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">483</span>'
        '<span class="pull-cap">days as tag champions, August 23, 2015 to December 18, 2016</span></span>'
        "That second reign lasted 483 days, the longest single run with any WWE tag title. Booty-O's "
        "cereal, unicorn horns and Woods's trombone made them a merchandise machine, and they came "
        "to the ring at WrestleMania 32 out of a giant cereal box. Big E was recognized in six "
        "SmackDown tag title reigns between 2017 and 2020, for eight tag reigns in all.",

        "One thing gets repeated without a source. Big E is often called the first Black NXT "
        "Champion. No source we opened says it in those words. What the record does show: he was "
        "the second NXT Champion, after Seth Rollins. The milestone theGrio did document is the WWE "
        "title in 2021. He was the fourth Black WWE Champion, after The Rock, Bobby Lashley and Kofi "
        "Kingston, and it was the first time the title passed between two Black men.",

        "The singles run began when Kingston was hurt in mid-2020, and the October 2020 draft left "
        "Big E alone on SmackDown. He won the Intercontinental title from Sami Zayn in a lumberjack "
        "match that aired on Christmas Day and lost it to Apollo Crews in a Nigerian Drum Fight at "
        "WrestleMania 37. On July 18, 2021 in Fort Worth he won the Money in the Bank ladder match by "
        "hitting Rollins with the Big Ending and pulling down the case. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">9.13.21</span>'
        '<span class="pull-cap">Raw: cashed in on Bobby Lashley right after Lashley beat Randy Orton</span></span>'
        "He cashed in on Raw on September 13, 2021, minutes after Bobby Lashley retained against "
        "Randy Orton, and pinned him with the Big Ending. The win made him WWE's 33rd Triple Crown "
        "Champion. He beat Lashley again in a cage and Drew McIntyre at Crown Jewel, lost a "
        "non-title champion-vs-champion match to Roman Reigns, and dropped the title in a fatal "
        "five-way won by Brock Lesnar at Day 1 on January 1, 2022, after 110 days.",

        "Ten weeks later it ended. On the March 11, 2022 SmackDown, teaming with Kingston against "
        "Sheamus and Ridge Holland, Holland's overhead belly-to-belly on the floor dropped him on his "
        "head. He fractured his C1 and C6 vertebrae, with no ligament or spinal cord damage and no "
        "surgery. Doctors later told him the C1 had healed fibrously rather than as bone, and in "
        "April 2024 he said he was not medically cleared and was unlikely to be. He confirmed his "
        "retirement in February 2026. As of November 9, 2026 he is still with WWE as a panelist on "
        "its Premium Live Event kickoff shows, a role a May 2026 report said would continue after "
        "Kingston and Woods left the company. He turned down a commentary seat because of the "
        "travel. His memoir, How I Got Over, is announced for 2027.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["NXT", "WWE"],
        promo_labels={"NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("1&times;", "WWE Championship"),
            ("1&times;", "NXT Championship"),
            ("2&times;", "Intercontinental"),
            ("8&times;", "Tag reigns"),
            ("110",      "Day WWE title reign"),
            ("2022",     "Last match"),
        ],
        lead=("Every row is sourced in the research file, from the 2013 NXT title win to the Day 1 "
              "five-way on January 1, 2022. It is a documented subset, not a career count, and no "
              "career win&ndash;loss total is printed because none was verified. His final match, "
              "the March 11, 2022 SmackDown tag where he broke his neck, is left out because no "
              "source we opened gives its result. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",   "World title"),
            ("483", "Longest tag reign (days)"),
            ("8",   "Tag team reigns"),
            ("33rd", "Triple Crown Champion"),
        ],
        lead=("A Triple Crown in WWE: the WWE Championship, the Intercontinental title and the tag "
              "titles, plus the NXT Championship before any of them."),
        rows=[
            dict(ic="W", name="WWE Championship", count="1",
                 sub="September 13, 2021, Money in the Bank cash-in on Bobby Lashley on Raw &middot; "
                     "beat Lashley in a cage and Drew McIntyre at Crown Jewel &middot; lost in the Day 1 "
                     "fatal five-way on January 1, 2022 &middot; <b>110 days</b>"),
            dict(ic="NX", name="NXT Championship", count="1",
                 sub="January 9, 2013, beat Seth Rollins, No Disqualification &middot; the second NXT "
                     "Champion &middot; lost to Bo Dallas on the June 12, 2013 episode. WWE counts 153 "
                     "days because of tape delay"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="2",
                 sub="November 18, 2013, beat Curtis Axel, lost to Bad News Barrett at Extreme Rules on "
                     "May 4, 2014 after <b>167 days</b> &middot; December 2020, lumberjack win over Sami "
                     "Zayn aired on Christmas Day, lost to Apollo Crews at WrestleMania 37"),
            dict(ic="TT", name="WWE (Raw) Tag Team Championship", count="2",
                 sub="With The New Day &middot; April 26, 2015, beat Tyson Kidd and Cesaro at Extreme "
                     "Rules &middot; August 23, 2015, SummerSlam fatal four-way, held <b>483 days</b> "
                     "until Cesaro and Sheamus won at Roadblock on December 18, 2016"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="6",
                 sub="With The New Day, 2017&ndash;2020 &middot; Battleground 2017, the Sin City Street "
                     "Fight in September 2017, August 2018, Extreme Rules 2019, November 8, 2019 in "
                     "Manchester (111 days) and April 17, 2020, when he pinned The Miz. The group's "
                     "seventh reign, in October 2020, was Kingston and Woods only"),
            dict(ic="MB", name="Money in the Bank", count="1",
                 sub="July 18, 2021, Dickies Arena, Fort Worth &middot; eight-man ladder match, 17:40"),
            dict(ic="F", name="FCW Florida Tag Team Championship", count="1",
                 sub="With Calvin Raines, in WWE's developmental territory"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Two units. The second is the whole story: see the '
              '<a href="/tag-teams/the-new-day/">The New Day</a> team page.'),
        cards=[
            dict(era="WWE &middot; 2012&ndash;2013",
                 name="Dolph Ziggler and AJ Lee",
                 members="Dolph Ziggler, AJ Lee, Big E Langston",
                 desc="His main-roster debut on December 17, 2012 was an attack on John Cena. He "
                      "worked as the enforcer for Ziggler, AJ Lee's boyfriend, and teamed with "
                      "Ziggler at WrestleMania 29."),
            dict(era="WWE &middot; 2014&ndash;2024",
                 name="The New Day",
                 members="Kofi Kingston, Xavier Woods, Big E",
                 desc="Formed in 2014 and debuted as a trio on the November 28, 2014 SmackDown. Eight "
                      "tag reigns with Big E, the 483-day reign, Booty-O's and a WrestleMania 33 "
                      "hosting job. At the 10-year anniversary on December 2, 2024, Kingston and "
                      "Woods threw Big E out and turned heel."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One man, four presentations, and one name change.",
        cards=[
            dict(mono="BL", era="FCW and NXT &middot; 2009&ndash;2013", name="Big E Langston",
                 desc="The developmental name. He won the FCW Florida tag titles and the NXT "
                      "Championship under it."),
            dict(mono="EN", era="WWE &middot; 2012&ndash;2014", name="The enforcer",
                 desc="The silent muscle behind Dolph Ziggler and AJ Lee, then a singles "
                      "Intercontinental Champion."),
            dict(mono="ND", era="WWE &middot; 2014&ndash;2020", name="New Day Big E",
                 desc="The trio era: Booty-O's, unicorn horns and Francesca the "
                      "trombone, and a tag champion eight times."),
            dict(mono="BE", era="WWE &middot; 2020&ndash;present", name="Big E",
                 desc="Singles champion, then broadcaster. The Big Ending won him Money in the Bank "
                      "and the WWE title before the 2022 injury moved him to the panel desk."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Wrestling mat, football field, powerlifting platform, then WWE.",
        rows=[
            dict(year="2004&ndash;06", title="Iowa Hawkeyes",
                 desc="Redshirts in 2004, misses 2005 with a camp injury, and plays one season on the "
                      "defensive line in 2006. Earns a Bachelor of Arts."),
            dict(year="2009", title="FCW",
                 desc="Signs a developmental deal after a tryout. The Big Ending comes from a "
                      "suggestion by Curt Hawkins."),
            dict(year="2010&ndash;11", title="Powerlifting records",
                 desc="Florida and national raw records in July 2010, then American raw records with a "
                      "799-pound deadlift and 2,039-pound total in 2011."),
            dict(year="2012", title="Main-roster debut",
                 desc="Attacks John Cena on Raw on December 17 as the enforcer for Dolph Ziggler and AJ Lee."),
            dict(year="2013", title="NXT and Intercontinental Champion",
                 desc="Beats Seth Rollins for the NXT title on January 9 and Curtis Axel for the "
                      "Intercontinental title on November 18."),
            dict(year="2014", title="The New Day forms",
                 desc="Loses the IC title to Bad News Barrett in May. The New Day debuts on SmackDown "
                      "on November 28."),
            dict(year="2015", title="Tag champions",
                 desc="Wins the titles at Extreme Rules in April and again at SummerSlam in August, the "
                      "start of the 483-day reign."),
            dict(year="2016", title="Booty-O's",
                 desc="Comes out of a cereal box at WrestleMania 32. The record reign ends at Roadblock "
                      "on December 18."),
            dict(year="2017", title="SmackDown and WrestleMania host",
                 desc="Co-hosts WrestleMania 33 and trades the SmackDown tag titles with The Usos."),
            dict(year="2019", title="KofiMania year",
                 desc="Wins the SmackDown tag titles with Woods while Kingston is WWE Champion, then "
                      "again with Kingston in November. The Feel the Power podcast starts December 2."),
            dict(year="2020", title="Singles push",
                 desc="Last SmackDown tag reign ends in July. The draft splits the group in October, and "
                      "he wins the IC title from Sami Zayn in December."),
            dict(year="2021", title="WWE Champion",
                 desc="Wins Money in the Bank on July 18 and cashes in on Bobby Lashley on September 13."),
            dict(year="2022", title="Broken neck",
                 desc="Loses the title at Day 1 on January 1. Fractures his C1 and C6 vertebrae on the "
                      "March 11 SmackDown and never wrestles again."),
            dict(year="2024", title="Not cleared",
                 desc="Says in April he is not medically cleared. Co-hosts the WrestleMania 40 Kickoff. "
                      "Thrown out of The New Day on December 2."),
            dict(year="2026", title="Retirement confirmed",
                 desc="Confirms his retirement in February and stays with WWE on the kickoff panel "
                      "after Kingston and Woods leave in May."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Bobby Lashley",
                 desc="Big E cashed in on him on September 13, 2021 and beat him again in a steel cage "
                      "two weeks later. Both were in the Day 1 five-way that ended Big E's reign."),
            dict(name="Seth Rollins",
                 desc="Big E beat him for the NXT title in 2013 and hit him with the Big Ending to win "
                      "Money in the Bank in 2021."),
            dict(name="The Usos",
                 desc="The 2017 SmackDown tag feud: titles changed hands at Battleground, the "
                      "SummerSlam Kickoff, a Las Vegas street fight and Hell in a Cell."),
            dict(name="Cesaro",
                 desc="With Sheamus he ended the 483-day reign in 2016 and the third SmackDown reign in "
                      "2018. With Shinsuke Nakamura he beat Big E in a tables match in 2020."),
            dict(name="Apollo Crews",
                 desc="Big E retained the Intercontinental title against him at Fastlane 2021, then "
                      "lost it to him in a Nigerian Drum Fight at WrestleMania 37."),
            dict(name="Roman Reigns",
                 desc="WWE Champion against Universal Champion at Survivor Series 2021. Reigns won the "
                      "non-title match clean."),
            dict(name="The Revival",
                 desc="Took the SmackDown tag titles at Clash of Champions 2019. Big E and Kingston "
                      "won them back in Manchester that November."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A podcast, a cartoon lead, a Netflix special, a panel seat and a memoir on the way.",
        rows=[
            dict(when="2019&ndash;23", title="The New Day: Feel the Power", kind="Podcast",
                 desc="The trio's WWE podcast, launched December 2, 2019. In October 2024 Big E said he "
                      "would like to bring it back."),
            dict(when="2019&ndash;21", title="Lazor Wulf", kind="TV",
                 desc="Main voice role as Canon Wulf in the animated series."),
            dict(when="2021", title="Escape the Undertaker", kind="Film",
                 desc="Netflix interactive special starring The New Day, released in October."),
            dict(when="2024", title="Laid", kind="TV",
                 desc="Acting role as Stu Jackward. He also appeared on Weakest Link in 2023."),
            dict(when="2025", title="Your Friendly Neighborhood Spider-Man", kind="TV",
                 desc="Voice of Bulldozer."),
            dict(when="2025&ndash;26", title="WWE kickoff panel", kind="TV",
                 desc="Panelist on the Premium Live Event kickoff shows hosted by Joe Tessitore."),
            dict(when="2026", title="Hell's Kitchen", kind="TV",
                 desc="Two episodes."),
            dict(when="2027", title="How I Got Over", kind="Book",
                 desc="Memoir from BenBella Books on healing from depression and psychosis, announced "
                      "for 2027."),
            dict(when="2013&ndash;", title="WWE games", kind="Game",
                 desc="Playable from WWE 2K14, as Big E Langston, through WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead=("Before wrestling he was a raw powerlifter in USA Powerlifting. These are his two "
              "documented meets. Every record listed has since been broken."),
        stats=[
            ("2,039", "lb raw total, 2011"),
            ("799",   "lb deadlift, 2011"),
            ("611",   "lb squat, 2010"),
            ("490",   "lb bench, 2010"),
        ],
        rows=[
            dict(name="2010 USAPL United States Open, 275 lb class",
                 sub="July 11, 2010, Davie, Florida &middot; 611 squat, 490 bench, 749 deadlift, 1,850 "
                     "total &middot; all four Florida state raw records, national raw records in the "
                     "deadlift and total"),
            dict(name="2011 USAPL Raw Nationals, super heavyweight",
                 sub="Scranton, Pennsylvania &middot; American and national raw records with a 799 "
                     "deadlift and 2,039 total"),
            dict(name="Florida state wrestling champion",
                 sub="Tampa Preparatory School, before he moved to Wharton High School for football"),
            dict(name="Pro Wrestling Illustrated",
                 sub="Tag Team of the Year 2015 and 2016 with The New Day &middot; No. 9 in the PWI 500 "
                     "in 2022"),
        ],
        footnote="Lifts in pounds, raw, per Wikipedia's account of USAPL meet results.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Big_E_(wrestler)"),
        dict(k="Wikipedia", v="The New Day", href="https://en.wikipedia.org/wiki/The_New_Day_(professional_wrestling)"),
        dict(k="Wikipedia", v="SmackDown tag title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_SmackDown_Tag_Team_Champions"),
        dict(k="UPI", v="Raw, September 13, 2021: the cash-in",
             href="https://www.upi.com/Entertainment_News/TV/2021/09/14/WWE-Raw-Big-E-cashes-in-becomes-WWE-Champion/2961631615615/"),
        dict(k="Sports Illustrated", v="Why he retired, February 2026",
             href="https://www.si.com/fannation/wrestling/features/big-e-reveals-why-he-decided-to-retire-from-wwe-and-wrestling-exclusive"),
        dict(k="POST Wrestling", v="Retirement statement, February 6, 2026",
             href="https://www.postwrestling.com/?p=129495"),
        dict(k="Wrestling Inc.", v="WWE status after New Day exit, May 2026",
             href="https://www.wrestlinginc.com/2167614/wwe-big-e-kofi-kingston-xavier-woods-new-day-status-depart/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/big-e.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Big E retired? Has he been cleared to wrestle?",
            a="Yes, he is retired, and no report says he was ever cleared. He broke his neck on March "
              "11, 2022. In April 2024 he said he was not medically cleared and unlikely to be. He "
              "confirmed his retirement in a statement on <b>February 6, 2026</b>. Wikipedia dates a "
              "formal announcement to October 9, 2025, so sources differ on the exact date.",
            q_ld="Is Big E retired from wrestling?",
            a_ld="Yes. Big E broke his neck on WWE SmackDown on March 11, 2022 and never wrestled "
                 "again. In April 2024 he said he was not medically cleared, and he confirmed his "
                 "retirement from in-ring competition in a statement on February 6, 2026."),
        dict(
            q="Is Big E still with WWE?",
            a="Yes, as last reported. After Kofi Kingston and Xavier Woods left WWE in May 2026, a May "
              "8, 2026 report (Wrestlevotes via Fightful Select) said he would stay on as a panelist on "
              "WWE's Premium Live Event kickoff shows. He has turned down a commentary job because of "
              "the travel.",
            q_ld="Is Big E still with WWE in 2026?",
            a_ld="As last reported, yes. A May 2026 report said Big E would remain with WWE as a "
                 "panelist on its Premium Live Event kickoff shows after Kofi Kingston and Xavier Woods "
                 "left the company."),
        dict(
            q="When did Big E win the WWE Championship?",
            a="On <b>September 13, 2021</b> on Raw. He cashed in his Money in the Bank contract on "
              "Bobby Lashley right after Lashley retained against Randy Orton, and pinned him with the "
              "Big Ending. He held the title 110 days and lost it in a fatal five-way at Day 1 on "
              "January 1, 2022, won by Brock Lesnar.",
            q_ld="When did Big E win the WWE Championship?",
            a_ld="Big E won the WWE Championship on September 13, 2021 on Raw by cashing in his Money "
                 "in the Bank contract on Bobby Lashley. He held it 110 days and lost it at WWE Day 1 "
                 "on January 1, 2022 in a fatal five-way won by Brock Lesnar."),
        dict(
            q="Was Big E the first Black NXT Champion?",
            a="He was the <b>second NXT Champion</b>, after Seth Rollins, which means he was the first "
              "Black man to hold the title. That is an inference from the title history: no source we "
              "opened states it in those words. The milestone that is documented is his 2021 WWE "
              "title, which made him the fourth Black WWE Champion.",
            q_ld="Was Big E the first Black NXT Champion?",
            a_ld="Big E was the second NXT Champion, winning the title from Seth Rollins on January 9, "
                 "2013, so he was the first Black wrestler to hold it by inference from the title "
                 "history. His 2021 WWE Championship win made him the fourth Black WWE Champion."),
        dict(
            q="How did Big E break his neck?",
            a="On the <b>March 11, 2022</b> SmackDown, in a tag match with Kofi Kingston against "
              "Sheamus and Ridge Holland, Holland's overhead belly-to-belly suplex on the floor landed "
              "him on his head. He fractured the C1 and C6 vertebrae. There was no ligament or spinal "
              "cord damage and he did not need surgery.",
            q_ld="How did Big E get injured?",
            a_ld="Big E fractured his C1 and C6 vertebrae on WWE SmackDown on March 11, 2022, when "
                 "Ridge Holland's overhead belly-to-belly suplex on the arena floor landed him on his "
                 "head. He did not need surgery but never returned to the ring."),
        dict(
            q="How many tag team titles did Big E win with The New Day?",
            a="Eight reigns: two with the WWE (Raw) Tag Team Championship in 2015, including the "
              "<b>483-day</b> reign, and six with the SmackDown Tag Team Championship from 2017 to 2020. "
              "Kingston and Woods won further tag titles without him in 2020, 2021 and 2025.",
            q_ld="How many tag team championships did Big E win?",
            a_ld="Big E was recognized in eight tag team championship reigns with The New Day: two WWE "
                 "Tag Team Championship reigns in 2015, including a 483-day reign, and six SmackDown Tag "
                 "Team Championship reigns between 2017 and 2020."),
        dict(
            q="Who was Big E's first partner on the main roster?",
            a="Dolph Ziggler and AJ Lee. He debuted on Raw on December 17, 2012 by attacking John Cena "
              "and worked as the enforcer for Ziggler, AJ Lee's boyfriend. He and Ziggler lost to Team "
              "Hell No at WrestleMania 29.",
            q_ld="Who did Big E debut with in WWE?",
            a_ld="Big E debuted on WWE Raw on December 17, 2012 as the enforcer for Dolph Ziggler and AJ "
                 "Lee, attacking John Cena. He teamed with Ziggler at WrestleMania 29."),
        dict(
            q="Did Big E play college football?",
            a="Yes. He was a defensive lineman at the <b>University of Iowa</b>. He redshirted in 2004, "
              "missed 2005 with a preseason injury and played one season, in 2006. He earned a Bachelor "
              "of Arts.",
            q_ld="Did Big E play college football?",
            a_ld="Yes. Big E was a defensive lineman for the Iowa Hawkeyes. He redshirted in 2004, "
                 "missed 2005 with an injury and played in 2006, and earned a Bachelor of Arts from the "
                 "University of Iowa."),
        dict(
            q="How strong is Big E?",
            a="Record strong. At the 2011 USAPL Raw Nationals he set American raw records with a "
              "<b>799-pound deadlift</b> and a 2,039-pound total. His first meet in 2010 produced a "
              "611-pound squat, a 490-pound bench and a 749-pound deadlift. Those records have since "
              "been broken.",
            q_ld="What were Big E's powerlifting records?",
            a_ld="At the 2011 USAPL Raw Nationals, Big E set American and national raw records with a "
                 "799-pound deadlift and a 2,039-pound total. His 2010 debut meet produced a 611-pound "
                 "squat, 490-pound bench and 749-pound deadlift. The records have since been broken."),
        dict(
            q="What were Booty-O's?",
            a="The New Day's cereal gimmick, introduced in 2016 with the slogan \"They make sure you "
              "ain't booty.\" The team came to the ring out of a giant cereal box at WrestleMania 32 on "
              "April 3, 2016. Pancakes replaced the cereal in early 2018.",
            q_ld="What were Booty-O's?",
            a_ld="Booty-O's was The New Day's fictional cereal brand, introduced in 2016. The team "
                 "entered WrestleMania 32 out of a giant Booty-O's box, and the gimmick gave way to "
                 "pancakes in early 2018."),
        dict(
            q="What was The New Day: Feel the Power?",
            a="The trio's WWE podcast. It launched on <b>December 2, 2019</b> and ended in late 2023. In "
              "October 2024 Big E said he would like to bring it back.",
            q_ld="What was The New Day: Feel the Power?",
            a_ld="The New Day: Feel the Power was a WWE podcast hosted by Big E, Kofi Kingston and "
                 "Xavier Woods. It launched on December 2, 2019 and ended in late 2023."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Ettore Ewen"),
        dict(label="Born", value="March 1, 1986", sub="Tampa, Florida &middot; age 40"),
        dict(label="Billed from", value="Tampa, Florida"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm &middot; billed"),
        dict(label="Weight", value="285 lb", sub="129 kg &middot; billed"),
        dict(label="College", value="University of Iowa", sub="Defensive line, 2004&ndash;2006 &middot; BA"),
        dict(label="Debut", value="December 17, 2009", sub="FCW era"),
        dict(label="Last match", value="March 11, 2022", sub="SmackDown tag, broken neck"),
        dict(label="Finisher", value="Big Ending", sub="suggested by Curt Hawkins in 2009"),
        dict(label="Raw total", value="2,039 lb", sub="USAPL Raw Nationals 2011 &middot; American record then"),
        dict(label="Also known as", value="Big E Langston"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1986-03-01",
    bornplace="Tampa, Florida, USA",
    nationality="United States",
    alumni="University of Iowa",
    height_cm=180,
    weight_kg=129,
    ld=dict(
        alternateName=["Ettore Ewen", "Big E Langston"],
        award=["WWE Championship (1 reign, 2021-2022)",
               "NXT Championship (1 reign, 2013)",
               "WWE Intercontinental Championship (2 reigns)",
               "WWE Tag Team Championship (2 reigns, with The New Day)",
               "SmackDown Tag Team Championship (6 reigns, with The New Day)",
               "Money in the Bank (2021)",
               "FCW Florida Tag Team Championship (1 reign, with Calvin Raines)",
               "PWI Tag Team of the Year (2015, 2016)"],
        knowsAbout=["Professional wrestling", "Powerlifting", "American football", "WWE"],
        description="Big E (Ettore Ewen) is an American retired professional wrestler and former "
                    "powerlifter. A former Iowa Hawkeyes defensive lineman, he was NXT Champion, a "
                    "two-time Intercontinental Champion, an eight-time tag team champion with The New "
                    "Day and WWE Champion in 2021. A broken neck in March 2022 ended his in-ring career, "
                    "and he works for WWE as a kickoff-show panelist.",
        sameAs=["https://en.wikipedia.org/wiki/Big_E_(wrestler)"],
    ),
)
