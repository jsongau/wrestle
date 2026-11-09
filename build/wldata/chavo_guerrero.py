# -*- coding: utf-8 -*-
"""Chavo Guerrero Jr. - dossier data.

Compiled November 9, 2026, from data/chavo-guerrero.md (every fact there carries a
URL). New page; nothing to harvest. Status: re-signed with WWE in November 2025 and,
as of a June 12, 2026 interview, an on-call independent contractor-producer for
WWE's AAA. No later change was found on November 9, 2026.

Deliberate omissions:
  * No career win-loss total. None was verified (Cagematch is JS-gated).
  * No Signature section. No star rating for any Chavo match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links. No official account was verified.
  * Chris Benoit is never named or linked (site rule). Two three-way tag matches
    he was in (Survivor Series 2002, WrestleMania XIX) name the other teams only.
  * Undated or ambiguously dated bouts (Bash at the Beach 1998 hair match, Royal
    Rumble 2004 loss to Eddie, the Lucha Underground loser-leaves match with Rey
    Mysterio) are in the prose, not the record table.
  * The 2008 title is WWE's ECW brand championship, a different title from
    /titles/ecw-world-championship/, so it is not linked there.
"""

ROWS = [
    # ---- WCW
    dict(result="L", date="1996-07-22", promo="WCW", landmark=True,
         event="Monday Nitro", opponent="Dean Malenko",
         stip="His Nitro debut", title=""),
    dict(result="L", date="1996-08-03", promo="WCW",
         event="WCW", opponent="Ric Flair",
         stip="First WCW title shot, lost by submission", title="WCW United States Championship"),
    dict(result="W", date="1998-06-14", promo="WCW", landmark=True,
         event="The Great American Bash 1998", opponent="Eddie Guerrero",
         stip="Nephew beats uncle in the middle of their 1998 feud", title=""),
    dict(result="W", date="2000-06-07", promo="WCW", landmark=True,
         event="Thunder", opponent="Daffney",
         stip="Triangle match, first title reign", title="WCW Cruiserweight Championship"),
    dict(result="W", date="2000-06-11", promo="WCW",
         event="The Great American Bash 2000", opponent="Disco Inferno",
         stip="Title retained", title="WCW Cruiserweight Championship"),
    dict(result="W", date="2000-12-06", promo="WCW",
         event="Thunder", opponent="Mike Sanders",
         stip="Second title reign", title="WCW Cruiserweight Championship"),
    dict(result="W", date="2001-01-14", promo="WCW",
         event="Sin", opponent="Shane Helms",
         stip="Title retained, brainbuster finish", title="WCW Cruiserweight Championship"),
    dict(result="W", date="2001-02-18", promo="WCW",
         event="SuperBrawl Revenge", opponent="Rey Mysterio Jr.",
         stip="Title retained", title="WCW Cruiserweight Championship"),
    dict(result="L", date="2001-03-18", promo="WCW",
         event="Greed", opponent="Shane Helms",
         stip="Title lost at WCW's last pay-per-view, 13:57", title="WCW Cruiserweight Championship"),
    # ---- WWF / WWE
    dict(result="W", date="2001-07-16", promo="WWF", landmark=True,
         event="Jakked", opponent="Essa Rios",
         stip="WWF debut, as part of The Alliance", title=""),
    dict(result="L", date="2002-04-13", promo="WWE",
         event="Metal", opponent="Billy Kidman",
         stip="Title match as challenger", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2002-11-17", promo="WWE", type="tag", landmark=True,
         event="Survivor Series 2002", opponent="Edge & Rey Mysterio; Kurt Angle's team",
         stip="Triple threat elimination, with Eddie as Los Guerreros", title="WWE Tag Team Championship"),
    dict(result="L", date="2003-02-06", promo="WWE", type="tag",
         event="SmackDown", opponent="Team Angle",
         stip="Titles lost to Shelton Benjamin and Charlie Haas", title="WWE Tag Team Championship"),
    dict(result="L", date="2003-03-30", promo="WWE", type="tag",
         event="WrestleMania XIX", opponent="Team Angle",
         stip="Triple threat tag, Team Angle retained", title="WWE Tag Team Championship"),
    dict(result="W", date="2003-09-18", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The World's Greatest Tag Team",
         stip="Second reign with Eddie", title="WWE Tag Team Championship"),
    dict(result="L", date="2003-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="The Basham Brothers",
         stip="Titles lost", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-01-08", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Basham Brothers",
         stip="Title match lost, then Chavo attacks Eddie and ends Los Guerreros",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2004-02-15", promo="WWE", landmark=True,
         event="No Way Out 2004", opponent="Rey Mysterio",
         stip="With his father's help", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2004-05-06", promo="WWE",
         event="SmackDown", opponent="Jacqueline",
         stip="Title lost to a low blow; taped May 4", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2004-05-16", promo="WWE",
         event="Judgment Day 2004", opponent="Jacqueline",
         stip="Title regained in Los Angeles", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2004-05-20", promo="WWE",
         event="SmackDown", opponent="Chavo Classic; Spike Dudley",
         stip="Triple threat; his father pins him; taped May 18", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2005-02-20", promo="WWE",
         event="No Way Out 2005", opponent="Funaki, Paul London and the gauntlet field",
         stip="Six-man gauntlet, eliminated Paul London", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2005-03-31", promo="WWE",
         event="SmackDown", opponent="Paul London",
         stip="Title lost; date disputed, see the fact file", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2005-11-18", promo="WWE", landmark=True,
         event="SmackDown", opponent="JBL",
         stip="His first match after Eddie's death", title=""),
    dict(result="W", date="2007-02-18", promo="WWE", landmark=True,
         event="No Way Out 2007", opponent="Gregory Helms and the Cruiserweight Open field",
         stip="Cruiserweight Open, pinned Jimmy Wang Yang", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2007-07-22", promo="WWE",
         event="The Great American Bash 2007", opponent="Hornswoggle",
         stip="Title lost", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2008-01-22", promo="WWE", landmark=True,
         event="ECW", opponent="CM Punk",
         stip="La Familia interference", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2008-03-30", promo="WWE", landmark=True,
         event="WrestleMania XXIV", opponent="Kane",
         stip="Title lost in 11 seconds", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2008-09-07", promo="WWE",
         event="Unforgiven 2008", opponent="Matt Hardy, Mark Henry, The Miz, Finlay",
         stip="Championship Scramble, Matt Hardy won", title="ECW Championship (WWE brand)"),
    # ---- TNA
    dict(result="W", date="2012-10-14", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory 2012", opponent="Christopher Daniels & Kazarian; AJ Styles & Kurt Angle",
         stip="Three-way tag, with Hernandez", title="TNA World Tag Team Championship"),
    dict(result="L", date="2013-01-31", promo="TNA", type="tag",
         event="Impact Wrestling", opponent="Austin Aries & Bobby Roode",
         stip="Titles lost; taped January 25", title="TNA World Tag Team Championship"),
    dict(result="W", date="2013-04-11", promo="TNA", type="tag",
         event="Impact Wrestling", opponent="Austin Aries & Bobby Roode",
         stip="Titles regained", title="TNA World Tag Team Championship"),
    dict(result="L", date="2013-06-02", promo="TNA", type="tag",
         event="Slammiversary XI", opponent="Four-way tag field",
         stip="Titles lost in a four-way", title="TNA World Tag Team Championship"),
    # ---- Lucha Underground
    dict(result="L", date="2014-10-29", promo="IND",
         event="Lucha Underground", opponent="Blue Demon Jr.",
         stip="Lucha Underground debut", title=""),
]

DATA = dict(
    slug="chavo-guerrero",
    name="Chavo Guerrero",
    realname="Salvador Guerrero IV",
    epithet="Third-Generation Guerrero",
    hook="Record, Titles & the Family Name",
    art="chavo-guerrero",

    meta_desc=("Chavo Guerrero Jr.: Gory's grandson and Eddie's nephew. Six Cruiserweight "
               "reigns in WCW and WWE, two WWE tag titles with Eddie as Los Guerreros, Kerwin "
               "White, the 2008 ECW title, TNA tag gold, Lucha Underground, and his AAA producer "
               "role. Full sourced record."),
    og_desc=("Chavo Guerrero Jr.: Pepe, Los Guerreros, six Cruiserweight reigns, Kerwin White, "
             "the 2008 ECW title, TNA and Lucha Underground, GLOW and The Iron Claw, and his 2026 "
             "AAA role, all sourced."),
    tw_desc="Chavo Guerrero Jr.: Eddie's nephew and partner, six-time cruiserweight champion, and the Guerrero who carried the name after 2005.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1994",
    height_imp="5&#8242;9&#8243;",
    weight_lb="215",
    world_titles="1",
    vitals_tagline="Third generation",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="VLR", title="VivaVLR.com", sub="Merch store with Rey Mysterio",
             tag="Shop", href="https://vivavlr.com/"),
        dict(ic="WWE", title="Legends gear", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Chavo_Guerrero_Jr."),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Los Guerreros &middot; six Cruiserweight reigns &middot; ECW champion 2008",
    hero_tag="El Paso, Texas &middot; billed from Ciudad Ju&aacute;rez and El Paso &middot; <em>WCW "
             "&middot; WWE &middot; TNA &middot; Lucha Underground &middot; 1994&ndash;present</em>",
    now_label="NOW",
    now_bold="On-call producer for WWE's AAA",
    now_tail=(" &middot; re-signed with WWE in November 2025 to help the AAA shows; in June 2026 "
              "he called himself an independent contractor-producer, on call when needed"),
    hstats=[
        dict(value="6", x=True,  label="Cruiserweight Reigns"),
        dict(value="2", x=True,  label="WWE Tag Titles with Eddie"),
        dict(value="2", x=True,  label="TNA Tag Titles"),
        dict(value="2008", x=False, label="ECW Champion"),
    ],
    ghost_link="From Gory's grandson to the producer helping AAA talent learn the WWE style",
    vlabel="Est. 1994 &middot; El Paso, Texas",
    mono="CG",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Chavo Guerrero Jr.</b> is the third generation of the most important family in "
        "Mexican-American wrestling. His grandfather was Gory Guerrero. His father was Chavo "
        "Guerrero Sr., the oldest of Gory's six children. His uncles Mando, Hector and Eddie "
        "Guerrero all wrestled too. He was born Salvador Guerrero IV in El Paso, Texas, on "
        "October 20, 1970, and debuted in Mexico in May 1994. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&times;</span>'
        '<span class="pull-cap">Cruiserweight Championship reigns, two in WCW and four in WWE, 2000&ndash;2007</span></span>'
        "After a 1996 New Japan tour he joined WCW in May 1996 and lost to Dean Malenko on his "
        "Nitro debut that July. For two years he played Eddie's nephew and punching bag. He "
        "beat Eddie at The Great American Bash on June 14, 1998, then lost a hair match to him "
        "at Bash at the Beach that July and shaved his head. What came next is the part WCW fans "
        "remember: a man in love with a hobby horse named Pep&eacute;, a run that ended in "
        "January 1999 when Norman Smiley burned the horse.",

        "He became Lieutenant Loco in the Misfits in Action in 2000, then a real cruiserweight "
        "champion. He won the WCW Cruiserweight title from Daffney on Thunder on June 7, 2000, "
        "and won it again from Mike Sanders on December 6. He held it until Shane Helms beat him "
        "at Greed on March 18, 2001, WCW's last pay-per-view. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWE Tag Team Championship reigns with Eddie as Los Guerreros, 2002&ndash;2003</span></span>'
        "His WCW contract came with the March 2001 sale, and he debuted on WWF Jakked on July "
        "16, 2001. In 2002 he and Eddie became Los Guerreros on SmackDown. They won the WWE Tag "
        "Team Championship at Survivor Series on November 17, 2002 and won it back on September "
        "18, 2003. The Wrestling Observer named them 2002 Tag Team of the Year.",

        "On January 8, 2004 Chavo turned on Eddie, and Eddie beat him at the Royal Rumble. Chavo "
        "took the WWE Cruiserweight title from Rey Mysterio at No Way Out on February 15, 2004, "
        "with his father, now called Chavo Classic, in his corner. Jacqueline beat him for it, "
        "he won it back, and then his father pinned him in a triple threat to become the oldest "
        "cruiserweight champion at 55. He won it again in a gauntlet at No Way Out 2005 and in "
        "the Cruiserweight Open at No Way Out 2007, ending Gregory Helms' 385-day reign. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">11s</span>'
        '<span class="pull-cap">how long Kane needed to take the ECW Championship from him at WrestleMania XXIV</span></span>'
        "In 2005 he played Kerwin White on Raw, a suburban golfer billed from Palm Springs, with "
        "Nick Nemeth as his caddie. WWE dropped the act after Eddie died on November 13, 2005. "
        "Chavo came back as himself and beat JBL on SmackDown five days later.",

        "He beat CM Punk for WWE's ECW Championship on January 22, 2008, with help from La "
        "Familia, and lost it to Kane in 11 seconds at WrestleMania XXIV. A 2009 feud with "
        "Hornswoggle won the Observer's Worst Feud of the Year. WWE released him at his own "
        "request on June 25, 2011. In TNA he won the World Tag Team Championship twice with "
        "Hernandez, first at Bound for Glory on October 14, 2012. In Lucha Underground he "
        "debuted in October 2014, turned heel, held the Gift of the Gods title briefly, and lost "
        "a loser-leaves match to Rey Mysterio. He later co-founded Naci&oacute;n Lucha Libre in "
        "2019, advised Andrade El Idolo in AEW in 2021 and managed Bandido at ROH Supercard of "
        "Honor XV in 2022. Off camera he was fight coordinator on GLOW, wrestling coordinator on "
        "Young Rock, and played The Sheik in The Iron Claw.",

        "His current role is backstage. He sat in the crowd at the first WWE and AAA Worlds "
        "Collide in July 2025, his first WWE appearance since 2011, and in September 2025 he "
        "held up a banner for Eddie's AAA work at Worlds Collide: Las Vegas. On November 12, "
        "2025 he said he had re-signed with WWE to help with AAA. In June 2026 he described the "
        "deal as independent contractor-producer: he worked the first four or five shows, took a "
        "month off, and is now on call. His job, he said, is helping AAA talent adapt to the WWE "
        "style. No later change had been reported as of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "WWF", "WWE", "TNA", "IND"],
        promo_labels={"WCW": "WCW", "WWF": "WWF", "WWE": "WWE", "TNA": "TNA",
                      "IND": "Lucha Underground"},
        stats=[
            ("6&times;", "Cruiserweight titles"),
            ("2&times;", "WWE Tag titles"),
            ("2&times;", "TNA Tag titles"),
            ("1",        "ECW title"),
            ("1996",     "Nitro debut"),
            ("2011",     "Left WWE"),
        ],
        lead=("Thirty-four documented bouts and title changes from 1996 to 2014, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. Two SmackDown title changes from 2004 are listed on their air "
              "dates; they were taped two days earlier. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("6&times;", "Cruiserweight (WCW + WWE)"),
            ("2&times;", "WWE Tag Team"),
            ("2&times;", "TNA World Tag Team"),
            ("1",        "ECW (WWE brand)"),
        ],
        lead=("Six cruiserweight reigns across two companies, tag gold with Eddie and with "
              "Hernandez, and one run with the ECW brand title that WWE counts as a world "
              "championship."),
        rows=[
            dict(ic="CW", name="WCW Cruiserweight Championship", count="2",
                 sub="June 7, 2000, Thunder, triangle match over Daffney; lost to Lance Storm about "
                     "a month later &middot; December 6, 2000, Thunder, over Mike Sanders; lost to "
                     "Shane Helms at Greed, March 18, 2001"),
            dict(ic="CW", name="WWE Cruiserweight Championship", count="4",
                 sub="February 15, 2004, No Way Out, over Rey Mysterio; lost to Jacqueline &middot; "
                     "May 16, 2004, Judgment Day, over Jacqueline; lost when Chavo Classic pinned "
                     "him &middot; February 20, 2005, No Way Out gauntlet; lost to Paul London "
                     "&middot; February 18, 2007, No Way Out Cruiserweight Open; lost to Hornswoggle "
                     "at The Great American Bash, July 22, 2007"),
            dict(ic="T", name="WWE Tag Team Championship", count="2",
                 sub="With Eddie Guerrero as Los Guerreros &middot; November 17, 2002, Survivor "
                     "Series; lost to Team Angle February 6, 2003 &middot; September 18, 2003, "
                     "SmackDown; lost to the Basham Brothers October 23, 2003"),
            dict(ic="E", name="ECW Championship (WWE brand, 2006&ndash;2010)", count="1",
                 sub="January 22, 2008, ECW, over CM Punk; lost to Kane in 11 seconds at "
                     "WrestleMania XXIV, March 30, 2008. Not the original ECW World Heavyweight title"),
            dict(ic="TNA", name="TNA World Tag Team Championship", count="2",
                 sub="With Hernandez &middot; October 14, 2012, Bound for Glory; lost to Austin "
                     "Aries and Bobby Roode in January 2013 &middot; April 11, 2013, Impact; lost "
                     "in a four-way at Slammiversary XI, June 2, 2013"),
            dict(ic="LU", name="Lucha Underground Gift of the Gods Championship", count="1",
                 sub="Lost to Brian Cage a week after winning it; the exact date is unclear in "
                     "the sources"),
            dict(ic="WWC", name="WWC Caribbean Heavyweight Championship", count="1",
                 sub="Won July 16, 2011, weeks after leaving WWE"),
            dict(ic="IND", name="Independent titles", count="5",
                 sub="Ring Ka King Tag Team with Bulldog Hart (2011) &middot; Vendetta Pro "
                     "Heavyweight (July 28 to October 27, 2012) &middot; IWR/WCR Heavyweight "
                     "&middot; FWE Heavyweight &middot; Talk &rsquo;N Shop A Mania 24/7"),
            dict(ic="WO", name="Wrestling Observer awards", count="2",
                 sub="Tag Team of the Year 2002, with Eddie &middot; Worst Feud of the Year 2009, "
                     "against Hornswoggle"),
            dict(ic="CAC", name="Cauliflower Alley Club Men's Wrestling Award", count="1",
                 sub="2008, with the Guerrero family"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Family first, then whoever needed a Guerrero.",
        cards=[
            dict(era="WWE &middot; 2002&ndash;2004",
                 name="Los Guerreros",
                 members="Chavo Guerrero, Eddie Guerrero",
                 desc="Uncle and nephew on SmackDown. Two WWE Tag Team Championship reigns and the "
                      "2002 Observer Tag Team of the Year. Chavo ended it by attacking Eddie on "
                      "January 8, 2004."),
            dict(era="WCW &middot; 2000",
                 name="Misfits in Action",
                 members="Lt. Loco, Corporal Cajun, Bill DeMott, Lash LeRoux, Van Hammer",
                 desc="The military-themed WCW unit. Chavo was Lieutenant Loco before he won his "
                      "first Cruiserweight title."),
            dict(era="WWE &middot; 2004",
                 name="Chavo and Chavo Classic",
                 members="Chavo Guerrero Jr., Chavo Guerrero Sr.",
                 desc="Father and son as cruiserweight heels against Eddie. It ended with the "
                      "father pinning the son for the title."),
            dict(era="WWE &middot; 2008",
                 name="La Familia",
                 members="Chavo Guerrero and stablemates",
                 desc="Their interference won him the ECW Championship from CM Punk on January "
                      "22, 2008."),
            dict(era="TNA &middot; 2012&ndash;2013",
                 name="Chavo Guerrero &amp; Hernandez",
                 members="Chavo Guerrero, Hernandez",
                 desc="Two TNA World Tag Team Championship reigns, starting at Bound for Glory "
                      "2012."),
            dict(era="AEW &middot; ROH &middot; 2021&ndash;2022",
                 name="In the corner",
                 members="Andrade El Idolo; Bandido",
                 desc="Andrade's executive consultant in AEW from July 21, 2021 until Andrade turned "
                      "on him that September. Bandido's manager at Supercard of Honor XV on April "
                      "1, 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One family name and a lot of different men wearing it.",
        cards=[
            dict(mono="CG", era="WCW &middot; 1996&ndash;1998", name="Eddie's nephew",
                 desc="The young cruiserweight in his uncle's shadow, then his rival. He beat Eddie "
                      "in June 1998 and lost his hair to him a month later."),
            dict(mono="P", era="WCW &middot; 1998&ndash;1999", name="Chavo and Pep&eacute;",
                 desc="The &ldquo;psycho&rdquo; who rode a hobby horse named Pep&eacute; until Norman "
                      "Smiley burned it in January 1999."),
            dict(mono="LL", era="WCW &middot; 2000", name="Lieutenant Loco",
                 desc="His name in the Misfits in Action, the group he was in when he won his first "
                      "title."),
            dict(mono="LG", era="WWE &middot; 2002&ndash;2004", name="Los Guerreros",
                 desc="Eddie's partner on SmackDown, then the nephew who turned on him."),
            dict(mono="KW", era="Raw &middot; 2005", name="Kerwin White",
                 desc="From July 4, 2005: a golf-cart suburbanite billed from Palm Springs, with "
                      "Nick Nemeth as his caddie. Dropped after Eddie's death."),
            dict(mono="EC", era="ECW &middot; 2008", name="ECW champion",
                 desc="The La Familia heel who took the title from CM Punk and lost it to Kane."),
            dict(mono="LU", era="Lucha Underground &middot; 2014&ndash;2018", name="The Temple heel",
                 desc="Debuted in October 2014, turned heel a week later, and lost a loser-leaves "
                      "match to Rey Mysterio."),
            dict(mono="PR", era="2017&ndash;present", name="Coordinator and producer",
                 desc="GLOW, Young Rock, The Iron Claw, and since 2025 an on-call producer for WWE's "
                      "AAA."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Mexico, Japan, WCW, ten years in WWE, and then everywhere.",
        rows=[
            dict(year="1994", title="Debut in Mexico",
                 desc="Starts wrestling in May 1994, the third generation of Guerreros."),
            dict(year="1996", title="New Japan, then WCW",
                 desc="Works Best of the Super Junior IV, joins WCW in May, and loses to Dean "
                      "Malenko on his Nitro debut on July 22."),
            dict(year="1998", title="The Eddie feud and Pep&eacute;",
                 desc="Beats Eddie at The Great American Bash on June 14, loses a hair match to him "
                      "in July, and starts the Pep&eacute; act."),
            dict(year="2000", title="First Cruiserweight title",
                 desc="Lieutenant Loco in the Misfits in Action; wins the title on June 7 and again "
                      "on December 6."),
            dict(year="2001", title="WCW ends, WWF begins",
                 desc="Loses the title to Shane Helms at Greed on March 18; debuts on WWF Jakked on "
                      "July 16."),
            dict(year="2002", title="Los Guerreros",
                 desc="Teams with Eddie on SmackDown from August and wins the WWE Tag Team "
                      "Championship at Survivor Series on November 17."),
            dict(year="2003", title="Second tag title reign",
                 desc="Loses the belts on February 6, misses Judgment Day injured, and wins them "
                      "back on September 18."),
            dict(year="2004", title="Turns on Eddie",
                 desc="Attacks Eddie on January 8, wins the Cruiserweight title on February 15, and "
                      "loses it to his father in May."),
            dict(year="2005", title="Kerwin White, then grief",
                 desc="Another Cruiserweight title in February. Kerwin White debuts on July 4. "
                      "Eddie dies on November 13; Chavo beats JBL on November 18."),
            dict(year="2007", title="Cruiserweight Open",
                 desc="Wins his sixth Cruiserweight title on February 18 and loses it to Hornswoggle "
                      "on July 22."),
            dict(year="2008", title="ECW champion",
                 desc="Beats CM Punk on January 22 and loses to Kane at WrestleMania XXIV on March 30."),
            dict(year="2011", title="Leaves WWE",
                 desc="Released at his request on June 25; wins the WWC Caribbean title on July 16."),
            dict(year="2012", title="TNA tag champion",
                 desc="Signs with TNA in July and wins the tag titles with Hernandez on October 14."),
            dict(year="2013", title="Out of TNA",
                 desc="Second tag reign from April 11 to June 2; written out on December 12."),
            dict(year="2014", title="Lucha Underground",
                 desc="Debuts on October 29 and turns heel on November 5."),
            dict(year="2017", title="GLOW",
                 desc="Fight coordinator on the Netflix series through 2018. His father died on "
                      "February 11, 2017."),
            dict(year="2019", title="Naci&oacute;n Lucha Libre",
                 desc="Co-founds the promotion with Alberto El Patr&oacute;n; it debuts July 11 and "
                      "closes January 8, 2020."),
            dict(year="2021", title="AEW and Young Rock",
                 desc="Andrade El Idolo's executive consultant from July 21; wrestling coordinator "
                      "on Young Rock."),
            dict(year="2023", title="The Iron Claw",
                 desc="Plays The Sheik and consults on the Von Erich film."),
            dict(year="2025", title="Back with WWE, through AAA",
                 desc="At Worlds Collide in July; says on November 12 he has re-signed to help AAA."),
            dict(year="2026", title="On-call producer",
                 desc="Describes himself in June as an independent contractor-producer for AAA, "
                      "available when needed."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of them were family, or felt like it.",
        cards=[
            dict(name="Eddie Guerrero", slug="eddie-guerrero",
                 desc="Uncle, rival and partner. Chavo beat him at the 1998 Great American Bash and "
                      "lost his hair to him a month later. They won two WWE tag title reigns as Los "
                      "Guerreros, then Chavo turned on him in January 2004 and lost at the Royal "
                      "Rumble."),
            dict(name="Rey Mysterio", slug="rey-mysterio",
                 desc="Chavo kept the WCW Cruiserweight title against him at SuperBrawl Revenge in "
                      "2001 and took the WWE version from him at No Way Out 2004. Rey beat him in a "
                      "Lucha Underground loser-leaves match."),
            dict(name="The Hurricane", slug="the-hurricane",
                 desc="As Shane Helms he lost to Chavo at Sin and beat him for the title at Greed in "
                      "2001. In 2007 Chavo's Cruiserweight Open win ended Helms' 385-day reign."),
            dict(name="Team Angle",
                 desc="Shelton Benjamin and Charlie Haas took the tag titles from Los Guerreros on "
                      "February 6, 2003, kept them at WrestleMania XIX, and lost them back as The "
                      "World's Greatest Tag Team on September 18, 2003."),
            dict(name="Hornswoggle",
                 desc="Took the Cruiserweight title from him at the 2007 Great American Bash. Their "
                      "2009 feud won the Observer's Worst Feud of the Year and WrestleCrap's Gooker."),
            dict(name="CM Punk", slug="cm-punk",
                 desc="Chavo ended Punk's ECW Championship reign on January 22, 2008, with La Familia "
                      "helping."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Screen",
        lead="He has spent as much time teaching wrestling to actors as doing it.",
        rows=[
            dict(when="2016", title="Chavo Guerrero's Warrior's Creed", kind="Comic",
                 desc="Lion Forge series from June 2016, written by Fabian Nicieza."),
            dict(when="2016&ndash;17", title="Grimm, Vigilante Diaries, Detective", kind="TV / Film",
                 desc="Acting roles, including James Vazquez on Grimm."),
            dict(when="2017&ndash;18", title="GLOW", kind="Coordinator",
                 desc="Fight coordinator on the Netflix series. His uncle Mando had coordinated the "
                      "original GLOW."),
            dict(when="2021", title="Young Rock", kind="Coordinator",
                 desc="Wrestling coordinator; filming in Australia took him off AEW."),
            dict(when="2023", title="The Iron Claw", kind="Film",
                 desc="Played The Sheik and worked as a consultant."),
            dict(when="Docs", title="Viva La Raza: The Legacy of Eddie Guerrero", kind="Film",
                 desc="Also appears in two Rey Mysterio documentaries."),
            dict(when="Ongoing", title="The Chavo Show &middot; VivaVLR &middot; Los Guerreros beer", kind="Business",
                 desc="A GeekNation show, a merch store with Rey Mysterio, and a craft beer brewed "
                      "in Covina, California."),
            dict(when="Games", title="19+ video games", kind="Game",
                 desc="From WCW/nWo Revenge through the SmackDown and SmackDown vs. Raw series to "
                      "WWE '12."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("6", "Cruiserweight reigns"),
            ("3", "No Way Out title wins"),
            ("2002", "Observer Tag Team of the Year"),
        ],
        rows=[
            dict(name="Six Cruiserweight Championship reigns",
                 sub="Two in WCW (2000) and four in WWE (2004&ndash;2007), counted from the title "
                     "history."),
            dict(name="Won the Cruiserweight title at three straight No Way Outs",
                 sub="2004 over Rey Mysterio, 2005 in a gauntlet, and 2007 in the Cruiserweight Open."),
            dict(name="Ended a 385-day reign",
                 sub="His February 18, 2007 Open win ended Gregory Helms' run, the longest in the "
                     "title's history."),
            dict(name="Lost a title to his own father",
                 sub="Chavo Classic pinned him in May 2004 and became the oldest Cruiserweight "
                     "champion, at 55."),
            dict(name="2002 Wrestling Observer Tag Team of the Year",
                 sub="With Eddie Guerrero as Los Guerreros."),
            dict(name="Tag champion in WWE and TNA",
                 sub="Two reigns with Eddie, two with Hernandez."),
            dict(name="The other side of the ledger",
                 sub="Lost the ECW title in 11 seconds at WrestleMania XXIV, and the 2009 Hornswoggle "
                     "feud won the Observer's Worst Feud of the Year."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia's "
                  "\"five-time world tag team champion\" line was not matched to a reign list and "
                  "is not adopted."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Chavo_Guerrero_Jr."),
        dict(k="Wikipedia", v="Los Guerreros", href="https://en.wikipedia.org/wiki/Los_Guerreros"),
        dict(k="Title history", v="WWE Cruiserweight changes",
             href="https://thehistoryofwwe.com/wwe-cruiserweight-title-history/"),
        dict(k="Wrestling Inc", v="Status with WWE and AAA, June 12, 2026",
             href="https://www.wrestlinginc.com/2193480/wwe-aaa-chavo-guerrero-status-independent-contractor-producer/"),
        dict(k="Fightful", v="Re-signed with WWE, November 12, 2025",
             href="https://www.fightful.com/wrestling/chavo-guerrero-jr-announces-he-re-signed-with-wwe-says-hes-helping-with-aaa"),
        dict(k="F4W", v="Re-signing and AAA role",
             href="https://www.f4wonline.com/news/wwe/chavo-guerrero-confirms-signing-with-wwe-comments-role-aaa"),
        dict(k="ESPN", v="Chavo Guerrero Sr. obituary, February 11, 2017",
             href="https://www.espn.com/wwe/story/_/id/18668419"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/chavo-guerrero.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How is Chavo Guerrero related to Eddie Guerrero?",
            a="Eddie was his uncle. Chavo's father, Chavo Guerrero Sr., was Eddie's oldest brother, "
              "and both were sons of Gory Guerrero. Chavo and Eddie feuded in WCW in 1998 and "
              "teamed as Los Guerreros in WWE from 2002.",
            q_ld="How is Chavo Guerrero Jr. related to Eddie Guerrero?",
            a_ld="Eddie Guerrero was Chavo Guerrero Jr.'s uncle. Chavo Jr.'s father, Chavo Guerrero "
                 "Sr., was the oldest of Gory Guerrero's six children, and Eddie was his younger "
                 "brother. Chavo Jr. and Eddie teamed as Los Guerreros in WWE and won the WWE Tag "
                 "Team Championship twice."),
        dict(
            q="How many times did Chavo Guerrero win the Cruiserweight Championship?",
            a="Six. Two WCW reigns in 2000 and four WWE reigns: No Way Out 2004, Judgment Day 2004, "
              "No Way Out 2005 and No Way Out 2007.",
            q_ld="How many times was Chavo Guerrero Jr. Cruiserweight Champion?",
            a_ld="Chavo Guerrero Jr. held the Cruiserweight Championship six times: twice in WCW in "
                 "2000 and four times in WWE between February 2004 and July 2007."),
        dict(
            q="Who is Chavo Classic?",
            a="His father, Chavo Guerrero Sr., who joined him in WWE in 2004 at 55. In May 2004 he "
              "pinned his own son in a triple threat with Spike Dudley to win the Cruiserweight "
              "title, becoming its oldest champion. He died on February 11, 2017, at 68.",
            q_ld="Who was Chavo Classic in WWE?",
            a_ld="Chavo Classic was Chavo Guerrero Sr., father of Chavo Guerrero Jr. In 2004, at age "
                 "55, he won the WWE Cruiserweight Championship by pinning his son in a triple "
                 "threat match, becoming the oldest Cruiserweight Champion. He died on February 11, "
                 "2017, aged 68."),
        dict(
            q="When did Los Guerreros win the WWE Tag Team Championship?",
            a="Twice: at Survivor Series on November 17, 2002, and on SmackDown on September 18, "
              "2003. They lost the first reign to Team Angle and the second to the Basham Brothers.",
            q_ld="When did Los Guerreros win the WWE Tag Team Championship?",
            a_ld="Los Guerreros, Eddie Guerrero and Chavo Guerrero Jr., won the WWE Tag Team "
                 "Championship at Survivor Series on November 17, 2002 and on SmackDown on "
                 "September 18, 2003."),
        dict(
            q="Who was Kerwin White?",
            a="Chavo's 2005 Raw character, which started on July 4, 2005: a suburban golfer billed "
              "from Palm Springs, with Nick Nemeth as his caddie. WWE dropped it after Eddie died on "
              "November 13, 2005.",
            q_ld="Who was Kerwin White in WWE?",
            a_ld="Kerwin White was a character played by Chavo Guerrero Jr. on WWE Raw from July 4, "
                 "2005. It was dropped after Eddie Guerrero's death on November 13, 2005, and "
                 "Chavo returned under his own name."),
        dict(
            q="Did Chavo Guerrero win the ECW Championship?",
            a="Yes, WWE's ECW brand title. He beat CM Punk on January 22, 2008 and lost to Kane in 11 "
              "seconds at WrestleMania XXIV on March 30, 2008. It is a different title from the "
              "original ECW World Heavyweight Championship.",
            q_ld="Did Chavo Guerrero Jr. hold the ECW Championship?",
            a_ld="Yes. Chavo Guerrero Jr. won WWE's ECW Championship from CM Punk on January 22, "
                 "2008 and lost it to Kane in 11 seconds at WrestleMania XXIV on March 30, 2008."),
        dict(
            q="What was Pepe in WCW?",
            a="A hobby horse. In 1998 WCW turned Chavo into a &ldquo;psycho&rdquo; obsessed with a "
              "horse named Pep&eacute;. It ended in January 1999 when Norman Smiley burned it.",
            q_ld="What was Pepe in Chavo Guerrero's WCW storyline?",
            a_ld="Pepe was a hobby horse that Chavo Guerrero Jr. carried as part of a WCW character "
                 "beginning in 1998. The storyline ended in January 1999 when Norman Smiley burned "
                 "the horse."),
        dict(
            q="What is Chavo Guerrero doing in 2026?",
            a="Working behind the scenes for WWE's AAA. He said on November 12, 2025 that he had "
              "re-signed with WWE to help the AAA shows. In June 2026 he called the deal independent "
              "contractor-producer and said he is on call when AAA needs him.",
            q_ld="What is Chavo Guerrero Jr. doing in 2026?",
            a_ld="As of November 9, 2026, Chavo Guerrero Jr. works as an on-call independent "
                 "contractor-producer for WWE's AAA brand. He said he re-signed with WWE in "
                 "November 2025, and in June 2026 he said he helps AAA talent adapt to the WWE "
                 "style."),
        dict(
            q="Did Chavo Guerrero work in TNA?",
            a="Yes, from July 2012 to December 2013. He and Hernandez won the TNA World Tag Team "
              "Championship twice, first at Bound for Glory on October 14, 2012.",
            q_ld="Did Chavo Guerrero Jr. win titles in TNA?",
            a_ld="Yes. Chavo Guerrero Jr. and Hernandez won the TNA World Tag Team Championship "
                 "twice, at Bound for Glory on October 14, 2012 and on Impact on April 11, 2013."),
        dict(
            q="Was Chavo Guerrero in AEW?",
            a="Briefly. He debuted on Dynamite on July 21, 2021 as Andrade El Idolo's executive "
              "consultant. Andrade turned on him that September, and he left to film Young Rock.",
            q_ld="Was Chavo Guerrero Jr. in AEW?",
            a_ld="Yes. Chavo Guerrero Jr. appeared in AEW from July 21, 2021 as the executive "
                 "consultant of Andrade El Idolo, until Andrade turned on him on September 11, 2021."),
        dict(
            q="Did Chavo Guerrero work on GLOW and The Iron Claw?",
            a="Yes. He was fight coordinator on GLOW in 2017 and 2018. He played The Sheik in The "
              "Iron Claw (2023) and consulted on the film. He was also wrestling coordinator on "
              "Young Rock.",
            q_ld="What film and TV work has Chavo Guerrero Jr. done?",
            a_ld="Chavo Guerrero Jr. was fight coordinator on Netflix's GLOW (2017-2018), wrestling "
                 "coordinator on Young Rock (2021), and played The Sheik in The Iron Claw (2023)."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Salvador Guerrero IV"),
        dict(label="Born", value="October 20, 1970", sub="El Paso, Texas &middot; age 56"),
        dict(label="Billed from", value="Ciudad Ju&aacute;rez &middot; El Paso",
             sub="Palm Springs, California as Kerwin White"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm, as billed"),
        dict(label="Weight", value="215 lb", sub="98 kg &middot; as billed"),
        dict(label="Family", value="Gory (grandfather) &middot; Chavo Sr. (father)",
             sub="uncles Eddie, Mando and Hector"),
        dict(label="Debut", value="May 1994", sub="Mexico"),
        dict(label="WCW debut", value="July 22, 1996", sub="Nitro, lost to Dean Malenko"),
        dict(label="WWF debut", value="July 16, 2001", sub="Jakked, beat Essa Rios"),
        dict(label="Left WWE", value="June 25, 2011", sub="released at his request"),
        dict(label="Now", value="AAA producer", sub="on call, per June 2026 interview"),
        dict(label="Also known as", value="Lt. Loco &middot; Kerwin White"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1970-10-20",
    bornplace="El Paso, Texas, United States",
    nationality="United States",
    height_cm=175,
    weight_kg=98,
    ld=dict(
        alternateName=["Chavo Guerrero Jr.", "Salvador Guerrero IV", "Kerwin White", "Lt. Loco"],
        award=["WCW Cruiserweight Championship (2 reigns, 2000)",
               "WWE Cruiserweight Championship (4 reigns, 2004-2007)",
               "WWE Tag Team Championship (2 reigns, with Eddie Guerrero, 2002-2003)",
               "ECW Championship (1 reign, 2008)",
               "TNA World Tag Team Championship (2 reigns, with Hernandez, 2012-2013)",
               "WWC Caribbean Heavyweight Championship (2011)",
               "Wrestling Observer Newsletter Tag Team of the Year (2002, with Eddie Guerrero)",
               "Cauliflower Alley Club Men's Wrestling Award (2008)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "WWE", "WCW", "TNA",
                    "Wrestling coordination for film and television"],
        description="Chavo Guerrero Jr. is an American professional wrestler and producer, "
                    "grandson of Gory Guerrero, son of Chavo Guerrero Sr. and nephew of Eddie "
                    "Guerrero. He held the Cruiserweight Championship six times in WCW and WWE, "
                    "won the WWE Tag Team Championship twice with Eddie as Los Guerreros, won "
                    "WWE's ECW Championship in 2008, and won the TNA World Tag Team Championship "
                    "twice with Hernandez. He later worked in Lucha Underground, AEW and ROH, "
                    "coordinated wrestling for GLOW and Young Rock, and since 2025 has worked as a "
                    "producer for WWE's AAA.",
        sameAs=["https://en.wikipedia.org/wiki/Chavo_Guerrero_Jr."],
    ),
)
