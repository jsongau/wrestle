# -*- coding: utf-8 -*-
"""Lance Storm - dossier data.

Compiled November 9, 2026, from data/lance-storm.md (every fact there carries a
URL). New page: nothing harvested. Status: TNA Wrestling producer, as last
reported in June 2026 (Fightful, June 11, 2026). No August to November 2026
report about his role was found, so the "now" line says "as last reported."

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any Storm match was opened in a
    source, and the brief forbids inventing one.
  * No walk-out band. His entrance themes were not confirmed in an opened source.
  * No social links. No official account was verified.
  * Storm Wrestling Academy graduates are not named. No opened source listed them.
  * Undated bouts (ECW debut vs Balls Mahoney, Heat Wave 1997 vs Taz, the 1994
    Night of the Legends street fight, the May 28, 2001 Raw invasion) are in the
    prose, not the record table.
  * WCW Cruiserweight win date: not found. It sits in the titles list, not the table.
"""

ROWS = [
    # ---- Canada
    dict(result="D", date="1990-10-02", promo="IND", landmark=True,
         event="Canadian Wrestling Connection, Ponoka", opponent="Chris Jericho",
         stip="Time-limit draw; his debut, against his classmate", title=""),
    # ---- ECW
    dict(result="L", date="1997-04-13", promo="ECW",
         event="Barely Legal", opponent="Rob Van Dam",
         stip="Pinned at the Philadelphia pay-per-view", title=""),
    dict(result="W", date="1997-12-06", promo="ECW", type="tag", landmark=True,
         event="Better Than Ever", opponent="The Can-Am Express; Axl Rotten & Balls Mahoney",
         stip="Three-way, with Chris Candido; first ECW tag reign, 203 days",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="1998-03-01", promo="ECW", type="tag",
         event="Living Dangerously", opponent="Shane Douglas & Chris Candido",
         stip="With Al Snow, who pinned the world champion", title=""),
    dict(result="L", date="1998-06-27", promo="ECW", type="tag",
         event="Hardcore TV, Philadelphia", opponent="Rob Van Dam & Sabu",
         stip="With Candido; titles change hands", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-01-10", promo="ECW",
         event="Guilty as Charged 1999", opponent="Rob Van Dam",
         stip="Title challenge", title="ECW World Television Championship"),
    dict(result="W", date="1999-05-16", promo="ECW",
         event="Hardcore Heaven 1999", opponent="Tommy Dreamer",
         stip="Pinfall", title=""),
    dict(result="W", date="2000-01-09", promo="ECW", type="tag", landmark=True,
         event="Guilty as Charged 2000", opponent="Tommy Dreamer & Raven",
         stip="The Impact Players, with Justin Credible, win the titles",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-02-26", promo="ECW", type="tag",
         event="Hardcore TV, Cincinnati", opponent="Tommy Dreamer & Masato Tanaka",
         stip="Titles lost after 48 days", title="ECW World Tag Team Championship"),
    dict(result="W", date="2000-03-12", promo="ECW", type="tag",
         event="Living Dangerously 2000", opponent="Mike Awesome & Raven; Tommy Dreamer & Masato Tanaka",
         stip="Three-way dance; third reign, vacated April 22", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-05-14", promo="ECW", landmark=True,
         event="Hardcore Heaven 2000", opponent="Justin Credible",
         stip="Main event against his own partner; last ECW appearance",
         title="ECW World Heavyweight Championship"),
    # ---- WCW
    dict(result="W", date="2000-07-18", promo="WCW", landmark=True,
         event="Nitro, Auburn Hills", opponent="Mike Awesome",
         stip="Tournament final for the vacant title; renamed it the Canadian Heavyweight title",
         title="WCW United States Championship"),
    dict(result="W", date="2000-07-24", promo="WCW",
         event="WCW, Cleveland", opponent="Big Vito",
         stip="Submission; his second WCW title in a week", title="WCW Hardcore Championship"),
    dict(result="L", date="2000-08-07", promo="WCW",
         event="Nitro, Denver", opponent="Booker T",
         stip="World title shot", title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-09-17", promo="WCW",
         event="Fall Brawl 2000", opponent="General Rection",
         stip="Jim Duggan as referee; title retained", title="WCW United States Championship"),
    dict(result="L", date="2000-09-22", promo="WCW",
         event="House show, Amarillo", opponent="Terry Funk",
         stip="Title change WCW never recognized", title="WCW United States Championship"),
    dict(result="W", date="2000-09-23", promo="WCW",
         event="House show, Lubbock", opponent="Terry Funk",
         stip="Wins it back the next night; second reign", title="WCW United States Championship"),
    dict(result="L", date="2000-10-29", promo="WCW", type="tag",
         event="Halloween Havoc 2000", opponent="General Rection",
         stip="Handicap, Storm and Jim Duggan; title lost", title="WCW United States Championship"),
    dict(result="W", date="2000-11-10", promo="WCW",
         event="Nitro, London", opponent="General Rection",
         stip="Third reign; aired November 13", title="WCW United States Championship"),
    dict(result="L", date="2000-11-26", promo="WCW",
         event="Mayhem 2000", opponent="General Rection",
         stip="Title lost", title="WCW United States Championship"),
    dict(result="W", date="2000-12-17", promo="WCW",
         event="Starrcade 2000", opponent="Ernest Miller",
         stip="Submission", title=""),
    dict(result="L", date="2001-02-18", promo="WCW",
         event="SuperBrawl Revenge", opponent="Ernest Miller",
         stip="Singles", title=""),
    dict(result="W", date="2001-03-18", promo="WCW", type="tag", landmark=True,
         event="Greed", opponent="Konnan & Hugh Morrus",
         stip="With Mike Awesome, on WCW's final pay-per-view", title=""),
    # ---- WWF / WWE
    dict(result="L", date="2001-07-22", promo="WWF", type="tag",
         event="Invasion", opponent="Edge & Christian",
         stip="With Mike Awesome, for the Alliance", title=""),
    dict(result="W", date="2001-07-23", promo="WWF", landmark=True,
         event="Raw is War, Buffalo", opponent="Albert",
         stip="Wins the title the night after Invasion", title="WWF Intercontinental Championship"),
    dict(result="L", date="2001-08-19", promo="WWF",
         event="SummerSlam 2001", opponent="Edge",
         stip="Title lost after 27 days", title="WWF Intercontinental Championship"),
    dict(result="W", date="2001-12-17", promo="WWF", landmark=True,
         event="Raw", opponent="The Rock",
         stip="Upset, with help from Test, in his return from the storyline firing", title=""),
    dict(result="L", date="2002-01-20", promo="WWF",
         event="Royal Rumble 2002", opponent="The Rumble field",
         stip="Eliminated by Al Snow", title=""),
    dict(result="W", date="2002-07-21", promo="WWE", type="tag", landmark=True,
         event="Vengeance 2002", opponent="Hulk Hogan & Edge",
         stip="The Un-Americans, Storm and Christian, win the tag titles",
         title="World Tag Team Championship"),
    dict(result="L", date="2002-09-23", promo="WWE", type="tag",
         event="WWE TV", opponent="Kane & The Hurricane",
         stip="With Christian; titles lost", title="World Tag Team Championship"),
    dict(result="W", date="2003-01-06", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Booker T & Goldust",
         stip="With William Regal; second reign", title="World Tag Team Championship"),
    dict(result="L", date="2003-01-19", promo="WWE", type="tag",
         event="Royal Rumble 2003", opponent="The Dudley Boyz",
         stip="With Regal; titles lost", title="World Tag Team Championship"),
    dict(result="W", date="2003-01-20", promo="WWE", type="tag",
         event="Raw", opponent="The Dudley Boyz",
         stip="With Regal; titles back the next night, third reign", title="World Tag Team Championship"),
    dict(result="W", date="2003-02-23", promo="WWE", type="tag",
         event="No Way Out 2003", opponent="Kane & Rob Van Dam",
         stip="With Regal; titles retained", title="World Tag Team Championship"),
    dict(result="L", date="2003-03-31", promo="WWE", type="tag",
         event="Raw", opponent="Kane & Rob Van Dam; The Dudley Boyz",
         stip="With Chief Morley, three-way elimination; fourth reign ends after a week",
         title="World Tag Team Championship"),
    dict(result="L", date="2003-05-18", promo="WWE",
         event="Judgment Day 2003", opponent="Battle royal field",
         stip="Battle royal for the vacant title, won by Christian", title="WWE Intercontinental Championship"),
    dict(result="L", date="2003-06-16", promo="WWE",
         event="Raw", opponent="Garrison Cade",
         stip="The \"boring\" storyline with Steve Austin", title=""),
    dict(result="L", date="2003-12-14", promo="WWE", type="tag",
         event="Armageddon 2003", opponent="Tag team turmoil field",
         stip="With Val Venis; won by Ric Flair & Batista", title="World Tag Team Championship"),
    dict(result="W", date="2004-04-19", promo="WWE", landmark=True,
         event="Calgary Saddledome", opponent="Steven Richards",
         stip="His last regular match, in his adopted hometown", title=""),
    # ---- after full-time
    dict(result="W", date="2005-06-12", promo="ECW", landmark=True,
         event="ECW One Night Stand", opponent="Chris Jericho",
         stip="Justin Credible helped; the ECW reunion show", title=""),
    dict(result="L", date="2006-04-01", promo="ROH",
         event="Ring of Honor", opponent="Bryan Danielson",
         stip="World title challenge", title="ROH World Championship"),
    dict(result="L", date="2009-07-25", promo="ROH",
         event="Ring of Honor", opponent="Chris Hero",
         stip="Singles", title=""),
    dict(result="L", date="2016-04-02", promo="IND", landmark=True,
         event="OMEGA", opponent="Matt Hardy",
         stip="Missy Hyatt in his corner; his final match", title="OMEGA Heavyweight Championship"),
]

DATA = dict(
    slug="lance-storm",
    name="Lance Storm",
    realname="Lance Timothy Evers",
    epithet="The Impact Player",
    hook="Record, Titles &amp; the Fundamentals",
    art="lance-storm",

    meta_desc=("Lance Storm: Calgary-trained technician, three-time ECW tag champion with Chris "
               "Candido and Justin Credible, three-time WCW US champion and Team Canada leader, "
               "WWF Intercontinental champion, four-time World Tag champion with Christian and "
               "William Regal, trainer and TNA producer. Full sourced record."),
    og_desc=("Lance Storm, sourced: the Impact Players, three WCW belts at once, the Canadian "
             "Heavyweight joke, the Un-Americans, the Storm Wrestling Academy and his TNA producer role."),
    tw_desc="Lance Storm: three WCW titles at once, seven tag title reigns across ECW and WWE, and a reputation as the most serious man on the mic.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1990",
    height_imp="5&#8242;11&#8243;",
    weight_lb="231",
    vitals_tagline="If I could be serious for a moment",
    support_note="Watch &middot; Profile",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com alumni page",
             tag="Visit", href="https://www.wwe.com/superstars/lancestorm"),
        dict(ic="W", title="Biography", sub="Wikipedia",
             tag="Read", href="https://en.wikipedia.org/wiki/Lance_Storm"),
        dict(ic="TNA", title="TNA Wrestling", sub="Where he produces",
             tag="Visit", charity=True, href="https://www.tnawrestling.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW tag champion &middot; WCW US champion &middot; WWF Intercontinental champion",
    hero_tag="Sarnia, Ontario &middot; billed from Calgary, Alberta &middot; <em>Smoky Mountain &middot; "
             "WAR &middot; ECW &middot; WCW &middot; WWF/WWE &middot; 1990&ndash;2016 in the ring</em>",
    now_label="NOW",
    now_bold="TNA producer",
    now_tail=(" &middot; as last reported in June 2026, back from nasal surgery for Slammiversary; "
              "full-time in-ring career ended April 19, 2004, final match April 2, 2016"),
    hstats=[
        dict(value="7",  x=True,  label="Tag Title Reigns, ECW &amp; WWE"),
        dict(value="3",  x=True,  label="WCW US Title Reigns"),
        dict(value="3",  x=False, label="WCW Belts at Once"),
        dict(value="1",  x=True,  label="Intercontinental Title"),
    ],
    ghost_link="From the Calgary camp to the producer's chair",
    vlabel="Est. 1990 &middot; Sarnia, Ontario",
    mono="LS",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Lance Storm</b> made seriousness a gimmick and fundamentals a selling point. He "
        "won seven tag title reigns between ECW and WWE, three WCW United States Championship "
        "reigns, and the WWF Intercontinental Championship. He did it as the man who opened "
        "promos with &ldquo;If I could be serious for a moment.&rdquo; Born Lance Timothy Evers "
        "in Sarnia, Ontario, on April 3, 1969, he played volleyball at Wilfrid Laurier "
        "University before he ever stepped into a ring. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">tag title reigns: three in ECW, four World Tag Team reigns in WWF/WWE</span></span>'
        "He debuted on October 2, 1990 in Ponoka, Alberta, wrestling his classmate Chris Jericho "
        "to a time-limit draw.",

        "His training is often filed under the Hart Dungeon, and WWE.com calls him a Hart "
        "Dungeon alumnus. Wikipedia tells it differently. Storm trained at the Hart Brothers "
        "Wrestling Camp at the Silver Dollar Action Centre in Calgary, under Ed Langley and Brad "
        "Young. Jericho, his classmate, has said Keith Hart's only involvement was a short visit "
        "to collect fees. So the Hart name was on the door, but the teaching came from Langley "
        "and Young. This page uses that account and notes WWE's billing.",

        "The 1990s were spent abroad and on the road. He and Jericho toured Japan for Frontier "
        "Martial-Arts Wrestling in 1991, worked Smoky Mountain Wrestling as the Thrillseekers in "
        "1994, and Storm won the CWA World Junior Heavyweight title twice in Austria and Germany. "
        "From November 1995 to January 1998 he wrestled for Genichiro Tenryu's WAR in Japan, "
        "winning its International Junior Heavyweight Tag Team title twice with Yuji Yasuraoka. "
        'In 1997 he joined <a href="/promotions/ecw/">ECW</a>. '
        '<span class="pull" aria-hidden="true"><span class="pull-fig">203</span>'
        '<span class="pull-cap">days as ECW tag champion with Chris Candido, December 1997 to June 1998</span></span>'
        "He won the ECW World Tag Team Championship with Chris Candido on December 6, 1997, "
        "then formed the Impact Players with Justin Credible in 1999, with Dawn Marie at "
        "ringside. They won the titles twice in 2000. He also worked as an ECW booker.",

        "WCW signed him in mid-2000 and gave him the best run of his career. He won the vacant "
        "United States Championship from Mike Awesome on July 18, 2000 and announced it was now "
        "the Canadian Heavyweight Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">3 belts</span>'
        '<span class="pull-cap">US, Cruiserweight and Hardcore titles held at once, summer 2000</span></span>'
        "Within weeks he also held the Cruiserweight and Hardcore titles, renamed them, and gave "
        "them away to Elix Skipper and Carl Ouellet on August 14. He led Team Canada from August "
        "2000, held the US title three times, and wrestled on WCW's final pay-per-view, Greed.",

        "On May 28, 2001 he became the first WCW wrestler to invade WWF television. He beat "
        "Albert for the Intercontinental Championship on July 23, 2001 and lost it to Edge at "
        "SummerSlam. In 2002 he joined Christian and Test as the Un-Americans and won the tag "
        "titles with Christian at Vengeance. With William Regal he won them twice more in "
        "January 2003, and Chief Morley handed him a fourth reign by decree that March. His "
        "last regular match was a win over Steven Richards in Calgary on April 19, 2004.",

        "He left WWE in May 2005 and opened the Storm Wrestling Academy in Calgary that "
        "September. He beat Jericho at the first ECW One Night Stand in June 2005, challenged "
        "Bryan Danielson for the ROH World Championship in 2006, and wrestled his final match "
        "against Matt Hardy on April 2, 2016. WWE hired him as a producer in November 2019 and "
        "furloughed him in April 2020. He has produced for Impact, now TNA, since a return "
        "announced in February 2022, and was still in that job as of a June 2026 report.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ECW", "WCW", "WWF", "WWE", "ROH"],
        promo_labels={"IND": "Canada &amp; indies", "ECW": "ECW", "WCW": "WCW",
                      "WWF": "WWF", "WWE": "WWE", "ROH": "ROH"},
        stats=[
            ("3&times;", "ECW Tag titles"),
            ("3&times;", "WCW US titles"),
            ("4&times;", "World Tag titles"),
            ("1&times;", "Intercontinental"),
            ("1990",     "Debut"),
            ("2016",     "Final match"),
        ],
        lead=("Forty-three documented bouts and title changes from 1990 to 2016, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. The September 2000 Funk title trade happened at house shows WCW "
              "never recognized; WWE&rsquo;s lineage does. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("7&times;", "Tag reigns, ECW &amp; WWE"),
            ("3&times;", "WCW US"),
            ("1&times;", "Intercontinental"),
        ],
        lead=("He never held a world title. He held nearly everything below one, on three "
              "continents, and in WCW he held three belts at the same time."),
        rows=[
            dict(ic="TT", name="World Tag Team Championship (WWF/WWE)", count="4",
                 sub="With Christian, won July 21, 2002 at Vengeance from Hulk Hogan and Edge, lost "
                     "September 23, 2002 to Kane and The Hurricane &middot; with William Regal, won "
                     "January 6, 2003 from Booker T and Goldust, lost January 19 to the Dudley Boyz "
                     "&middot; with Regal, won back January 20, 2003 &middot; with Chief Morley, "
                     "named champions by Morley March 24, 2003, lost March 31 to Kane and Rob Van Dam"),
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="July 23, 2001, Raw is War, Buffalo, from Albert &middot; lost to Edge at "
                     "SummerSlam, August 19, 2001"),
            dict(ic="ET", name="ECW World Tag Team Championship", count="3",
                 sub="With Chris Candido, December 6, 1997 to June 27, 1998, 203 days &middot; with "
                     "Justin Credible, January 9 to February 26, 2000, 48 days &middot; with Credible, "
                     "March 12, 2000, vacated April 22, 2000 at CyberSlam, 41 days"),
            dict(ic="US", name="WCW United States Championship", count="3",
                 sub="July 18, 2000, Nitro, beat Mike Awesome in a tournament final; renamed it the "
                     "&ldquo;Canadian Heavyweight&rdquo; title &middot; September 23, 2000, Lubbock, "
                     "from Terry Funk (not recognized by WCW, recognized by WWE) &middot; November 10, "
                     "2000, Nitro in London, from General Rection, lost to Rection at Mayhem, "
                     "November 26"),
            dict(ic="CW", name="WCW Cruiserweight Championship", count="1",
                 sub="Won from Lt. Loco (Chavo Guerrero, in his Misfits in Action gimmick), summer 2000; renamed the &ldquo;100 kg and Under&rdquo; "
                     "title; given to Elix Skipper, August 14, 2000"),
            dict(ic="HC", name="WCW Hardcore Championship", count="1",
                 sub="Won from Big Vito, Cleveland, July 24, 2000; given to Carl Ouellet, August 14, 2000"),
            dict(ic="WR", name="WAR International Junior Heavyweight Tag Team Championship", count="2",
                 sub="With Yuji Yasuraoka, in Genichiro Tenryu&rsquo;s WAR, 1995&ndash;1998"),
            dict(ic="6M", name="WAR World Six-Man Tag Team Championship", count="1",
                 sub="With Koki Kitahara and Nobutaka Araya, June 1997"),
            dict(ic="CW", name="CWA World Junior Heavyweight Championship", count="2",
                 sub="Catch Wrestling Association, Austria and Germany, 1993"),
            dict(ic="TV", name="SMW Beat the Champ Television Championship", count="1",
                 sub="Smoky Mountain Wrestling, 1994"),
            dict(ic="CR", name="CRMW Commonwealth Mid-Heavyweight Championship", count="5",
                 sub="Canadian Rocky Mountain Wrestling; he also held its North American title once "
                     "and its North American tag title twice with Chris Jericho"),
            dict(ic="WO", name="Wrestling Observer Most Underrated", count="1",
                 sub="2001"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was the straight man in every group he joined.",
        cards=[
            dict(era="FMW &middot; SMW &middot; 1991&ndash;1994",
                 name="Sudden Impact, then the Thrillseekers",
                 members="Lance Storm, Chris Jericho",
                 desc="His classmate and first opponent became his first partner. They toured Japan "
                      "in 1991 and worked Smoky Mountain Wrestling in 1994, where they beat the "
                      "Heavenly Bodies in a street fight."),
            dict(era="ECW &middot; 1997&ndash;1998",
                 name="Storm and Candido",
                 members="Lance Storm, Chris Candido",
                 desc="ECW tag champions for 203 days from December 6, 1997. Storm walked out on "
                      "Candido during a title match on July 22, 1998 and started a feud."),
            dict(era="ECW &middot; 1999&ndash;2000",
                 name="The Impact Players",
                 members="Lance Storm, Justin Credible; Dawn Marie; Jason",
                 desc="Formed at Crossing the Line in February 1999. Two ECW tag title reigns in "
                      "2000. Credible threw the belts down at CyberSlam to chase the world title, "
                      "then beat Storm for it at Hardcore Heaven."),
            dict(era="WCW &middot; 2000&ndash;2001",
                 name="Team Canada",
                 members="Lance Storm, Mike Awesome, Elix Skipper, Carl Ouellet, Major Gunns; later Jim Duggan",
                 desc="Formed at New Blood Rising in Vancouver on August 13, 2000. Storm led it to "
                      "the end of WCW, finishing with a tag win beside Awesome at Greed."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="WCW and ECW invaders",
                 desc="Storm was the first WCW wrestler on WWF television, on May 28, 2001. His "
                      "Intercontinental title came during the Invasion."),
            dict(era="WWE &middot; 2002",
                 name="The Un-Americans",
                 members="Lance Storm, Christian, Test",
                 desc="Formed in June 2002. Storm and Christian won the tag titles at Vengeance on "
                      "July 21. The group broke up on September 30, 2002."),
            dict(era="WWE &middot; 2002&ndash;2003",
                 name="Storm and Regal",
                 members="Lance Storm, William Regal",
                 desc="Two World Tag Team title reigns in January 2003, beating Booker T and "
                      "Goldust, then the Dudley Boyz the night after losing to them."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same man, same work rate. The flag he waved changed.",
        cards=[
            dict(mono="LS", era="Calgary &middot; Japan &middot; 1990&ndash;1998", name="The traveling junior",
                 desc="Calgary graduate, Jericho's partner, CWA and WAR junior champion. Six years "
                      "of Japan, Europe and the Southeast before ECW."),
            dict(mono="IP", era="ECW &middot; 1997&ndash;2000", name="The Impact Player",
                 desc="The technician in a brawling company, with Dawn Marie at his side. He also "
                      "booked much of ECW's TV and pay-per-view content."),
            dict(mono="TC", era="WCW &middot; 2000&ndash;2001", name="The Canadian champion",
                 desc="The anti-American heel who renamed every belt he won. The US title became "
                      "the Canadian Heavyweight title, the Hardcore title the S.H.I.T. title."),
            dict(mono="UA", era="WWF/WWE &middot; 2001&ndash;2004", name="The Un-American",
                 desc="Alliance invader, Intercontinental champion, Christian's and Regal's partner. "
                      "In 2003 the \"boring\" storyline turned his style into the joke."),
            dict(mono="IC", era="Indies &middot; 2010", name="The Ideal Canadian",
                 desc="A masked gimmick he used at a 2010 event in Tulalip. He has also been billed "
                      "as Lance T. Storm and The SWA Kid."),
            dict(mono="SWA", era="2005&ndash;present", name="The trainer and producer",
                 desc="Founder of the Storm Wrestling Academy in 2005, WWE producer in 2019 and "
                      "2020, and a producer for Impact and TNA since."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A volleyball player from Sarnia to the producer's headset.",
        rows=[
            dict(year="1990", title="Debut",
                 desc="Trained at the Hart Brothers camp in Calgary by Ed Langley and Brad Young, he "
                      "debuts on October 2 in Ponoka with a draw against Chris Jericho."),
            dict(year="1991", title="Japan with Jericho",
                 desc="Tours Frontier Martial-Arts Wrestling as Sudden Impact in October."),
            dict(year="1993", title="Europe",
                 desc="Wins the CWA World Junior Heavyweight title twice between June and October."),
            dict(year="1994", title="Smoky Mountain",
                 desc="Works Jim Cornette's promotion as the Thrillseekers with Jericho and holds its "
                      "Beat the Champ TV title."),
            dict(year="1995", title="WAR",
                 desc="Joins Genichiro Tenryu's promotion in November. Two junior tag title reigns "
                      "with Yuji Yasuraoka and a six-man title in June 1997 follow."),
            dict(year="1997", title="ECW",
                 desc="Debuts against Balls Mahoney in February, faces Rob Van Dam at Barely Legal, "
                      "and wins the tag titles with Chris Candido on December 6."),
            dict(year="1998", title="Turns on Candido",
                 desc="Loses the titles to Van Dam and Sabu on June 27 and walks out on Candido on "
                      "July 22."),
            dict(year="1999", title="The Impact Players",
                 desc="Forms the team with Justin Credible in February; Dawn Marie is beside them."),
            dict(year="2000", title="Two promotions, six titles",
                 desc="Wins the ECW tag titles twice with Credible, loses to him for the ECW world "
                      "title on May 14, jumps to WCW, wins the US title on July 18, and holds the "
                      "US, Cruiserweight and Hardcore titles at once. Forms Team Canada on August 13."),
            dict(year="2001", title="Greed, then the Invasion",
                 desc="Wins on WCW's last pay-per-view on March 18, invades Raw on May 28, and wins "
                      "the Intercontinental title on July 23. Beats The Rock on Raw on December 17."),
            dict(year="2002", title="The Un-Americans",
                 desc="Moves to SmackDown in the March draft, forms the group in June, and wins the "
                      "tag titles with Christian at Vengeance on July 21."),
            dict(year="2003", title="Three more tag reigns",
                 desc="Two with William Regal in January and one with Chief Morley in March. The "
                      "\"boring\" storyline with Steve Austin follows in June."),
            dict(year="2004", title="Last regular match",
                 desc="Beats Steven Richards at the Calgary Saddledome on April 19 and moves into "
                      "a backstage role."),
            dict(year="2005", title="Storm Wrestling Academy",
                 desc="Leaves WWE in May, beats Jericho at ECW One Night Stand on June 12, and opens "
                      "his Calgary school in September."),
            dict(year="2006", title="Ring of Honor",
                 desc="Challenges Bryan Danielson for the ROH World title on April 1."),
            dict(year="2011", title="World of Hurt",
                 desc="A reality series follows Storm and ten of his students."),
            dict(year="2016", title="Final match",
                 desc="Loses to Matt Hardy for the OMEGA title on April 2, with Missy Hyatt in his "
                      "corner. Launches the Killing the Town podcast in October."),
            dict(year="2019", title="Producer",
                 desc="Works with Impact as a producer and, from November, joins WWE as one."),
            dict(year="2020", title="Furloughed",
                 desc="WWE furloughs him on April 15 in its COVID-19 cuts."),
            dict(year="2022", title="Back to Impact",
                 desc="His return to Impact as a producer and coach is announced in February."),
            dict(year="2026", title="TNA producer",
                 desc="Comments on TNA's visa delays at the AMC launch in January, has nasal "
                      "surgery, and expects to be at Slammiversary on June 28, per a June 11 report."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners became opponents more often than not.",
        cards=[
            dict(name="Chris Jericho",
                 desc="His classmate, debut opponent and first partner. Fifteen years after their "
                      "1990 draw, Storm beat him at ECW One Night Stand with Justin Credible's help."),
            dict(name="Chris Candido",
                 desc="Partner for an ECW tag reign of 203 days. Storm walked out on him mid-match "
                      "on July 22, 1998, and Dawn Marie debuted as a parody of Candido's girlfriend."),
            dict(name="Justin Credible",
                 desc="Impact Players partner for two title reigns. At Hardcore Heaven 2000 he beat "
                      "Storm for the ECW world title in Storm's final ECW match."),
            dict(name="General Rection",
                 desc="Four US title matches in ten weeks of 2000. Storm beat him at Fall Brawl, lost "
                      "the belt at Halloween Havoc, won it back in London, and lost it at Mayhem."),
            dict(name="Edge",
                 desc="Beat Storm and Mike Awesome with Christian at Invasion, then took his "
                      "Intercontinental title at SummerSlam 2001."),
            dict(name="Rob Van Dam",
                 desc="Pinned Storm at Barely Legal, took his ECW tag titles with Sabu in 1998, and "
                      "with Kane ended his last World Tag Team reign in 2003."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media, Teaching &amp; Games",
        lead="He talks about the business as carefully as he wrestled.",
        rows=[
            dict(when="2005&ndash;", title="Storm Wrestling Academy", kind="School",
                 desc="His Calgary school, first semester September 2005."),
            dict(when="2011", title="World of Hurt", kind="TV",
                 desc="Reality series featuring Storm and ten academy students."),
            dict(when="2011", title="Storm Warning and Storm Front", kind="Books",
                 desc="E-books; Storm Front covers his 2001 to 2004 WWE run. He also wrote a column "
                      "for Fighting Spirit Magazine."),
            dict(when="2016&ndash;19", title="Killing the Town", kind="Podcast",
                 desc="With Don Callis and Cyrus on PodcastOne, from October 18, 2016."),
            dict(when="2014&ndash;20", title="Screen work", kind="Film/TV",
                 desc="The Gym, Chokeslam, The Edge and Christian Show That Totally Reeks of "
                      "Awesomeness, Damnation, and the voice of Lance Fury on Corner Gas Animated."),
            dict(when="2000&ndash;04", title="Video games", kind="Game",
                 desc="ECW Hardcore Revolution, WCW Backstage Assault, WWF With Authority!, "
                      "SmackDown! Here Comes the Pain and WWE Day of Reckoning, among others."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("3", "WCW titles at once"),
            ("7", "Tag reigns, ECW and WWE"),
            ("1st", "WCW name on WWF TV"),
        ],
        rows=[
            dict(name="Three WCW titles at the same time",
                 sub="US, Cruiserweight and Hardcore, summer 2000. Wikipedia calls him the first "
                     "and only WCW wrestler to do it."),
            dict(name="First WCW wrestler on WWF television",
                 sub="Raw is War, May 28, 2001, the opening move of the Invasion."),
            dict(name="Intercontinental title the night after Invasion",
                 sub="Beat Albert on Raw in Buffalo, July 23, 2001."),
            dict(name="Seven tag title reigns in two companies",
                 sub="Three ECW World Tag Team reigns and four WWF/WWE World Tag Team reigns, with "
                     "five different partners."),
            dict(name="Pinned The Rock on Raw",
                 sub="December 17, 2001, with help from Test."),
            dict(name="Wrestled on WCW's last pay-per-view",
                 sub="Greed, March 18, 2001, a tag win with Mike Awesome."),
            dict(name="Wrestling Observer Most Underrated, 2001",
                 sub="The year he moved from WCW to the WWF."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official alumni profile", href="https://www.wwe.com/superstars/lancestorm"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Lance_Storm"),
        dict(k="Wikipedia", v="ECW World Tag Team title history",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="WCW US title history",
             href="https://en.wikipedia.org/wiki/List_of_WCW_United_States_Heavyweight_Champions"),
        dict(k="Legacy of Wrestling", v="Match and title history",
             href="https://legacyofwrestling.com/LanceStorm.html"),
        dict(k="Fightful", v="June 2026: back from surgery for Slammiversary",
             href="https://www.fightful.com/wrestling/lance-storm-provides-update-after-nasal-surgery-says-he-should-be-at-tna-slammiversary-2026/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/lance-storm.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Lance Storm train in the Hart Dungeon?",
            a="Not in the strict sense. Wikipedia says he trained at the Hart Brothers Wrestling Camp "
              "in Calgary under Ed Langley and Brad Young, and his classmate Chris Jericho has said "
              "Keith Hart only stopped by to collect fees. WWE.com still bills him as a Hart Dungeon "
              "alumnus.",
            q_ld="Did Lance Storm train in the Hart Dungeon?",
            a_ld="Lance Storm trained at the Hart Brothers Wrestling Camp in Calgary, taught by Ed "
                 "Langley and Brad Young, according to Wikipedia. WWE.com describes him as a Hart "
                 "Dungeon alumnus."),
        dict(
            q="What is Lance Storm doing in 2026?",
            a="He works as a producer for TNA Wrestling. In January 2026 he commented on TNA's visa "
              "delays around its AMC debut, and on June 11, 2026 Fightful reported him back from "
              "nasal surgery and expecting to work Slammiversary on June 28. No later change in his "
              "role had been reported as of November 9, 2026.",
            q_ld="What is Lance Storm doing in 2026?",
            a_ld="As of November 9, 2026, Lance Storm works as a producer for TNA Wrestling. A June "
                 "11, 2026 Fightful report said he was returning from nasal surgery in time for "
                 "TNA Slammiversary on June 28, 2026."),
        dict(
            q="Who were the Impact Players?",
            a="Lance Storm and Justin Credible in ECW, with Dawn Marie and Jason. Formed in February "
              "1999, they won the ECW World Tag Team Championship on January 9, 2000 and again on "
              "March 12, 2000. The second reign ended when Credible threw the belts down at "
              "CyberSlam on April 22 to chase the world title.",
            q_ld="Who were the Impact Players in ECW?",
            a_ld="The Impact Players were Lance Storm and Justin Credible, an ECW tag team formed in "
                 "February 1999 and accompanied by Dawn Marie. They won the ECW World Tag Team "
                 "Championship twice in 2000."),
        dict(
            q="What was the WCW Canadian Heavyweight Championship?",
            a="The WCW United States Championship, renamed by Storm as a heel joke after he won it "
              "on July 18, 2000. He did the same to the Cruiserweight title (the &ldquo;100 kg and "
              "Under&rdquo; title) and the Hardcore title (the S.H.I.T. title) before giving both "
              "away on August 14, 2000.",
            q_ld="What was the WCW Canadian Heavyweight Championship?",
            a_ld="It was Lance Storm's unofficial name for the WCW United States Heavyweight "
                 "Championship, which he won on July 18, 2000 by beating Mike Awesome in a tournament "
                 "final."),
        dict(
            q="How many times was Lance Storm WCW United States Champion?",
            a="Three, per the title's official lineage: from July 18, 2000, from September 23, 2000 "
              "after a house-show trade with Terry Funk that WCW never recognized, and from "
              "November 10, 2000 in London. General Rection took the belt from him at Halloween "
              "Havoc and again at Mayhem.",
            q_ld="How many times was Lance Storm WCW United States Champion?",
            a_ld="Lance Storm held the WCW United States Heavyweight Championship three times in "
                 "2000, beginning July 18, September 23 and November 10. WCW did not recognize the "
                 "September reign; WWE does."),
        dict(
            q="Did Lance Storm hold three WCW titles at once?",
            a="Yes. In summer 2000 he held the United States, Cruiserweight and Hardcore titles at "
              "the same time. Wikipedia calls him the first and only WCW wrestler to do it.",
            q_ld="Did Lance Storm hold three WCW championships at the same time?",
            a_ld="Yes. In 2000 Lance Storm held the WCW United States, Cruiserweight and Hardcore "
                 "Championships at the same time."),
        dict(
            q="Who did Lance Storm win tag titles with in WWE?",
            a="Christian, at Vengeance on July 21, 2002, as the Un-Americans; William Regal, twice, "
              "on January 6 and January 20, 2003; and Chief Morley, who named himself and Storm "
              "champions on March 24, 2003. All four are World Tag Team Championship reigns.",
            q_ld="Who did Lance Storm win the World Tag Team Championship with?",
            a_ld="Lance Storm won the World Tag Team Championship four times: once with Christian in "
                 "2002, twice with William Regal in January 2003, and once with Chief Morley in "
                 "March 2003."),
        dict(
            q="When did Lance Storm win the Intercontinental Championship?",
            a="On July 23, 2001, on Raw is War in Buffalo, beating Albert the night after Invasion. "
              "Edge took it from him at SummerSlam on August 19, 2001.",
            q_ld="When did Lance Storm win the Intercontinental Championship?",
            a_ld="Lance Storm won the WWF Intercontinental Championship from Albert on July 23, 2001 "
                 "and lost it to Edge at SummerSlam on August 19, 2001."),
        dict(
            q="Who were the Un-Americans?",
            a="Lance Storm, Christian and Test, a 2002 WWE heel group formed in June. Storm and "
              "Christian won the tag titles at Vengeance on July 21. The group broke up on September 30, 2002.",
            q_ld="Who were the Un-Americans in WWE?",
            a_ld="The Un-Americans were a 2002 WWE stable of Lance Storm, Christian and Test. Storm and Christian won the tag team titles at Vengeance on "
                 "July 21, 2002."),
        dict(
            q="What was Lance Storm's finishing move?",
            a="The Canadian Maple Leaf, which WWE.com lists as his signature move.",
            q_ld="What was Lance Storm's finishing move?",
            a_ld="Lance Storm's signature finishing move was the Canadian Maple Leaf."),
        dict(
            q="When was Lance Storm's last match?",
            a="His last regular match was a win over Steven Richards in Calgary on April 19, 2004. "
              "His final match of all was a loss to Matt Hardy for the OMEGA Heavyweight "
              "Championship on April 2, 2016.",
            q_ld="When was Lance Storm's last match?",
            a_ld="Lance Storm's final match was on April 2, 2016, a loss to Matt Hardy for the OMEGA "
                 "Heavyweight Championship. His last regular WWE match was on April 19, 2004."),
        dict(
            q="Does Lance Storm run a wrestling school?",
            a="He opened the Storm Wrestling Academy in Calgary in 2005, after leaving WWE in May; "
              "the first semester began that September. The 2011 series World of Hurt followed him "
              "and ten students.",
            q_ld="Does Lance Storm run a wrestling school?",
            a_ld="Lance Storm founded the Storm Wrestling Academy in Calgary, Alberta in 2005. The "
                 "2011 reality series World of Hurt featured Storm and ten of its students."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Lance Timothy Evers"),
        dict(label="Born", value="April 3, 1969", sub="Sarnia, Ontario &middot; age 57"),
        dict(label="Billed from", value="Calgary, Alberta", sub="per WWE.com"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm &middot; as billed"),
        dict(label="Weight", value="231 lb", sub="105 kg &middot; as billed"),
        dict(label="Trained by", value="Ed Langley &middot; Brad Young",
             sub="Hart Brothers camp, Calgary; WWE bills it as the Hart Dungeon"),
        dict(label="Debut", value="October 2, 1990", sub="Ponoka, Alberta, draw with Chris Jericho"),
        dict(label="Last match", value="April 2, 2016",
             sub="L to Matt Hardy, OMEGA; last regular match April 19, 2004"),
        dict(label="Finisher", value="Canadian Maple Leaf", sub="per WWE.com"),
        dict(label="Catchphrase", value="&ldquo;If I could be serious for a moment&rdquo;",
             sub="WWE.com wording; also quoted as &ldquo;for a minute&rdquo;"),
        dict(label="Now", value="TNA producer", sub="as last reported, June 2026"),
        dict(label="Also known as", value="Lance T. Storm &middot; The SWA Kid &middot; The Ideal Canadian"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1969-04-03",
    bornplace="Sarnia, Ontario, Canada",
    nationality="Canada",
    height_cm=180,
    weight_kg=105,
    ld=dict(
        alternateName=["Lance Timothy Evers", "Lance T. Storm", "The SWA Kid", "The Ideal Canadian"],
        award=["World Tag Team Championship (4 reigns, 2002-2003)",
               "WWF Intercontinental Championship (1 reign, 2001)",
               "ECW World Tag Team Championship (3 reigns, 1997-2000)",
               "WCW United States Heavyweight Championship (3 reigns, 2000)",
               "WCW Cruiserweight Championship (1 reign, 2000)",
               "WCW Hardcore Championship (1 reign, 2000)",
               "WAR International Junior Heavyweight Tag Team Championship (2 reigns)",
               "WAR World Six-Man Tag Team Championship (1 reign)",
               "CWA World Junior Heavyweight Championship (2 reigns, 1993)",
               "Wrestling Observer Newsletter Most Underrated (2001)"],
        knowsAbout=["Professional wrestling", "ECW", "WCW", "WWE", "Wrestling training",
                    "Wrestling production"],
        description="Lance Storm is a Canadian professional wrestler, trainer and producer. "
                    "Trained in Calgary, he wrestled in Japan for WAR, won the ECW World Tag Team "
                    "Championship three times with Chris Candido and Justin Credible, held the WCW "
                    "United States, Cruiserweight and Hardcore titles at once in 2000 while leading "
                    "Team Canada, and in WWF/WWE won the Intercontinental Championship and four "
                    "World Tag Team Championships with Christian, William Regal and Chief Morley. "
                    "He founded the Storm Wrestling Academy in 2005 and works as a producer for "
                    "TNA Wrestling.",
        sameAs=["https://en.wikipedia.org/wiki/Lance_Storm",
                "https://www.wwe.com/superstars/lancestorm"],
    ),
)
