# -*- coding: utf-8 -*-
"""Kofi Kingston - dossier data.

Compiled November 9, 2026, FROM data/kofi-kingston.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest. Status was
searched, not recalled: as of 2026-11-09 he wrestles in AEW as "Kofi", one half
of The New Level with Austin Creed (Xavier Woods), aligned with Swerve
Strickland. The trio held the AEW World Trios Championship from All In London
(August 30, 2026) to WrestleDream (October 17, 2026) and face Hangman Page,
Bandido and Brody King in a Texas Death match at Full Gear.

Sections and deliberate omissions:
  * Slot 5 is "factions": The New Day (linked to /tag-teams/the-new-day/ in the
    overview prose), Air Boom, the R-Truth team, and The New Level.
  * Slot 10 is "feats": Triple Crown, Grand Slam, the 483-day reign, the team
    reign records, the Rumble saves.
  * Signature section ships with dashes, not stars: no Wrestling Observer
    rating was verified for any of these matches.
  * Walk-out band: the AEW theme, A$AP Ferg's "New Level", per Wikipedia's New
    Day article (single source, flagged in the .md). Links only, no Spotify id.
    His WWE theme credits were not verified, so there is no lineage.
  * No x_url / ig_url: WWE.com lists @TrueKofi, but a September 2026 report
    says he changed his social name after the AEW debut. Omitted, not guessed.
  * No career win-loss total: none verified. record.total is the row count.
  * Tag title count "16" is Wikipedia's figure. The rule that adds up to it is
    printed in the titles lead and the .md.
  * Not printed: Full Gear 2026 date, Air Boom loss date, the SummerSlam 2008 IC
    opponent, the CM Punk tag loss date (sources conflict).
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- WWE, early singles run (2008-2013)
    dict(result="W", date="2008-01-22", promo="WWE", landmark=True,
         event="ECW (Charlottesville, Va.)", opponent="David Owen",
         stip="Singles. WWE debut on the ECW brand", title=""),
    dict(result="L", date="2008-03-30", promo="WWE", type="tag",
         event="WrestleMania XXIV", opponent="The battle royal field",
         stip="24-man battle royal; eliminated by Mark Henry", title=""),
    dict(result="W", date="2008-06-29", promo="WWE", landmark=True,
         event="Night of Champions", opponent="Chris Jericho",
         stip="Singles. First championship in WWE", title="WWE Intercontinental Championship"),
    dict(result="W", date="2008-10-26", promo="WWE", type="tag",
         event="Cyber Sunday", opponent_html=True,
         opponent='<a class="opp-link" href="/wrestlers/cody-rhodes/">Cody Rhodes</a> &amp; Ted DiBiase Jr.',
         stip="Tag, with CM Punk", title="World Tag Team Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="CM Punk, Christian, Shelton Benjamin, MVP, Mark Henry & Finlay",
         stip="Money in the Bank ladder match. Punk won", title=""),
    dict(result="W", date="2009-06-01", promo="WWE",
         event="Raw", opponent="MVP",
         stip="Singles. First United States title", title="WWE United States Championship"),
    dict(result="L", date="2009-10-05", promo="WWE",
         event="Raw", opponent="The Miz",
         stip="Singles. Ended a 126-day reign", title="WWE United States Championship"),
    dict(result="W", date="2009-11-22", promo="WWE", type="tag", landmark=True,
         event="Survivor Series", opponent="Team Orton",
         stip="5-on-5 elimination. Sole survivor; eliminated Randy Orton", title=""),
    dict(result="L", date="2009-12-13", promo="WWE",
         event="TLC", opponent="Randy Orton",
         stip="Singles", title=""),
    dict(result="L", date="2010-01-11", promo="WWE",
         event="Raw", opponent="Randy Orton & John Cena",
         stip="Triple threat. Orton won", title=""),
    dict(result="L", date="2010-02-21", promo="WWE", type="tag",
         event="Elimination Chamber", opponent_html=True,
         opponent='<a class="opp-link" href="/wrestlers/john-cena/">John Cena</a>, Sheamus, Randy Orton, Triple H &amp; Ted DiBiase Jr.',
         stip="Elimination Chamber; eliminated by Sheamus", title="WWE Championship"),
    dict(result="L", date="2010-03-28", promo="WWE", type="tag",
         event="WrestleMania XXVI", opponent="The ladder field",
         stip="Money in the Bank ladder match. Jack Swagger won", title=""),
    dict(result="W", date="2010-05-23", promo="WWE",
         event="Over the Limit", opponent="Drew McIntyre",
         stip="Singles. Second IC reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2010-07-28", promo="WWE",
         event="SmackDown (aired Aug. 6)", opponent="Dolph Ziggler",
         stip="Singles", title="WWE Intercontinental Championship"),
    dict(result="W", date="2011-01-04", promo="WWE",
         event="SmackDown (aired Jan. 7)", opponent="Dolph Ziggler",
         stip="Singles. Third IC reign", title="WWE Intercontinental Championship"),
    dict(result="W", date="2011-04-03", promo="WWE", type="tag",
         event="WrestleMania XXVII", opponent="The Corre",
         stip="Eight-man tag, with Big Show, Kane & Santino Marella", title=""),
    dict(result="W", date="2011-05-01", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Sheamus",
         stip="Tables match. Second US title", title="WWE United States Championship"),
    dict(result="L", date="2011-06-19", promo="WWE",
         event="Capitol Punishment", opponent="Dolph Ziggler",
         stip="Singles", title="WWE United States Championship"),
    dict(result="W", date="2011-08-22", promo="WWE", type="tag",
         event="Raw", opponent="David Otunga & Michael McGillicutty",
         stip="Tag, with Evan Bourne as Air Boom", title="WWE Tag Team Championship"),
    dict(result="L", date="2012-01-29", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2012 Rumble field",
         stip="Walked on his hands to the steps to stay in", title=""),
    dict(result="L", date="2012-02-19", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="CM Punk, Chris Jericho, Dolph Ziggler, R-Truth & The Miz",
         stip="Elimination Chamber; eliminated by Jericho", title="WWE Championship"),
    dict(result="W", date="2012-04-30", promo="WWE", type="tag",
         event="Raw SuperShow", opponent="Primo & Epico",
         stip="Tag, with R-Truth", title="WWE Tag Team Championship"),
    dict(result="L", date="2012-09-16", promo="WWE", type="tag",
         event="Night of Champions", opponent="Kane & Daniel Bryan",
         stip="Tag, with R-Truth; Kane pinned Kingston", title="WWE Tag Team Championship"),
    dict(result="W", date="2012-10-17", promo="WWE",
         event="Main Event", opponent="The Miz",
         stip="Singles. Fourth IC reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2012-12-31", promo="WWE",
         event="Raw", opponent="Wade Barrett",
         stip="Singles. Ended a 74-day reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2013-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2013 Rumble field",
         stip="Rode Tensai's back and JBL's chair to stay in; eliminated by Cody Rhodes", title=""),
    dict(result="W", date="2013-04-15", promo="WWE",
         event="Raw", opponent="Antonio Cesaro",
         stip="Singles. Third US title", title="WWE United States Championship"),
    dict(result="L", date="2013-05-19", promo="WWE",
         event="Extreme Rules", opponent="Dean Ambrose",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2014-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2014 Rumble field",
         stip="Leapt from the barricade back to the apron; eliminated by Roman Reigns", title=""),
    # ---- The New Day (2014-2025)
    dict(result="W", date="2015-04-26", promo="WWE", type="tag", landmark=True,
         event="Extreme Rules", opponent="Tyson Kidd & Cesaro",
         stip="Tag, with Big E. The New Day's first title", title="WWE Tag Team Championship"),
    dict(result="L", date="2015-06-14", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The Prime Time Players",
         stip="Tag", title="WWE Tag Team Championship"),
    dict(result="W", date="2015-08-23", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="Los Matadores, The Lucha Dragons & The Prime Time Players",
         stip="Fatal four-way. Starts the 483-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2016-12-18", promo="WWE", type="tag", landmark=True,
         event="Roadblock: End of the Line", opponent="Cesaro & Sheamus",
         stip="Tag. Ended the record 483-day reign", title="Raw Tag Team Championship"),
    dict(result="L", date="2017-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2017 Rumble field",
         stip="Hung on to the ring post after Baron Corbin tried to put him out", title=""),
    dict(result="W", date="2017-09-12", promo="WWE", type="tag",
         event="SmackDown", opponent="The Usos",
         stip="Sin City Street Fight", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2018-10-16", promo="WWE", type="tag",
         event="SmackDown 1000", opponent="Cesaro & Sheamus",
         stip="Tag", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-04-07", promo="WWE", landmark=True,
         event="WrestleMania 35", opponent="Daniel Bryan",
         stip="Singles. KofiMania: first African-born world champion in WWE",
         title="WWE Championship"),
    dict(result="L", date="2019-10-04", promo="WWE", landmark=True,
         event="SmackDown (20th anniversary, first on Fox)", opponent="Brock Lesnar",
         stip="Singles. About 10 seconds; ended a 180-day reign", title="WWE Championship"),
    dict(result="W", date="2019-11-08", promo="WWE", type="tag",
         event="SmackDown", opponent="The Revival",
         stip="Tag, with Big E", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-02-27", promo="WWE", type="tag",
         event="Super ShowDown", opponent="The Miz & John Morrison",
         stip="Tag. Ended a 111-day reign", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-07-19", promo="WWE", type="tag",
         event="The Horror Show at Extreme Rules", opponent="Cesaro & Shinsuke Nakamura",
         stip="Tables match, with Big E", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2020-10-09", promo="WWE", type="tag",
         event="SmackDown", opponent="Cesaro & Shinsuke Nakamura",
         stip="Tag, with Xavier Woods. Seventh SmackDown reign, a record", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-12-20", promo="WWE", type="tag",
         event="TLC", opponent="The Hurt Business",
         stip="Tag", title="Raw Tag Team Championship"),
    dict(result="L", date="2021-04-10", promo="WWE", type="tag",
         event="WrestleMania 37 Night 1", opponent="AJ Styles & Omos",
         stip="Tag, with Xavier Woods", title="Raw Tag Team Championship"),
    dict(result="L", date="2021-07-18", promo="WWE",
         event="Money in the Bank", opponent="Bobby Lashley",
         stip="Singles", title="WWE Championship"),
    dict(result="W", date="2022-12-10", promo="WWE", type="tag",
         event="NXT Deadline", opponent="Pretty Deadly",
         stip="Tag, with Xavier Woods. Tag Team Triple Crown", title="NXT Tag Team Championship"),
    dict(result="L", date="2023-02-04", promo="WWE", type="tag",
         event="NXT Vengeance Day", opponent="Gallus, Pretty Deadly & Chase University",
         stip="Fatal four-way. Gallus won", title="NXT Tag Team Championship"),
    dict(result="W", date="2025-04-19", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 41 Night 1", opponent="The War Raiders",
         stip="Tag, with Xavier Woods", title="World Tag Team Championship"),
    dict(result="L", date="2025-06-30", promo="WWE", type="tag",
         event="Raw", opponent="Finn Balor & JD McDonagh",
         stip="Tag. Ended a 72-day reign", title="World Tag Team Championship"),
    dict(result="L", date="2026-04-17", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Damian Priest & R-Truth",
         stip="Tag, with Grayson Waller. Last WWE match", title="WWE Tag Team Championship"),
    # ---- AEW (2026)
    dict(result="W", date="2026-08-30", promo="AEW", type="tag", landmark=True,
         event="All In: London, Wembley Stadium", opponent="Trios Roulette Royale field",
         stip="Seven-team royale, 39:03, with Austin Creed & Swerve Strickland. AEW debut",
         title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-02", promo="AEW", type="tag",
         event="Dynamite, Allen, Texas", opponent="The Rascalz",
         stip="Trios. Kofi scored the pin", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-09", promo="AEW", type="tag",
         event="Dynamite", opponent="Orange Cassidy, Kyle O'Reilly & Roderick Strong",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-23", promo="AEW", type="tag",
         event="Dynamite", opponent="The Demand",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="Hangman Adam Page, Bandido & Brody King",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag", landmark=True,
         event="WrestleDream, Orlando", opponent="Hangman Adam Page, Bandido & Brody King",
         stip="Two out of three falls. Ended a 48-day reign", title="AEW World Trios Championship"),
]

_FAQ = [
    ("Is Kofi Kingston still wrestling in 2026?",
     "Yes. He left WWE in May 2026 and has wrestled in AEW since All In London on August 30, "
     "2026, billed simply as <b>Kofi</b>. He teams with Austin Creed, the former Xavier Woods, "
     "as The New Level. As of November 9, 2026 they are set to face Hangman Page, Bandido and "
     "Brody King for the AEW World Trios Championship in a Texas Death match at Full Gear.",
     "Yes. As of November 9, 2026, Kofi Kingston wrestles for AEW under the name Kofi, teaming "
     "with Austin Creed (Xavier Woods) as The New Level alongside Swerve Strickland. The trio "
     "held the AEW World Trios Championship from August 30 to October 17, 2026 and are booked "
     "against Hangman Page, Bandido and Brody King in a Texas Death match at AEW Full Gear."),
    ("Why did Kofi Kingston leave WWE?",
     "The exit was reported on May 2, 2026 as a mutual decision to part ways, per Fightful and "
     "POST Wrestling. Reports said he and Woods turned down a pay cut of more than 50 percent. "
     "That reason comes from reporting, not an official statement. His last WWE match was a tag "
     "loss with Grayson Waller to Damian Priest and R-Truth on the <b>April 17, 2026</b> SmackDown.",
     "Kofi Kingston's departure from WWE was reported on May 2, 2026 as a mutual decision to "
     "part ways. Reports said he and Xavier Woods declined a pay cut of more than 50 percent. His "
     "last WWE match was on the April 17, 2026 SmackDown, a tag loss with Grayson Waller to "
     "Damian Priest and R-Truth."),
    ("What is The New Level in AEW?",
     "It is the AEW name for Kofi and Austin Creed, the two active members of The New Day. They "
     "debuted under it at All In London on August 30, 2026, entering to A$AP Ferg's \"New Level\". "
     "Big E is not part of it. With Swerve Strickland they won the AEW World Trios Championship "
     "that night.",
     "The New Level is the AEW tag team of Kofi (Kofi Kingston) and Austin Creed (Xavier Woods), "
     "formerly The New Day in WWE. They debuted at AEW All In London on August 30, 2026 and won "
     "the AEW World Trios Championship with Swerve Strickland that night."),
    ("When did Kofi Kingston win the WWE Championship?",
     "At WrestleMania 35 on <b>April 7, 2019</b>, at MetLife Stadium, he beat Daniel Bryan. The "
     "run-up was called KofiMania. Wikipedia lists him as the first African-born world champion "
     "in WWE history. He held the title 180 days.",
     "Kofi Kingston won the WWE Championship by beating Daniel Bryan at WrestleMania 35 on April "
     "7, 2019, at MetLife Stadium in New Jersey. The storyline was known as KofiMania. He held "
     "the title for 180 days."),
    ("How did Kofi Kingston lose the WWE Championship?",
     "Brock Lesnar beat him in about 10 seconds on October 4, 2019, the SmackDown 20th "
     "anniversary episode and the show's first night on Fox. Kofi later joked it was 8 seconds. "
     "The reign lasted 180 days.",
     "Kofi Kingston lost the WWE Championship to Brock Lesnar on October 4, 2019, on SmackDown's "
     "20th anniversary episode, its first broadcast on Fox. The match lasted about 10 seconds "
     "and ended his 180-day reign."),
    ("How many tag team titles has Kofi Kingston won?",
     "Wikipedia counts <b>16</b> tag team championships in WWE: one original World Tag Team "
     "title with CM Punk, seven in the WWE, Raw and World Tag Team lineage (with Evan Bourne, "
     "R-Truth and The New Day), seven SmackDown titles and one NXT title. Add the AEW World Trios "
     "Championship from 2026 for his first title outside WWE.",
     "Wikipedia credits Kofi Kingston with 16 tag team championships in WWE: one original World "
     "Tag Team Championship with CM Punk, seven in the WWE, Raw and World Tag Team Championship "
     "lineage, seven SmackDown Tag Team Championships and one NXT Tag Team Championship. He also "
     "won the AEW World Trios Championship in 2026."),
    ("How long was The New Day's longest tag title reign?",
     "<b>483 days</b>, from SummerSlam on August 23, 2015 to Roadblock: End of the Line on "
     "December 18, 2016. It broke Demolition's 478-day record and stood as the longest male tag "
     "reign until The Usos passed it in 2022.",
     "The New Day's longest reign lasted 483 days, from SummerSlam on August 23, 2015 to "
     "December 18, 2016, when they lost to Cesaro and Sheamus. It broke Demolition's 478-day "
     "record and was the longest men's tag team reign in WWE until The Usos passed it in 2022."),
    ("Has Kofi Kingston ever won the Royal Rumble?",
     "No. He is famous for not getting thrown out: walking on his hands in 2012, riding "
     "Tensai's back and JBL's chair in 2013, leaping from the barricade in 2014, and hanging on "
     "to the ring post in 2017. He was eliminated every year.",
     "No. Kofi Kingston never won a Royal Rumble match. He is known for creative saves, "
     "including walking on his hands in 2012, using Tensai and a commentary chair in 2013, "
     "jumping from the barricade in 2014 and clinging to the ring post in 2017."),
    ("Is Kofi Kingston really from Jamaica?",
     "No. He was born in Kumasi, Ghana, on August 14, 1981, and grew up in Massachusetts. He "
     "debuted in 2008 with a Jamaican character and dropped it on Raw on October 19, 2009, after "
     "which WWE billed him from Ghana.",
     "No. Kofi Kingston was born in Kumasi, Ghana, on August 14, 1981, and grew up in "
     "Massachusetts. WWE first presented him with a Jamaican character in 2008, which he dropped "
     "in October 2009, and he has been billed from Ghana since."),
    ("Is Kofi Kingston a Grand Slam champion?",
     "Yes. Per Wikipedia he is WWE's 30th Triple Crown champion and 20th Grand Slam champion, "
     "and the first to hold both the singles Triple Crown and the Tag Team Triple Crown, which "
     "he completed with the NXT Tag Team titles in December 2022.",
     "Yes. Kofi Kingston is WWE's 30th Triple Crown Champion and 20th Grand Slam Champion, and "
     "he was the first wrestler to complete both the singles Triple Crown and the Tag Team "
     "Triple Crown, the latter with the NXT Tag Team Championship in December 2022."),
]

DATA = dict(
    slug="kofi-kingston",
    name="Kofi Kingston",
    realname="Kofi Nahaje Sarkodie-Mensah",
    epithet="KofiMania",
    hook="Record, Titles & The New Day",
    art="kofi-kingston",

    meta_desc=("Kofi Kingston: WrestleMania 35 WWE Champion, 16 WWE tag titles with The New Day "
               "and others, four IC and three US titles, the Royal Rumble saves, and his 2026 move "
               "to AEW as The New Level. Full sourced record."),
    og_desc=("KofiMania, the 483-day New Day reign, the Rumble saves, and a 2026 AEW debut with "
             "Austin Creed as The New Level. Every row sourced."),
    tw_desc="Kofi Kingston: WWE Champion 2019, 16 WWE tag titles, now Kofi of The New Level in AEW.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2006",
    height_imp="6&#8242;0&#8243;",
    weight_lb="212",
    world_titles="1",
    vitals_tagline="KofiMania",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/kofi-kingston"),
        dict(ic="2K", title="WWE 2K", sub="Playable from SmackDown vs. Raw 2009 to 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Champion at WrestleMania 35 &middot; 16 WWE tag titles &middot; The New Day &middot; now The New Level in AEW",
    hero_tag="Kumasi, Ghana &middot; <em>raised in Massachusetts &middot; WWE 2006&ndash;2026, AEW 2026&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, The New Level",
    now_tail=(" &middot; with Austin Creed and Swerve Strickland; trios champions from All In to "
              "WrestleDream, Texas Death rematch set for Full Gear"),
    hstats=[
        dict(value="1",   x=True,  label="World Title"),
        dict(value="16",  x=True,  label="WWE Tag Titles"),
        dict(value="483", x=False, label="Day Tag Reign"),
        dict(value="4",   x=True,  label="Intercontinental Titles"),
    ],
    ghost_link="From a Boston College dorm to WWE Champion at WrestleMania 35",
    vlabel="Est. 2006 &middot; Kumasi, Ghana",
    mono="KK",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Kofi Kingston</b> was born Kofi Nahaje Sarkodie-Mensah in Kumasi, Ghana, on August 14, "
        "1981, and grew up in Massachusetts. He studied communications at Boston College, trained "
        "at Chaotic Wrestling with Killer Kowalski among his teachers, and had his first match on "
        "June 4, 2006. WWE signed him that September. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2008</span>'
        '<span class="pull-cap">WWE debut, January 22, beating David Owen in Charlottesville</span></span>'
        "He debuted on WWE's ECW brand on January 22, 2008 and won the Intercontinental title from "
        "Chris Jericho five months later.",

        "The first decade was a run of midcard gold. He won the Intercontinental Championship four "
        "times and the United States Championship three times between 2008 and 2013, plus tag "
        "titles with CM Punk, Evan Bourne as Air Boom, and R-Truth. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2009</span>'
        '<span class="pull-cap">sole survivor at Survivor Series after eliminating Randy Orton</span></span>'
        "A 2009 feud with Randy Orton peaked when he was the sole survivor at Survivor Series. Per "
        "Wikipedia, a botched finish in January 2010 led Orton to complain, and the push stopped.",

        "Two points need care. First, he is not Jamaican. WWE introduced him with a Jamaican "
        "accent in 2008 and he dropped it on Raw on October 19, 2009, after which he was billed "
        "from Ghana. Second, his tag title count depends on how the belts are grouped. Wikipedia "
        "counts sixteen WWE tag championships: one original World Tag Team title, seven in the "
        "WWE, Raw and World Tag Team lineage, seven SmackDown titles and one NXT title. Some of the "
        "New Day reigns were won by two members and shared with the third under the Freebird Rule.",

        "In November 2014 he formed The New Day with Big E and Xavier Woods. The group turned heel "
        "in April 2015, back to babyface in February 2016, and became the dominant team of the "
        "decade. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">483</span>'
        '<span class="pull-cap">days as tag champions, August 23, 2015 to December 18, 2016</span></span>'
        "Their second reign ran 483 days and broke Demolition's record. They won seven SmackDown "
        "tag titles, a record, and 13 WWE tag reigns as a team. Along the way he became the man "
        "who will not leave the Royal Rumble, walking on his hands in 2012 and leaping from the "
        "barricade in 2014.",

        "In February 2019 Daniel Bryan beat him in the Elimination Chamber, and the run that "
        "followed became known as KofiMania. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">WM 35</span>'
        '<span class="pull-cap">beat Daniel Bryan for the WWE Championship, April 7, 2019</span></span>'
        "At WrestleMania 35 on April 7, 2019 he beat Bryan for the WWE Championship, which "
        "Wikipedia records as the first world title for an African-born wrestler in WWE. He held "
        "it 180 days. Brock Lesnar took it in about 10 seconds on October 4, 2019, the first "
        "SmackDown on Fox.",

        "The last WWE years were tag runs and a turn. He and Woods won the NXT Tag Team titles in "
        "December 2022, which made him the first wrestler with both the singles and tag Triple "
        "Crowns. On December 2, 2024 they kicked Big E out of the group and turned heel. They won "
        "the World Tag Team Championship at WrestleMania 41 on April 19, 2025. His last WWE match "
        "was April 17, 2026, and the exit was reported on May 2 as mutual.",

        "AEW signed both men less than a day before All In London. On August 30, 2026 at Wembley "
        "Stadium, Kofi and Austin Creed debuted as The New Level and won the AEW World Trios "
        "Championship with Swerve Strickland in a 39-minute royale. They held it 48 days and lost "
        "it to Hangman Page, Bandido and Brody King at WrestleDream on October 17. As of November "
        "9, 2026 a Texas Death rematch for the titles is set for Full Gear. The full team history "
        'is on <a href="/tag-teams/the-new-day/">The New Day</a> page.',
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "AEW"],
        promo_labels={"WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("1&times;",  "WWE Championship"),
            ("4&times;",  "Intercontinental"),
            ("3&times;",  "United States"),
            ("16&times;", "WWE tag titles"),
            ("1&times;",  "AEW trios title"),
            ("2026",      "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the 2008 ECW-brand debut to "
              "the WrestleDream trios loss on October 17, 2026. It is a documented subset, not a "
              "career count, and no win&ndash;loss total is printed because none was verified. "
              "NXT rows are filed under WWE. Royal Rumble rows are counted as losses because he "
              "never won one. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Six nights the career turns on. No Wrestling Observer rating was verified for "
                    "any of them, so none is quoted."),
    signature=[
        dict(rating="&mdash;", event="Survivor Series 2009", opponent="Team Orton",
             stip="Sole survivor, eliminating Randy Orton"),
        dict(rating="&mdash;", event="Extreme Rules 2011", opponent="Sheamus",
             stip="Tables match for the United States title"),
        dict(rating="&mdash;", event="SummerSlam 2015", opponent="Los Matadores, The Lucha Dragons & The Prime Time Players",
             stip="The New Day start a 483-day reign"),
        dict(rating="&mdash;", event="SmackDown 2017", opponent="The Usos",
             stip="Sin City Street Fight for the SmackDown tag titles"),
        dict(rating="&mdash;", event="WrestleMania 35", opponent="Daniel Bryan",
             stip="KofiMania ends with the WWE Championship"),
        dict(rating="&mdash;", event="All In London 2026", opponent="The Trios Roulette Royale field",
             stip="AEW debut and the World Trios titles at Wembley"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",   "WWE Championship"),
            ("16",  "WWE tag titles (Wikipedia count)"),
            ("483", "Longest tag reign (days)"),
            ("180", "WWE title reign (days)"),
        ],
        lead=("Twenty-four championships in WWE by Wikipedia's count, plus the AEW World Trios "
              "title. The tag total groups the belts by lineage, as set out in the rows below."),
        rows=[
            dict(ic="W", name="WWE Championship", count="1",
                 sub="April 7, 2019, beat Daniel Bryan at WrestleMania 35 &middot; <b>180 days</b> "
                     "&middot; lost to Brock Lesnar in about 10 seconds on the October 4, 2019 "
                     "SmackDown, the show's first night on Fox"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="4",
                 sub="June 29, 2008, beat Chris Jericho &middot; May 23, 2010, beat Drew McIntyre "
                     "&middot; January 2011, beat Dolph Ziggler &middot; October 17, 2012, beat The "
                     "Miz, lost to Wade Barrett on December 31"),
            dict(ic="US", name="WWE United States Championship", count="3",
                 sub="June 1, 2009, beat MVP, 126 days &middot; May 1, 2011, beat Sheamus in a Tables "
                     "match &middot; April 15, 2013, beat Antonio Cesaro, lost to Dean Ambrose at "
                     "Extreme Rules"),
            dict(ic="TT", name="WWE / Raw / World Tag Team Championship lineage", count="7",
                 sub="With Evan Bourne as Air Boom (August 22, 2011) &middot; with R-Truth (April 30 "
                     "to September 16, 2012) &middot; five with The New Day, including the <b>483-day</b> "
                     "reign from SummerSlam 2015 and the WrestleMania 41 win over The War Raiders "
                     "on April 19, 2025"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="7",
                 sub="All with The New Day, 2017&ndash;2020, a record. One 2019 reign was won by Big E "
                     "and Woods while he held the WWE title and shared under the Freebird Rule"),
            dict(ic="WT", name="World Tag Team Championship (original)", count="1",
                 sub="With CM Punk, won at Cyber Sunday on October 26, 2008 over Cody Rhodes and Ted "
                     "DiBiase Jr."),
            dict(ic="NX", name="NXT Tag Team Championship", count="1",
                 sub="With Xavier Woods, December 10, 2022 at NXT Deadline over Pretty Deadly &middot; "
                     "56 days &middot; completed the Tag Team Triple Crown"),
            dict(ic="A", name="AEW World Trios Championship", count="1",
                 sub="With Austin Creed and Swerve Strickland &middot; won in his AEW debut at All In "
                     "London, August 30, 2026 &middot; <b>48 days</b>, lost to Hangman Page, Bandido "
                     "and Brody King at WrestleDream on October 17, 2026"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four partnerships. One of them lasted more than a decade.",
        cards=[
            dict(era="WWE &middot; 2011&ndash;2012",
                 name="Air Boom",
                 members="Kofi Kingston, Evan Bourne",
                 desc="Two high flyers who won the WWE Tag Team Championship on Raw on August 22, "
                      "2011 from David Otunga and Michael McGillicutty."),
            dict(era="WWE &middot; 2012",
                 name="Kingston and R-Truth",
                 members="Kofi Kingston, R-Truth",
                 desc="Tag champions from April 30, 2012 until Kane and Daniel Bryan beat them at "
                      "Night of Champions in Boston on September 16."),
            dict(era="WWE &middot; 2014&ndash;2026",
                 name="The New Day",
                 members="Kofi Kingston, Big E, Xavier Woods",
                 desc="Debuted November 28, 2014. A record 13 WWE tag reigns as a team, the 483-day "
                      "run, and the momentum behind KofiMania. Kingston and Woods kicked Big E out "
                      "on December 2, 2024."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="The New Level",
                 members="Kofi, Austin Creed; with Swerve Strickland",
                 desc="The New Day's AEW name. Debuted and won the World Trios titles at All In "
                      "London on August 30, 2026, then lost them at WrestleDream on October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three billings and one constant: the high-flyer who keeps landing on his feet.",
        cards=[
            dict(mono="JM", era="WWE &middot; 2008&ndash;2009", name="The Jamaican character",
                 desc="Introduced with a Jamaican accent that Wikipedia ties to Damian Marley's "
                      "Welcome to Jamrock. He dropped it on Raw on October 19, 2009."),
            dict(mono="GH", era="WWE &middot; 2009&ndash;2014", name="Kofi Kingston from Ghana",
                 desc="Billed from Ghana, West Africa, his real birthplace. Four IC titles, three US "
                      "titles and Trouble in Paradise as the finish."),
            dict(mono="ND", era="WWE &middot; 2014&ndash;2026", name="The New Day",
                 desc="Positivity, unicorn horns and Booty-O's. Heel in 2015, beloved by 2016, "
                      "WWE Champion in 2019, and heel again in December 2024."),
            dict(mono="K", era="AEW &middot; 2026&ndash;present", name="Kofi",
                 desc="A single name in AEW, as one half of The New Level with Austin Creed."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Boston College, Chaotic Wrestling, two decades of WWE, and a fresh start in AEW.",
        rows=[
            dict(year="2006", title="First match, WWE deal",
                 desc="Debuts for Chaotic Wrestling on June 4 and signs a WWE developmental contract "
                      "in September."),
            dict(year="2008", title="Debut and first title",
                 desc="Debuts on the ECW brand on January 22, wins the IC title from Chris Jericho on "
                      "June 29, and the World Tag Team title with CM Punk on October 26."),
            dict(year="2009", title="Orton feud",
                 desc="Wins the US title on June 1, drops the Jamaican accent in October, and is sole "
                      "survivor against Team Orton at Survivor Series."),
            dict(year="2010&ndash;11", title="Midcard champion",
                 desc="Two more IC reigns, a US title in a Tables match with Sheamus, and the Air "
                      "Boom tag titles."),
            dict(year="2012", title="The hand walk",
                 desc="Walks on his hands to survive the Royal Rumble, wins the tag titles with "
                      "R-Truth, and takes a fourth IC title."),
            dict(year="2013", title="Third US title",
                 desc="Beats Antonio Cesaro on April 15, loses to Dean Ambrose in May, and has elbow "
                      "surgery."),
            dict(year="2014", title="The New Day",
                 desc="Leaps from the barricade at the Rumble and debuts The New Day with Big E and "
                      "Xavier Woods on November 28."),
            dict(year="2015&ndash;16", title="483 days",
                 desc="Heel turn, first tag title at Extreme Rules, and the record 483-day reign from "
                      "SummerSlam 2015 to December 18, 2016."),
            dict(year="2017&ndash;18", title="SmackDown tag division",
                 desc="Trades the SmackDown titles with The Usos and holds them again until SmackDown "
                      "1000."),
            dict(year="2019", title="KofiMania",
                 desc="Beats Daniel Bryan for the WWE Championship at WrestleMania 35 and loses it to "
                      "Brock Lesnar on October 4."),
            dict(year="2020", title="Record seventh SmackDown title",
                 desc="Loses the titles to Cesaro and Nakamura in a Tables match, wins them back with "
                      "Woods on October 9, then moves to Raw."),
            dict(year="2021", title="Raw tag titles and a title shot",
                 desc="Regains the Raw titles on March 15, loses them at WrestleMania 37, and "
                      "challenges Bobby Lashley at Money in the Bank."),
            dict(year="2022", title="Tag Team Triple Crown",
                 desc="Wins the NXT Tag Team titles with Woods at NXT Deadline on December 10."),
            dict(year="2024", title="Heel turn",
                 desc="Kicks Big E out of The New Day on the December 2 Raw."),
            dict(year="2025", title="WrestleMania 41",
                 desc="Wins the World Tag Team titles from The War Raiders on April 19 and holds them "
                      "until June 30."),
            dict(year="2026", title="WWE exit, AEW debut",
                 desc="Last WWE match April 17, exit reported May 2, AEW debut and trios gold at All "
                      "In London on August 30, title loss at WrestleDream on October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Randy Orton",
                 desc="The 2009 feud that nearly made him. Kingston was sole survivor at Survivor "
                      "Series, Orton won at TLC and in a January 2010 triple threat, and the push "
                      "stopped after a botched finish."),
            dict(name="Dolph Ziggler",
                 desc="They traded the Intercontinental title in 2010 and 2011, and Ziggler took his "
                      "US title at Capitol Punishment. Kingston called him one of his favorite "
                      "opponents."),
            dict(name="Sheamus",
                 desc="Lost the 2011 Tables match to Kingston. With Cesaro, he ended the 483-day "
                      "reign at Roadblock and took the SmackDown titles at SmackDown 1000."),
            dict(name="Daniel Bryan",
                 desc="Beat him in the February 2019 Elimination Chamber. Kingston beat Bryan for the "
                      "WWE Championship at WrestleMania 35 two months later."),
            dict(name="Brock Lesnar",
                 desc="Took the WWE title from him in about 10 seconds on October 4, 2019, and "
                      "eliminated him from the 2020 Royal Rumble."),
            dict(name="Cesaro",
                 desc="On the other side of the New Day's first title win, the Roadblock loss, "
                      "SmackDown 1000 and both 2020 title changes."),
            dict(name="The Usos",
                 desc="The 2017 SmackDown tag series, settled for a time in the Sin City Street Fight "
                      "on September 12."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Kids' TV, a Netflix adventure, a book and every WWE game since 2008.",
        rows=[
            dict(when="2012", title="Kickin' It", kind="TV",
                 desc="Guest role as himself."),
            dict(when="2016", title="Scooby-Doo! and WWE: Curse of the Speed Demon", kind="Film",
                 desc="Voice role."),
            dict(when="2017", title="The Book of Booty", kind="Book",
                 desc="Written with Big E and Xavier Woods."),
            dict(when="2021", title="Escape the Undertaker", kind="Film",
                 desc="Netflix interactive film with The New Day, released October 5, 2021."),
            dict(when="2008&ndash;", title="WWE games", kind="Game",
                 desc="From WWE SmackDown vs. Raw 2009 through WWE 2K26. Cover athlete of WWE All "
                      "Stars (2011)."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records and firsts, each with the source rule that makes it true.",
        stats=[
            ("30th", "Triple Crown champion"),
            ("20th", "Grand Slam champion"),
            ("13",   "WWE tag reigns as a team"),
        ],
        rows=[
            dict(name="First African-born world champion in WWE",
                 sub="WrestleMania 35, April 7, 2019, per Wikipedia. CBS Sports called him the second "
                     "African American WWE Champion."),
            dict(name="First to hold both Triple Crowns",
                 sub="30th singles Triple Crown and third Tag Team Triple Crown, the latter completed "
                     "with the NXT tag titles on December 10, 2022."),
            dict(name="483-day tag reign",
                 sub="August 23, 2015 to December 18, 2016. Broke Demolition's 478 days and was the "
                     "longest men's tag reign until The Usos passed it in 2022."),
            dict(name="Seven SmackDown tag titles",
                 sub="A record, with The New Day, 2017 to 2020. The team's 13 WWE tag reigns are also "
                     "a record."),
            dict(name="The Royal Rumble saves",
                 sub="Hand walk in 2012, Tensai and JBL's chair in 2013, barricade leap in 2014, ring "
                     "post in 2017. The 2012 spot won a Slammy."),
            dict(name="Title won in AEW debut",
                 sub="AEW World Trios Championship at All In London, August 30, 2026."),
        ],
        footnote=("No win-loss total appears here because none is verified. The 16 tag titles and "
                  "24 WWE championships are Wikipedia's counts; the grouping is in the research file."),
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="AEW &middot; August 30, 2026",
        track="New Level",
        artist="A$AP Ferg",
        meta="The New Level's AEW entrance",
        note=("<b>Kofi and Austin Creed walked out at Wembley to A$AP Ferg's New Level</b>, which "
              "also gave the team its AEW name. Wrestling Inc. reported that Big E and Peter "
              "Rosenberg helped with the theme. His WWE-era New Day theme credits were not "
              "verified, so no lineage is listed."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=A%24AP+Ferg+New+Level"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/A%24AP%20Ferg%20New%20Level"),
            dict(svc="Wrestling Inc.", sub="The theme story",
                 href="https://www.wrestlinginc.com/2250802/kofi-austin-creed-wwe-big-e-peter-rosenberg-aew-new-level-theme/"),
        ],
        foot=("Source: Wikipedia's New Day article (single source) and Wrestling Inc. No Spotify id "
              "was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Kofi_Kingston"),
        dict(k="Wikipedia", v="The New Day, title history",
             href="https://en.wikipedia.org/wiki/The_New_Day_(professional_wrestling)"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/kofi-kingston"),
        dict(k="CBS Sports", v="WrestleMania 35 result",
             href="https://www.cbssports.com/wwe/news/wwe-wrestlemania-35-results-kofi-kingston-becomes-second-african-american-to-win-wwe-title"),
        dict(k="POST Wrestling", v="WWE departure, May 2, 2026",
             href="https://www.postwrestling.com/2026/05/02/kofi-kingston-and-xavier-woods-depart-wwe/"),
        dict(k="POST Wrestling", v="All In London 2026, trios title win",
             href="https://www.postwrestling.com/2026/08/30/aew-all-in-london-2026-buy-in-results-the-new-level-win-trios-gold-in-aew-debut-britt-baker-returns-more/"),
        dict(k="Wrestling Inc.", v="Full Gear Texas Death match set, November 2026",
             href="https://www.wrestlinginc.com/2308863/austin-creed-bandido-aew-dynanmite-attack-kofi-swerve-strickland/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/kofi-kingston.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[dict(q=q, a=a, q_ld=q, a_ld=ald) for (q, a, ald) in _FAQ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kofi Nahaje Sarkodie-Mensah"),
        dict(label="Born", value="August 14, 1981", sub="Kumasi, Ghana &middot; age 45"),
        dict(label="Billed from", value="Ghana, West Africa"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; WWE.com billing"),
        dict(label="Weight", value="212 lb", sub="96 kg &middot; WWE.com billing"),
        dict(label="College", value="Boston College", sub="Communications"),
        dict(label="Trained by", value="Chaotic Wrestling", sub="Killer Kowalski, Mike Hollow; then OVW"),
        dict(label="Debut", value="June 4, 2006", sub="Chaotic Wrestling &middot; WWE debut January 22, 2008"),
        dict(label="Last match", value="October 17, 2026",
             sub="L, AEW WrestleDream, Orlando, trios titles"),
        dict(label="Finisher", value="Trouble in Paradise", sub="WWE.com"),
        dict(label="World titles", value="1", sub="WWE Championship, April 7 to October 4, 2019"),
        dict(label="Also known as", value="Kofi &middot; Kofi Nahaje Kingston"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1981-08-14",
    bornplace="Kumasi, Ghana",
    nationality="Ghana",
    alumni="Boston College",
    height_cm=183,
    weight_kg=96,
    ld=dict(
        alternateName=["Kofi Nahaje Sarkodie-Mensah", "Kofi", "Kofi Nahaje Kingston"],
        award=["WWE Championship (1 reign, 2019)",
               "WWE Intercontinental Championship (4 reigns)",
               "WWE United States Championship (3 reigns)",
               "WWE, Raw and World Tag Team Championship lineage (7 reigns)",
               "SmackDown Tag Team Championship (7 reigns, with The New Day)",
               "World Tag Team Championship, original (1 reign, with CM Punk, 2008)",
               "NXT Tag Team Championship (1 reign, with Xavier Woods, 2022)",
               "AEW World Trios Championship (1 reign, with Austin Creed and Swerve Strickland, 2026)",
               "30th WWE Triple Crown Champion and 20th Grand Slam Champion"],
        knowsAbout=["Professional wrestling", "WWE", "All Elite Wrestling", "Tag team wrestling"],
        description="Kofi Kingston is a Ghanaian-born professional wrestler raised in Massachusetts. In WWE he won "
                    "the WWE Championship at WrestleMania 35 in 2019, four Intercontinental and "
                    "three United States titles, and 16 tag team titles, most with The New Day. He "
                    "left WWE in 2026 and, as of November 2026, wrestles for AEW as Kofi in The New "
                    "Level with Austin Creed.",
        sameAs=["https://en.wikipedia.org/wiki/Kofi_Kingston",
                "https://www.wwe.com/superstars/kofi-kingston"],
    ),
)
