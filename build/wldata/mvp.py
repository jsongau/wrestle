# -*- coding: utf-8 -*-
"""MVP (Montel Vontavious Porter) - dossier data.

Compiled November 9, 2026, FROM data/mvp.md (every claim is sourced there).
New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-09 he is under AEW contract
(a late-2025 extension he says runs through age 57, per Fightful, August 30,
2026), manages The Hurt Syndicate, no longer takes match bookings, and expects
his final match "probably next year." His most recent documented TV appearance
is in the corner on the October 31, 2026 Collision (PWTorch).

Background: one neutral sentence on his prison term, sourced to Wikipedia and to
coverage of his own 2019 TEDx talk. No detail of the offense is printed.

Chris Benoit: site rule. The 2007 US title win over Benoit is a career-defining
fact, so it appears as one record row and in plain text. No rivalry card. The
autolinker already skips chris-benoit.

Sections and deliberate omissions:
  * Slot 5 is "factions" (Hardy team, Kojima-gun, Team MVP, Beat Down Clan,
    The Hurt Business, The Hurt Syndicate).
  * Slot 10 is "feats": the 343-day reign (with the record claim stated
    exactly), the inaugural IWGP IC title, awards and the BJJ black belt.
  * No Signature section: no sourced star ratings were found.
  * No walk-out theme band: "Return of the Ronin" is named by Wikipedia as his
    2014 TNA theme, but no streaming link was verified, and the band needs links.
  * No x_url / ig_url: handles not verified this pass.
  * No world_titles in the identity bar: he has never held a major world title.
  * No career win-loss total: none verified. record.total is the honest row count.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Independents (as Antonio Banks)
    dict(result="L", date="2005-02-19", promo="ROH",
         event="Do or Die IV", opponent="Homicide",
         stip="Singles, as Antonio Banks", title="FIP World Heavyweight Championship"),
    # ---- WWE, first run (2006-2010)
    dict(result="W", date="2006-10-08", promo="WWE", landmark=True,
         event="No Mercy", opponent="Marty Garner",
         stip="Singles. Main-roster in-ring debut", title=""),
    dict(result="L", date="2006-12-17", promo="WWE", landmark=True,
         event="Armageddon", opponent="Kane",
         stip="Inferno match", title=""),
    dict(result="W", date="2007-05-20", promo="WWE", landmark=True,
         event="Judgment Day", opponent="Chris Benoit",
         stip="Two out of three falls. First singles title in WWE",
         title="WWE United States Championship"),
    dict(result="W", date="2007-06-24", promo="WWE",
         event="Vengeance: Night of Champions", opponent="Ric Flair",
         stip="Singles. First title defense", title="WWE United States Championship"),
    dict(result="W", date="2007-08-31", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Deuce 'n Domino",
         stip="Tag, with Matt Hardy, his storyline rival", title="WWE Tag Team Championship"),
    dict(result="L", date="2007-11-16", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="John Morrison & The Miz",
         stip="Tag, with Matt Hardy. Titles lost", title="WWE Tag Team Championship"),
    dict(result="L", date="2008-01-27", promo="WWE",
         event="Royal Rumble", opponent="Ric Flair",
         stip="Singles", title=""),
    dict(result="L", date="2008-03-30", promo="WWE", type="tag",
         event="WrestleMania XXIV", opponent="CM Punk, Chris Jericho, John Morrison, Carlito, Mr. Kennedy & Shelton Benjamin",
         stip="Money in the Bank ladder match. Punk won", title=""),
    dict(result="L", date="2008-04-27", promo="WWE", landmark=True,
         event="Backlash", opponent="Matt Hardy",
         stip="Singles. Ended a 343-day reign", title="WWE United States Championship"),
    dict(result="W", date="2009-03-20", promo="WWE", landmark=True,
         event="SmackDown (500th episode)", opponent="Shelton Benjamin",
         stip="Singles. Second reign", title="WWE United States Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="CM Punk, Kane, Christian, Kofi Kingston, Mark Henry, Finlay & Shelton Benjamin",
         stip="Money in the Bank ladder match. Punk won", title=""),
    dict(result="L", date="2009-06-01", promo="WWE",
         event="Raw", opponent="Kofi Kingston",
         stip="Singles. Title lost after the draft to Raw", title="WWE United States Championship"),
    dict(result="L", date="2010-01-31", promo="WWE",
         event="Royal Rumble", opponent="The Miz",
         stip="Singles challenge", title="WWE United States Championship"),
    dict(result="L", date="2010-02-21", promo="WWE",
         event="Elimination Chamber", opponent="The Miz",
         stip="Singles challenge", title="WWE United States Championship"),
    dict(result="L", date="2010-03-28", promo="WWE", type="tag",
         event="WrestleMania XXVI", opponent="Jack Swagger and the ladder field",
         stip="Money in the Bank ladder match. His third. Swagger won", title=""),
    # ---- NJPW (2011-2013)
    dict(result="W", date="2011-05-15", promo="NJPW", landmark=True,
         event="Invasion Tour 2011: Attack on East Coast, Philadelphia", opponent="Toru Yano",
         stip="Tournament final. Inaugural champion", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2011-10-10", promo="NJPW", landmark=True,
         event="Destruction '11, Tokyo", opponent="Masato Tanaka",
         stip="Singles. Ended a 148-day reign", title="IWGP Intercontinental Championship"),
    # ---- TNA (2014-2015)
    dict(result="W", date="2014-03-09", promo="TNA", type="tag", landmark=True,
         event="Lockdown, Coral Gables", opponent="Team Dixie: Bobby Roode, Austin Aries & The BroMans",
         stip="Lethal Lockdown, with The Wolves and Willow. Control of wrestling operations at stake",
         title=""),
    # ---- WWE, return (2020-2024)
    dict(result="L", date="2020-01-26", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2020 Rumble field",
         stip="Surprise No. 12 entrant, eliminated by Brock Lesnar. WWE return", title=""),
    dict(result="L", date="2020-08-03", promo="WWE",
         event="Raw", opponent="Apollo Crews",
         stip="Singles. MVP brought his own belt; Crews left with both", title="WWE United States Championship"),
    dict(result="L", date="2020-08-23", promo="WWE",
         event="SummerSlam", opponent="Apollo Crews",
         stip="Singles rematch", title="WWE United States Championship"),
    # ---- GCW Bloodsport
    dict(result="L", date="2024-11-24", promo="IND",
         event="Josh Barnett's Bloodsport XII (GCW)", opponent="Josh Barnett",
         stip="Bloodsport rules. Technical submission", title=""),
    # ---- AEW (2024-present)
    dict(result="W", date="2025-01-15", promo="AEW", type="tag", landmark=True,
         event="Dynamite: Maximum Carnage", opponent="Mark Briscoe & Private Party",
         stip="Trios, with Bobby Lashley & Shelton Benjamin. AEW in-ring debut", title=""),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="The Demand",
         stip="Trios, with Lashley & Benjamin", title=""),
    dict(result="W", date="2025-10-07", promo="AEW", type="tag",
         event="Dynamite: Title Tuesday", opponent="The Demand",
         stip="Trios Street Fight", title=""),
    dict(result="W", date="2025-10-18", promo="AEW", type="tag", landmark=True,
         event="WrestleDream", opponent="The Demand",
         stip="Tornado trios. Earned a trios title shot", title=""),
    dict(result="L", date="2025-10-22", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="The Opps",
         stip="Trios, after Ricochet interfered. Samoa Joe pinned MVP; most recent documented match",
         title="AEW World Trios Championship"),
]

DATA = dict(
    slug="mvp",
    name="MVP",
    realname="Hassan Hamid Assad",
    epithet="Montel Vontavious Porter",
    hook="Record, Titles & The Hurt Business",
    art="mvp",

    meta_desc=("MVP: 343-day US Champion, WWE tag champion with Matt Hardy, the first IWGP "
               "Intercontinental Champion, TNA's investor, and the manager behind The Hurt Business "
               "and The Hurt Syndicate. Full sourced record."),
    og_desc=("Montel Vontavious Porter: a 343-day US title reign, the first IWGP Intercontinental "
             "title, and the voice of The Hurt Business and The Hurt Syndicate."),
    tw_desc="MVP: 343 days as US Champion, first IWGP IC Champion, Hurt Syndicate boss. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2002",
    height_imp="6&#8242;3&#8243;",
    weight_lb="259",
    vitals_tagline="The VIP Lounge",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/mvp"),
        dict(ic="2K", title="WWE 2K", sub="Playable in WWE 2K22", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="343-day US Champion &middot; WWE tag champion &middot; first IWGP Intercontinental Champion &middot; The Hurt Business",
    hero_tag="Liberty City, Miami &middot; <em>billed from Miami &middot; WWE 2006&ndash;2010, "
             "NJPW 2011&ndash;2013, TNA 2014&ndash;2015, WWE 2020&ndash;2024, AEW 2024&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, manager of The Hurt Syndicate",
    now_tail=(" &middot; signed through age 57, no longer taking match bookings, and in Bobby "
              "Lashley and Shelton Benjamin's corner on the October 31, 2026 Collision"),
    hstats=[
        dict(value="343", x=False, label="Day US Title Reign"),
        dict(value="2",   x=True,  label="US Title Reigns"),
        dict(value="1st", x=False, label="IWGP IC Champion"),
        dict(value="3",   x=True,  label="Mania Ladder Matches"),
    ],
    ghost_link="From the indies as Antonio Banks to the man behind The Hurt Business",
    vlabel="Est. 2002 &middot; Miami, Florida",
    mono="MVP",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>MVP</b> was born in Miami's Liberty City on October 28, 1973 and grew up in "
        "Opa-locka. He has spoken publicly, including in a 2019 TEDx talk, about the nine and a "
        "half years he spent in prison starting at age 16. He started wrestling in 2002, trained "
        "by Soulman Alex G and Norman Smiley, and worked Florida's independents as Antonio Banks. "
        "WWE signed him in 2005 and sent him to Deep South Wrestling, where the Montel Vontavious "
        "Porter character was built: an arrogant, self-obsessed athlete with an NFL-style "
        "inflatable entrance tunnel.",

        "He arrived on SmackDown on August 4, 2006 and won his first main-roster match at No "
        "Mercy that October. He lost an Inferno match to Kane at Armageddon. On May 20, 2007 he "
        "beat Chris Benoit two falls to one at Judgment Day for the United States Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">343</span>'
        '<span class="pull-cap">days as US Champion, May 20, 2007 to April 27, 2008</span></span>'
        "He held it 343 days, through a win over Ric Flair, until Matt Hardy took it at Backlash "
        "on April 27, 2008. In the middle of that feud the two were forced into a team, and MVP "
        "and Hardy won the WWE Tag Team Championship on August 31, 2007. John Morrison and The "
        "Miz took the tag titles on November 16.",

        "The reign is often called a record, and the claim needs care. Wikipedia describes it as "
        "the longest in SmackDown history and, at the time, the longest US title reign of the WWE "
        "era. It was not the longest in the title's history, which then ranked it third. Dean "
        "Ambrose passed it for the WWE-era mark in 2014. So it was a record when it ended, but "
        "it is not the longest US title reign ever and it no longer holds the WWE-era record.",

        "He won the title again from Shelton Benjamin on the 500th SmackDown, March 20, 2009, "
        "and lost it to Kofi Kingston on Raw that June. He was in three WrestleMania Money in the "
        "Bank ladder matches and won none. WWE released him on December 2, 2010. In New Japan he "
        "became the first IWGP Intercontinental Champion, beating Toru Yano in the tournament "
        "final in Philadelphia on May 15, 2011. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1st</span>'
        '<span class="pull-cap">IWGP Intercontinental Champion, May 15, 2011, Philadelphia</span></span>'
        "Masato Tanaka took it 148 days later. In TNA in 2014 he played an investor who led Team "
        "MVP to a Lethal Lockdown win over Team Dixie for control of wrestling operations, then "
        "turned heel and formed the Beat Down Clan.",

        "WWE brought him back as a surprise Royal Rumble entrant on January 26, 2020 and hired "
        "him as a backstage producer. On February 10 he reopened the VIP Lounge, his talk-show "
        "set, for Drew McIntyre and turned heel when McIntyre refused his offer. That summer he "
        "built The Hurt Business around Bobby Lashley, with Shelton Benjamin and later Cedric "
        "Alexander. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2021</span>'
        '<span class="pull-cap">Lashley won the WWE Championship with MVP in his corner</span></span>'
        "Lashley won the US title in 2020 and the WWE Championship in 2021 with MVP talking for "
        "him. MVP turned on Lashley for Omos in April 2022, and his WWE contract expired on "
        "August 16, 2024.",

        "He debuted in AEW at Grand Slam on September 25, 2024 and rebuilt the group as The Hurt "
        "Syndicate with Benjamin and Lashley, who won the AEW World Tag Team Championship in "
        "January 2025 and held it 214 days. MVP wrestled in trios matches through October 2025. "
        "As of November 9, 2026 he manages the group on AEW television. He told Fightful in "
        "August 2026 that his contract runs through age 57, that he no longer takes match "
        "bookings, and that his final match is probably coming in 2027.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "NJPW", "TNA", "AEW", "ROH", "IND"],
        promo_labels={"WWE": "WWE", "NJPW": "NJPW", "TNA": "TNA", "AEW": "AEW",
                      "ROH": "ROH", "IND": "Indie"},
        stats=[
            ("343",    "Day US title reign"),
            ("2&times;", "US titles"),
            ("1&times;", "WWE tag title"),
            ("1&times;", "IWGP IC title"),
            ("3",      "Mania ladder matches"),
            ("2025",   "Last documented match"),
        ],
        lead=("Every row is sourced in the research file, from a 2005 Ring of Honor match as "
              "Antonio Banks to an AEW trios title match on October 22, 2025. It is a documented "
              "subset, not a career count, and no career win&ndash;loss total is printed because "
              "none was verified. He now works as a manager and says he no longer takes "
              "bookings. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("343", "Longest reign (days)"),
            ("148", "Days as first IWGP IC Champion"),
            ("2",   "Major promotions with gold"),
            ("0",   "World titles"),
        ],
        lead=("Gold in WWE and New Japan, plus a run of independent belts. He has never held a "
              "major world title, and he has said his criminal record may be part of why."),
        rows=[
            dict(ic="US", name="WWE United States Championship", count="2",
                 sub="May 20, 2007, beat Chris Benoit two falls to one at Judgment Day &middot; "
                     "<b>343 days</b>, lost to Matt Hardy at Backlash on April 27, 2008 &middot; "
                     "March 20, 2009, beat Shelton Benjamin on the 500th SmackDown, lost to Kofi "
                     "Kingston on Raw on June 1, 2009. Full lineage on the "
                     '<a href="/titles/united-states-championship/">United States Championship</a> page'),
            dict(ic="TT", name="WWE Tag Team Championship", count="1",
                 sub="With Matt Hardy &middot; August 31, 2007, beat Deuce 'n Domino on SmackDown "
                     "&middot; lost to John Morrison and The Miz on November 16, 2007. See the "
                     '<a href="/titles/wwe-tag-team-championship/">WWE Tag Team Championship</a> page'),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="1",
                 sub="Inaugural champion &middot; May 15, 2011, beat Toru Yano in the tournament "
                     "final in Philadelphia &middot; <b>148 days</b>, lost to Masato Tanaka at "
                     "Destruction '11 on October 10, 2011. The belt was retired on January 6, "
                     '2026. More on <a href="/promotions/njpw/">New Japan</a>'),
            dict(ic="C", name="CCW Heavyweight Championship", count="1",
                 sub="Coastal Championship Wrestling, August 20, 2005, as Antonio Banks"),
            dict(ic="F", name="FOW Tag Team Championship", count="1",
                 sub="Future of Wrestling, with Punisher"),
            dict(ic="I", name="Independent heavyweight titles", count="6",
                 sub="WCR Heavyweight (3), BLW World Heavyweight (1) plus the 2018 BLW Title "
                     "Rumble, SCW Florida Heavyweight (1), and APW Universal Heavyweight (1), "
                     "October 10, 2016 to March 25, 2017"),
            dict(ic="&#9733;", name="Slammy Award, Trash Talker of the Year", count="1",
                 sub="2020, shared with Lacey Evans"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Six teams and groups. He led four of them.",
        cards=[
            dict(era="WWE &middot; 2007",
                 name="MVP and Matt Hardy",
                 members="MVP, Matt Hardy",
                 desc="Rivals forced into a team. They won the WWE Tag Team Championship on August "
                      "31, 2007 while still feuding, and Hardy later ended MVP's US title reign."),
            dict(era="NJPW &middot; 2011",
                 name="Kojima-gun",
                 members="Led by Satoshi Kojima",
                 desc="His unit when he debuted at The New Beginning on February 20, 2011."),
            dict(era="TNA &middot; 2014",
                 name="Team MVP",
                 members="MVP, Davey Richards, Eddie Edwards, Willow",
                 desc="Beat Team Dixie in Lethal Lockdown on March 9, 2014, with Bully Ray as "
                      "referee and control of TNA's wrestling operations at stake."),
            dict(era="TNA &middot; 2015",
                 name="Beat Down Clan",
                 members="MVP, Kenny King, Samoa Joe, Low Ki, Eric Young",
                 desc="His heel group, formed in January 2015. He left TNA on July 17, 2015."),
            dict(era="WWE &middot; 2020&ndash;2021",
                 name="The Hurt Business",
                 members="MVP, Bobby Lashley, Shelton Benjamin, Cedric Alexander",
                 desc="MVP and Lashley allied in June 2020 and the name came with Benjamin in July. "
                      "Alexander joined in September. Lashley won the US and WWE Championships in "
                      "the group, and declared it over on March 29, 2021."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="The Hurt Syndicate",
                 members="MVP, Shelton Benjamin, Bobby Lashley; MJF in 2025",
                 desc="The group rebuilt in AEW in October 2024. Lashley and Benjamin held the AEW "
                      "World Tag Team Championship for 214 days in 2025. MJF joined in May 2025 "
                      "and was voted out on August 6."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name since 2006. The job around it changed four times.",
        cards=[
            dict(mono="AB", era="Indies &middot; 2002&ndash;2005", name="Antonio Banks",
                 desc="Florida independents and one Ring of Honor match. He won the CCW "
                      "Heavyweight title in August 2005."),
            dict(mono="MVP", era="WWE &middot; 2006&ndash;2010", name="Montel Vontavious Porter",
                 desc="The big-contract athlete with the inflatable tunnel. Two US titles, a tag "
                      "title and the nickname Captain during the Hardy run."),
            dict(mono="IN", era="TNA &middot; 2014&ndash;2015", name="The investor",
                 desc="Bought into TNA in the story, beat Team Dixie for control, then turned heel "
                      "on May 8, 2014."),
            dict(mono="HB", era="WWE and AEW &middot; 2020&ndash;present", name="The manager",
                 desc="Host of the VIP Lounge and the voice of The Hurt Business and The Hurt "
                      "Syndicate. He says he no longer takes match bookings."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Florida indies, WWE, Japan, TNA, WWE again, and AEW.",
        rows=[
            dict(year="1973", title="Born in Miami",
                 desc="Born October 28 in Liberty City and raised in Opa-locka, Florida."),
            dict(year="2002", title="Wrestling debut",
                 desc="Trains with Soulman Alex G and Norman Smiley and works the independents as "
                      "Antonio Banks."),
            dict(year="2005", title="Ring of Honor, then WWE",
                 desc="Loses to Homicide for the FIP title at Do or Die IV in February, wins the CCW "
                      "title in August, and signs a WWE developmental deal."),
            dict(year="2006", title="SmackDown debut",
                 desc="Arrives on August 4, beats Marty Garner at No Mercy on October 8, and loses "
                      "an Inferno match to Kane on December 17."),
            dict(year="2007", title="US Champion and tag champion",
                 desc="Wins the US title from Chris Benoit on May 20 and the tag titles with Matt "
                      "Hardy on August 31. A WWE wellness check finds Wolff-Parkinson-White "
                      "syndrome, a heart condition, in August."),
            dict(year="2008", title="The reign ends",
                 desc="Loses to Ric Flair at the Royal Rumble, works the WrestleMania XXIV ladder "
                      "match, and loses the US title to Hardy on April 27 after 343 days."),
            dict(year="2009", title="Second US title",
                 desc="Beats Shelton Benjamin on the 500th SmackDown and loses to Kofi Kingston on "
                      "Raw on June 1."),
            dict(year="2010", title="Released",
                 desc="Mentors Percy Watson on NXT season 2, works his third Mania ladder match, "
                      "and is released on December 2."),
            dict(year="2011", title="First IWGP Intercontinental Champion",
                 desc="Debuts in NJPW on February 20 and wins the new title from Toru Yano on May "
                      "15. Masato Tanaka takes it on October 10."),
            dict(year="2013", title="Leaves New Japan",
                 desc="Announces his NJPW exit on February 26."),
            dict(year="2014", title="TNA's investor",
                 desc="Returns to TNA on January 30, wins Lethal Lockdown on March 9, and turns heel "
                      "on May 8."),
            dict(year="2015", title="Beat Down Clan",
                 desc="Forms the group in January and leaves TNA on July 17."),
            dict(year="2020", title="WWE return and The Hurt Business",
                 desc="Enters the Royal Rumble at No. 12, reopens the VIP Lounge on February 10, and "
                      "builds The Hurt Business around Bobby Lashley. Wins a jiu-jitsu world title "
                      "at the IBJJF Masters Worlds in December."),
            dict(year="2021", title="Lashley's WWE title",
                 desc="Manages Lashley to the WWE Championship. Breaks a rib on September 13."),
            dict(year="2022", title="Turns on Lashley",
                 desc="Sides with Omos on April 4. His last televised match before AEW comes in "
                      "July."),
            dict(year="2024", title="WWE exit, AEW debut",
                 desc="Earns a jiu-jitsu black belt in April, leaves WWE when his contract expires "
                      "on August 16, and debuts in AEW at Grand Slam on September 25."),
            dict(year="2025", title="The Hurt Syndicate",
                 desc="Wrestles his first AEW match on January 15, manages the 214-day tag title "
                      "reign, beats The Demand at WrestleDream, and loses a trios title match to "
                      "The Opps on October 22."),
            dict(year="2026", title="Manager only",
                 desc="Says his contract runs through age 57 and his final match is coming soon. "
                      "Misses All In on August 30 over a visa issue. Active on Collision in October."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Matt Hardy",
                 desc="Partner and rival at once. They won the tag titles together in August 2007 "
                      "while feuding, and Hardy ended the 343-day US title reign at Backlash 2008."),
            dict(name="Kane",
                 desc="The 2006 feud that ended in an Inferno match at Armageddon, which gave MVP "
                      "storyline burns."),
            dict(name="Ric Flair",
                 desc="MVP beat him at Vengeance in June 2007 in his first US title defense. Flair "
                      "won their singles match at the 2008 Royal Rumble."),
            dict(name="The Miz",
                 desc="Took the tag titles from MVP and Hardy with John Morrison in 2007, then beat "
                      "MVP for the US title at the 2010 Royal Rumble and Elimination Chamber."),
            dict(name="Kofi Kingston",
                 desc="Ended MVP's second US title reign on Raw on June 1, 2009."),
            dict(name="Drew McIntyre",
                 desc="The guest when the VIP Lounge returned on February 10, 2020. McIntyre turned "
                      "down MVP's offer to manage him, and MVP turned heel."),
            dict(name="Apollo Crews",
                 desc="The 2020 US title feud. MVP carried his own version of the belt, and Crews "
                      "beat him on Raw and again at SummerSlam."),
            dict(name="The Demand",
                 desc="Ricochet's AEW group. They beat the Hurt Syndicate at All Out 2025, then lost "
                      "a Street Fight and a tornado trios match at WrestleDream."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A film cameo, three singles, a TEDx stage and a run of WWE games.",
        rows=[
            dict(when="2010", title="MacGruber", kind="Film",
                 desc="A cameo alongside Chris Jericho, Big Show, Kane, Mark Henry and The Great Khali."),
            dict(when="2010", title="NXT, season 2", kind="TV",
                 desc="Pro to Percy Watson, who finished fifth."),
            dict(when="2011&ndash;14", title="Music releases", kind="Music",
                 desc="Holla to da World with Dwayne Swayze (2011), Tokyo (2013) and Return of the "
                      "Ronin (2014), his TNA entrance theme."),
            dict(when="2019", title="TEDx talk", kind="Talk",
                 desc="He spoke about his own past and about recidivism in the United States."),
            dict(when="2026", title="Marking Out with MVP & Dwayne Swayze", kind="Podcast",
                 desc="His podcast. He discussed his AEW contract and final match on it in August "
                      "2026. He earlier hosted a show on MLW Radio."),
            dict(when="2007&ndash;", title="WWE games", kind="Game",
                 desc="Playable in WWE SmackDown vs. Raw 2008 through 2011 and WWE 2K22, and in "
                      "WWE 2K23 and 2K24."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports, stated exactly.",
        stats=[
            ("343", "Day US reign"),
            ("1st", "IWGP IC Champion"),
            ("BJJ", "Black belt, 2024"),
        ],
        rows=[
            dict(name="A 343-day United States Championship reign",
                 sub="May 20, 2007 to April 27, 2008. The longest in SmackDown history and, when "
                     "it ended, the longest of the WWE era. Third in the title's history at the "
                     "time; Dean Ambrose passed the WWE-era mark in 2014."),
            dict(name="The first IWGP Intercontinental Champion",
                 sub="Won the tournament final over Toru Yano in Philadelphia on May 15, 2011."),
            dict(name="Three WrestleMania Money in the Bank ladder matches",
                 sub="WrestleMania XXIV, 25 and XXVI. Punk won the first two, Jack Swagger the third."),
            dict(name="Wrestling Observer awards",
                 sub="Most Improved Wrestler of 2007 (also named by The Baltimore Sun) and Most "
                     "Underrated of 2008."),
            dict(name="Comeback Wrestler of the Year, 2020",
                 sub="Named by Pro Wrestling Illustrated and CBS Sports. Ranked No. 23 in the PWI "
                     "500 in 2008."),
            dict(name="Brazilian jiu-jitsu black belt",
                 sub="Gold at the December 2020 IBJJF Masters Worlds, promoted to brown belt on the "
                     "spot, and awarded his black belt in April 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Montel_Vontavious_Porter"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/mvp"),
        dict(k="Wikipedia", v="The Hurt Syndicate", href="https://en.wikipedia.org/wiki/The_Hurt_Syndicate"),
        dict(k="Wikipedia", v="IWGP Intercontinental title history",
             href="https://en.wikipedia.org/wiki/IWGP_Intercontinental_Championship"),
        dict(k="WWE.com", v="Raw, February 10, 2020: the VIP Lounge returns",
             href="https://wwe.com/amp/shows/raw/wwe-raw-feb-10-2020/article/mvp-drew-mcintyre-vip-lounge"),
        dict(k="Fightful", v="MVP on his AEW contract and final match, August 30, 2026",
             href="https://www.fightful.com/wrestling/mvp-reveals-current-aew-contract-takes-him-through-57-years-old/"),
        dict(k="PWTorch", v="Collision results, October 31, 2026",
             href="https://www.pwtorch.com/site/2026/10/31/aew-collision-results-10-31-the-cut-vs-the-conglomeration-triangle-of-madness-defend-stardom-titles-hurt-syndicate-takeshita-speedball-and-dragunov-in-action/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/mvp.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is MVP still wrestling in 2026?",
            a="He is still with AEW, but as a manager. In August 2026 he told Fightful he no longer "
              "takes match bookings and expects his final match <b>probably in 2027</b>. His most "
              "recent documented match was an AEW trios title loss on October 22, 2025. As of "
              "November 9, 2026 he manages The Hurt Syndicate, and he was in the corner on the "
              "October 31, 2026 Collision.",
            q_ld="Is MVP still wrestling in 2026?",
            a_ld="As of November 9, 2026, MVP is under contract with AEW and manages The Hurt "
                 "Syndicate, but he said in August 2026 that he no longer takes match bookings and "
                 "expects his final match probably in 2027. His most recent documented match was an "
                 "AEW World Trios Championship loss to The Opps on October 22, 2025."),
        dict(
            q="Was MVP's US title reign a record?",
            a="Partly. He held the United States Championship for <b>343 days</b>, from May 20, "
              "2007 to April 27, 2008. Wikipedia calls it the longest reign in SmackDown history "
              "and, at the time, the longest of the WWE era. It ranked third in the title's full "
              "history, and Dean Ambrose passed the WWE-era mark in 2014.",
            q_ld="Was MVP's United States Championship reign a record?",
            a_ld="MVP held the WWE United States Championship for 343 days, from May 20, 2007 to "
                 "April 27, 2008. It was the longest reign in SmackDown history and, at the time, "
                 "the longest of the WWE era, but it ranked third in the title's full history, and "
                 "Dean Ambrose broke the WWE-era record in 2014."),
        dict(
            q="Who did MVP win the tag titles with?",
            a="<b>Matt Hardy</b>, his storyline rival. They beat Deuce 'n Domino for the WWE Tag "
              "Team Championship on SmackDown on August 31, 2007 and lost it to John Morrison and "
              "The Miz on November 16, 2007.",
            q_ld="Who did MVP win the WWE Tag Team Championship with?",
            a_ld="MVP won the WWE Tag Team Championship with Matt Hardy on SmackDown on August 31, "
                 "2007 by beating Deuce 'n Domino. They lost the titles to John Morrison and The Miz "
                 "on November 16, 2007."),
        dict(
            q="Was MVP the first IWGP Intercontinental Champion?",
            a="Yes. He beat Toru Yano in the tournament final at New Japan's Invasion Tour show in "
              "Philadelphia on <b>May 15, 2011</b>. He held the title 148 days and lost it to Masato "
              "Tanaka at Destruction '11 in Tokyo on October 10, 2011.",
            q_ld="Was MVP the first IWGP Intercontinental Champion?",
            a_ld="Yes. MVP became the inaugural IWGP Intercontinental Champion on May 15, 2011 in "
                 "Philadelphia, beating Toru Yano in the tournament final. He held the title for 148 "
                 "days before losing it to Masato Tanaka on October 10, 2011."),
        dict(
            q="What was The Hurt Business?",
            a="MVP's WWE stable. He and Bobby Lashley allied in June 2020, Shelton Benjamin's "
              "arrival in July gave the group its name, and Cedric Alexander joined in September. "
              "Lashley won the US title in 2020 and the WWE Championship in 2021 with MVP as his "
              "mouthpiece.",
            q_ld="What was The Hurt Business?",
            a_ld="The Hurt Business was a WWE stable led by MVP, formed in mid-2020 with Bobby "
                 "Lashley and Shelton Benjamin and later Cedric Alexander. Lashley won the United "
                 "States Championship in 2020 and the WWE Championship in 2021 as part of the group."),
        dict(
            q="Who is in The Hurt Syndicate?",
            a="MVP, Bobby Lashley and Shelton Benjamin. MVP debuted in AEW on September 25, 2024 "
              "and the group took the name when Lashley arrived on October 30. MJF was a member "
              "from May 2025 until he was voted out on August 6, 2025. Lashley and Benjamin held "
              "the AEW World Tag Team Championship for 214 days in 2025.",
            q_ld="Who is in The Hurt Syndicate?",
            a_ld="The Hurt Syndicate is MVP, Bobby Lashley and Shelton Benjamin in AEW. It formed in "
                 "late 2024, briefly included MJF from May to August 2025, and Lashley and Benjamin "
                 "held the AEW World Tag Team Championship for 214 days in 2025."),
        dict(
            q="What is the VIP Lounge?",
            a="MVP's talk-show segment. It returned on Raw on <b>February 10, 2020</b> with Drew "
              "McIntyre as guest. McIntyre turned down MVP's offer to manage him, and MVP turned "
              "heel, which set up the managerial role that produced The Hurt Business.",
            q_ld="What is MVP's VIP Lounge?",
            a_ld="The VIP Lounge is MVP's in-ring talk-show segment. It returned on WWE Raw on "
                 "February 10, 2020 with Drew McIntyre as guest; McIntyre rejected MVP's offer to "
                 "manage him and MVP turned heel."),
        dict(
            q="Did MVP wrestle in TNA?",
            a="Yes, in three stints. He had a few matches in 2003 and 2004, returned on January 30, "
              "2014 as a storyline investor, led Team MVP to a Lethal Lockdown win over Team Dixie "
              "on March 9, 2014, formed the Beat Down Clan in 2015, and left on July 17, 2015. He "
              "appeared again at Operation Override in 2019.",
            q_ld="Did MVP wrestle in TNA?",
            a_ld="Yes. MVP had sporadic TNA matches in 2003 and 2004, returned in January 2014 as a "
                 "storyline investor, won the Lethal Lockdown match at Lockdown on March 9, 2014, "
                 "formed the Beat Down Clan in 2015 and left TNA on July 17, 2015."),
        dict(
            q="What is MVP's real name?",
            a="Wikipedia gives his birth name as Alvin Antonio Burke Jr. and also lists the name "
              "<b>Hassan Hamid Assad</b>. MVP stands for Montel Vontavious Porter, the character "
              "WWE built in 2005. He wrestled as Antonio Banks before that.",
            q_ld="What is MVP's real name?",
            a_ld="MVP was born Alvin Antonio Burke Jr. and also uses the name Hassan Hamid Assad, "
                 "according to Wikipedia. MVP stands for Montel Vontavious Porter; he wrestled as "
                 "Antonio Banks on the independent circuit before WWE."),
        dict(
            q="Why was MVP never a world champion?",
            a="He never held a major world title. MVP has said in interviews that he believes his "
              "felony conviction made WWE hesitant to put the top title on him. His biggest singles "
              "titles are two WWE US Championships and the first IWGP Intercontinental title.",
            q_ld="Why was MVP never a world champion?",
            a_ld="MVP never held a major world championship. He has said in interviews that he "
                 "believes his felony conviction made WWE hesitant to make him world champion. His "
                 "biggest singles titles are two WWE United States Championships and the inaugural "
                 "IWGP Intercontinental Championship."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Ring name", value="MVP", sub="Montel Vontavious Porter"),
        dict(label="Real name", value="Hassan Hamid Assad", sub="born Alvin Antonio Burke Jr. &middot; Wikipedia"),
        dict(label="Born", value="October 28, 1973", sub="Liberty City, Miami, Florida &middot; age 53"),
        dict(label="Billed from", value="Miami, Florida"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; WWE.com billing"),
        dict(label="Weight", value="259 lb", sub="117 kg &middot; WWE.com billing"),
        dict(label="Trained by", value="Soulman Alex G &middot; Norman Smiley"),
        dict(label="Debut", value="2002", sub="as Antonio Banks &middot; WWE TV August 4, 2006"),
        dict(label="Last match", value="October 22, 2025",
             sub="L, trios title match vs The Opps, AEW Dynamite &middot; most recent documented"),
        dict(label="Moves", value="Playmaker &middot; Play of the Day",
             sub="Ballin' Elbow &middot; WWE.com"),
        dict(label="Best reign", value="343 days", sub="WWE US Championship, 2007&ndash;2008"),
        dict(label="Contract", value="AEW, through age 57", sub="per MVP to Fightful, August 2026"),
        dict(label="Also known as", value="Antonio Banks &middot; Captain"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-10-28",
    bornplace="Miami, Florida, USA",
    nationality="United States",
    height_cm=191,
    weight_kg=117,
    ld=dict(
        alternateName=["Montel Vontavious Porter", "Hassan Hamid Assad", "Alvin Antonio Burke Jr.",
                       "Antonio Banks"],
        award=["WWE United States Championship (2 reigns, 2007-2009)",
               "WWE Tag Team Championship (1 reign, with Matt Hardy, 2007)",
               "IWGP Intercontinental Championship (inaugural champion, 2011)",
               "CCW Heavyweight Championship (2005)",
               "Slammy Award, Trash Talker of the Year (2020)",
               "Wrestling Observer Newsletter Most Improved Wrestler (2007)",
               "Pro Wrestling Illustrated Comeback of the Year (2020)"],
        knowsAbout=["Professional wrestling", "Brazilian jiu-jitsu", "WWE",
                    "New Japan Pro-Wrestling", "TNA Wrestling", "All Elite Wrestling"],
        description="MVP (Montel Vontavious Porter) is an American professional wrestler and "
                    "manager. He is a two-time WWE United States Champion whose first reign lasted "
                    "343 days, a former WWE Tag Team Champion with Matt Hardy, and the first IWGP "
                    "Intercontinental Champion. He led The Hurt Business in WWE and, as of November "
                    "2026, manages The Hurt Syndicate in AEW.",
        sameAs=["https://en.wikipedia.org/wiki/Montel_Vontavious_Porter",
                "https://www.wwe.com/superstars/mvp"],
    ),
)
