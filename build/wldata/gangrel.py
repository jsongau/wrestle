# -*- coding: utf-8 -*-
"""Gangrel (David William Heath) - dossier data.

Compiled November 30, 2026, from data/gangrel.md (every fact there carries a
URL). New page, nothing harvested. The "now" fields describe what was found on
2026-11-30: he is a head trainer, with Rusev, at the KECH Pro Wrestling Academy
in Nashville (PWInsider, May 13, 2026). A February 2026 CCW title defense and
three July 2026 interview stories are headline-only and stay out of the record.

Family-friendly rule (WWE is TV-PG): the entrance is described as stage blood
in a chalice. A 2007 non-wrestling project from the Slam Wrestling interview is
left out. Only the marriage to Luna Vachon, his on-screen manager, is mentioned.

Deliberate omissions:
  * No career win-loss total. None was verified. record.total is the row count.
  * No Signature section. No sourced star rating and no confirmed finisher.
  * No walk-out band. Entrance theme title and credits were not confirmed.
  * No social links. No official account verified.
  * Undated or result-less bouts stay in prose: the 1993 WWF tryout, the June 1995
    ECW debut, the October 26, 1998 Kane match where the Brood formed, the 1999
    and 2000 Royal Rumble entries (entry numbers not verified), the 2007 Raw 15th
    Anniversary battle royal (winner not confirmed), and the February 7, 2026 CCW
    title defense (headline only).
  * AEW appearances (2020, 2022, 2024) were not matches. They are in the career
    section.
  * The Ministry of Darkness card is unlinked (cards take no href); the overview
    links /factions/ministry-of-darkness/, which was on disk at final build.
"""

ROWS = [
    # ---- WWF, The Black Phantom
    dict(result="L", date="1994-02-26", promo="WWF",
         event="Superstars", opponent="Razor Ramon",
         stip="WWF TV debut, as The Black Phantom", title=""),
    dict(result="L", date="1995-07-09", promo="WWF",
         event="WWF", opponent="1-2-3 Kid",
         stip="Last match of his first WWF run", title=""),
    # ---- WWF, Gangrel and The Brood
    dict(result="W", date="1998-08-16", promo="WWF", landmark=True,
         event="Sunday Night Heat", opponent="Scott Taylor",
         stip="Debut as Gangrel", title=""),
    dict(result="W", date="1998-11-01", promo="WWF", type="tag", landmark=True,
         event="Sunday Night Heat", opponent="The Oddities",
         stip="With Edge and Christian, the Brood's first match", title=""),
    dict(result="NC", date="1998-11-02", promo="WWF", type="tag",
         event="Raw Is War", opponent="New Age Outlaws & X-Pac",
         stip="The Brood against DX, no contest", title=""),
    dict(result="W", date="1998-12-13", promo="WWF", type="tag", landmark=True,
         event="Rock Bottom: In Your House", opponent="Al Snow, Scorpio & Bob Holly",
         stip="Six-man against the J.O.B. Squad, the Brood's first PPV win", title=""),
    dict(result="L", date="1999-01-24", promo="WWF", landmark=True,
         event="Royal Rumble 1999", opponent="X-Pac",
         stip="Title match", title="WWF European Championship"),
    dict(result="L", date="1999-04-25", promo="WWF", type="tag",
         event="Backlash 1999", opponent="The Acolytes & Mideon",
         stip="Six-man, with Edge and Christian", title=""),
    dict(result="L", date="1999-04-26", promo="WWF", type="tag",
         event="Raw Is War", opponent="Kane & X-Pac",
         stip="With Edge", title=""),
    dict(result="L", date="1999-05-24", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="Kane & X-Pac",
         stip="With Edge, title match", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-06-13", promo="WWF", type="tag",
         event="Sunday Night Heat", opponent="The Hardy Boyz & Michael Hayes",
         stip="Six-man elimination, with Edge and Christian", title=""),
    dict(result="L", date="1999-07-11", promo="WWF", type="tag", landmark=True,
         event="Sunday Night Heat", opponent="Big Boss Man, Mideon & Viscera",
         stip="Against the Corporate Ministry; Gangrel turns on Edge", title=""),
    # ---- independents
    dict(result="L", date="2014-06-14", promo="IND", type="tag",
         event="House of Hardcore 6", opponent="X-Pac & Rikishi",
         stip="With Matt Striker", title=""),
]

DATA = dict(
    slug="gangrel",
    name="Gangrel",
    realname="David William Heath",
    epithet="The Brood · Vampire Warrior",
    hook="Record, Factions & the Ring of Fire",
    art="gangrel",

    meta_desc=("Gangrel (David Heath): the Vampire Warrior, PWI Rookie of the Year 1993, leader "
               "of the Brood with Edge and Christian, part of the Ministry of Darkness, the New "
               "Brood with the Hardy Boyz, and now a head trainer with Rusev. Full sourced record."),
    og_desc=("The vampire who rose through a ring of fire with Edge and Christian, joined the "
             "Ministry of Darkness, and now trains wrestlers in Nashville. All sourced."),
    tw_desc="Gangrel: the Brood, the Ministry of Darkness, the New Brood, and a Nashville wrestling school.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1988",
    height_imp="6&#8242;1&#8243;",
    weight_lb="250",
    vitals_tagline="The other side of darkness",
    support_note="Merch &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="EC", title="Edge and Christian", sub="Wrestle Lore tag team page",
             tag="Visit", href="/tag-teams/edge-and-christian/"),
        dict(ic="KECH", title="KECH Pro Wrestling Academy", sub="PWInsider, May 2026",
             tag="Read", charity=True,
             href="https://pwinsider.com/article/207858/rusev-wrestling-academy-now-open-in-nashville.html?p=1"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Brood &middot; Ministry of Darkness &middot; PWI Rookie of the Year 1993",
    hero_tag="Fort Lauderdale, Florida &middot; <em>Stampede &middot; USWA &middot; WWF &middot; ECW &middot; 1988&ndash;</em>",
    now_label="NOW",
    now_bold="Head trainer, Nashville",
    now_tail=(" &middot; runs the KECH Pro Wrestling Academy with Rusev, open since May 2026; "
              "no WWE or AEW role found in 2026"),
    hstats=[
        dict(value="3",    x=False, label="Brood Members"),
        dict(value="1",    x=True,  label="USWA Southern Title"),
        dict(value="1993", x=False, label="PWI Rookie of the Year"),
        dict(value="102",  x=False, label="PWI 500 Rank, 1999"),
    ],
    ghost_link="From the Vampire Warrior to the ring of fire",
    vlabel="Est. 1988 &middot; Fort Lauderdale, Florida",
    mono="GR",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Gangrel</b> is David William Heath, born in Fort Lauderdale, Florida, on February 16, "
        "1969. Boris Malenko trained him, and he debuted in 1988. In Stampede Wrestling he was a "
        "masked Blackheart with Tom Nash. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1993</span>'
        '<span class="pull-cap">PWI Rookie of the Year, as the Vampire Warrior</span></span>'
        "With Luna Vachon he built the Vampire Warrior, a character drawn from the film The Lost "
        "Boys. As the Vampire Warrior he won the USWA Southern Championship and was PWI's 1993 "
        "Rookie of the Year.",

        "His first WWF run was as The Black Phantom. He lost to Razor Ramon on Superstars on "
        "February 26, 1994, and his last match of that run was a loss to the 1-2-3 Kid on July 9, "
        "1995. He came back as Gangrel on Sunday Night Heat on August 16, 1998, and beat Scott "
        "Taylor. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10.26.98</span>'
        '<span class="pull-cap">the Raw where Edge ran in and the Brood was born</span></span>'
        "On Raw on October 26, 1998, Edge ran in during Gangrel's match with Kane and sided with "
        "Gangrel and Christian. That was the Brood.",

        "The Brood rose to the stage through a ring of fire. Gangrel drank stage blood from a "
        "chalice and spat it toward the crowd, and the &ldquo;blood bath&rdquo; soaked an "
        "opponent under red lights. They beat the J.O.B. Squad at Rock Bottom on December 13, "
        "1998, for their first pay-per-view win. In 1999 they joined The Undertaker's "
        '<a href="/factions/ministry-of-darkness/">Ministry of Darkness</a> and lowered the noose into the Hell in a Cell at WrestleMania XV.',

        "Two things get mixed up. Gangrel never held a WWF title. X-Pac beat him for the European "
        "Championship at the 1999 Royal Rumble, and on May 24, 1999, he and Edge lost a WWF Tag "
        "Team Championship match to Kane and X-Pac. The Brood also did not last into the fall. "
        "Some listings end it on October 18, 1999, but the split came on July 11, 1999, when he "
        "turned on Edge during a loss to the Corporate Ministry.",

        "He then led the New Brood with Matt and Jeff Hardy until they turned on him after No "
        "Mercy in October 1999. WWE released him in June 2001 and twice more after rehiring him. "
        "He was in the Raw 15th Anniversary battle royal in 2007. In 2024 he walked out at AEW "
        "Double or Nothing to help Adam Copeland. Since May 2026 he has been a head trainer with "
        "Rusev at the KECH Pro Wrestling Academy in Nashville.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "IND"],
        promo_labels={"WWF": "WWF", "IND": "Indies"},
        stats=[
            ("0",    "WWF titles"),
            ("2",    "WWF title matches"),
            ("8",    "Brood matches listed"),
            ("1988", "Debut"),
            ("1998", "Gangrel debut"),
            ("2001", "First WWE release"),
        ],
        lead=("Thirteen documented bouts from his 1994 WWF debut as The Black Phantom to a 2014 "
              "House of Hardcore tag match. This is a highlight set, not a career count. No "
              "career win&ndash;loss total is published because none was verified. Bouts "
              "without a result in a source, such as the Kane match where the Brood formed and "
              "his 2007 Raw 15th Anniversary battle royal, are told in the career section "
              "instead. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "USWA Southern"),
            ("1993",     "PWI Rookie"),
            ("No. 102",  "PWI 500, 1999"),
            ("2010",     "LPW Hall of Fame"),
        ],
        lead=("No WWF or WWE title. His gold came in the territories and on the independents, "
              "and Wikipedia lists dozens of regional belts. These are the ones with a story."),
        rows=[
            dict(ic="U", name="USWA Southern Championship", count="1",
                 sub="Won as the Vampire Warrior, the same era he was PWI&rsquo;s Rookie of the "
                     "Year"),
            dict(ic="FL", name="NWA Florida Heavyweight and Tag Team Championships", count="2",
                 sub="One reign each, in his home state"),
            dict(ic="S", name="Stampede International Tag Team Championship", count="1",
                 sub="From the Blackhearts era in Calgary"),
            dict(ic="NW", name="WCWC Pacific Northwest, Legacy and Tag Team Championships", count="9",
                 sub="Three reigns of each"),
            dict(ic="TC", name="ASW Trans-Canada Heavyweight Championship", count="3",
                 sub="Three reigns"),
            dict(ic="HOF", name="LPW Hall of Fame", count="1",
                 sub="Class of 2010"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups, all of them dark, two of them with Edge and Christian.",
        cards=[
            dict(era="Stampede &middot; early 1990s",
                 name="The Blackhearts",
                 members="Gangrel and Tom Nash, masked as Apocalypse and Destruction",
                 desc="Billed as Stu Hart's illegitimate sons, they came \"to claim the Hart "
                      "throne in Calgary.\" They also toured Japan."),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Brood",
                 members="Gangrel, Edge, Christian",
                 desc="Formed on Raw on October 26, 1998. The ring of fire, the chalice and the "
                      "blood bath. First PPV win at Rock Bottom. Ended when Gangrel turned on Edge "
                      "on July 11, 1999."),
            dict(era="WWF &middot; 1999",
                 name="The Ministry of Darkness",
                 members="The Undertaker, Paul Bearer, the Acolytes, Mideon, Viscera, the Brood",
                 desc="The Brood feuded with the Ministry in February 1999 and then joined it. At "
                      "WrestleMania XV they lowered the noose into the Hell in a Cell."),
            dict(era="WWF &middot; 1999",
                 name="The New Brood",
                 members="Gangrel, Matt Hardy, Jeff Hardy",
                 desc="Formed after the Hardys dropped Michael Hayes in August 1999. The night after "
                      "No Mercy the Hardys disowned the name and attacked him."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A dozen names. Most of them were vampires.",
        cards=[
            dict(mono="BH", era="Stampede &middot; Japan", name="Blackheart Apocalypse",
                 desc="Masked with Tom Nash as the Blackhearts. Also worked as Destruction."),
            dict(mono="VW", era="USWA &middot; indies &middot; early 1990s", name="Vampire Warrior",
                 desc="Built with Luna Vachon from The Lost Boys. USWA Southern Champion and PWI's "
                      "1993 Rookie of the Year."),
            dict(mono="BP", era="WWF &middot; 1994&ndash;1995", name="The Black Phantom",
                 desc="WWF debut against Razor Ramon on February 26, 1994. Last match July 9, 1995."),
            dict(mono="GR", era="WWF &middot; WWE &middot; AEW &middot; 1998&ndash;", name="Gangrel",
                 desc="Debuted August 16, 1998. When his lease on the name from White Wolf ran out, "
                      "a judge ruled he had more right to it after ten years of use."),
            dict(mono="VG", era="Independents", name="Vampiro Guerrero",
                 desc="One of several later vampire names, with Lestat The Vampire and Vampire "
                      "Master."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Florida, Calgary, Memphis, the WWF twice, and a wrestling school in Nashville.",
        rows=[
            dict(year="1988", title="Debut",
                 desc="Trained by Boris Malenko in Florida. Starts on the Florida independents."),
            dict(year="1993", title="Rookie of the Year",
                 desc="PWI Rookie of the Year as the Vampire Warrior. WWF tryout dark match in "
                      "Columbus, Ohio, on June 14."),
            dict(year="1994", title="The Black Phantom",
                 desc="WWF debut on Superstars on February 26, a loss to Razor Ramon. Marries Luna "
                      "Vachon on Halloween."),
            dict(year="1995", title="Out, and to ECW",
                 desc="Debuts in ECW at Barbed Wire, Hoodies & Chokeslams in June. Last WWF match "
                      "of the run July 9, against the 1-2-3 Kid."),
            dict(year="1998", title="Gangrel and the Brood",
                 desc="Debuts as Gangrel August 16. Edge runs in on October 26 and the Brood forms. "
                      "First PPV win at Rock Bottom on December 13."),
            dict(year="1999", title="Ministry of Darkness",
                 desc="European title match at the Royal Rumble. Joins The Undertaker's Ministry. "
                      "Tag title match with Edge May 24. Turns on Edge July 11. Leads the New Brood "
                      "until October."),
            dict(year="2001", title="Released",
                 desc="Off the main roster since November 2000. Released in June after damaging "
                      "four vertebrae, by his account."),
            dict(year="2005", title="Rehired",
                 desc="Back with WWE in June and sent to OVW. Released two months later."),
            dict(year="2007", title="Raw 15th Anniversary",
                 desc="Released January 18 after another return. In the 15-man battle royal on "
                      "December 10."),
            dict(year="2009", title="Australia",
                 desc="Works Hulk Hogan's Hulkamania tour of Australia."),
            dict(year="2014", title="House of Hardcore",
                 desc="Loses a tag match with Matt Striker to X-Pac and Rikishi on June 14."),
            dict(year="2020", title="AEW",
                 desc="Appears at Full Gear on November 7."),
            dict(year="2022", title="Rampage",
                 desc="Shows up with the Young Bucks on May 27 during their feud with the Hardys."),
            dict(year="2024", title="The Brood logo returns",
                 desc="Helps Adam Copeland in his barbed wire cage match with Malakai Black at "
                      "Double or Nothing on May 26. Stars in the film The After Dark."),
            dict(year="2026", title="Head trainer",
                 desc="Opens the KECH Pro Wrestling Academy in Nashville with Rusev. PWInsider "
                      "reports it open on May 13."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="His Brood brothers, the team that took his New Brood, and the champions he chased.",
        cards=[
            dict(name="Edge", slug="edge",
                 desc="Brood brother from October 1998 until Gangrel turned on him July 11, 1999. "
                      "Twenty-five years later Gangrel helped him at Double or Nothing."),
            dict(name="Christian", slug="christian",
                 desc="The Brood's third member. He refused to follow Gangrel after the split."),
            dict(name="The Hardy Boyz",
                 desc="Brood opponents in May and June 1999, then the New Brood, then the October "
                      "1999 attack that ended it."),
            dict(name="X-Pac", slug="x-pac",
                 desc="Beat him for the European title at the 1999 Royal Rumble, twice beat him and "
                      "Edge with Kane, and faced him again at House of Hardcore in 2014."),
            dict(name="Kane", slug="kane",
                 desc="The Brood formed during their October 26, 1998 match. Kane later tried to set "
                      "the group on fire and kept the tag titles against Gangrel and Edge."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="The Brood joined his Ministry of Darkness in 1999."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, Games &amp; Interviews",
        lead="A vampire on screen too.",
        rows=[
            dict(when="1999", title="WWF Attitude", kind="Game",
                 desc="His first video game. He also appears in WrestleMania 2000 and both 2000 "
                      "SmackDown! games, and as WWE '13 downloadable content."),
            dict(when="2011", title="Slam Wrestling career interview", kind="Interview",
                 desc="Matthew Byer's October 31, 2011 piece on the Blackhearts, the Brood and his "
                      "releases."),
            dict(when="2024", title="The After Dark", kind="Film",
                 desc="Plays the leader of the old world vampires."),
            dict(when="2026", title="WWE Legends deal and WrestleMania 39", kind="Interview",
                 desc="Fightful, July 16, 2026, on why a Legends deal fell through and who blocked "
                      "a WrestleMania 39 appearance."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1993", "PWI Rookie of the Year"),
            ("3", "Brood members"),
            ("2", "WWF title matches"),
        ],
        rows=[
            dict(name="Led the Brood",
                 sub="With Edge and Christian, from October 26, 1998 to July 11, 1999."),
            dict(name="PWI Rookie of the Year",
                 sub="1993, as the Vampire Warrior. Ranked No. 102 in the 1999 PWI 500."),
            dict(name="Two WWF title matches",
                 sub="European title against X-Pac at the 1999 Royal Rumble; tag titles with Edge "
                     "against Kane and X-Pac on May 24, 1999."),
            dict(name="Kept his name in court",
                 sub="A judge ruled he had more right to the Gangrel name after ten years of use, "
                     "by his account in 2011."),
            dict(name="Head trainer in Nashville",
                 sub="KECH Pro Wrestling Academy with Rusev, open by May 13, 2026."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Billed "
                  "height and weight are WWE figures."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Gangrel"),
        dict(k="Wikipedia", v="The Brood", href="https://en.wikipedia.org/wiki/The_Brood_(professional_wrestling)"),
        dict(k="Slam Wrestling", v="Career interview, 2011",
             href="https://slamwrestling.net/interviews/gangrel-looks-back-at-a-bloody-good-career/"),
        dict(k="PWInsider", v="KECH academy open, May 2026",
             href="https://pwinsider.com/article/207858/rusev-wrestling-academy-now-open-in-nashville.html?p=1"),
        dict(k="F4W", v="Partnering with Rusev",
             href="https://www.f4wonline.com/news/wwe/gangrel-rusev-wrestling-school-nashville"),
        dict(k="Fightful", v="Gangrel news archive", href="https://www.fightful.com/tag/gangrel/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/gangrel.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Gangrel's real name?",
            a="David William Heath. He was born February 16, 1969, in Fort Lauderdale, Florida.",
            q_ld="What is Gangrel's real name?",
            a_ld="Gangrel's real name is David William Heath. He was born on February 16, 1969, in "
                 "Fort Lauderdale, Florida."),
        dict(
            q="Who was in the Brood?",
            a="Gangrel, Edge and Christian. The group formed on Raw on October 26, 1998, when Edge "
              "ran in during Gangrel's match with Kane.",
            q_ld="Who were the members of the Brood in WWF?",
            a_ld="The Brood was Gangrel, Edge and Christian. The group formed on Raw on October 26, "
                 "1998."),
        dict(
            q="Was the Brood part of the Ministry of Darkness?",
            a="Yes. The Brood feuded with The Undertaker's Ministry of Darkness in February 1999 and "
              "then joined it. At WrestleMania XV they lowered the noose into the Hell in a Cell.",
            q_ld="Was the Brood in the Ministry of Darkness?",
            a_ld="Yes. Gangrel, Edge and Christian's Brood joined The Undertaker's Ministry of "
                 "Darkness in 1999."),
        dict(
            q="What was the Brood's entrance?",
            a="They rose to the stage through a ring of fire. Gangrel drank stage blood from a "
              "chalice and spat it toward the crowd. The blood bath soaked an opponent while the "
              "lights were out.",
            q_ld="What was the Brood's entrance in WWF?",
            a_ld="Gangrel's Brood rose through a ring of fire, and Gangrel drank stage blood from a "
                 "chalice. Their blood bath soaked opponents in stage blood."),
        dict(
            q="Why did the Brood break up?",
            a="Gangrel turned on Edge during a loss to the Corporate Ministry on Sunday Night Heat "
              "on July 11, 1999. Edge and Christian refused to follow him.",
            q_ld="When did the Brood split up?",
            a_ld="The Brood split on July 11, 1999, when Gangrel turned on Edge on Sunday Night Heat."),
        dict(
            q="What was the New Brood?",
            a="Gangrel with Matt and Jeff Hardy in 1999. It ended the night after No Mercy in "
              "October 1999, when the Hardys disowned the name and attacked him.",
            q_ld="Who was in the New Brood?",
            a_ld="The New Brood was Gangrel with Matt and Jeff Hardy in 1999."),
        dict(
            q="Did Gangrel ever win a WWF title?",
            a="No. He lost to X-Pac for the European title at the 1999 Royal Rumble, and he and Edge "
              "lost a WWF Tag Team title match to Kane and X-Pac on May 24, 1999.",
            q_ld="Did Gangrel win a championship in WWF?",
            a_ld="No. Gangrel challenged for the WWF European Championship and the WWF Tag Team "
                 "Championship in 1999 but did not win either."),
        dict(
            q="Was Gangrel the Vampire Warrior?",
            a="Yes. He built the Vampire Warrior with Luna Vachon, won the USWA Southern "
              "Championship with it, and was PWI's 1993 Rookie of the Year.",
            q_ld="Was Gangrel known as the Vampire Warrior?",
            a_ld="Yes. David Heath wrestled as the Vampire Warrior before WWF and was PWI's Rookie of "
                 "the Year in 1993."),
        dict(
            q="Was Gangrel married to Luna Vachon?",
            a="Yes. They married on Halloween 1994 and divorced in 2006. She managed him in the WWF "
              "in late 1999.",
            q_ld="Was Gangrel married to Luna Vachon?",
            a_ld="Yes. Gangrel married Luna Vachon in 1994. They divorced in 2006."),
        dict(
            q="What is Gangrel doing in 2026?",
            a="He is a head trainer, with Rusev, at the KECH Pro Wrestling Academy in Nashville. "
              "PWInsider reported the school open on May 13, 2026. No WWE or AEW role was found as of "
              "November 30, 2026.",
            q_ld="What is Gangrel doing in 2026?",
            a_ld="As of November 30, 2026, Gangrel is a head trainer with Rusev at the KECH Pro "
                 "Wrestling Academy in Nashville, Tennessee."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="David William Heath"),
        dict(label="Born", value="February 16, 1969", sub="Fort Lauderdale, Florida &middot; age 57"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="250 lb", sub="113 kg &middot; as billed"),
        dict(label="Billed from", value="The Other Side of Darkness"),
        dict(label="Trained by", value="Boris Malenko"),
        dict(label="Debut", value="1988"),
        dict(label="Gangrel debut", value="August 16, 1998", sub="W over Scott Taylor, Heat"),
        dict(label="Now", value="Head trainer", sub="KECH Pro Wrestling Academy, Nashville"),
        dict(label="Also known as",
             value="Vampire Warrior &middot; The Black Phantom &middot; Blackheart Apocalypse &middot; Vampiro Guerrero"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1969-02-16",
    bornplace="Fort Lauderdale, Florida, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=113,
    ld=dict(
        alternateName=["David Heath", "David William Heath", "Vampire Warrior", "The Black Phantom",
                       "Blackheart Apocalypse", "Vampiro Guerrero", "Lestat The Vampire", "Vampire Master"],
        award=["USWA Southern Championship (1 reign)",
               "PWI Rookie of the Year (1993)",
               "NWA Florida Heavyweight Championship (1 reign)",
               "LPW Hall of Fame (Class of 2010)"],
        knowsAbout=["Professional wrestling", "WWE", "Wrestling training"],
        description="Gangrel is David William Heath, an American professional wrestler. As "
                    "Gangrel he led the Brood with Edge and Christian in the WWF from 1998 to "
                    "1999, joined The Undertaker's Ministry of Darkness, and later led the New "
                    "Brood with the Hardy Boyz. Earlier he was the Vampire Warrior, PWI's 1993 "
                    "Rookie of the Year. In 2026 he became a head trainer at the KECH Pro "
                    "Wrestling Academy in Nashville.",
        sameAs=["https://en.wikipedia.org/wiki/Gangrel"],
    ),
)
