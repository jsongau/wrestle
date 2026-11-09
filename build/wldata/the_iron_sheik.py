# -*- coding: utf-8 -*-
"""The Iron Sheik - dossier data.

Compiled November 9, 2026, from data/the-iron-sheik.md (every fact there carries
a URL). New page; there was no old Wrestle Lore page to harvest. Hossein Khosrow
Ali Vaziri died at home in Fayetteville, Georgia, on June 7, 2023, aged 81. This
is a legacy page: the status line describes his Hall of Fame standing, not any
activity. The cause of death is not printed because it was not confirmed in an
opened primary or WWE source.

Corrections to the research brief, each sourced in the .md:
  * He was NOT on Iran's 1968 Olympic team. He tried out and was cut in the
    national finals. The page says so plainly.
  * "AAU coaching" is not supported. The record is a 1971 AAU Greco-Roman title
    and a single-source claim that he assisted the US staff at Munich in 1972.
  * No ECW appearance was found in any source consulted, so ECW is omitted.
  * He was in no Royal Rumble from 1988 to 1991. His only Rumble was 1992, as
    Colonel Mustafa.

Deliberate omissions:
  * No career win-loss total. ProFightDB's 173 is a database count.
  * No Signature section. No star rating for any of his matches was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links. The famous Twitter account was written by his managers and
    he has died; no live account is linked.
  * Undated bouts (the Steamboat falls-count-anywhere match in November 1980, the
    MSG Boot Camp Match with Sgt. Slaughter, the May 19, 1992 bout with Reno
    Riggins whose result is not given) are in the prose, not the table.
"""

ROWS = [
    # ---- WWF, first visit
    dict(result="W", date="1979-06-04", promo="WWF", type="multi",
         event="Madison Square Garden", opponent="20-man battle royal",
         stip="As the Great Hossein Arab, wins $10,000 and a title shot", title=""),
    dict(result="L", date="1979-06-04", promo="WWF",
         event="Madison Square Garden", opponent="Bob Backlund",
         stip="Title shot the same night", title="WWF Championship"),
    # ---- WWF, the Iron Sheik
    dict(result="W", date="1983-12-26", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Bob Backlund",
         stip="Arnold Skaaland throws in the towel during the Camel Clutch; 24,592 fans with the Felt Forum",
         title="WWF Championship"),
    dict(result="L", date="1984-01-23", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Hulk Hogan",
         stip="Hogan breaks the Camel Clutch and wins with the leg drop, about five minutes",
         title="WWF Championship"),
    dict(result="W", date="1985-03-31", promo="WWF", type="tag", landmark=True,
         event="WrestleMania I", opponent="Barry Windham & Mike Rotunda",
         stip="With Nikolai Volkoff; Sheik's cane shot, Volkoff's pin; the first title won at a WrestleMania",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1985-06-17", promo="WWF", type="tag",
         event="Championship Wrestling, Poughkeepsie", opponent="Barry Windham & Mike Rotunda",
         stip="With Nikolai Volkoff; the U.S. Express take the belts back",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1986-04-07", promo="WWF", type="multi",
         event="WrestleMania 2", opponent="20-man battle royal",
         stip="Eliminated 13th, by Bruno Sammartino, at 5:22; Andre the Giant won", title=""),
    dict(result="W", date="1987-03-29", promo="WWF", type="tag",
         event="WrestleMania III", opponent="The Killer Bees",
         stip="With Nikolai Volkoff; disqualification after Jim Duggan's 2x4", title=""),
    # ---- WCW
    dict(result="L", date="1989-05-07", promo="WCW",
         event="WrestleWar 1989", opponent="Sting",
         stip="Against the reigning TV champion", title=""),
    dict(result="L", date="1990-07-07", promo="WCW",
         event="Great American Bash 1990", opponent="Mike Rotunda",
         stip="Pinfall", title=""),
    dict(result="L", date="1990-11-24", promo="WCW",
         event="WCW house show", opponent="Junkyard Dog",
         stip="One of his last WCW bouts", title=""),
    # ---- WWF, Colonel Mustafa
    dict(result="W", date="1991-03-11", promo="WWF", landmark=True,
         event="WWF TV debut as Colonel Mustafa", opponent="Billy Burke",
         stip="Submission; arrives beside Sgt. Slaughter and General Adnan", title=""),
    dict(result="W", date="1991-06-03", promo="WWF",
         event="Madison Square Garden", opponent="Jim Duggan",
         stip="Countout", title=""),
    dict(result="W", date="1991-07-14", promo="WWF",
         event="WrestleFest 1991", opponent="Jimmy Snuka",
         stip="Pinfall", title=""),
    dict(result="L", date="1991-08-26", promo="WWF", type="tag", landmark=True,
         event="SummerSlam 1991", opponent="Hulk Hogan & Ultimate Warrior",
         stip="Handicap match, with Sgt. Slaughter and General Adnan", title=""),
    dict(result="L", date="1991-10-28", promo="WWF",
         event="Madison Square Garden", opponent="Big Boss Man",
         stip="Pinfall", title=""),
    dict(result="L", date="1991-11-27", promo="WWF", type="tag",
         event="Survivor Series 1991", opponent="El Matador, Jim Duggan, Sgt. Slaughter & Texas Tornado",
         stip="Four-on-four elimination", title=""),
    dict(result="L", date="1991-12-29", promo="WWF", type="tag",
         event="Madison Square Garden", opponent="Sgt. Slaughter",
         stip="Handicap flag match, with General Adnan", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", type="multi",
         event="Royal Rumble 1992", opponent="The 1992 Rumble field",
         stip="Entered No. 24, eliminated by Randy Savage after 2:36; Ric Flair won the vacant title",
         title="WWF Championship (vacant)"),
    dict(result="L", date="1992-04-19", promo="WWF", type="tag",
         event="UK Rampage 1992", opponent="Legion of Doom",
         stip="With Dino Bravo", title=""),
    # ---- legend years
    dict(result="L", date="1999-10-10", promo="IND", type="tag",
         event="Heroes of Wrestling", opponent="The Bushwhackers",
         stip="With Nikolai Volkoff, their first teaming since 1987", title=""),
    dict(result="W", date="2001-04-01", promo="WWF", type="multi", landmark=True,
         event="WrestleMania X-Seven", opponent="Gimmick Battle Royal",
         stip="Wins it as the crowd cheers him", title=""),
    dict(result="NC", date="2008-03-10", promo="WWE", type="tag",
         event="Raw", opponent="Barry Windham & Mike Rotunda",
         stip="WrestleMania I rematch with Volkoff, broken up before it began", title=""),
    dict(result="W", date="2010-04-24", promo="IND", type="tag", landmark=True,
         event="Millennium Wrestling Federation, Melrose", opponent="Dylan Kage",
         stip="With Jay Lethal; Kage submits to the Camel Clutch on the floor; his last match", title=""),
]

DATA = dict(
    slug="the-iron-sheik",
    name="The Iron Sheik",
    realname="Hossein Khosrow Ali Vaziri",
    epithet="The Iron Sheik",
    hook="Record, Titles & the Camel Clutch",
    art="the-iron-sheik",

    meta_desc=("The Iron Sheik: Iranian amateur wrestler, 1971 AAU Greco-Roman champion, WWF "
               "Champion over Bob Backlund in 1983, Hulk Hogan's opponent the night Hulkamania "
               "began, WrestleMania I tag champion with Nikolai Volkoff, 2005 Hall of Famer. "
               "Full sourced record and career."),
    og_desc=("The towel at the Garden, the leg drop four weeks later, the cane at WrestleMania I, "
             "Colonel Mustafa and the Twitter legend. All sourced."),
    tw_desc="The Iron Sheik held the WWF title for 28 days, and that is why Hulkamania has a start date.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1972",
    height_imp="6&#8242;0&#8243;",
    weight_lb="258",
    world_titles="1",
    vitals_tagline="The Camel Clutch",
    support_note="Read &middot; Watch &middot; Remember",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com Hall of Fame page", tag="Visit",
             href="https://www.wwe.com/superstars/iron-sheik"),
        dict(ic="PW", title="Fact &amp; Fantasy", sub="POST Wrestling life story, June 2023",
             tag="Read", href="https://www.postwrestling.com/?p=75922"),
        dict(ic="F4W", title="Obituary", sub="F4W Online, June 2023", tag="Read",
             href="https://www.f4wonline.com/news/wwe/wwe-hall-of-famer-the-iron-sheik-passes-away-at-81"),
        dict(ic="WP", title="Full biography", sub="Wikipedia, with the full title list",
             tag="Read", href="https://en.wikipedia.org/wiki/The_Iron_Sheik"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWF Champion 1983 &middot; WrestleMania I tag champion &middot; Hall of Fame 2005",
    hero_tag="Damghan, Iran &middot; billed from Tehran &middot; <em>AWA &middot; Mid-Atlantic "
             "&middot; Georgia &middot; WWF &middot; WCW &middot; 1972&ndash;2010</em>",
    now_label="1942&ndash;2023",
    now_bold="Died June 7, 2023, at 81",
    now_tail=(" &middot; at home in Fayetteville, Georgia &middot; WWE Hall of Fame 2005, NWA "
              "Hall of Fame 2008"),
    hstats=[
        dict(value="1",    x=True,  label="WWF Championship"),
        dict(value="1",    x=True,  label="WWF Tag Title, WrestleMania I"),
        dict(value="1971", x=False, label="AAU Greco-Roman Champion"),
        dict(value="2005", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Iranian mat to the night Hulkamania began",
    vlabel="Est. 1972 &middot; Damghan, Iran",
    mono="IS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>The Iron Sheik</b> held the WWF Championship for 28 days, and those four weeks "
        "changed the business. On December 26, 1983 at Madison Square Garden he locked Bob "
        "Backlund in the Camel Clutch, and Backlund's manager Arnold Skaaland threw in the towel. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">28</span>'
        '<span class="pull-cap">days as WWF Champion, December 26, 1983 to January 23, 1984</span></span>'
        "On January 23, 1984, in the same building, Hulk Hogan took Backlund's place as the "
        "challenger. Hogan powered out of the Camel Clutch, ran the Sheik into the turnbuckles and "
        "pinned him with the leg drop in about five minutes. Hulkamania dates from that night, and "
        "the man on the other side of it was a heel from Tehran.",

        "He was born Hossein Khosrow Ali Vaziri in Damghan, Iran, on March 15, 1942, the date on "
        "his passport. His hero was the Olympic champion Gholamreza Takhti. He served in the "
        "Iranian Army and moved to the United States, where he won the 1971 AAU Greco-Roman "
        "national title at 180.5 pounds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1971</span>'
        '<span class="pull-cap">AAU Greco-Roman national champion, at 180.5 pounds</span></span>'
        "POST Wrestling reports that he was an assistant coach for the US team at the 1972 Munich "
        "Olympics under Alan Rice. That year he entered Verne Gagne's camp in Minnesota, trained "
        "under Billy Robinson in the class that included Ric Flair, and debuted in the AWA. As the "
        "Great Hossein Arab he won a 20-man battle royal at the Garden on June 4, 1979, then lost "
        "the title shot to Backlund the same night.",

        "The WWF built him into the decade's lead villain. He swung Persian clubs, wore curled-toe "
        "boots and spat at the mention of the USA. Freddie Blassie paired him with Nikolai "
        "Volkoff in 1984. Volkoff sang the Soviet anthem while Sheik waved the flag of Iran. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">championship ever won at a WrestleMania, March 31, 1985</span></span>'
        "At WrestleMania I on March 31, 1985, Sheik hit Barry Windham with Blassie's cane and "
        "Volkoff pinned him for the WWF Tag Team Championship. The U.S. Express won the belts back "
        "on June 17. In May 1987, after he and Jim Duggan were arrested together in New Jersey, he "
        "was placed on probation and the WWF released him. He came back as Colonel Mustafa in 1991 "
        "beside Sgt. Slaughter, worked SummerSlam against Hogan and the Ultimate Warrior, and drew "
        "No. 24 in the 1992 Royal Rumble.",

        "One part of his legend is wrong. Old WWF material said he was on Iran's 1968 Olympic "
        "team. He was not. He tried out for the Greco-Roman squad and was cut in the national "
        "finals, according to Legends Revealed, and POST Wrestling says he never competed at the "
        "Olympics or won a medal there. The 1971 AAU title is the gold he actually won. Wrestle "
        "Lore also found no ECW appearance in any source it checked, and his only Royal Rumble "
        "was the 1992 match.",

        "The second act was on his own terms. Fans cheered him when he won the Gimmick Battle "
        "Royal at WrestleMania X-Seven in 2001. Sgt. Slaughter, his old enemy and partner, "
        "inducted him into the WWE Hall of Fame on April 2, 2005 in Los Angeles. From the late "
        "2000s a profane Twitter account in his voice, written by his managers Jian and Page "
        "Magen, made him famous to a generation that never saw him wrestle. Their documentary, The "
        "Sheik, was crowdfunded in 2013 and released in 2014. He wrestled his last match on April "
        "24, 2010, beside Jay Lethal, and won it with the Camel Clutch. He died at home in "
        "Fayetteville, Georgia, on June 7, 2023, at 81.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "WWE", "IND"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "WWE": "WWE", "IND": "Independents"},
        stats=[
            ("1&times;", "WWF Championship"),
            ("28",       "Day reign"),
            ("1&times;", "WWF Tag title"),
            ("1985",     "WrestleMania I"),
            ("2001",     "X-Seven battle royal"),
            ("2010",     "Last match"),
        ],
        lead=("Twenty-four documented bouts from 1979 to 2010, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. "
              "ProFightDB holds 173 of his matches, which is its own database, not his career. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Championship"),
            ("1&times;", "WWF Tag Team"),
            ("1971",     "AAU Greco-Roman"),
            ("2005",     "Hall of Fame"),
        ],
        lead=("One world title, held for four weeks, and a tag title won on the first WrestleMania "
              "card. The territory belts came first."),
        rows=[
            dict(ic="W", name="WWF Championship", count="1",
                 sub="December 26, 1983, Madison Square Garden, over Bob Backlund when Arnold Skaaland "
                     "threw in the towel &middot; lost to Hulk Hogan January 23, 1984 &middot; "
                     "<b>28 days</b> (computed; Wikipedia says 29)"),
            dict(ic="T", name="WWF World Tag Team Championship", count="1",
                 sub="With Nikolai Volkoff &middot; won March 31, 1985 at WrestleMania I from the U.S. "
                     "Express &middot; lost to the U.S. Express June 17, 1985, Poughkeepsie, New York"),
            dict(ic="MA", name="NWA Mid-Atlantic Heavyweight Championship", count="1",
                 sub="Won from Jim Brunzell, May 1980 &middot; lost to Ricky Steamboat in a "
                     "falls-count-anywhere match, November 1980"),
            dict(ic="TV", name="NWA National Television Championship", count="1",
                 sub="Georgia Championship Wrestling &middot; won the vacant title May 1983 &middot; "
                     "lost to Ronnie Garvin July 1983"),
            dict(ic="CT", name="NWA Canadian Tag Team Championship (Vancouver)", count="1",
                 sub="With The Texas Outlaw"),
            dict(ic="IN", name="Independent titles", count="10",
                 sub="ACCW Heavyweight (2) &middot; CWA Heavyweight &middot; IAW Heavyweight &middot; "
                     "IAW Tag Team with Brian Costello (3) &middot; IWA Intercontinental &middot; IWA "
                     "United States &middot; NWA 2000 American Heritage"),
            dict(ic="AAU", name="AAU Greco-Roman National Championship", count="1",
                 sub="1971, at 180.5 pounds &middot; amateur"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2005 &middot; April 2, 2005, Universal Amphitheatre, Los Angeles "
                     "&middot; inducted by Sgt. Slaughter"),
            dict(ic="NWA", name="NWA Hall of Fame", count="1", sub="2008"),
            dict(ic="GT", name="George Tragos/Lou Thesz Hall of Fame", count="1", sub="2016"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He always had a flag, a manager and a partner who sang.",
        cards=[
            dict(era="WWF &middot; 1984&ndash;1986",
                 name="Freddie Blassie's team",
                 members="The Iron Sheik, Nikolai Volkoff; managed by Freddie Blassie",
                 desc="Vince McMahon paired them after Volkoff's return in July 1984. They won the "
                      "WWF Tag Team Championship at WrestleMania I with Blassie's cane."),
            dict(era="WWF &middot; 1986&ndash;1987",
                 name="Slick's team",
                 members="The Iron Sheik, Nikolai Volkoff; managed by Slick",
                 desc="Slick took the contracts when Blassie retired in late 1986. The team beat the "
                      "Killer Bees by disqualification at WrestleMania III and ended in 1987."),
            dict(era="WWF &middot; 1991&ndash;1992",
                 name="Slaughter, Adnan and Mustafa",
                 members="Sgt. Slaughter, General Adnan, Colonel Mustafa",
                 desc="The heel group around Sgt. Slaughter in 1991 and 1992. All three "
                      "lost a handicap match to Hulk Hogan and the Ultimate Warrior at SummerSlam."),
            dict(era="1999&ndash;2010",
                 name="The reunions",
                 members="The Iron Sheik, Nikolai Volkoff, Slick",
                 desc="Heroes of Wrestling in 1999, a broken-up WrestleMania I rematch on Raw in "
                      "March 2008, and an anthem segment on Raw in November 2010."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names. One hold.",
        cards=[
            dict(mono="AV", era="Iran &middot; Minnesota &middot; to 1972", name="Ali Vaziri, amateur",
                 desc="Takhti's admirer, an army man, the 1971 AAU Greco-Roman champion, then a "
                      "student in Verne Gagne's camp."),
            dict(mono="GH", era="WWF &middot; 1979", name="The Great Hossein Arab",
                 desc="Won the 20-man battle royal at the Garden on June 4, 1979 and lost to Bob "
                      "Backlund that night."),
            dict(mono="HA", era="Mid-Atlantic &middot; 1980&ndash;1981", name="Hussein Arab",
                 desc="Mid-Atlantic champion in 1980 and an NWA World title challenger against Dusty "
                      "Rhodes in July 1981."),
            dict(mono="IS", era="Georgia &middot; WWF &middot; 1983&ndash;1988", name="The Iron Sheik",
                 desc="Persian clubs, curled boots, the Camel Clutch and the flag of Iran. WWF "
                      "Champion and WrestleMania I tag champion."),
            dict(mono="CM", era="WWF &middot; 1991&ndash;1992", name="Colonel Mustafa",
                 desc="Debuted March 11, 1991 beside Sgt. Slaughter and General Adnan. Entered the "
                      "1992 Royal Rumble at No. 24."),
            dict(mono="LG", era="2001&ndash;2023", name="The legend",
                 desc="Cheered at WrestleMania X-Seven, inducted in 2005, and loud on Twitter for "
                      "more than a decade."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Army wrestler to WWF Champion to the most quoted account on wrestling Twitter.",
        rows=[
            dict(year="1942", title="Born in Damghan",
                 desc="March 15, 1942 by his passport; he celebrated on September 9."),
            dict(year="1968", title="Cut from the Olympic squad",
                 desc="Tries out for Iran's Greco-Roman team for Mexico City and is cut in the national "
                      "finals. Takhti, his idol, is found dead in January."),
            dict(year="1971", title="AAU champion",
                 desc="Wins the AAU Greco-Roman national title at 180.5 pounds."),
            dict(year="1972", title="Munich, then Gagne's camp",
                 desc="Reported as an assistant coach for the US team at Munich. Trains with Ric Flair "
                      "in Verne Gagne's camp and debuts in the AWA."),
            dict(year="1979", title="The Garden battle royal",
                 desc="As the Great Hossein Arab, wins a 20-man battle royal at MSG on June 4 and loses "
                      "to Bob Backlund that night."),
            dict(year="1980", title="Mid-Atlantic champion",
                 desc="Takes the title from Jim Brunzell in May and loses it to Ricky Steamboat in "
                      "November."),
            dict(year="1983", title="WWF Champion",
                 desc="National TV champion in Georgia in May. On December 26 at MSG, Skaaland throws in "
                      "the towel for Backlund."),
            dict(year="1984", title="Hulkamania begins",
                 desc="Loses the title to Hulk Hogan on January 23. Joins Nikolai Volkoff under Freddie "
                      "Blassie."),
            dict(year="1985", title="WrestleMania I tag champions",
                 desc="Wins the belts from the U.S. Express on March 31 and loses them back on June 17."),
            dict(year="1986", title="WrestleMania 2 and Slick",
                 desc="Eliminated by Bruno Sammartino in the battle royal on April 7. Slick replaces the "
                      "retiring Blassie late in the year."),
            dict(year="1987", title="WrestleMania III, then released",
                 desc="Beats the Killer Bees by disqualification on March 29. After a May arrest in New "
                      "Jersey alongside Jim Duggan, he gets probation and the WWF lets him go."),
            dict(year="1988", title="A short return",
                 desc="Back in the WWF from February 18 until July."),
            dict(year="1989", title="WCW",
                 desc="Surprises Atlanta on February 25, feuds with Ricky Steamboat, and loses to Sting "
                      "at WrestleWar on May 7."),
            dict(year="1991", title="Colonel Mustafa",
                 desc="Debuts March 11 with Sgt. Slaughter and General Adnan and loses to Hogan and the "
                      "Ultimate Warrior at SummerSlam on August 26."),
            dict(year="1992", title="Last WWF run",
                 desc="Enters the Royal Rumble at No. 24 on January 19. Wrestles his last WWF match on "
                      "May 19."),
            dict(year="1997", title="Manager of The Sultan",
                 desc="Returns to the WWF in a manager's role."),
            dict(year="2001", title="WrestleMania X-Seven",
                 desc="Wins the Gimmick Battle Royal on April 1 to cheers."),
            dict(year="2005", title="Hall of Fame",
                 desc="Inducted by Sgt. Slaughter on April 2 in Los Angeles. Volkoff goes in the same "
                      "night."),
            dict(year="2010", title="Last match",
                 desc="Teams with Jay Lethal in Melrose, Massachusetts, on April 24 and wins with the "
                      "Camel Clutch."),
            dict(year="2014", title="The Sheik",
                 desc="The documentary his managers crowdfunded in 2013 is released."),
            dict(year="2023", title="Dies at 81",
                 desc="Dies at home in Fayetteville, Georgia, on June 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other end of the Camel Clutch.",
        cards=[
            dict(name="Bob Backlund", slug="bob-backlund",
                 desc="Beat the Great Hossein Arab at the Garden in 1979. Four years later Sheik "
                      "attacked him after a Persian club challenge and took his title on December 26, "
                      "1983, when Skaaland threw in the towel."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Took the WWF Championship from him on January 23, 1984 and started Hulkamania. "
                      "Hogan beat him again with the Ultimate Warrior at SummerSlam 1991, when Sheik was "
                      "Colonel Mustafa."),
            dict(name="Sgt. Slaughter",
                 desc="The patriot he fought in a Boot Camp Match at the Garden in the 1980s. They "
                      "teamed in 1991, fought again in 1992 house shows, and Slaughter inducted him "
                      "into the Hall of Fame."),
            dict(name="Barry Windham", slug="barry-windham",
                 desc="Half of the U.S. Express. Sheik's cane shot cost Windham and Mike Rotunda the "
                      "tag titles at WrestleMania I, and they took them back on June 17, 1985."),
            dict(name="Ricky Steamboat", slug="ricky-steamboat",
                 desc="Took the Mid-Atlantic title from him in a falls-count-anywhere match in "
                      "November 1980. They feuded again in WCW in 1989."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="He was more famous at 70 than at 40.",
        rows=[
            dict(when="Late 2000s&ndash;", title="Twitter", kind="Social",
                 desc="A profane, all-caps account in his voice, written by his managers Jian and Page "
                      "Magen, that made him a meme for fans who never saw him wrestle."),
            dict(when="2013", title="Crowdfunding", kind="Film",
                 desc="The Magens raised $40,441 in August 2013 to finish a documentary first planned "
                      "for 2008 as Iron Sheik: From A to Z."),
            dict(when="2014", title="The Sheik", kind="Film",
                 desc="The finished documentary on his life."),
            dict(when="2005", title="WWE Hall of Fame", kind="Honor",
                 desc="Inducted by Sgt. Slaughter at the Universal Amphitheatre in Los Angeles, "
                      "before WrestleMania 21."),
            dict(when="2023", title="Tributes", kind="Memorial",
                 desc="Wrestlers and promotions marked his death in June 2023, per Fightful and TJR "
                      "Wrestling roundups."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("28",     "Day WWF title reign"),
            ("1st",    "Title won at a WrestleMania"),
            ("24,592", "Saw the title change"),
        ],
        rows=[
            dict(name="Ended Bob Backlund's WWF Championship reign",
                 sub="December 26, 1983, Madison Square Garden; 24,592 fans including the Felt Forum, "
                     "per POST Wrestling."),
            dict(name="Hulk Hogan's first WWF Championship opponent",
                 sub="January 23, 1984. Hogan took Backlund's place as the challenger."),
            dict(name="Won the first championship at a WrestleMania",
                 sub="With Nikolai Volkoff, March 31, 1985, the sixth match on the WrestleMania I card."),
            dict(name="1971 AAU Greco-Roman national champion",
                 sub="At 180.5 pounds. The 1968 Olympic team claim is false; this is the real gold."),
            dict(name="Won the first battle royal at Madison Square Garden",
                 sub="June 4, 1979, as the Great Hossein Arab, for $10,000 and a title shot."),
            dict(name="WrestleMania X-Seven Gimmick Battle Royal winner",
                 sub="April 1, 2001, sixteen years after WrestleMania I."),
            dict(name="Three halls of fame",
                 sub="WWE (2005), NWA (2008), George Tragos/Lou Thesz (2016)."),
            dict(name="Wrestling Observer Most Underrated, 1980",
                 sub="During his Mid-Atlantic run."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. ProFightDB's "
                  "173-match count is a database figure, not a career total."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/iron-sheik"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/The_Iron_Sheik"),
        dict(k="Wikipedia", v="The Iron Sheik and Nikolai Volkoff",
             href="https://en.wikipedia.org/wiki/The_Iron_Sheik_and_Nikolai_Volkoff"),
        dict(k="POST Wrestling", v="Fact &amp; Fantasy: The Life and Times of The Iron Sheik",
             href="https://www.postwrestling.com/?p=75922"),
        dict(k="Legends Revealed", v="The 1968 Olympic claim, checked",
             href="https://legendsrevealed.com/entertainment/2013/11/05/did-the-iron-sheik-really-win-a-gold-medal-at-the-1968-olympics"),
        dict(k="F4W Online", v="Obituary, June 2023",
             href="https://www.f4wonline.com/news/wwe/wwe-hall-of-famer-the-iron-sheik-passes-away-at-81"),
        dict(k="ProFightDB", v="Match database", href="https://www.profightdb.com/wrestlers/the-iron-sheik-12.html"),
        dict(k="Wikipedia", v="WrestleMania I", href="https://en.wikipedia.org/wiki/WrestleMania_I"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/the-iron-sheik.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did the Iron Sheik win the WWF Championship?",
            a="On December 26, 1983 at Madison Square Garden he trapped Bob Backlund in the Camel "
              "Clutch, and Backlund's manager Arnold Skaaland threw in the towel. Two days earlier "
              "Sheik had attacked Backlund after a Persian club challenge.",
            q_ld="How did the Iron Sheik win the WWF Championship?",
            a_ld="The Iron Sheik won the WWF Championship from Bob Backlund on December 26, 1983 at "
                 "Madison Square Garden, when Backlund's manager Arnold Skaaland threw in the towel "
                 "while Backlund was trapped in the Camel Clutch."),
        dict(
            q="How long did the Iron Sheik hold the WWF title?",
            a="28 days, from December 26, 1983 to January 23, 1984, by the calendar. Wikipedia lists "
              "29 and WWE.com says just under a month. Hulk Hogan beat him in about five minutes at "
              "the Garden.",
            q_ld="How long was the Iron Sheik WWF Champion?",
            a_ld="The Iron Sheik held the WWF Championship from December 26, 1983 to January 23, 1984, "
                 "28 days by the calendar, before losing it to Hulk Hogan at Madison Square Garden."),
        dict(
            q="Was the Iron Sheik in the Olympics?",
            a="No. He tried out for Iran's 1968 Greco-Roman team and was cut in the national finals, "
              "per Legends Revealed, and POST Wrestling says he never competed at the Olympics. His "
              "real amateur gold was the 1971 AAU Greco-Roman national title. POST Wrestling also "
              "reports he was an assistant coach for the US team at Munich in 1972.",
            q_ld="Did the Iron Sheik compete in the Olympics?",
            a_ld="No. The Iron Sheik tried out for Iran's 1968 Olympic Greco-Roman wrestling team but "
                 "did not make it and never competed at the Olympics. He won the 1971 AAU Greco-Roman "
                 "national championship in the United States."),
        dict(
            q="Who did the Iron Sheik lose the title to?",
            a="Hulk Hogan, on January 23, 1984 at Madison Square Garden. Hogan broke the Camel Clutch, "
              "ran him into the turnbuckles and won with the leg drop. It was Hogan's first WWF "
              "Championship.",
            q_ld="Who beat the Iron Sheik for the WWF Championship?",
            a_ld="Hulk Hogan beat the Iron Sheik for the WWF Championship on January 23, 1984 at "
                 "Madison Square Garden, winning his first WWF title."),
        dict(
            q="What did the Iron Sheik win at WrestleMania I?",
            a="The WWF Tag Team Championship, with Nikolai Volkoff, from Barry Windham and Mike "
              "Rotunda on March 31, 1985. Sheik hit Windham with Freddie Blassie's cane and Volkoff "
              "pinned him. It was the first title ever won at a WrestleMania. They lost the belts back "
              "on June 17, 1985.",
            q_ld="What did the Iron Sheik win at WrestleMania I?",
            a_ld="At WrestleMania I on March 31, 1985, the Iron Sheik and Nikolai Volkoff won the WWF "
                 "Tag Team Championship from the U.S. Express, Barry Windham and Mike Rotunda. It was "
                 "the first championship won at a WrestleMania."),
        dict(
            q="What was the Iron Sheik's finishing move?",
            a="The Camel Clutch. It won him the WWF title in 1983 and his last match in 2010. "
              "He also swung Persian clubs as part of his act.",
            q_ld="What was the Iron Sheik's finishing move?",
            a_ld="The Iron Sheik's finishing move was the Camel Clutch."),
        dict(
            q="Who was Colonel Mustafa?",
            a="The Iron Sheik, renamed for a 1991&ndash;1992 WWF run beside Sgt. Slaughter and "
              "General Adnan. He debuted on March 11, 1991, lost at SummerSlam 1991 to Hulk Hogan and "
              "the Ultimate Warrior, and entered the 1992 Royal Rumble at No. 24.",
            q_ld="Was Colonel Mustafa the Iron Sheik?",
            a_ld="Yes. The Iron Sheik wrestled as Colonel Mustafa in the WWF in 1991 and 1992, "
                 "alongside Sgt. Slaughter and General Adnan."),
        dict(
            q="Why did the Iron Sheik leave the WWF in 1987?",
            a="After he and Jim Duggan were arrested together in New Jersey in May 1987, he was "
              "placed on probation and the WWF released him. That ended his team with Nikolai "
              "Volkoff.",
            q_ld="Why did the Iron Sheik leave the WWF in 1987?",
            a_ld="The WWF released the Iron Sheik after a May 1987 arrest in New Jersey alongside Jim "
                 "Duggan; he received probation, and his tag team with Nikolai Volkoff ended."),
        dict(
            q="When was the Iron Sheik inducted into the WWE Hall of Fame?",
            a="Class of 2005. Sgt. Slaughter inducted him on April 2, 2005 at the Universal "
              "Amphitheatre in Los Angeles. Nikolai Volkoff was inducted the same night.",
            q_ld="When was the Iron Sheik inducted into the WWE Hall of Fame?",
            a_ld="The Iron Sheik was inducted into the WWE Hall of Fame on April 2, 2005 in Los "
                 "Angeles by Sgt. Slaughter."),
        dict(
            q="Who wrote the Iron Sheik's tweets?",
            a="His managers, Jian and Page Magen. The account's profane style made him famous online "
              "from the late 2000s, and the Magens also produced the 2014 documentary The Sheik.",
            q_ld="Who ran the Iron Sheik's Twitter account?",
            a_ld="The Iron Sheik's Twitter account was written by his managers, Jian and Page Magen, "
                 "who also produced the 2014 documentary The Sheik."),
        dict(
            q="When did the Iron Sheik die?",
            a="On June 7, 2023, at his home in Fayetteville, Georgia. He was 81.",
            q_ld="When did the Iron Sheik die?",
            a_ld="The Iron Sheik, Hossein Khosrow Ali Vaziri, died on June 7, 2023 at his home in "
                 "Fayetteville, Georgia, at age 81."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Hossein Khosrow Ali Vaziri"),
        dict(label="Born", value="March 15, 1942",
             sub="Damghan, Iran &middot; passport date; he celebrated on September 9"),
        dict(label="Died", value="June 7, 2023",
             sub="Fayetteville, Georgia &middot; age 81"),
        dict(label="Billed from", value="Tehran, Iran", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="Weight", value="258 lb", sub="117 kg &middot; as billed"),
        dict(label="Amateur", value="1971 AAU Greco-Roman champion",
             sub="cut from Iran's 1968 Olympic squad, not a member"),
        dict(label="Trained by", value="Verne Gagne camp &middot; Billy Robinson"),
        dict(label="Debut", value="1972", sub="AWA"),
        dict(label="Last match", value="April 24, 2010",
             sub="W with Jay Lethal over Dylan Kage, Melrose, Massachusetts"),
        dict(label="Finisher", value="Camel Clutch"),
        dict(label="Hall of Fame", value="Class of 2005", sub="inducted by Sgt. Slaughter"),
        dict(label="Also known as", value="The Great Hossein Arab &middot; Colonel Mustafa"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1942-03-15",
    bornplace="Damghan, Iran",
    nationality="Iran",
    height_cm=183,
    weight_kg=117,
    ld=dict(
        deathDate="2023-06-07",
        deathPlace="Fayetteville, Georgia",
        alternateName=["Hossein Khosrow Ali Vaziri", "The Great Hossein Arab", "Hussein Arab",
                       "Colonel Mustafa", "Ali Vaziri"],
        award=["WWF Championship (1 reign, 1983-1984)",
               "WWF World Tag Team Championship (1 reign, with Nikolai Volkoff, 1985)",
               "NWA Mid-Atlantic Heavyweight Championship (1 reign, 1980)",
               "NWA National Television Championship (1 reign, 1983)",
               "NWA Canadian Tag Team Championship, Vancouver (1 reign, with The Texas Outlaw)",
               "AAU Greco-Roman National Championship (1971)",
               "WWE Hall of Fame (Class of 2005)",
               "NWA Hall of Fame (2008)",
               "George Tragos/Lou Thesz Hall of Fame (2016)"],
        knowsAbout=["Professional wrestling", "Greco-Roman wrestling", "WWE", "American Wrestling Association"],
        description="The Iron Sheik, born Hossein Khosrow Ali Vaziri in Iran, was a professional "
                    "wrestler and 1971 AAU Greco-Roman national champion. He won the WWF "
                    "Championship from Bob Backlund on December 26, 1983 and lost it to Hulk Hogan "
                    "on January 23, 1984. With Nikolai Volkoff he won the WWF Tag Team Championship "
                    "at WrestleMania I. He later wrestled as Colonel Mustafa, was inducted into the "
                    "WWE Hall of Fame in 2005, and died on June 7, 2023.",
        sameAs=["https://en.wikipedia.org/wiki/The_Iron_Sheik",
                "https://www.wwe.com/superstars/iron-sheik"],
    ),
)
