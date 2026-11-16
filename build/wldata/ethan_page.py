# -*- coding: utf-8 -*-
"""Ethan Page - dossier data.

Compiled November 16, 2026, FROM data/ethan-page.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-16 he is the Intercontinental
Champion on Raw. He beat Chad Gable for it on Raw on November 2, 2026. On
November 9 Rey Fenix won a triple threat over Gable and Big Cass to become No. 1
contender. No date for Page vs Fenix had been set, and the November 16 Raw
preview lists no Page match.

Sections and deliberate omissions:
  * No Signature section: no star ratings in an opened source.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Slot 5 is factions (Monster Mafia / The North, Troll Boyz, Men of the Year,
    The Firm). No tag-team page exists for The North.
  * Not rows (opponent or date missing in opened sources): the AAW tag win with
    Elgin, the Evolve tag win with ACH, the AAA Mixed Tag win with Chelsea Green,
    the Gargano "I Quit" match, Unbreakable and Slammiversary 2020 defenses.
  * Event names for some AEW TV rows are given as "AEW" because the show was not
    named in the opened text.
  * The first Impact tag reign length is disputed (380 / 382 / 383 days), so the
    page prints dates and "longest in the title's history," not a day count.
"""

ROWS = [
    # ---- Canadian and American independents
    dict(result="W", date="2013-09-01", promo="Indie", type="tag",
         event="IWL New Era 8", opponent="The Young Bucks",
         stip="With Josh Alexander as Monster Mafia", title="IWL Tag Team Championship"),
    dict(result="L", date="2014-05-24", promo="ROH",
         event="ROH TV", opponent="Silas Young",
         stip="Televised ROH debut, as #AllEgo", title=""),
    dict(result="W", date="2015-05-22", promo="Indie", type="tag",
         event="PWG DDT4, quarterfinal", opponent="World's Cutest Tag Team",
         stip="With Josh Alexander; Roderick Strong helped", title="PWG World Tag Team Championship"),
    dict(result="L", date="2015-05-22", promo="Indie", type="tag",
         event="PWG DDT4, semifinal", opponent="The Beaver Boys",
         stip="Titles lost the same night", title="PWG World Tag Team Championship"),
    dict(result="W", date="2015-06-20", promo="Indie",
         event="AAW", opponent="Josh Alexander",
         stip="Beat his own partner for the title", title="AAW Heavyweight Championship"),
    dict(result="L", date="2016-07-22", promo="Indie",
         event="AAW", opponent="Josh Prohibition",
         stip="Reign ends after 13 months", title="AAW Heavyweight Championship"),
    # ---- Impact Wrestling
    dict(result="W", date="2019-07-05", promo="Impact", type="tag", landmark=True,
         event="Bash at the Brewery", opponent="LAX",
         stip="The North win the titles; record reign begins", title="Impact World Tag Team Championship"),
    dict(result="W", date="2019-07-07", promo="Impact", type="tag",
         event="Slammiversary XVII", opponent="LAX and The Rascalz",
         stip="Three-way defense", title="Impact World Tag Team Championship"),
    dict(result="L", date="2020-07-21", promo="Impact", type="tag", landmark=True,
         event="Impact!", opponent="The Motor City Machine Guns",
         stip="Ends the longest reign in the title's history", title="Impact World Tag Team Championship"),
    dict(result="W", date="2020-10-24", promo="Impact", type="tag", landmark=True,
         event="Bound for Glory", opponent="MCMG, The Good Brothers, Ace Austin & Madman Fulton",
         stip="Four-way; second reign", title="Impact World Tag Team Championship"),
    dict(result="L", date="2020-11-14", promo="Impact", type="tag",
         event="Turning Point", opponent="The Good Brothers",
         stip="Second reign ends at 21 days", title="Impact World Tag Team Championship"),
    dict(result="L", date="2020-12-12", promo="Impact",
         event="Final Resolution", opponent="Karl Anderson",
         stip="Singles", title=""),
    # ---- AEW
    dict(result="L", date="2021-03-07", promo="AEW", landmark=True,
         event="Revolution", opponent="Scorpio Sky",
         stip="AEW debut as surprise entrant; Face of the Revolution ladder match", title=""),
    dict(result="L", date="2021-05-30", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Sting & Darby Allin",
         stip="Men of the Year, with Scorpio Sky", title=""),
    dict(result="W", date="2021-06-18", promo="AEW",
         event="AEW", opponent="Darby Allin",
         stip="Handicap match, with Scorpio Sky", title=""),
    dict(result="L", date="2021-07-14", promo="AEW",
         event="AEW", opponent="Darby Allin",
         stip="Coffin match", title=""),
    dict(result="L", date="2021-11-13", promo="AEW", type="tag",
         event="Full Gear", opponent="The Inner Circle",
         stip="Men of the Year and American Top Team; Jericho pins Lambert", title=""),
    dict(result="L", date="2023-07-01", promo="AEW", landmark=True,
         event="AEW", opponent="MJF",
         stip="First AEW world title shot, days after his face turn", title="AEW World Championship"),
    dict(result="L", date="2023-12-05", promo="AEW",
         event="AEW", opponent="Kenny Omega",
         stip="Last AEW match", title=""),
    dict(result="W", date="2024-02-10", promo="ROH",
         event="ROH", opponent="Anthony Henry",
         stip="Last ROH appearance", title=""),
    # ---- WWE NXT
    dict(result="L", date="2024-06-09", promo="WWE",
         event="NXT Battleground", opponent="Trick Williams",
         stip="First WWE title shot, 12 days after his debut", title="NXT Championship"),
    dict(result="W", date="2024-07-07", promo="WWE", landmark=True,
         event="NXT Heatwave", opponent="Trick Williams, Je'Von Evans, Shawn Spears",
         stip="Fatal four-way; wins the title", title="NXT Championship"),
    dict(result="L", date="2024-10-01", promo="WWE", landmark=True,
         event="NXT, CW premiere, Chicago", opponent="Trick Williams",
         stip="CM Punk as special referee; reign ends at 86 days", title="NXT Championship"),
    dict(result="L", date="2024-10-27", promo="WWE",
         event="NXT Halloween Havoc", opponent="Trick Williams",
         stip="Devil's Playground rematch", title="NXT Championship"),
    dict(result="L", date="2025-04-27", promo="TNA",
         event="TNA Rebellion", opponent="Joe Hendry, Frankie Kazarian",
         stip="Three-way; Hendry retains", title="TNA World Championship"),
    dict(result="W", date="2025-05-27", promo="WWE", landmark=True,
         event="NXT", opponent="Ricky Saints",
         stip="Wins the title; record reign begins", title="NXT North American Championship"),
    dict(result="W", date="2025-06-07", promo="WWE",
         event="Worlds Collide", opponent="Je'Von Evans, Rey Fenix, Laredo Kid",
         stip="Four-way; steals the pin to retain", title="NXT North American Championship"),
    dict(result="L", date="2026-02-07", promo="AAA", type="tag",
         event="AAA on Fox", opponent="Mr. Iguana & Lola Vice",
         stip="Chelsea Green injured and pulled; titles lost after 97 days", title="AAA World Mixed Tag Team Championship"),
    dict(result="L", date="2026-02-24", promo="WWE", landmark=True,
         event="NXT", opponent="Myles Borne",
         stip="Ends a 273-day reign, the longest in the title's history", title="NXT North American Championship"),
    dict(result="L", date="2026-04-14", promo="WWE",
         event="NXT", opponent="Tony D'Angelo",
         stip="Last NXT match", title="NXT Championship"),
    dict(result="W", date="2026-04-20", promo="WWE", landmark=True,
         event="Raw, after WrestleMania 42", opponent="Je'Von Evans",
         stip="Main-roster debut; Rusev helps", title=""),
    dict(result="L", date="2026-05-23", promo="WWE",
         event="Saturday Night's Main Event XLIV", opponent="Penta",
         stip="Title match", title="Intercontinental Championship"),
    dict(result="L", date="2026-08-31", promo="WWE",
         event="Raw", opponent="Dragon Lee",
         stip="Lee earns the title shot at Chad Gable", title=""),
    dict(result="W", date="2026-11-02", promo="WWE", landmark=True,
         event="Raw", opponent="Chad Gable",
         stip="Exposed turnbuckle, then the Egoplex; Gable's fifth defense", title="Intercontinental Championship"),
]

DATA = dict(
    slug="ethan-page",
    name="Ethan Page",
    realname="Julian Micevski",
    epithet="All Ego",
    hook="Record, Titles & The North",
    art="ethan-page",

    meta_desc=("Ethan Page: Canadian indies, The North with Josh Alexander and the longest Impact "
               "tag title reign, Men of the Year in AEW, NXT Champion 2024, a record North "
               "American title reign, and Intercontinental Champion in 2026. Sourced."),
    og_desc=("From Stoney Creek indies to the Intercontinental title. Two Impact tag reigns, NXT "
             "gold, and a record North American run. Every fact sourced."),
    tw_desc="Ethan Page: The North, Men of the Year, NXT Champion, and the Intercontinental Champion who beat Chad Gable.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2006",
    height_imp="6&#8242;2&#8243;",
    weight_lb="225",
    vitals_tagline="Julian Logan &middot; #AllEgo &middot; The North",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Shop", sub="Official merch", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="N", title="WWE on Netflix", sub="Watch Raw", tag="Watch",
             href="https://www.netflix.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Ethan_Page"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Intercontinental Champion &middot; NXT Champion 2024 &middot; 2&times; Impact World Tag Team Champion",
    hero_tag="Stoney Creek, Ontario &middot; billed from Hamilton &middot; <em>Canadian indies &middot; Impact "
             "&middot; AEW &middot; NXT &middot; Raw &middot; 2006&ndash;present</em>",
    now_label="NOW",
    now_bold="Intercontinental Champion, Raw",
    now_tail=(" &middot; won the title from Chad Gable on November 2, 2026; Rey Fenix became "
              "his No. 1 contender on November 9, with no match date set"),
    hstats=[
        dict(value="2",    x=True,  label="Impact Tag Reigns"),
        dict(value="86",   x=False, label="Days as NXT Champ"),
        dict(value="273",  x=False, label="Days as N.A. Champ"),
        dict(value="2026", x=False, label="IC Champion"),
    ],
    ghost_link="From Stoney Creek indies to the Intercontinental title",
    vlabel="Est. 2006 &middot; Stoney Creek, Ontario",
    mono="EP",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ethan Page</b> was born Julian Micevski on September 20, 1989 in Stoney Creek, "
        "Ontario. He is of Macedonian and Serbian descent and holds black belts in karate and "
        "taekwondo. He debuted on November 12, 2006 as Julian Logan in Brantford, Ontario. "
        "In 2011 he and Josh Alexander formed Monster Mafia. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">AIW Absolute Championship reigns, 2013 to 2015</span></span>'
        "He won the AIW Absolute title three times, the AAW Heavyweight title from Alexander, "
        "and tag gold in Alpha-1, IWL, AAW and PWG. In Evolve he feuded with Johnny Gargano and "
        "held the tag titles for a night with ACH.",

        "Impact signed him in 2017 as Chandler Park, the cousin of Joseph Park. He came back as "
        "Ethan Page in October 2018 and reunited with Alexander as The North in April 2019. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">Impact World Tag Team Championship reigns as The North</span></span>'
        "They beat LAX for the Impact World Tag Team Championship at Bash at the Brewery on July "
        "5, 2019. They held it until July 21, 2020, the longest reign in the title's history. "
        "They won it back at Bound for Glory on October 24, 2020 and lost it to The Good "
        "Brothers three weeks later. Impact wrote him out at Hard To Kill in January 2021.",

        "He debuted in AEW at Revolution on March 7, 2021 as the surprise entrant in the Face of "
        "the Revolution ladder match. Scorpio Sky won it, and the two became Men of the Year. "
        "Sting and Darby Allin beat them at Double or Nothing. They sided with Dan Lambert's "
        "American Top Team, and Page helped Sky win the TNT title in March 2022. He later joined "
        "The Firm, turned face in June 2023, and lost to MJF for the AEW World Championship on "
        "July 1, 2023.",

        "Some figures need care. Two Wikipedia articles give the first Impact tag reign as 380 "
        "and 383 days, and the calendar count is 382. This page prints the dates instead. The "
        "current Wikipedia names Rip Impact and Ernie Moore as trainers, while an older version "
        "names Ernie Moore, Michael Elgin and Adam Flash. His 6 foot 2, 225 pound size is billed, "
        "not measured.",

        "Page arrived in NXT on May 28, 2024 by attacking champion Trick Williams. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">86</span>'
        '<span class="pull-cap">days as NXT Champion, July 7 to October 1, 2024</span></span>'
        "He lost to Williams at Battleground, then won the NXT Championship in a fatal four-way "
        "at Heatwave on July 7, 2024. Williams took it back on NXT's CW premiere on October 1 "
        "with CM Punk as referee. On May 27, 2025 Page beat Ricky Saints for the NXT North "
        "American Championship. He kept it 273 days, until Myles Borne beat him on February 24, "
        "2026. It was reported as the longest reign in the title's history.",

        "In the same run he challenged Joe Hendry for the TNA World Championship at Rebellion in "
        "April 2025 and held the AAA Mixed Tag titles with Chelsea Green for 97 days. He was "
        "called up to Raw the night after WrestleMania 42 and beat Je'Von Evans in his debut "
        "with help from Rusev. Penta beat him for the Intercontinental Championship at Saturday "
        "Night's Main Event on May 23, 2026.",

        '<span class="pull" aria-hidden="true"><span class="pull-fig">5</span>'
        '<span class="pull-cap">defenses Chad Gable made before Page took the title</span></span>'
        "On October 19 he attacked Chad Gable and Rey Mysterio after Gable's triple threat "
        "defense. On Raw on November 2, 2026 he beat Gable for the Intercontinental "
        "Championship. He kicked Gable into an exposed turnbuckle and won with the Egoplex. "
        "On November 9 Rey Fenix became his No. 1 contender. As of November 16, 2026 he is the "
        "champion and no date for that match has been set.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "AEW", "Impact", "TNA", "ROH", "AAA", "Indie"],
        promo_labels={"WWE": "WWE", "AEW": "AEW", "Impact": "Impact", "TNA": "TNA",
                      "ROH": "ROH", "AAA": "AAA", "Indie": "Independents"},
        stats=[
            ("2&times;", "Impact tag reigns"),
            ("1&times;", "NXT Championship"),
            ("273",      "Days as N.A. champ"),
            ("1&times;", "Intercontinental title"),
            ("2024",     "NXT title win"),
            ("2006",     "Debut"),
        ],
        lead=("Documented bouts from 2013 to 2026, a highlight subset and not a career count. No "
              "career win&ndash;loss total is published because none was verified. Some "
              "independent and AEW TV rows name only the promotion because the show was not "
              "named in the source. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",   "Intercontinental reign"),
            ("86",  "Days as NXT Champion"),
            ("273", "Days as N.A. Champion"),
            ("2",   "Impact tag reigns"),
        ],
        lead="Singles gold in three promotions and tag gold in seven, most of it with Josh Alexander.",
        rows=[
            dict(ic="IC", name="Intercontinental Championship", count="1",
                 sub="November 2, 2026, Raw, from Chad Gable &middot; <b>current</b> &middot; "
                     "Rey Fenix named No. 1 contender November 9"),
            dict(ic="NX", name="NXT Championship", count="1",
                 sub="July 7, 2024, Heatwave, fatal four-way &middot; lost to Trick Williams "
                     "October 1, 2024 &middot; <b>86 days</b>"),
            dict(ic="NA", name="NXT North American Championship", count="1",
                 sub="May 27, 2025, from Ricky Saints &middot; lost to Myles Borne February 24, "
                     "2026 &middot; <b>273 days</b>, reported as the longest reign"),
            dict(ic="IM", name="Impact World Tag Team Championship", count="2",
                 sub="With Josh Alexander as The North &middot; July 5, 2019 from LAX to July "
                     "21, 2020 (MCMG), the longest reign in the title's history &middot; October "
                     "24, 2020 at Bound for Glory to November 14, 2020 (The Good Brothers), 21 days"),
            dict(ic="AA", name="AAA World Mixed Tag Team Championship", count="1",
                 sub="With Chelsea Green &middot; November 2, 2025 to February 7, 2026 &middot; 97 days"),
            dict(ic="AW", name="AAW", count="2",
                 sub="Heavyweight Championship, June 20, 2015 from Josh Alexander to July 22, "
                     "2016 &middot; Tag Team Championship with Michael Elgin, December 30, 2013"),
            dict(ic="AI", name="AIW Absolute Championship", count="3",
                 sub="Three reigns, June 2013 to November 2015"),
            dict(ic="A1", name="Alpha-1 Wrestling", count="4",
                 sub="Tag Team Championship twice (with Cody Rhodes, with Josh Alexander) "
                     "&middot; Alpha Male Championship &middot; Outer Limits Championship"),
            dict(ic="TT", name="Other tag titles", count="5",
                 sub="With Alexander: PWG World Tag Team (May 22, 2015, won and lost the same "
                     "night) &middot; IWL (from The Young Bucks, 2013&ndash;2014) &middot; FPW "
                     "&middot; PWR (2019) &middot; IWC &middot; plus Evolve Tag Team with ACH (2017)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups, and the one that matters most is a two-man team from Ontario.",
        cards=[
            dict(era="Indies &middot; Impact &middot; 2011&ndash;2021",
                 name="Monster Mafia / The North",
                 members="Ethan Page, Josh Alexander",
                 desc="Debuted September 24, 2011. Split in 2015 when Alexander retired, reunited "
                      "in Impact in 2019 as The North. Two Impact tag reigns, the first the "
                      "longest in the title's history. No. 4 in the 2020 PWI Tag Team 50."),
            dict(era="Evolve &middot; 2017",
                 name="Troll Boyz",
                 members="Ethan Page, ACH",
                 desc="Won the Evolve Tag Team Championship on September 22, 2017 and lost it "
                      "the next night."),
            dict(era="AEW &middot; 2021&ndash;2022",
                 name="Men of the Year",
                 members="Ethan Page, Scorpio Sky; allied with Dan Lambert's American Top Team",
                 desc="Formed after Revolution 2021. Page credits Tony Khan with the pairing. "
                      "Sky won the TNT title in March 2022 with Page's help. Lambert's exit in "
                      "mid-2022 ended the team."),
            dict(era="AEW &middot; 2022&ndash;2023",
                 name="The Firm",
                 members="Stokely Hathaway's group",
                 desc="Joined around All Out 2022. Matt Hardy won his contract on May 28, 2023, "
                      "and Page turned face a month later."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names, two of them in Impact alone.",
        cards=[
            dict(mono="JL", era="Indies &middot; 2006", name="Julian Logan",
                 desc="His debut name, at a Pure Wrestling Association show in Brantford."),
            dict(mono="AE", era="ROH &middot; indies &middot; 2014", name="#AllEgo",
                 desc="His ROH TV debut name, May 24, 2014. The All Ego tag stayed with him."),
            dict(mono="CP", era="Impact &middot; 2017&ndash;2018", name="Chandler Park",
                 desc="Introduced November 30, 2017 as the cousin of Joseph Park."),
            dict(mono="EP", era="2018&ndash;present", name="Ethan Page",
                 desc="From his October 4, 2018 Impact return through AEW, NXT and Raw."),
            dict(mono="KM", era="Impact &middot; 2020&ndash;2021", name="The Karate Man",
                 desc="The storyline character who \"killed\" Ethan Page at Hard To Kill on "
                      "January 16, 2021 to write him out of Impact."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty years, from Brantford to the Intercontinental title.",
        rows=[
            dict(year="2006", title="Debut",
                 desc="Debuts as Julian Logan on November 12 in Brantford, Ontario."),
            dict(year="2011", title="Monster Mafia",
                 desc="Forms a team with Josh Alexander on September 24."),
            dict(year="2013", title="Indie gold",
                 desc="IWL tag titles from The Young Bucks, AAW tag titles with Michael Elgin, "
                      "first AIW Absolute reign."),
            dict(year="2014", title="Evolve and ROH",
                 desc="Evolve debut May 9, ROH TV debut as #AllEgo May 24."),
            dict(year="2015", title="PWG and AAW",
                 desc="PWG tag titles won and lost on May 22, AAW Heavyweight title from "
                      "Alexander June 20, Gargano \"I Quit\" match in October."),
            dict(year="2017", title="Impact",
                 desc="Evolve tag titles with ACH in September, Impact debut as Chandler Park "
                      "November 30."),
            dict(year="2019", title="The North",
                 desc="Reunites with Alexander in April and wins the Impact tag titles July 5."),
            dict(year="2020", title="Record reign",
                 desc="Loses the titles July 21 after the longest reign in their history, "
                      "regains them October 24, loses them November 14."),
            dict(year="2021", title="AEW",
                 desc="Written out of Impact January 16. AEW debut March 7. Men of the Year "
                      "with Scorpio Sky."),
            dict(year="2023", title="Face turn",
                 desc="Matt Hardy wins his contract in May, face turn June 30, MJF title match "
                      "July 1, last AEW match December 5."),
            dict(year="2024", title="NXT Champion",
                 desc="NXT debut May 28, NXT Championship July 7, loses it October 1."),
            dict(year="2025", title="North American Champion",
                 desc="TNA Rebellion title match April 27, North American title May 27, AAA "
                      "Mixed Tag titles with Chelsea Green November 2."),
            dict(year="2026", title="Raw and the IC title",
                 desc="Loses the North American title February 24, Raw debut April 20, beats "
                      "Chad Gable for the Intercontinental title November 2."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="One partner, one NXT rival, and a run of Raw challengers.",
        cards=[
            dict(name="Josh Alexander",
                 desc="His partner in Monster Mafia and The North, with two Impact tag reigns. "
                      "Page also beat him for the AAW Heavyweight title in 2015."),
            dict(name="Trick Williams",
                 desc="Page attacked him on his NXT debut, lost to him at Battleground, took the "
                      "NXT title in a four-way at Heatwave, then lost it back on October 1, 2024."),
            dict(name="Chad Gable",
                 desc="Page attacked Gable on October 19, 2026 and beat him for the "
                      "Intercontinental title on November 2."),
            dict(name="Rey Fenix",
                 desc="Lost the Worlds Collide 2025 four-way to Page. Became his No. 1 contender "
                      "on November 9, 2026."),
            dict(name="Penta",
                 desc="Beat Page for the Intercontinental title at Saturday Night's Main Event "
                      "on May 23, 2026."),
            dict(name="Darby Allin",
                 desc="Beat Men of the Year with Sting at Double or Nothing 2021. Page won a "
                      "handicap match, then lost a coffin match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Milestones &amp; Recognition",
        lead="The firsts and the records that stand out on paper.",
        rows=[
            dict(when="2020", title="Longest Impact tag reign", kind="Record",
                 desc="The North, July 5, 2019 to July 21, 2020."),
            dict(when="2020", title="PWI Tag Team 50, No. 4", kind="Ranking",
                 desc="The North, with Josh Alexander."),
            dict(when="2024", title="NXT Champion", kind="Title",
                 desc="Heatwave, July 7, 2024, six weeks after his NXT debut."),
            dict(when="2026", title="Longest N.A. title reign", kind="Record",
                 desc="273 days, as reported when Myles Borne ended it."),
            dict(when="2025&ndash;26", title="WWE 2K25 and WWE 2K26", kind="Video game",
                 desc="Playable in WWE 2K25 and on the WWE 2K26 roster."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2",   "Impact tag reigns"),
            ("273", "Days as N.A. champ"),
            ("3",   "Promotions with major gold"),
        ],
        rows=[
            dict(name="Longest Impact World Tag Team reign",
                 sub="With Josh Alexander, July 5, 2019 to July 21, 2020."),
            dict(name="NXT Champion six weeks after debuting",
                 sub="Debut May 28, 2024; title at Heatwave July 7, 2024."),
            dict(name="Longest NXT North American title reign",
                 sub="273 days, May 27, 2025 to February 24, 2026."),
            dict(name="Champion in Impact, WWE and AAA",
                 sub="Impact tag, NXT, North American and Intercontinental, AAA Mixed Tag."),
            dict(name="Won and lost the PWG tag titles in one night",
                 sub="DDT4, May 22, 2015, quarterfinal win, semifinal loss."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Ethan Page", href="https://en.wikipedia.org/wiki/Ethan_Page"),
        dict(k="Wikipedia", v="The North", href="https://en.wikipedia.org/wiki/The_North_(professional_wrestling)"),
        dict(k="F4W", v="Impact tag titles change at Bash at the Brewery",
             href="https://www.f4wonline.com/tna-news/tag-team-titles-change-hands-impact-bash-brewery-287361"),
        dict(k="Bleacher Report", v="Sting and Allin beat Men of the Year",
             href="https://bleacherreport.com/articles/2943794-sting-darby-allin-beat-scorpio-sky-ethan-page-at-aew-double-or-nothing-2021"),
        dict(k="F4W", v="NXT Champion at Heatwave",
             href="https://www.f4wonline.com/news/nxt/ethan-page-crowned-nxt-champion-at-heatwave"),
        dict(k="POST Wrestling", v="North American title win, 2025",
             href="https://www.postwrestling.com/2025/05/27/ethan-page-wins-nxt-north-american-championship/"),
        dict(k="WWE.com", v="Raw, November 2, 2026: IC title win",
             href="https://www.wwe.com/shows/raw/2026-11-02/results"),
        dict(k="Fightful", v="Fenix becomes No. 1 contender", href="https://www.fightful.com/?p=338266"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ethan-page.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Ethan Page's real name?",
            a="Julian Micevski. He was born on September 20, 1989 in Stoney Creek, Ontario, and "
              "debuted in 2006 as Julian Logan.",
            q_ld="What is Ethan Page's real name?",
            a_ld="Ethan Page's real name is Julian Micevski. He was born on September 20, 1989 in "
                 "Stoney Creek, Ontario, Canada."),
        dict(
            q="Is Ethan Page the Intercontinental Champion?",
            a="Yes. He beat Chad Gable on Raw on November 2, 2026, kicking him into an exposed "
              "turnbuckle and finishing with the Egoplex. It was Gable's fifth defense.",
            q_ld="When did Ethan Page win the Intercontinental Championship?",
            a_ld="Ethan Page won the WWE Intercontinental Championship from Chad Gable on Raw on "
                 "November 2, 2026."),
        dict(
            q="Who is Ethan Page's next challenger?",
            a="Rey Fenix. He won a triple threat over Gable and Big Cass on Raw on November 9, "
              "2026 to become No. 1 contender. As of November 16 no date had been set.",
            q_ld="Who is the No. 1 contender to Ethan Page's Intercontinental title?",
            a_ld="Rey Fenix became the No. 1 contender to Ethan Page's Intercontinental "
                 "Championship on WWE Raw on November 9, 2026."),
        dict(
            q="Who were The North?",
            a="Ethan Page and Josh Alexander. They first teamed as Monster Mafia in 2011 and "
              "won the Impact World Tag Team Championship twice as The North. The first reign, "
              "July 5, 2019 to July 21, 2020, is the longest in the title's history.",
            q_ld="How many times did The North win the Impact World Tag Team Championship?",
            a_ld="The North, Ethan Page and Josh Alexander, won the Impact World Tag Team "
                 "Championship twice: from LAX on July 5, 2019 and at Bound for Glory on "
                 "October 24, 2020."),
        dict(
            q="How long was The North's first Impact tag title reign?",
            a="Sources differ. Wikipedia gives 380 days on Page's article and 383 on The North's, "
              "and the calendar count from July 5, 2019 to July 21, 2020 is 382. All agree it "
              "is the longest reign in the title's history.",
            q_ld="Who did The North lose the Impact tag titles to in 2020?",
            a_ld="The North lost the Impact World Tag Team Championship to The Motor City "
                 "Machine Guns on Impact on July 21, 2020, and their second reign ended against "
                 "The Good Brothers at Turning Point on November 14, 2020."),
        dict(
            q="Who were Men of the Year in AEW?",
            a="Ethan Page and Scorpio Sky, paired after Page's AEW debut at Revolution 2021. They "
              "lost to Sting and Darby Allin at Double or Nothing 2021 and later sided with Dan "
              "Lambert's American Top Team.",
            q_ld="Who was in Men of the Year in AEW?",
            a_ld="Men of the Year was the AEW tag team of Ethan Page and Scorpio Sky, formed in "
                 "March 2021."),
        dict(
            q="Was Ethan Page NXT Champion?",
            a="Yes. He won a fatal four-way at NXT Heatwave on July 7, 2024 and held the title "
              "86 days, until Trick Williams beat him on October 1, 2024.",
            q_ld="When did Ethan Page win the NXT Championship?",
            a_ld="Ethan Page won the NXT Championship at NXT Heatwave on July 7, 2024 in a fatal "
                 "four-way with Trick Williams, Je'Von Evans and Shawn Spears."),
        dict(
            q="How long did Ethan Page hold the NXT North American Championship?",
            a="273 days. He beat Ricky Saints on May 27, 2025 and lost to Myles Borne on February "
              "24, 2026. It was reported as the longest reign in the title's history.",
            q_ld="Who ended Ethan Page's NXT North American Championship reign?",
            a_ld="Myles Borne beat Ethan Page for the NXT North American Championship on NXT on "
                 "February 24, 2026, ending a 273-day reign."),
        dict(
            q="Who did Ethan Page wrestle in his Raw debut?",
            a="Je'Von Evans, on the Raw after WrestleMania 42 on April 20, 2026. Page won with "
              "help from Rusev.",
            q_ld="When did Ethan Page debut on WWE Raw?",
            a_ld="Ethan Page debuted on WWE Raw on April 20, 2026, defeating Je'Von Evans."),
        dict(
            q="Was Ethan Page Chandler Park in Impact?",
            a="Yes. He debuted in Impact on November 30, 2017 as Chandler Park, the cousin of "
              "Joseph Park, and returned as Ethan Page in October 2018.",
            q_ld="Who played Chandler Park in Impact Wrestling?",
            a_ld="Ethan Page played Chandler Park in Impact Wrestling from November 2017."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Julian Micevski"),
        dict(label="Born", value="September 20, 1989", sub="Stoney Creek, Ontario &middot; age 37"),
        dict(label="Billed from", value="Hamilton, Ontario"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm, as billed"),
        dict(label="Weight", value="225 lb", sub="102 kg &middot; as billed"),
        dict(label="Trained by", value="Ernie Moore &middot; Rip Impact", sub="mentor Michael Elgin"),
        dict(label="Debut", value="November 12, 2006", sub="as Julian Logan"),
        dict(label="Finishers", value="Egoplex &middot; Twisted Grin"),
        dict(label="Title", value="Intercontinental", sub="since November 2, 2026"),
        dict(label="Brand", value="Raw", sub="since April 20, 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1989-09-20",
    bornplace="Stoney Creek, Ontario, Canada",
    nationality="Canada",
    height_cm=188,
    weight_kg=102,
    ld=dict(
        alternateName=["Julian Micevski", "Julian Logan", "Chandler Park", "#AllEgo"],
        award=["WWE Intercontinental Championship (2026)",
               "NXT Championship (1 reign, 2024)",
               "NXT North American Championship (1 reign, 2025-2026)",
               "Impact World Tag Team Championship (2 reigns, with Josh Alexander)",
               "AAA World Mixed Tag Team Championship (with Chelsea Green)"],
        knowsAbout=["Professional wrestling", "WWE", "WWE NXT", "All Elite Wrestling",
                    "Impact Wrestling", "Ring of Honor"],
        description="Ethan Page is a Canadian professional wrestler signed to WWE. A former NXT "
                    "Champion and record-holding NXT North American Champion, he won two Impact "
                    "World Tag Team Championships with Josh Alexander as The North and became "
                    "WWE Intercontinental Champion in November 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Ethan_Page"],
    ),
)
