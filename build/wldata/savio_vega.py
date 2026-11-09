# -*- coding: utf-8 -*-
"""Savio Vega (Juan Rivera) - dossier data.

Built from data/savio-vega.md (compiled November 9, 2026). Every row carries a
day-precision date from a source listed there. Covers Mid-South's El Corsario,
WWC's TNT, the WWF's Kwang and Savio Vega, the Nation of Domination, Los Boricuas,
IWA Puerto Rico, the WWC return, MLW, and the AAA producer and commentary work.

Status as of 2026-11-09: alive. AAA producer since June 2025, on the AAA English
commentary team since May 23, 2026 (the most recent report found).

Deliberate omissions and corrections:
  * The old page's WWF Tag Team Championship "with Razor Ramon" is gone. No source
    confirms it: the pair drew with Owen Hart and Yokozuna on Raw (July 31, 1995)
    and lost to The Smoking Gunns (January 1, 1996). They never won the belts.
  * The old page said he founded WWC. WWC (Capitol Sports) was founded in 1973 by
    Carlos Colon and Victor Jovica. He co-founded IWA Puerto Rico in 1999 (flagged
    in the .md: one source credits Victor Quinones alone).
  * The old page's King of the Ring 1996 quarterfinal "vs Triple H" was Steve
    Austin (Raw, June 17, 1996). Its In Your House 9 loss to Austin never happened
    (he lost to Justin Bradshaw that night). Its April 14 / Vega Baja birth data is
    replaced by August 10, 1964, Vega Alta. Its 54-47 record and finish percentages
    had no source.
  * No career win-loss total: none is verifiable.
  * No walk-out theme band: the theme title and a stable listening link were not
    verified.
  * No social links: none authenticated.
  * The December 2024 IWA match with John Hawking (billed as his last) has only one
    source and no exact date, so it has no record row.
  * The Survivor Series 1996 opponents named Razor Ramon and Diesel were the 1996
    replacements (Rick Bognar, Glenn Jacobs). The row is written so it does not
    auto-link Scott Hall's or Kevin Nash's pages.
  * No /matches/ page exists for any Savio Vega match, so signature cards stay
    unlinked. No signature card claims a star rating.
"""

ROWS = [
    # ------------------------------------------------------------ before the WWF
    dict(result="W", date="1985-08-14", promo="IND", landmark=True,
         event="Mid-South Wrestling TV (aired August 17)", opponent="Mark Ragin",
         stip="Singles, pro debut as the masked El Corsario, managed by Skandor Akbar", title=""),
    dict(result="W", date="1987-05-02", promo="IND", landmark=True,
         event="WWC (Capitol Sports), Puerto Rico", opponent="Miguel Perez",
         stip="Singles, debut as TNT", title="WWC North American Heavyweight Championship"),
    dict(result="W", date="1990-02-09", promo="IND", landmark=True,
         event="WWC, Puerto Rico", opponent="Leo Burke",
         stip="Singles, his first world title", title="WWC Universal Heavyweight Championship"),
    # ------------------------------------------------------------ WWF: Kwang
    dict(result="L", date="1994-01-22", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble, Providence", opponent="29 others",
         stip="Royal Rumble as Kwang, entrant 6 in place of Ludvig Borga, eliminated by Diesel", title=""),
    dict(result="L", date="1994-04-18", promo="WWF",
         event="Raw", opponent="Bret Hart",
         stip="Singles, as Kwang", title=""),
    dict(result="L", date="1994-05-09", promo="WWF",
         event="Raw", opponent="Razor Ramon",
         stip="King of the Ring qualifier, as Kwang", title=""),
    # ------------------------------------------------------------ WWF: Savio Vega 1995
    dict(result="W", date="1995-05-28", promo="WWF", landmark=True,
         event="Action Zone", opponent="Eli Blu",
         stip="Singles, first match as Savio Vega", title=""),
    dict(result="W", date="1995-06-25", promo="WWF",
         event="Sunday Night Slam", opponent="Irwin R. Schyster",
         stip="King of the Ring qualifier in the injured Razor Ramon's place, 5:01", title=""),
    dict(result="W", date="1995-06-25", promo="WWF",
         event="King of the Ring, Philadelphia", opponent="Yokozuna",
         stip="Tournament quarterfinal, won by countout, 8:24", title=""),
    dict(result="W", date="1995-06-25", promo="WWF",
         event="King of the Ring, Philadelphia", opponent="The Roadie",
         stip="Tournament semifinal, 6:36", title=""),
    dict(result="L", date="1995-06-25", promo="WWF", landmark=True,
         event="King of the Ring, Philadelphia", opponent="Mabel",
         stip="Tournament final, his fourth match of the day, 8:32", title=""),
    dict(result="L", date="1995-07-23", promo="WWF", type="tag",
         event="In Your House 2, Nashville", opponent="Men on a Mission (Mabel & Sir Mo)",
         stip="Tag with Razor Ramon", title=""),
    dict(result="D", date="1995-07-31", promo="WWF", type="tag",
         event="Raw", opponent="Owen Hart & Yokozuna",
         stip="Tag with Razor Ramon, time-limit draw", title="WWF Tag Team Championship"),
    dict(result="W", date="1995-11-19", promo="WWF", type="tag",
         event="Survivor Series, Landover", opponent="The Royals (Mabel, Jerry Lawler, Isaac Yankem, Hunter Hearst Helmsley)",
         stip="4-on-4 elimination with The Undertaker, Fatu and Henry Godwinn, all four survive, 14:21", title=""),
    # ------------------------------------------------------------ 1996: the Austin feud
    dict(result="L", date="1996-01-01", promo="WWF", type="tag",
         event="Raw (Raw Bowl)", opponent="The Smoking Gunns",
         stip="Tag with Razor Ramon", title="WWF Tag Team Championship"),
    dict(result="L", date="1996-01-21", promo="WWF", type="tag",
         event="Royal Rumble, Fresno", opponent="29 others",
         stip="Royal Rumble, entrant 10, eliminated Dory Funk Jr., eliminated by Vader", title=""),
    dict(result="L", date="1996-03-31", promo="WWF", landmark=True,
         event="WrestleMania XII, Anaheim", opponent="Steve Austin",
         stip="Singles, Ted DiBiase in Austin's corner, 10:05. Both men's WrestleMania debut", title=""),
    dict(result="W", date="1996-04-13", promo="WWF", landmark=True,
         event="Superstars", opponent="Steve Austin",
         stip="Singles, masked as The Caribbean Kid, unmasked after the pin", title=""),
    dict(result="W", date="1996-04-28", promo="WWF",
         event="In Your House 7, Omaha (dark match)", opponent="Steve Austin",
         stip="Singles, after the broadcast, 10:38", title=""),
    dict(result="W", date="1996-05-26", promo="WWF",
         event="In Your House 8, Florence (not aired)", opponent="Steve Austin",
         stip="Caribbean Strap match during the power outage, 15:00", title=""),
    dict(result="W", date="1996-05-28", promo="WWF", landmark=True,
         event="In Your House 8: Beware of Dog, North Charleston", opponent="Steve Austin",
         stip="Caribbean Strap match, 21:27. Ted DiBiase must leave the WWF", title=""),
    dict(result="W", date="1996-06-09", promo="WWF",
         event="Superstars", opponent="Marty Jannetty",
         stip="King of the Ring qualifier", title=""),
    dict(result="L", date="1996-06-17", promo="WWF", landmark=True,
         event="Raw", opponent="Steve Austin",
         stip="King of the Ring quarterfinal. Austin wins the tournament six days later", title=""),
    dict(result="L", date="1996-07-21", promo="WWF",
         event="In Your House 9, Vancouver (Free for All)", opponent="Justin Bradshaw",
         stip="Singles, 4:44", title=""),
    dict(result="L", date="1996-08-18", promo="WWF",
         event="SummerSlam, Cleveland", opponent="Owen Hart",
         stip="Singles, Sharpshooter after a shot with Owen's cast, 13:23", title=""),
    dict(result="NC", date="1996-11-17", promo="WWF", type="tag", opponent_html=True,
         event="Survivor Series, Madison Square Garden",
         opponent="Faarooq, Vader, Rick Bognar &amp; Glenn Jacobs (the 1996 Razor and Diesel)",
         stip="4-on-4 with Flash Funk, Jimmy Snuka and Yokozuna, Vega pinned at 8:39, no contest at 9:48",
         title=""),
    # ------------------------------------------------------------ 1997-1998: Nation, Los Boricuas
    dict(result="L", date="1997-01-19", promo="WWF", type="tag",
         event="Royal Rumble, San Antonio", opponent="29 others",
         stip="Royal Rumble, eliminated by Steve Austin after 46 seconds", title=""),
    dict(result="L", date="1997-03-23", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 13, Rosemont", opponent="Ahmed Johnson & Legion of Doom",
         stip="Chicago Street Fight, Nation of Domination with Faarooq and Crush, 10:46", title=""),
    dict(result="W", date="1997-08-03", promo="WWF", type="tag", landmark=True,
         event="SummerSlam, East Rutherford", opponent="Disciples of Apocalypse (Crush, Chainz, 8-Ball, Skull)",
         stip="Eight-man tag, Los Boricuas with Miguel Perez Jr., Jose Estrada Jr. and Jesus Castillo, 9:08",
         title=""),
    dict(result="W", date="1997-09-07", promo="WWF", type="tag", landmark=True,
         event="Ground Zero: In Your House, Louisville", opponent="Faarooq & Crush",
         stip="Triple threat, the three Gang Wars leaders, pinned Crush, 11:37", title=""),
    dict(result="L", date="1997-10-05", promo="WWF", type="tag",
         event="Badd Blood: In Your House, St. Louis", opponent="Disciples of Apocalypse",
         stip="Eight-man tag, Los Boricuas, 9:11", title=""),
    dict(result="L", date="1997-10-27", promo="WWF", type="tag",
         event="Raw", opponent="Legion of Doom",
         stip="Tag with Miguel Perez Jr.", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-01-18", promo="WWF", type="tag",
         event="Royal Rumble, San Jose", opponent="29 others",
         stip="Royal Rumble, entrant 26, eliminated by Steve Austin", title=""),
    dict(result="L", date="1998-02-15", promo="WWF", type="tag", landmark=True,
         event="No Way Out of Texas, Houston",
         opponent="Steve Austin, Owen Hart, Cactus Jack & Chainsaw Charlie",
         stip="Non-sanctioned eight-man main event with Triple H and the New Age Outlaws, 17:37", title=""),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV, Boston", opponent="14 other teams",
         stip="Tag team battle royal with Miguel Perez Jr., first team out", title=""),
    dict(result="W", date="1998-07-06", promo="WWF",
         event="Brawl for All tournament", opponent="Brakkus",
         stip="Shoot boxing bout, first round", title=""),
    dict(result="L", date="1998-08-10", promo="WWF",
         event="Brawl for All tournament", opponent="Darren Drozdov",
         stip="Quarterfinal. An arm injury from the tournament ends his WWF run that month", title=""),
    # ------------------------------------------------------------ Puerto Rico and indies
    dict(result="W", date="2005-11-11", promo="IND",
         event="IWA Puerto Rico", opponent="Carlos Cotto",
         stip="Singles, his second IWA world title", title="IWA World Heavyweight Championship"),
    dict(result="W", date="2013-11-16", promo="IND",
         event="WWC Crossfire, Puerto Rico", opponent="Chris Angel",
         stip="Singles, as TNT, 23 years after his first reign", title="WWC Universal Heavyweight Championship"),
    dict(result="W", date="2014-03-30", promo="IND",
         event="WWC Hora de la Verdad, Puerto Rico", opponent="Apolo",
         stip="Singles, as TNT", title="WWC Puerto Rico Heavyweight Championship"),
    dict(result="L", date="2019-07-25", promo="IND",
         event="MLW Never Say Never, New York City", opponent="Alexander Hammerstone",
         stip="Singles, after Dynasty interference, 7:40", title="MLW National Openweight Championship"),
]

DATA = dict(
    slug="savio-vega",
    name="Savio Vega",
    realname="Juan Rivera",
    epithet="The Pride of Puerto Rico",
    hook="Record & Career",
    art="savio-vega",

    meta_desc=("Savio Vega, Juan Rivera: WWC's TNT, the WWF's Kwang, 1995 King of the Ring "
               "finalist, the strap match that sent Ted DiBiase away from Steve Austin, Los "
               "Boricuas, IWA Puerto Rico co-founder, now with AAA. Sourced record and career."),
    og_desc=("Juan Rivera's whole career on one page: TNT in Puerto Rico, Kwang, Savio Vega and "
             "the 1996 Steve Austin feud, Los Boricuas, IWA Puerto Rico and AAA. Every fact "
             "sourced, and the old page's errors corrected."),
    tw_desc="Savio Vega: TNT, Kwang, the Caribbean Strap match with Steve Austin, Los Boricuas and IWA Puerto Rico.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="5&#8242;11&#8243;",
    weight_lb="260",
    vitals_tagline="El Hombre Dinamita",
    support_note="Read &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/savio-vega"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="TNT &middot; Kwang &middot; Los Boricuas",
    hero_tag=("Born in Vega Alta, Puerto Rico &middot; <em>Mid-South &middot; WWC &middot; WWF "
              "&middot; IWA &middot; MLW &middot; AAA &middot; 1985&ndash;2024</em>"),
    now_label="Now",
    now_bold="AAA producer and English commentator",
    now_tail=(" &middot; joined the AAA on FOX commentary team on May 23, 2026, the most recent "
              "report found &middot; born August 10, 1964"),
    hstats=[
        dict(value="3",    x=True,  label="WWC Universal reigns"),
        dict(value="3",    x=True,  label="IWA World Heavyweight reigns"),
        dict(value="5",    x=True,  label="WWC Television reigns"),
        dict(value="1995", x=False, label="King of the Ring finalist"),
    ],
    ghost_link="From Mid-South in 1985 to the AAA booth in 2026",
    vlabel="Est. 1985 &middot; Vega Alta, Puerto Rico",
    mono="SV",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Juan Rivera</b> has been a masked pirate, a karate heel, a ninja and a gang leader, "
        "and under most of those names he was working for or against Puerto Rico. Born August 10, "
        "1964 in Vega Alta, he debuted for Mid-South Wrestling on August 14, 1985 as the masked El "
        "Corsario. The WWF signed him after a tryout in Miami in 1987 and sent him home to grow. "
        "In WWC he became <b>TNT</b>, a martial artist managed by El Profe, and on February 9, 1990 "
        "he beat Leo Burke for the WWC Universal Heavyweight Championship, the promotion&rsquo;s "
        "world title. He held it three times across his career, along with three Puerto Rico "
        "titles, three Caribbean titles and five Television titles.",

        "The WWF called him up in 1993 and put him under a mask. As <b>Kwang</b>, a ninja managed "
        "by Harvey Wippleman, he debuted on television in the 1994 Royal Rumble. In May 1995 the "
        "mask came off: "
        '<a href="/wrestlers/razor-ramon/">Razor Ramon</a> introduced him at the first In Your '
        "House as his childhood friend, <b>Savio Vega</b>. Six weeks later Savio replaced the "
        "injured Razor in the King of the Ring tournament and won three matches in one day before "
        "Mabel beat him in the final. His big year was 1996, against "
        '<a href="/wrestlers/stone-cold-steve-austin/">Steve Austin</a>. Austin beat him at '
        "WrestleMania XII. Savio answered with a Caribbean Strap match at In Your House 8: Beware "
        "of Dog, won on May 28, 1996 in North Charleston in 21:27, and the stipulation sent Ted "
        "DiBiase out of the WWF. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">21:27</span>'
        '<span class="pull-cap">the Caribbean Strap match that sent Ted DiBiase out of the WWF, May 28, 1996</span></span>'
        "Austin, free of his manager, beat Savio in the King of the Ring quarterfinal on June 17, "
        "won the tournament on June 23, and cut the Austin 3:16 promo.",

        "Three corrections, because the old version of this page got them wrong. Savio Vega never "
        "held a WWF title. He and Razor Ramon challenged for the tag titles twice, a draw with "
        "Owen Hart and Yokozuna on July 31, 1995 and a loss to The Smoking Gunns on January 1, "
        "1996, and lost both. He did not found WWC, which Carlos Col&oacute;n and Victor Jovica "
        "started in 1973. And his 1996 King of the Ring loss was to Austin, not Triple H. The old "
        "page&rsquo;s birth date, its In Your House 9 match with Austin, and its 54&ndash;47 "
        "record had no source and are gone.",

        "In January 1997 he turned on Ahmed Johnson and joined Faarooq&rsquo;s Nation of "
        "Domination. When Faarooq broke the group up that June, Savio started his own: <b>Los "
        "Boricuas</b>, with Miguel P&eacute;rez Jr., Jes&uacute;s Castillo and Jos&eacute; Estrada "
        "Jr. Through 1997 they fought the Nation and the Disciples of Apocalypse in the Gang Wars. "
        "Los Boricuas beat the Disciples at SummerSlam, and at Ground Zero on September 7 Savio "
        "pinned Crush in a triple threat with Faarooq. In February 1998 he teamed with Triple H "
        "and the New Age Outlaws in the No Way Out of Texas main event. An arm injury from the Brawl for All "
        "tournament ended the run, and the WWF released him in August 1998.",

        "Back home, he co-founded <b>IWA Puerto Rico</b> with promoter Victor Qui&ntilde;ones and "
        "Miguel P&eacute;rez Jr. at the end of 1999, ran it on screen as general manager, and won "
        "its world title three times. He worked as a TNA road agent from 2008 to 2009, returned "
        "to WWC in 2013 to win the Universal title twice more, and challenged Alexander Hammerstone "
        "for an MLW title in 2019. WWE brought him back for cameos at Survivor Series 2020 and "
        "Backlash 2023 in San Juan. Since June 2025 he has been a producer for AAA, and on May 23, "
        "2026 he joined its English commentary team.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWF", "IND"],
        promo_labels={"WWF": "WWF", "IND": "Puerto Rico and indies"},
        stats=[
            ("3&times;", "WWC Universal"),
            ("3&times;", "IWA World Heavyweight"),
            ("5&times;", "WWC Television"),
            ("4",        "Matches at KOTR 1995"),
            ("1996",     "Strap match win"),
            ("0",        "WWF titles"),
        ],
        lead=("Forty-one documented bouts, from the 1985 Mid-South debut to the 2019 MLW title "
              "shot. Every WWF pay-per-view match we could verify, the whole 1996 Steve Austin "
              "series including two dark matches, his tag title challenges with Razor Ramon, and "
              "his title wins in Puerto Rico. This is a ledger of highlights, not a career count: no "
              "verified win&ndash;loss total exists, and none is estimated. Filter by promotion "
              "or match type, sort any column, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the WWF run is remembered for. No source gives a verified star "
                    "rating for any of them, so every card shows a dash."),
    signature=[
        dict(rating="&mdash;", event="In Your House 8: Beware of Dog, 1996", opponent="Steve Austin",
             stip="Caribbean Strap match, 21:27, Ted DiBiase leaves the WWF"),
        dict(rating="&mdash;", event="King of the Ring 1995, Philadelphia", opponent="Mabel",
             stip="Tournament final, after wins over IRS, Yokozuna and The Roadie"),
        dict(rating="&mdash;", event="WrestleMania XII, Anaheim", opponent="Steve Austin",
             stip="Both men's WrestleMania debut, 10:05"),
        dict(rating="&mdash;", event="Ground Zero 1997, Louisville", opponent="Faarooq and Crush",
             stip="Triple threat between the three Gang Wars leaders"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "WWC Universal"),
            ("3&times;", "WWC Puerto Rico"),
            ("3&times;", "IWA World Heavyweight"),
            ("0",        "WWF titles"),
        ],
        lead=("Every title came in Puerto Rico or on the independents. In the WWF he challenged "
              "for the tag titles three times and won none. Counts follow his Wikipedia title "
              "list; dates come from the sources in data/savio-vega.md."),
        rows=[
            dict(ic="U", name="WWC Universal Heavyweight Championship", count="3",
                 sub="February 9, 1990 over Leo Burke, his first world title &middot; November 16, "
                     "2013 at Crossfire over Chris Angel &middot; January 19, 2014"),
            dict(ic="P", name="WWC Puerto Rico Heavyweight Championship", count="3",
                 sub="First won February 4, 1989 &middot; the last on March 30, 2014 at Hora de la "
                     "Verdad over Apolo"),
            dict(ic="C", name="WWC Caribbean Heavyweight Championship", count="3",
                 sub="June 18, 1988 &middot; September 17, 1988 &middot; March 4, 1989"),
            dict(ic="T", name="WWC Television Championship", count="5",
                 sub="Between June 17, 1989 and October 26, 1991"),
            dict(ic="N", name="WWC North American Heavyweight Championship", count="1",
                 sub="May 2, 1987, in his debut as TNT, over Miguel P&eacute;rez"),
            dict(ic="W", name="WWC World Tag Team Championship", count="1",
                 sub="With Mr. Pogo, July 11, 1987"),
            dict(ic="I", name="IWA World Heavyweight Championship", count="3",
                 sub="Awarded to himself as the on-screen authority on March 2, 2002 &middot; "
                     "November 11, 2005 over Carlos Cotto &middot; one more reign"),
            dict(ic="G", name="IWA World Tag Team Championship", count="3",
                 sub="Twice with Miguel P&eacute;rez Jr., first in 2002 &middot; once with Invader"),
            dict(ic="H", name="IWA Hardcore Championship", count="1",
                 sub="Over Jes&uacute;s Castillo in 2001, vacated when he could not wrestle "
                     "&middot; sources disagree on June 16 or July 16"),
            dict(ic="O", name="Other promotions", count="10+",
                 sub="AWF Americas Heavyweight (2) &middot; WWA World and Puerto Rico Heavyweight "
                     "&middot; BSP World Heavyweight (2013) &middot; WAR Tag Team in Ecuador with "
                     "Condor Ort&iacute;z &middot; IWA Florida Tag Team with P&eacute;rez (2024) "
                     "&middot; CWA, LWA, NRW, RXW and 3LW heavyweight titles"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups, and the friendship with Razor Ramon that brought him to the WWF as himself.",
        cards=[
            dict(era="Mid-South &middot; 1985", name="Akbar's Army",
                 members="El Corsario, managed by Skandor Akbar",
                 desc="His first act. He debuted as Akbar's newest client, a masked villain, on "
                      "August 14, 1985."),
            dict(era="WWF &middot; 1995&ndash;1996", name="With Razor Ramon",
                 members="Razor Ramon, Savio Vega",
                 desc="On-screen childhood friends. They challenged Owen Hart and Yokozuna and The "
                      "Smoking Gunns for the tag titles and lost both times. They teamed for the "
                      "last time in March 1996."),
            dict(era="WWF &middot; January&ndash;June 1997", name="Nation of Domination",
                 members="Faarooq, Crush, Savio Vega, D'Lo Brown and others",
                 desc="He joined on January 25, 1997 by turning on Ahmed Johnson. Faarooq expelled "
                      "him and Crush when the group broke up that June."),
            dict(era="WWF &middot; 1997&ndash;1998", name="Los Boricuas",
                 members="Savio Vega, Miguel P&eacute;rez Jr., Jes&uacute;s Castillo, Jos&eacute; Estrada Jr.",
                 desc="His own Puerto Rican stable, one of three gangs in the Gang Wars with the "
                      "Nation and the Disciples of Apocalypse. Beat the Disciples at SummerSlam 1997."),
            dict(era="IWA Puerto Rico &middot; 1999&ndash;2010", name="IWA Puerto Rico",
                 members="Co-founded with Victor Qui&ntilde;ones and Miguel P&eacute;rez Jr.",
                 desc="He ran it on screen as general manager and won its world title three times. "
                      "He announced its revival on October 24, 2018."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("Five names. The masks came first, and the name he made famous was given to him by "
              "a storyline about an old friend."),
        cards=[
            dict(mono="EC", era="Mid-South &middot; UWA &middot; 1985", name="El Corsario",
                 desc="A masked pirate in Skandor Akbar's stable in Mid-South, and Corsario I in "
                      "Mexico's UWA."),
            dict(mono="TNT", era="WWC &middot; 1987&ndash;1993 &middot; 2013&ndash;2014", name="TNT",
                 desc="El Hombre Dinamita. A heel martial artist managed by El Profe, and three "
                      "times the WWC Universal Champion. He used the name again on his WWC "
                      "return."),
            dict(mono="K", era="WWF &middot; 1994&ndash;1995", name="Kwang",
                 desc="A masked ninja managed by Harvey Wippleman, with green mist. He came back "
                      "as Kwang one more time, in MLW's Battle Riot III in 2021."),
            dict(mono="CK", era="WWF &middot; April 13, 1996", name="The Caribbean Kid",
                 desc="One night only. He wore a mask in the colors of the Puerto Rican flag, pinned "
                      "Steve Austin on Superstars, and unmasked."),
            dict(mono="SV", era="WWF &middot; 1995&ndash;1999 &middot; since", name="Savio Vega",
                 desc="Introduced by Razor Ramon in May 1995 and billed from the South Bronx. The "
                      "Caribbean Kick, a spinning heel kick, was the finish."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Houston and Mid-South to San Juan, the WWF, IWA and the AAA broadcast booth.",
        rows=[
            dict(year="1985", title="Debut as El Corsario",
                 desc="Beats Mark Ragin in Mid-South on August 14 as Skandor Akbar's masked client."),
            dict(year="1987", title="TNT in WWC",
                 desc="After a WWF tryout in Miami, debuts in Puerto Rico on May 2 and wins the "
                      "North American title. Wins the WWC tag titles with Mr. Pogo on July 11."),
            dict(year="1990", title="Universal Champion",
                 desc="Beats Leo Burke on February 9 for WWC's world title. Tours Japan with All "
                      "Japan, W*ING and New Japan between 1987 and 1993."),
            dict(year="1993", title="Recalled by the WWF",
                 desc="Leaves WWC over booking, works for AWF, and is called up in July."),
            dict(year="1994", title="Kwang",
                 desc="Debuts as a masked ninja in the Royal Rumble on January 22 and loses a King "
                      "of the Ring qualifier to Razor Ramon in May."),
            dict(year="1995", title="Savio Vega",
                 desc="Introduced by Razor Ramon on May 14. Reaches the King of the Ring final on "
                      "June 25 and survives Survivor Series with The Undertaker's team."),
            dict(year="1996", title="The Austin feud",
                 desc="Loses to Steve Austin at WrestleMania XII, beats him as The Caribbean Kid, "
                      "wins the Caribbean Strap match on May 28, and loses to him in the King of "
                      "the Ring quarterfinal."),
            dict(year="1997", title="The Nation, then Los Boricuas",
                 desc="Joins the Nation of Domination in January, is thrown out in June, and leads "
                      "Los Boricuas through the Gang Wars."),
            dict(year="1998", title="Released",
                 desc="Works the No Way Out of Texas main event in February. Hurts his arm in Brawl "
                      "for All and is released in August."),
            dict(year="1999", title="IWA Puerto Rico",
                 desc="Spanish commentary for the WWF in the summer, released in September, and "
                      "co-founds IWA Puerto Rico at the end of the year."),
            dict(year="2002", title="IWA World Champion",
                 desc="Awards himself the IWA World Heavyweight title on March 2 as the on-screen "
                      "authority, and wins its tag titles with Miguel P&eacute;rez Jr."),
            dict(year="2008", title="TNA agent",
                 desc="Becomes a TNA road agent in July and head agent for the Knockouts in January "
                      "2009. Released July 31, 2009."),
            dict(year="2013", title="Back to WWC",
                 desc="Wins the Universal title from Chris Angel on November 16, again on January "
                      "19, 2014, and the Puerto Rico title on March 30, 2014."),
            dict(year="2019", title="MLW",
                 desc="Challenges Alexander Hammerstone for the National Openweight title in New "
                      "York on July 25 and loses after interference."),
            dict(year="2020", title="Survivor Series",
                 desc="Appears at The Undertaker's farewell on November 22."),
            dict(year="2023", title="Backlash in San Juan",
                 desc="Hands Bad Bunny a kendo stick wrapped in the Puerto Rican flag on May 6, "
                      "before his street fight with Damian Priest."),
            dict(year="2025", title="AAA producer",
                 desc="Works backstage at WWE and AAA's Worlds Collide in June and confirms he is "
                      "an agent on the AAA project."),
            dict(year="2026", title="AAA commentary",
                 desc="Joins the AAA English commentary team with Corey Graves and John Bradshaw "
                      "Layfield on May 23."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The man he helped make, the friend who brought him in, and the gangs of 1997.",
        cards=[
            dict(name="Steve Austin",
                 desc="Five singles matches in 1996, three of them Savio wins, plus the masked "
                      "Caribbean Kid pin. The strap match cost Austin his manager, and the King of "
                      "the Ring quarterfinal sent Austin on to 3:16. Austin threw him out of the "
                      "1997 and 1998 Royal Rumbles."),
            dict(name="Razor Ramon",
                 desc="Beat Kwang in a 1994 King of the Ring qualifier, then introduced Savio as his "
                      "childhood friend in 1995. Savio took his place in the 1995 tournament."),
            dict(name="Owen Hart",
                 desc="With Yokozuna, held off Savio and Razor's tag title challenge in 1995. Beat "
                      "Savio at SummerSlam 1996 with the Sharpshooter after a shot from his cast."),
            dict(name="Yokozuna",
                 desc="Lost to Savio by countout in the 1995 King of the Ring quarterfinal. Partners "
                      "at Survivor Series 1996."),
            dict(name="Disciples of Apocalypse",
                 desc="Crush's gang in the 1997 Gang Wars. Los Boricuas won at SummerSlam, lost at "
                      "Badd Blood, and the Observer named it the worst feud of the year."),
            dict(name="Faarooq",
                 desc="Brought Savio into the Nation in January 1997, expelled him in June, and lost "
                      "the three-way between the gang leaders at Ground Zero."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Broadcast",
        lead="Verified entries only.",
        rows=[
            dict(when="1999", title="WWF Spanish commentary", kind="TV",
                 desc="Called Fully Loaded and several episodes of Raw from the Spanish table, and "
                      "worked WWF Super Astros."),
            dict(when="2008", title="Governor of Puerto Rico campaign", kind="Storyline",
                 desc="A mock campaign for governor, run as an IWA storyline."),
            dict(when="2020", title="Survivor Series", kind="TV",
                 desc="On hand for The Undertaker's farewell ceremony on November 22."),
            dict(when="2023", title="Backlash, San Juan", kind="TV",
                 desc="A backstage segment with Bad Bunny and Rey Mysterio on May 6, handing over a "
                      "kendo stick wrapped in the Puerto Rican flag."),
            dict(when="2025", title="AAA producer", kind="Backstage",
                 desc="Producer for AAA from June 2025, including WWE and AAA's Worlds Collide."),
            dict(when="2026", title="AAA on FOX commentary", kind="TV",
                 desc="English color commentator and interpreter from the May 23 show, alongside "
                      "Corey Graves and JBL, replacing Rey Mysterio, who became AAA general manager."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, and the framing the sources support.",
        stats=[
            ("3",  "Wins at KOTR 1995"),
            ("21:27", "Strap match length"),
            ("#49", "PWI 500, 1996"),
        ],
        rows=[
            dict(name="1995 King of the Ring finalist",
                 sub="Replaced the injured Razor Ramon, beat IRS, Yokozuna and The Roadie, and lost "
                     "the final to Mabel on June 25, 1995."),
            dict(name="Sent Ted DiBiase out of the WWF",
                 sub="Won the Caribbean Strap match on May 28, 1996. The stipulation removed Steve "
                     "Austin's manager weeks before Austin 3:16."),
            dict(name="Austin's first WWF singles loss",
                 sub="As The Caribbean Kid on Superstars, April 13, 1996, as Wikipedia records it. "
                     "WWE's own profile frames his wins over Austin differently."),
            dict(name="Survivor Series 1995 survivor",
                 sub="All four members of The Darkside, with The Undertaker, survived on November "
                     "19, 1995."),
            dict(name="Three-time WWC Universal Champion",
                 sub="First in 1990, then twice more in 2013 and 2014, 23 years apart."),
            dict(name="IWA Puerto Rico co-founder",
                 sub="With Victor Qui&ntilde;ones and Miguel P&eacute;rez Jr. at the end of 1999. One "
                     "source credits Qui&ntilde;ones alone."),
        ],
        footnote=("No career win-loss total is published: none can be verified across Mid-South, "
                  "WWC, the WWF, IWA and the independents. The old version of this page showed a "
                  "54-47 record with finish percentages; it had no source and was removed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Savio Vega, full biography", href="https://en.wikipedia.org/wiki/Savio_Vega"),
        dict(k="WWE.com", v="Savio Vega alumni profile", href="https://www.wwe.com/superstars/savio-vega"),
        dict(k="Wikipedia", v="In Your House 8: Beware of Dog", href="https://en.wikipedia.org/wiki/In_Your_House_8:_Beware_of_Dog"),
        dict(k="Wikipedia", v="King of the Ring 1995", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1995)"),
        dict(k="Wikipedia", v="King of the Ring 1996", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1996)"),
        dict(k="Last Word on Sports", v="The Victor Quiñones story, IWA's founding", href="https://lastwordonsports.com/prowrestling/2018/05/13/the-victor-quinones-story/"),
        dict(k="TPWW", v="AAA TV notes, May 23, 2026", href="https://www.tpww.net/2026/05/5-23-aaa-tv-notes-rey-mysterio-revealed-as-official-new-gm-of-aaa-savio-vega-joins-aaa-english-commentary-team-rey-fenix-vs-laredo-kid-for-aaa-world-cruiserweight-title-set-for-noche-de-los-grande/"),
        dict(k="Online World of Wrestling", v="Title history and PPV list", href="https://onlineworldofwrestling.com/profile/savio-vega"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Savio Vega win the WWF Tag Team Championship with Razor Ramon?",
            a="No. They challenged twice and lost both. On Raw on July 31, 1995 they drew with Owen "
              "Hart and Yokozuna and lost the rematch a week later, and on January 1, 1996 they lost "
              "to The Smoking Gunns. Savio never held a WWF title.",
            q_ld="Did Savio Vega and Razor Ramon win the WWF Tag Team Championship?",
            a_ld="No. Savio Vega and Razor Ramon challenged for the WWF Tag Team Championship, drawing "
                 "with Owen Hart and Yokozuna on Raw on July 31, 1995 and losing to The Smoking Gunns "
                 "on January 1, 1996, but never won it. Savio Vega never held a WWF championship."),
        dict(
            q="What happened in the Savio Vega vs Steve Austin strap match?",
            a="Savio won a Caribbean Strap match at In Your House 8: Beware of Dog. A storm knocked out "
              "the power in Florence, South Carolina on May 26, 1996, so the match was run again on "
              "May 28 in North Charleston and aired there, 21:27. Under the stipulation Ted DiBiase, "
              "Austin's manager, had to leave the WWF.",
            q_ld="What happened in the strap match between Savio Vega and Steve Austin?",
            a_ld="Savio Vega defeated Steve Austin in a Caribbean Strap match at WWF In Your House 8: "
                 "Beware of Dog, aired May 28, 1996 from North Charleston, South Carolina, after a "
                 "power outage hit the original May 26 show. Because Vega won, Austin's manager Ted "
                 "DiBiase had to leave the WWF."),
        dict(
            q="Who beat Savio Vega in the 1996 King of the Ring?",
            a="Steve Austin, in the quarterfinal on Raw on June 17, 1996. Savio had qualified by "
              "beating Marty Jannetty on Superstars. Austin went on to win the tournament on June 23 "
              "and cut the Austin 3:16 promo. The old version of this page said Triple H; that was "
              "wrong.",
            q_ld="Who defeated Savio Vega in the 1996 King of the Ring tournament?",
            a_ld="Steve Austin defeated Savio Vega in the 1996 King of the Ring quarterfinal on Raw on "
                 "June 17, 1996. Austin won the tournament on June 23, 1996."),
        dict(
            q="Did Savio Vega win King of the Ring?",
            a="No, but he reached the 1995 final. He took the injured Razor Ramon's place, beat Irwin "
              "R. Schyster to qualify, then beat Yokozuna by countout and The Roadie on June 25, 1995 "
              "in Philadelphia before Mabel beat him in the final.",
            q_ld="Did Savio Vega win the King of the Ring?",
            a_ld="No. Savio Vega reached the final of the 1995 King of the Ring on June 25, 1995, in "
                 "Philadelphia, after beating Irwin R. Schyster, Yokozuna and The Roadie, and lost "
                 "the final to Mabel."),
        dict(
            q="Was Savio Vega Kwang?",
            a="Yes. Juan Rivera wrestled as Kwang, a masked ninja managed by Harvey Wippleman, from "
              "January 1994 to April 1995. Kwang's television debut was the 1994 Royal Rumble. He "
              "became Savio Vega in May 1995.",
            q_ld="Was Savio Vega the same wrestler as Kwang?",
            a_ld="Yes. Juan Rivera wrestled in the WWF as Kwang, a masked ninja, from January 1994 to "
                 "April 1995, debuting on television in the 1994 Royal Rumble, before becoming Savio "
                 "Vega in May 1995."),
        dict(
            q="Who were Los Boricuas?",
            a="Savio's Puerto Rican stable in the WWF in 1997 and 1998: Savio, Miguel P&eacute;rez "
              "Jr., Jes&uacute;s Castillo and Jos&eacute; Estrada Jr. They were one of three gangs in "
              "the Gang Wars with the Nation of Domination and the Disciples of Apocalypse, and beat "
              "the Disciples at SummerSlam 1997.",
            q_ld="Who were the members of Los Boricuas?",
            a_ld="Los Boricuas was a WWF stable from 1997 to 1998 led by Savio Vega with Miguel Perez "
                 "Jr., Jesus Castillo and Jose Estrada Jr. They feuded with the Nation of Domination "
                 "and the Disciples of Apocalypse and beat the Disciples at SummerSlam 1997."),
        dict(
            q="Was Savio Vega in the Nation of Domination?",
            a="Yes, for about five months. He turned on Ahmed Johnson to join Faarooq's Nation on "
              "January 25, 1997, and was on the losing side of the Chicago Street Fight at "
              "WrestleMania 13. Faarooq threw him out when the group broke up in June.",
            q_ld="Was Savio Vega a member of the Nation of Domination?",
            a_ld="Yes. Savio Vega joined the Nation of Domination on January 25, 1997, wrestled for it "
                 "at WrestleMania 13, and was expelled by Faarooq when the group broke up in June "
                 "1997. He then formed Los Boricuas."),
        dict(
            q="Did Savio Vega found IWA Puerto Rico?",
            a="He co-founded it. Victor Qui&ntilde;ones formed IWA Puerto Rico at the end of 1999 "
              "with Savio and Miguel P&eacute;rez Jr., and Savio ran it on screen as general manager. "
              "One history credits Qui&ntilde;ones alone. He did not found WWC, which began in 1973.",
            q_ld="Did Savio Vega found IWA Puerto Rico?",
            a_ld="Savio Vega co-founded IWA Puerto Rico with promoter Victor Quinones and Miguel Perez "
                 "Jr. at the end of 1999 and served as its on-screen general manager, though some "
                 "histories credit Quinones alone. He did not found WWC, which Carlos Colon and Victor "
                 "Jovica founded in 1973."),
        dict(
            q="What titles did Savio Vega win in Puerto Rico?",
            a="In WWC: the Universal Heavyweight title three times, the Puerto Rico and Caribbean "
              "titles three times each, the Television title five times, the North American title, "
              "and the tag titles with Mr. Pogo. In IWA: the world title three times, the tag titles "
              "three times and the Hardcore title once.",
            q_ld="What championships did Savio Vega win in Puerto Rico?",
            a_ld="In WWC, Savio Vega won the Universal Heavyweight Championship three times, the Puerto "
                 "Rico and Caribbean Heavyweight Championships three times each, the Television "
                 "Championship five times, the North American Heavyweight Championship and the World "
                 "Tag Team Championship. In IWA Puerto Rico he won the World Heavyweight Championship "
                 "three times, the World Tag Team Championship three times and the Hardcore "
                 "Championship once."),
        dict(
            q="What is Savio Vega doing in 2026?",
            a="Working for AAA. He has been an AAA producer since June 2025, and on May 23, 2026 he "
              "joined the English commentary team on AAA on FOX with Corey Graves and JBL. That is "
              "the most recent report we found.",
            q_ld="What is Savio Vega doing in 2026?",
            a_ld="As of the most recent report, Savio Vega works for Lucha Libre AAA Worldwide as a "
                 "producer, a role he began in June 2025, and since May 23, 2026 as an English-language "
                 "color commentator alongside Corey Graves and John Bradshaw Layfield."),
        dict(
            q="Who was The Caribbean Kid?",
            a="Savio, for one night. On Superstars on April 13, 1996 he wore a mask in the colors of "
              "the Puerto Rican flag, pinned Steve Austin and unmasked. Wikipedia records it as "
              "Austin's first WWF singles loss.",
            q_ld="Who was The Caribbean Kid in the WWF?",
            a_ld="The Caribbean Kid was Savio Vega under a Puerto Rican flag mask for one appearance on "
                 "WWF Superstars on April 13, 1996, when he pinned Steve Austin and then unmasked."),
        dict(
            q="What is Savio Vega's real name, and where is he from?",
            a="Juan Rivera, born August 10, 1964 in Vega Alta, Puerto Rico. The WWF billed him from "
              "the South Bronx as Razor Ramon's childhood friend. The old version of this page gave "
              "a different birth date and town with no source.",
            q_ld="What is Savio Vega's real name?",
            a_ld="Savio Vega's real name is Juan Rivera. He was born on August 10, 1964, in Vega Alta, "
                 "Puerto Rico, and was billed by the WWF from the South Bronx."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Juan Rivera"),
        dict(label="Born", value="August 10, 1964", sub="Vega Alta, Puerto Rico &middot; age 62"),
        dict(label="Billed from", value="The South Bronx", sub="WWE profile, the Razor Ramon storyline"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm (billed) &middot; one profile lists 6&#8242;0&#8243;"),
        dict(label="Weight", value="260 lb", sub="118 kg (billed)"),
        dict(label="Debut", value="August 14, 1985", sub="Mid-South, as El Corsario, over Mark Ragin"),
        dict(label="Ring names", value="TNT &middot; Kwang &middot; Savio Vega",
             sub="also El Corsario and, for one night, The Caribbean Kid"),
        dict(label="Finisher", value="Caribbean Kick", sub="spinning heel kick &middot; La Painkiller superkick from 2010"),
        dict(label="Managers", value="Skandor Akbar &middot; El Profe &middot; Harvey Wippleman"),
        dict(label="Family", value="Brother Dennis Rivera", sub="also wrestled in IWA"),
        dict(label="Now", value="AAA producer and commentator",
             sub="English commentary from May 23, 2026, the most recent report found"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1964-08-10",
    bornplace="Vega Alta, Puerto Rico",
    nationality="United States",
    height_cm=180,
    weight_kg=118,
    ld=dict(
        alternateName=["Juan Rivera", "TNT", "Kwang", "El Corsario", "The Caribbean Kid"],
        award=["WWC Universal Heavyweight Championship (3 reigns)",
               "WWC Puerto Rico Heavyweight Championship (3 reigns)",
               "WWC Caribbean Heavyweight Championship (3 reigns)",
               "WWC Television Championship (5 reigns)",
               "WWC North American Heavyweight Championship (1 reign)",
               "WWC World Tag Team Championship (1 reign, with Mr. Pogo)",
               "IWA World Heavyweight Championship (3 reigns)",
               "IWA World Tag Team Championship (3 reigns)",
               "IWA Hardcore Championship (1 reign)",
               "WWF King of the Ring finalist (1995)"],
        knowsAbout=["Professional wrestling", "WWF", "World Wrestling Council",
                    "IWA Puerto Rico", "Lucha Libre AAA Worldwide", "Strap match"],
        description="Savio Vega (Juan Rivera) is a Puerto Rican professional wrestler who won the "
                    "WWC Universal Heavyweight Championship as TNT, wrestled in the WWF as Kwang "
                    "and then Savio Vega from 1994 to 1999, reached the 1995 King of the Ring final, "
                    "and beat Steve Austin in a 1996 Caribbean Strap match that removed Ted DiBiase "
                    "from the WWF. He led Los Boricuas, co-founded IWA Puerto Rico in 1999, and since "
                    "2025 has worked for AAA as a producer and, from May 2026, an English commentator.",
        sameAs=["https://en.wikipedia.org/wiki/Savio_Vega",
                "https://www.wwe.com/superstars/savio-vega"],
    ),
)
