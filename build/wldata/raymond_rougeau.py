# -*- coding: utf-8 -*-
"""Raymond Rougeau - dossier data.

Compiled November 30, 2026, FROM data/raymond-rougeau.md (every claim is
sourced there). New page: no old Wrestle Lore page existed to harvest. Team
rows match data/jacques-rougeau.md and keep that file's URLs.

Status was searched, not recalled: Wikipedia says he has been mayor of
Rawdon, Quebec since November 16, 2021 and was re-elected in November 2025.
Fightful and Wrestling Inc. report his July 26, 2026 AEW Redemption
appearance in Montreal with Jacques.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Rougeau match was confirmed.
  * No walk-out band: "All-American Boys" is sourced as a song the brothers
    sang, but no recording link was verified. Covered in media.
  * No finisher, Hall of Fame line, x_url or ig_url: none verified.
  * Rows left out: his February 26, 1986 debut win (opponent not named), the
    December 1988 battle royal and Savage title shot (single source, no
    date), the August 8, 1996 boxing match with Owen Hart (no result), and
    the 2000 Lutte 2000 win over Richard Charland (year only).
  * Slot 5 uses "factions" for the Fabulous Rougeau Brothers; Jacques' page
    is hand-linked in the lead. No team page exists on disk.
  * Slot 10 holds feats, mostly his broadcasting and civic record.
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    dict(result="W", date="1986-08-28", promo="WWF", type="tag", landmark=True,
         event="The Big Event, Toronto", opponent="Greg Valentine & Brutus Beefcake",
         stip="With Jacques, over the Dream Team", title=""),
    dict(result="L", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III, Pontiac Silverdome", opponent="Greg Valentine & Brutus Beefcake",
         stip="With Jacques, 4:03; Dino Bravo jumped on Raymond", title=""),
    dict(result="L", date="1987-08-10", promo="WWF", type="tag", landmark=True,
         event="House show, Montreal Forum", opponent="The Hart Foundation",
         stip="Announced as a title win, then reversed to a DQ over the megaphone",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1988-07-01", promo="WWF", type="tag",
         event="WWF house show", opponent="Demolition",
         stip="With Jacques; Demolition retained", title="WWF Tag Team Championship"),
    dict(result="W", date="1988-07-31", promo="WWF", type="tag",
         event="WrestleFest 1988", opponent="The Killer Bees",
         stip="With Jacques", title=""),
    dict(result="D", date="1988-08-29", promo="WWF", type="tag",
         event="SummerSlam 1988", opponent="The British Bulldogs",
         stip="With Jacques; time-limit draw", title=""),
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series 1988", opponent="Bret Hart",
         stip="10-team elimination; Hart pinned Raymond with a small package", title=""),
    dict(result="W", date="1988-11-26", promo="WWF", type="tag",
         event="Saturday Night's Main Event", opponent="The Young Stallions",
         stip="With Jacques", title=""),
    dict(result="L", date="1989-01-15", promo="WWF", type="tag",
         event="Royal Rumble 1989", opponent="Jim Duggan & The Hart Foundation",
         stip="Six-man with Jacques and Dino Bravo, two out of three falls", title=""),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="The Bushwhackers",
         stip="With Jacques and Jimmy Hart", title=""),
    dict(result="W", date="1989-08-28", promo="WWF", type="tag", landmark=True,
         event="SummerSlam 1989", opponent="The Rockers & Tito Santana",
         stip="Six-man with Jacques and Rick Martel", title=""),
    dict(result="W", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series 1989", opponent="Roddy's Rowdies",
         stip="The Rude Brood, with Jacques, Rick Rude and Mr. Perfect", title=""),
    dict(result="L", date="1990-01-21", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble 1990", opponent="The Bushwhackers",
         stip="His last WWF match before retiring with back pain", title=""),
    dict(result="W", date="1998-03-30", promo="WWF", type="tag",
         event="Shotgun Saturday Night dark match", opponent="Edge, Shawn Stasiak & Tom Brandi",
         stip="Six-man with Jacques and Pierre Ouellet", title=""),
]

DATA = dict(
    slug="raymond-rougeau",
    name="Raymond Rougeau",
    realname="Raymond Rougeau",
    epithet="Ray",
    hook="Rougeau Brother, French voice of the WWF, mayor",
    art="raymond-rougeau",

    meta_desc=("Raymond Rougeau: the Fabulous Rougeau Brothers with Jacques in the WWF from 1986 to "
               "1990, a decade as the WWF's French-language play-by-play voice, WWE Network "
               "commentary to 2021, and mayor of Rawdon, Quebec since 2021. Dated and sourced."),
    og_desc=("Rougeau Brother, French voice of the WWF, mayor of Rawdon. Raymond Rougeau's career, "
             "dated and sourced."),
    tw_desc="Raymond Rougeau: Fabulous Rougeau Brother, WWF French commentator, mayor of Rawdon.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1971",
    height_imp="5&#8242;11&#8243;",
    weight_lb="229",
    vitals_tagline="Ray Rougeau",
    support_note="Read",
    sp_items=[
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Raymond_Rougeau"),
        dict(ic="FR", title="The Fabulous Rougeaus", sub="Team history", tag="Read",
             href="https://en.wikipedia.org/wiki/The_Fabulous_Rougeaus"),
        dict(ic="AEW", title="Rougeau family at AEW Redemption", sub="Fightful, 2026", tag="Read", charity=True,
             href="https://www.fightful.com/wrestling-news/rougeau-family-honored-at-aew-redemption-take-out-rocky-romero/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Fabulous Rougeau Brothers &middot; WWF French play-by-play 1992&ndash;2002 &middot; Mayor of Rawdon since 2021",
    hero_tag="Saint-Sulpice, Quebec &middot; billed from Montreal &middot; <em>Montreal &middot; "
             "Atlanta &middot; Lutte Internationale &middot; WWF &middot; 1971&ndash;1990</em>",
    now_label="NOW",
    now_bold="Mayor of Rawdon",
    now_tail=(" &middot; re-elected November 2025; saluted with Jacques at AEW Redemption in "
              "Montreal July 26, 2026"),
    hstats=[
        dict(value="6",  x=True,  label="Canadian Int'l Tag Reigns"),
        dict(value="10", x=False, label="Years of French PBP"),
        dict(value="1990", x=False, label="Last WWF Match"),
        dict(value="2021", x=False, label="Elected Mayor"),
    ],
    ghost_link="The older brother who left the ring for the broadcast booth and city hall",
    vlabel="Est. 1971 &middot; Saint-Sulpice, Quebec",
    mono="RR",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Raymond Rougeau</b> started training at 14 under his father and Eddie Auger. He "
        "debuted at 16 in Joliette in 1971 for the family's Montreal promotion. In 1976 he went to "
        "Atlanta to work for Jim Barnett. Back home he held the Canadian International Tag Team "
        "title six times, four with his younger brother Jacques and two with Pat Patterson.",

        "The brothers joined the WWF in February 1986 and debuted on a tour of Australia. They beat "
        "the Hart Foundation and the Dream Team in their first year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">Aug 10, 1987</span>'
        '<span class="pull-cap">Announced as WWF Tag Team Champions at the Montreal Forum, then reversed</span></span>'
        "At the Montreal Forum on August 10, 1987 they were announced as tag champions over the "
        "Hart Foundation. The decision was reversed because the megaphone was used. Around 1988 "
        "they turned heel under Jimmy Hart and sang their own theme, &ldquo;All-American Boys.&rdquo;",

        "They lost to the Bushwhackers at WrestleMania V and beat the Rockers and Tito Santana with "
        "Rick Martel at SummerSlam 1989. Raymond's last WWF match was a loss to the Bushwhackers "
        "at the 1990 Royal Rumble. Chronic back pain ended his full-time career.",

        "He moved to the microphone. From October 1992 to early 2002 he called WWF television in "
        "French for Quebec, Europe and Africa, beside Guy Hauray, Jean Brassard and Philippe "
        "Hartman. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2021</span>'
        '<span class="pull-cap">Elected mayor of Rawdon, Quebec, after 19 years on city council</span></span>'
        "He returned to call WWE Network pay-per-views in French from 2017 to 2021. He joined "
        "Rawdon's city council in 2002 and became mayor on November 16, 2021. Voters re-elected "
        "him in November 2025.",

        "Some records disagree. WWE.com dates the move to Jimmy Hart to 1987, while the team "
        "article puts the heel turn in 1988. Wikipedia gives 61% for his 2021 mayoral win and a "
        "Cultaholic report gives 60.87%. His 1996 boxing match with Owen Hart is placed at the "
        "Molson Centre in one article and the Forum in another.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF"],
        promo_labels={"WWF": "WWF"},
        stats=[
            ("1986", "WWF debut"),
            ("1987", "Forum reversal"),
            ("1988", "Heel turn"),
            ("1990", "Last WWF match"),
            ("1998", "Dark-match return"),
            ("6&times;", "Canadian Int'l Tag"),
        ],
        lead=("Fourteen dated bouts from 1986 to 1998, a highlight set and not a career count. His "
              "Montreal title matches before 1986 are not dated in any source opened. No career "
              "win&ndash;loss total is published because none was verified. Filter by match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("6",   "Canadian Int'l Tag reigns"),
            ("3",   "Junior heavyweight titles"),
            ("291", "PWI 500, 1994"),
            ("0",   "Recognized WWF titles"),
        ],
        lead="All of his belts came in Montreal. The one WWF title he won was taken back the same night.",
        rows=[
            dict(ic="CI", name="Canadian International Tag Team Championship", count="6",
                 sub="Lutte Internationale &middot; four with Jacques, two with Pat Patterson &middot; one "
                     "list dates IWA International Tag wins with Jacques to August 1983, July 2, 1984 and "
                     "June 11, 1985"),
            dict(ic="IJ", name="IWA International Junior Heavyweight Championship", count="1",
                 sub="Montreal"),
            dict(ic="MJ", name="NWA Montreal Junior Heavyweight Championship", count="1",
                 sub="Montreal"),
            dict(ic="NJ", name="NWF World Junior Heavyweight Championship", count="1",
                 sub="Won the 1973 tournament"),
            dict(ic="X", name="WWF Tag Team Championship (unrecognized)", count="0",
                 sub="August 10, 1987, Montreal Forum, over the Hart Foundation, reversed to a "
                     "disqualification"),
            dict(ic="PWI", name="Pro Wrestling Illustrated", count="1",
                 sub="PWI 500 No. 291, 1994"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His partner for most of his career was his younger brother, '
              '<a class="opp-link" href="/wrestlers/jacques-rougeau/">Jacques Rougeau</a>.'),
        cards=[
            dict(era="Late 1970s&ndash;1990",
                 name="The Fabulous Rougeau Brothers",
                 members="Raymond Rougeau, Jacques Rougeau; managed by Jimmy Hart from the heel turn",
                 desc="Lutte Internationale stars, then WWF babyfaces from 1986 and All-American Boys "
                      "heels from about 1988. The team ended when Raymond retired in 1990."),
            dict(era="Lutte Internationale",
                 name="With Pat Patterson",
                 members="Raymond Rougeau, Pat Patterson",
                 desc="Two of his six Canadian International Tag Team title reigns."),
            dict(era="Survivor Series 1989",
                 name="The Rude Brood",
                 members="Rick Rude, Mr. Perfect, Jacques and Raymond Rougeau",
                 desc="Beat Roddy's Rowdies on November 23, 1989."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Babyface, fake patriot, broadcaster, politician.",
        cards=[
            dict(mono="RB", era="1971&ndash;1988", name="Rougeau Brother",
                 desc="Hometown babyface in Montreal and in his first WWF years."),
            dict(mono="AA", era="1988&ndash;1990", name="All-American Boy",
                 desc="Mock patriot billed as soon to relocate to Memphis."),
            dict(mono="FR", era="1992&ndash;2002 &middot; 2017&ndash;2021", name="The French voice",
                 desc="Play-by-play for WWF and WWE French-language broadcasts."),
            dict(mono="MR", era="2021&ndash;present", name="Mayor Rougeau",
                 desc="Mayor of Rawdon, Quebec, after 19 years on its council."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Joliette, Atlanta, Montreal, the WWF and Rawdon city hall.",
        rows=[
            dict(year="1971", title="Debut",
                 desc="Aged 16, in Joliette, for his father's promotion."),
            dict(year="1973", title="Junior heavyweight",
                 desc="Wins the NWF World Junior Heavyweight tournament."),
            dict(year="1976", title="Atlanta",
                 desc="Works for Jim Barnett in the NWA."),
            dict(year="1983&ndash;85", title="Montreal tag champions",
                 desc="Tag title wins with Jacques in 1983, 1984 and 1985."),
            dict(year="1986", title="WWF",
                 desc="Debuts in Australia in February; beats the Dream Team at The Big Event."),
            dict(year="1987", title="WrestleMania III and the Forum",
                 desc="Loses to the Dream Team March 29; the August 10 title win is reversed."),
            dict(year="1988", title="Heel turn",
                 desc="All-American Boys under Jimmy Hart."),
            dict(year="1989", title="SummerSlam six-man",
                 desc="Beats the Rockers and Tito Santana with Jacques and Rick Martel."),
            dict(year="1990", title="Retires",
                 desc="Last WWF match at the Royal Rumble, January 21."),
            dict(year="1992", title="French play-by-play",
                 desc="Begins calling WWF television in French in October."),
            dict(year="1996", title="Boxes Owen Hart",
                 desc="WWF house show in Montreal, August 8."),
            dict(year="2002", title="Council and exit",
                 desc="Leaves the WWF as French programming ends; elected to Rawdon council in November."),
            dict(year="2017", title="Back on the call",
                 desc="French pay-per-view commentary for the WWE Network, to April 2021."),
            dict(year="2021", title="Mayor",
                 desc="Takes office in Rawdon November 16."),
            dict(year="2025", title="Re-elected",
                 desc="Second term as mayor, November."),
            dict(year="2026", title="AEW Redemption",
                 desc="Saluted with Jacques in Montreal, July 26."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Every feud he had in the WWF, he had beside his brother.",
        cards=[
            dict(name="The Hart Foundation",
                 desc="Beaten in 1986, the reversed Forum title match in 1987, and Bret's small package "
                      "at Survivor Series 1988."),
            dict(name="The Bushwhackers",
                 desc="Beat the Rougeaus at WrestleMania V and in Raymond's last WWF match."),
            dict(name="The Rockers",
                 desc="The 1989 feud, settled in the Rougeaus' favor at SummerSlam."),
            dict(name="Greg Valentine",
                 desc="The Dream Team lost to the brothers in 1986 and beat them at WrestleMania III."),
            dict(name="Owen Hart",
                 desc="Raymond came out of retirement to box him in Montreal on August 8, 1996."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Broadcast",
        lead="He spent more years calling wrestling than wrestling in the WWF.",
        rows=[
            dict(when="1988", title="&ldquo;All-American Boys&rdquo;", kind="Song",
                 desc="The brothers' heel theme, sung by the Rougeaus themselves."),
            dict(when="1992&ndash;1994", title="WWF French play-by-play", kind="TV",
                 desc="With Guy Hauray, October 1992 to April 1994."),
            dict(when="1993&ndash;1994", title="WWF interviewer", kind="TV",
                 desc="Interviewer and presenter."),
            dict(when="1994&ndash;1998", title="WWF French play-by-play", kind="TV",
                 desc="With Jean Brassard, until the WWF stopped French TV production in November 1998."),
            dict(when="1998", title="Superstars, international version", kind="TV",
                 desc="English play-by-play."),
            dict(when="2000&ndash;2002", title="WWF French play-by-play", kind="TV",
                 desc="With Philippe Hartman, January 2000 to January 2002."),
            dict(when="2017&ndash;2021", title="WWE Network French PPVs", kind="Streaming",
                 desc="Reunited with Brassard; let go after the Network moved to Peacock."),
            dict(when="2026", title="AEW Redemption Buy In", kind="TV",
                 desc="Montreal salute to 80 years of the Rougeau family, July 26, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("6&times;", "Canadian Int'l Tag"),
            ("4", "Council elections won"),
            ("2", "Mayoral elections won"),
        ],
        rows=[
            dict(name="Debut at 16",
                 sub="Joliette, Quebec, 1971."),
            dict(name="A decade of French play-by-play",
                 sub="WWF broadcasts for Quebec, Europe and Africa, 1992 to 2002."),
            dict(name="Rawdon city council",
                 sub="Elected 2002, re-elected 2005, 2009 and 2013 (66.12% in 2013)."),
            dict(name="Mayor of Rawdon",
                 sub="Elected 2021 with 61%, re-elected November 2025 with 59.1%."),
            dict(name="Search pilot",
                 sub="In September 2011 he flew his own plane to find a 77-year-old hunting friend lost "
                     "for two days near Lac-Saint-Jean."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Raymond Rougeau", href="https://en.wikipedia.org/wiki/Raymond_Rougeau"),
        dict(k="Wikipedia", v="The Fabulous Rougeaus", href="https://en.wikipedia.org/wiki/The_Fabulous_Rougeaus"),
        dict(k="Wikipedia", v="Jacques Rougeau", href="https://en.wikipedia.org/wiki/Jacques_Rougeau"),
        dict(k="Online World of Wrestling", v="Fabulous Rougeau Brothers",
             href="https://www.onlineworldofwrestling.com/profile/fabulous-rougeau-brothers"),
        dict(k="Cultaholic", v="Rougeau becomes mayor of Rawdon",
             href="https://cultaholic.com/en/posts/former-wwe-commentator-raymond-rougeau-becomes-mayor-of-canadian-town"),
        dict(k="Fightful", v="Rougeau family at AEW Redemption, July 26, 2026",
             href="https://www.fightful.com/wrestling-news/rougeau-family-honored-at-aew-redemption-take-out-rocky-romero/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/raymond-rougeau.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is Raymond Rougeau?",
            a="A Montreal wrestler, born in 1955, who teamed with his brother Jacques as the Fabulous "
              "Rougeau Brothers in the WWF from 1986 to 1990. He then called WWF television in French.",
            q_ld="Who is Raymond Rougeau?",
            a_ld="Raymond Rougeau is a Canadian former professional wrestler and commentator who teamed "
                 "with his brother Jacques as the Fabulous Rougeau Brothers in the WWF from 1986 to 1990."),
        dict(
            q="When did Raymond Rougeau retire?",
            a="In 1990, with chronic back pain. His last WWF match was a loss to the Bushwhackers at the "
              "Royal Rumble on January 21, 1990.",
            q_ld="Why did Raymond Rougeau retire from wrestling?",
            a_ld="Raymond Rougeau retired in 1990 because of chronic back pain. His last WWF match was at "
                 "the 1990 Royal Rumble."),
        dict(
            q="Was Raymond Rougeau a WWF commentator?",
            a="Yes. He called WWF programming in French from 1992 to 2002, worked as an interviewer in "
              "1993 and 1994, and called WWE Network pay-per-views in French from 2017 to 2021.",
            q_ld="Did Raymond Rougeau commentate for WWE?",
            a_ld="Raymond Rougeau was a French-language WWF commentator from 1992 to 2002 and called WWE "
                 "Network pay-per-views in French from 2017 to 2021."),
        dict(
            q="Who did Raymond Rougeau call matches with?",
            a="Guy Hauray from 1992 to 1994, Jean Brassard from 1994 to 1998 and again from 2017, and "
              "Philippe Hartman from 2000 to 2002.",
            q_ld="Who were Raymond Rougeau's French commentary partners?",
            a_ld="Raymond Rougeau's French broadcast partners were Guy Hauray, Jean Brassard and Philippe "
                 "Hartman."),
        dict(
            q="Did the Rougeaus win the WWF tag titles?",
            a="Not officially. They were announced as winners over the Hart Foundation at the Montreal "
              "Forum on August 10, 1987, but the decision was reversed.",
            q_ld="Did Raymond and Jacques Rougeau ever hold the WWF Tag Team Championship?",
            a_ld="No. Their August 10, 1987 win over the Hart Foundation in Montreal was reversed and never "
                 "recognized by the WWF."),
        dict(
            q="Is Raymond Rougeau a mayor?",
            a="Yes. He became mayor of Rawdon, Quebec on November 16, 2021 and was re-elected in "
              "November 2025. He had served on the town council since 2002.",
            q_ld="Which town is Raymond Rougeau mayor of?",
            a_ld="Raymond Rougeau is the mayor of Rawdon, Quebec, elected in 2021 and re-elected in "
                 "November 2025."),
        dict(
            q="Did Raymond Rougeau fight Owen Hart?",
            a="He came out of retirement to box Owen Hart at a WWF house show in Montreal on August 8, "
              "1996.",
            q_ld="When did Raymond Rougeau box Owen Hart?",
            a_ld="Raymond Rougeau boxed Owen Hart at a WWF house show in Montreal on August 8, 1996."),
        dict(
            q="How old was Raymond Rougeau when he debuted?",
            a="Sixteen. He debuted in Joliette in 1971 for his father's Montreal promotion after training "
              "from age 14.",
            q_ld="When did Raymond Rougeau make his wrestling debut?",
            a_ld="Raymond Rougeau debuted in 1971, aged 16, in Joliette, Quebec."),
        dict(
            q="What is Raymond Rougeau doing now?",
            a="He is mayor of Rawdon. On July 26, 2026 he appeared with Jacques at AEW Redemption in "
              "Montreal for a salute to the Rougeau family.",
            q_ld="Is Raymond Rougeau still alive?",
            a_ld="Yes. Raymond Rougeau, born February 18, 1955, is the mayor of Rawdon, Quebec and "
                 "appeared at AEW Redemption in Montreal on July 26, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Raymond Rougeau"),
        dict(label="Born", value="February 18, 1955", sub="Saint-Sulpice, Quebec &middot; age 71"),
        dict(label="Billed from", value="Montreal, Quebec"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm, as billed"),
        dict(label="Weight", value="229 lb", sub="104 kg &middot; as billed"),
        dict(label="Trained by", value="His father &middot; Eddie Auger"),
        dict(label="Debut", value="1971", sub="Joliette, Quebec, aged 16"),
        dict(label="Team", value="Fabulous Rougeau Brothers"),
        dict(label="Managed by", value="Jimmy Hart", sub="from about 1988"),
        dict(label="Broadcast", value="WWF French play-by-play", sub="1992&ndash;2002 &middot; 2017&ndash;2021"),
        dict(label="Office", value="Mayor of Rawdon", sub="since November 16, 2021"),
        dict(label="Last WWF match", value="January 21, 1990", sub="Royal Rumble"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1955-02-18",
    bornplace="Saint-Sulpice, Quebec, Canada",
    nationality="Canada",
    height_cm=180,
    weight_kg=104,
    ld=dict(
        alternateName=["Ray Rougeau"],
        award=["Canadian International Tag Team Championship (6 reigns)",
               "NWF World Junior Heavyweight Championship (1973 tournament)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Wrestling commentary",
                    "French-language broadcasting"],
        description="Raymond Rougeau is a Canadian former professional wrestler, French-language "
                    "wrestling commentator and politician. He teamed with his brother Jacques as the "
                    "Fabulous Rougeau Brothers in the WWF from 1986 to 1990, called WWF television in "
                    "French from 1992 to 2002, and has been mayor of Rawdon, Quebec since 2021.",
        sameAs=["https://en.wikipedia.org/wiki/Raymond_Rougeau"],
    ),
)
