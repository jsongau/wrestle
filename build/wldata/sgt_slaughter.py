# -*- coding: utf-8 -*-
"""Sgt. Slaughter - dossier data.

Compiled November 9, 2026, from data/sgt-slaughter.md (every fact there carries a
URL). New page: no older Wrestle Lore page existed to harvest. He is alive and
retired from the ring; his last match was March 29, 2014 in Northeast Wrestling
and his last WWE match was December 31, 2012. The "now" fields describe what was
reported in 2026: a live-action movie about his character in development and a
monthly podcast.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. The only star rating found was one reviewer's score
    for the 1984 boot camp match, which is not a reference rating.
  * No walk-out band. No entrance-theme title or credit was verified.
  * No social links. No official account was verified in an opened source.
  * Undated bouts (the 1980 Bob Backlund title match, the MSG match with Bruno
    Sammartino) and the March 29, 2014 final match, whose result was not found,
    are in the prose, not the record table.
  * The 1984-85 Hulk Hogan house-show matches were not verified and are not
    printed. Only the 1991 feud appears.
"""

ROWS = [
    # ---- WWF 1980-81
    dict(result="L", date="1981-05-04", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Pat Patterson",
         stip="Alley Fight; the Grand Wizard threw in the towel", title=""),
    # ---- Mid-Atlantic / JCP
    dict(result="W", date="1981-10-04", promo="NWA", landmark=True,
         event="House show, Charlotte", opponent="Ricky Steamboat",
         stip="Tournament final for the vacant title", title="NWA United States Heavyweight"),
    dict(result="L", date="1982-05-21", promo="NWA",
         event="Mid-Atlantic", opponent="Wahoo McDaniel",
         stip="Title change after a 229-day reign", title="NWA United States Heavyweight"),
    dict(result="W", date="1982-06-07", promo="NWA",
         event="House show, Greenville", opponent="Wahoo McDaniel",
         stip="Awarded the title after McDaniel was injured before the match",
         title="NWA United States Heavyweight"),
    dict(result="L", date="1982-08-22", promo="NWA",
         event="House show, Charlotte", opponent="Wahoo McDaniel",
         stip="Title change; second reign ends at 76 days", title="NWA United States Heavyweight"),
    dict(result="L", date="1983-03-12", promo="NWA", type="tag",
         event="Mid-Atlantic", opponent="Ricky Steamboat & Jay Youngblood",
         stip="Steel cage, with Don Kernodle; Observer Match of the Year",
         title="NWA World Tag Team (Mid-Atlantic)"),
    # ---- WWF 1984
    dict(result="W", date="1984-06-16", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="The Iron Sheik",
         stip="Boot Camp Match, pinfall with the Sheik's own boot", title=""),
    # ---- AWA
    dict(result="W", date="1988-12-13", promo="AWA",
         event="SuperClash III", opponent="Colonel DeBeers",
         stip="Boot camp match", title=""),
    # ---- WWF 1990-92
    dict(result="L", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Survivor Series elimination match",
         stip="Team captain of The Mercenaries", title=""),
    dict(result="W", date="1991-01-19", promo="WWF", landmark=True,
         event="Royal Rumble", opponent="Ultimate Warrior",
         stip="Pinfall, 12:47, after Randy Savage's scepter shot", title="WWF Championship"),
    dict(result="L", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="Hulk Hogan",
         stip="Pinfall, 20:26; ends a 64-day reign", title="WWF Championship"),
    dict(result="L", date="1991-08-26", promo="WWF", type="tag",
         event="SummerSlam", opponent="Hulk Hogan & Ultimate Warrior",
         stip="Three-on-two handicap, with General Adnan and Colonel Mustafa", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1992 Rumble field",
         stip="Eliminated by Sid", title=""),
    dict(result="W", date="1992-04-05", promo="WWF", type="tag",
         event="WrestleMania VIII", opponent="The Nasty Boys, The Mountie & Repo Man",
         stip="Eight-man tag, with Jim Duggan, Big Boss Man and Virgil", title=""),
    # ---- Commissioner era and later
    dict(result="L", date="1997-12-07", promo="WWF", landmark=True,
         event="D-Generation X: In Your House", opponent="Triple H",
         stip="Boot camp match, as WWF Commissioner", title=""),
    dict(result="W", date="1999-10-16", promo="IND",
         event="USA Pro", opponent="Bob Backlund",
         stip="Singles", title=""),
    dict(result="L", date="2001-04-01", promo="WWF", type="tag",
         event="WrestleMania X-Seven", opponent="Gimmick battle royal field",
         stip="Won by the Iron Sheik", title=""),
    dict(result="L", date="2003-11-24", promo="WWE",
         event="Raw", opponent="Randy Orton",
         stip="Singles", title=""),
    dict(result="W", date="2004-10-02", promo="IND",
         event="Northeast Wrestling", opponent="King Kong Bundy",
         stip="Singles", title=""),
    dict(result="L", date="2005-01-31", promo="WWE",
         event="Raw", opponent="Muhammad Hassan",
         stip="Singles", title=""),
    dict(result="W", date="2005-04-09", promo="IND",
         event="International Wrestling Cartel", opponent="The Honky Tonk Man",
         stip="Singles", title=""),
    dict(result="L", date="2005-06-13", promo="WWE",
         event="Raw", opponent="Chris Masters",
         stip="Master Lock Challenge", title=""),
    dict(result="W", date="2006-05-26", promo="IND",
         event="Empire Wrestling Federation", opponent="The Warlord",
         stip="Singles", title=""),
    dict(result="L", date="2007-06-24", promo="WWE", type="tag",
         event="Vengeance", opponent="Deuce & Domino",
         stip="Tag, with Jimmy Snuka, for the WWE Tag Team titles", title="WWE Tag Team Championship"),
    dict(result="W", date="2009-03-28", promo="IND",
         event="International Wrestling Cartel", opponent="Kamala",
         stip="Singles", title=""),
    dict(result="L", date="2010-11-15", promo="WWE",
         event="Raw", opponent="Alberto Del Rio",
         stip="Singles", title=""),
    dict(result="L", date="2011-06-27", promo="WWE",
         event="Raw", opponent="Jack Swagger",
         stip="Singles", title=""),
    dict(result="L", date="2012-12-31", promo="WWE", landmark=True,
         event="Raw", opponent="Antonio Cesaro",
         stip="United States title match; his last WWE match", title="WWE United States Championship"),
]

DATA = dict(
    slug="sgt-slaughter",
    name="Sgt. Slaughter",
    realname="Robert Rudolph Remus",
    epithet="The Drill Sergeant",
    hook="Record, Titles & the Turn",
    art="sgt-slaughter",

    meta_desc=("Sgt. Slaughter: the 1981 Alley Fight with Pat Patterson, two NWA United States "
               "title reigns, the Iron Sheik boot camp match, G.I. Joe, the 1991 WWF Championship "
               "win over the Ultimate Warrior, the WrestleMania VII loss to Hulk Hogan, commissioner "
               "and 2004 Hall of Famer. Full sourced record."),
    og_desc=("The drill sergeant who became a G.I. Joe, then turned on America during the Gulf War "
             "and won the WWF title. The Alley Fight, the boot camp matches and the WrestleMania VII "
             "loss, all sourced."),
    tw_desc="Sgt. Slaughter: a toy-aisle hero in 1985, the most hated man in the WWF in 1991, and WWF champion for 64 days.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1972",
    height_imp="6&#8242;6&#8243;",
    weight_lb="310",
    vitals_tagline="Cobra Clutch, boot camp rules",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="SS", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="AF", title="The Alley Fight", sub="WWE.com feature, 1981",
             tag="Read", href="https://www.wwe.com/classics/slaughter-patterson-alley-fight"),
        dict(ic="WM", title="WrestleMania VII Main Event", sub="WWE.com",
             tag="Watch", href="https://www.wwe.com/shows/wrestlemania/7/mainevent"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/sgt-slaughter"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; WWF Champion 1991 &middot; the first living G.I. Joe",
    hero_tag="Detroit, Michigan &middot; billed from Parris Island, South Carolina &middot; <em>AWA "
             "&middot; WWF &middot; Mid-Atlantic &middot; 1972&ndash;2014 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; last match March 29, 2014; announced a live-action movie about his "
              "character in September 2026"),
    hstats=[
        dict(value="1",    x=True,  label="WWF Title Reign"),
        dict(value="64",   x=False, label="Days as WWF Champion"),
        dict(value="2",    x=True,  label="NWA U.S. Title Reigns"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Bobby Remus to the drill sergeant who held the WWF title",
    vlabel="Est. 1972 &middot; Detroit, Michigan",
    mono="SS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Sgt. Slaughter</b> played both ends of the flag. In 1984 he was the patriot who beat "
        "the Iron Sheik in a boot camp match at Madison Square Garden, and in 1985 he became a G.I. "
        "Joe action figure and cartoon hero. In 1990 he came back to the WWF siding with Iraq on the "
        "eve of the Gulf War, and on January 19, 1991 he took the WWF Championship from the "
        "Ultimate Warrior at the Royal Rumble. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">64</span>'
        '<span class="pull-cap">days as WWF Champion, January 19 to March 24, 1991 (computed)</span></span>'
        "Hulk Hogan beat him for the title at WrestleMania VII on March 24, 1991. The angle drew "
        "him death threats, and he wore a bulletproof vest in public.",

        "He was born Robert Rudolph Remus in Detroit on August 27, 1948, and grew up on a farm in "
        "Minnesota. Verne Gagne and Billy Robinson trained him in 1972, and he started in the AWA "
        "as &ldquo;Beautiful&rdquo; Bobby Remus. He built the drill-sergeant character while "
        "running his father's roofing company during his mother's cancer treatment. Harley Race "
        "booked him as Bob Slaughter, and in 1978 he wore a mask in the AWA as Super Destroyer Mark "
        "II. The character is fiction. He never served in the military, and in 2024 he said he "
        "would stop telling Vietnam stories.",

        "His first WWF run, under the Grand Wizard in 1980 and 1981, made his name. He offered "
        "$5,000 to anyone who could break his Cobra Clutch, challenged Bob Backlund for the title "
        "and lost. On May 4, 1981 he fought Pat Patterson in an Alley Fight at the Garden that "
        "ended when the Grand Wizard threw in the towel. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">Wrestling Observer Match of the Year, 1981 and 1983</span></span>'
        "In the Mid-Atlantic territory he won the NWA United States title twice in 1981 and 1982, "
        "beating Ricky Steamboat in the first final and trading the belt with Wahoo McDaniel. With "
        "Don Kernodle he lost a steel cage match to Steamboat and Jay Youngblood on March 12, 1983, "
        "the Observer's Match of the Year.",

        "He left the WWF in 1985 because Hasbro wanted him for G.I. Joe and the WWF's toy deal was "
        "with LJN. He chose Hasbro. Four versions of his figure came out in the 1980s, and he voiced "
        "a cartoon version of himself. In the AWA he won the America's Heavyweight Championship from "
        "Larry Zbyszko in 1985 and beat Colonel DeBeers at SuperClash III. After the 1991 title run he "
        "turned face again with the line &ldquo;I want my country back,&rdquo; and he retired from "
        "full-time competition late in 1992.",

        "From August 4, 1997 he was the on-air WWF Commissioner. He lost a boot camp match to Triple "
        "H that December and handed the job to Shawn Michaels in late 1998. Pat Patterson, his Alley "
        "Fight opponent, inducted him into the WWE Hall of Fame on March 13, 2004. He wrestled his "
        "last WWE match against Antonio Cesaro on December 31, 2012 and his last match anywhere on "
        "March 29, 2014. In September 2026 he announced a live-action movie about his character.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "NWA", "AWA", "WWE", "IND"],
        promo_labels={"WWF": "WWF", "NWA": "Mid-Atlantic (NWA)", "AWA": "AWA", "WWE": "WWE",
                      "IND": "Independents"},
        stats=[
            ("1&times;", "WWF title"),
            ("2&times;", "NWA U.S. titles"),
            ("64",       "Day WWF reign"),
            ("1981",     "Alley Fight"),
            ("1984",     "Boot Camp Match"),
            ("2014",     "Last match"),
        ],
        lead=("Twenty-eight documented bouts and title changes from 1981 to 2012, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. His final match, on March 29, 2014, is left out because no source opened "
              "gave the result. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Championship"),
            ("2&times;", "NWA United States"),
            ("1&times;", "AWA America's"),
            ("2004",     "Hall of Fame"),
        ],
        lead=("One world title, held for 64 days in the middle of a war angle. The territory belts "
              "came first, and the halls of fame came later."),
        rows=[
            dict(ic="W", name="WWF Championship", count="1",
                 sub="January 19, 1991, Royal Rumble, Miami, from the Ultimate Warrior &middot; lost to "
                     "Hulk Hogan at WrestleMania VII, March 24, 1991 &middot; <b>64 days</b> (computed)"),
            dict(ic="US", name="NWA United States Heavyweight Championship (Mid-Atlantic)", count="2",
                 sub="October 4, 1981, Charlotte, tournament final over Ricky Steamboat; lost to Wahoo "
                     "McDaniel May 21, 1982 (229 days) &middot; June 7, 1982, Greenville, awarded when "
                     "McDaniel was injured; lost to McDaniel August 22, 1982 (76 days)"),
            dict(ic="T", name="NWA World Tag Team Championship (Mid-Atlantic)", count="1",
                 sub="With Don Kernodle &middot; claimed in Tokyo, September 1982, a disputed claim "
                     "&middot; lost to Ricky Steamboat and Jay Youngblood in a cage, March 12, 1983"),
            dict(ic="AM", name="AWA America's Heavyweight Championship", count="1",
                 sub="1985, from Larry Zbyszko, shortly after his AWA return"),
            dict(ic="GA", name="NWA Georgia Tag Team Championship", count="1", sub="With Pak Song"),
            dict(ic="TS", name="NWA Tri-State U.S. Tag Team Championship", count="1", sub="With Buck Robley"),
            dict(ic="IN", name="Independent titles", count="3",
                 sub="NWF Americas &middot; NCW Heavyweight &middot; USA Pro Heavyweight, one reign each"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; March 13, 2004, Hilton Midtown, New York City, inducted by "
                     "Pat Patterson"),
            dict(ic="HF", name="Other halls of fame", count="3",
                 sub="Professional Wrestling Hall of Fame (2016) &middot; George Tragos/Lou Thesz (2019, "
                     "Frank Gotch Award) &middot; Wrestling Observer (2023)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He always had a manager, a partner or a flag.",
        cards=[
            dict(era="WWF &middot; 1980&ndash;1981",
                 name="The Grand Wizard's charge",
                 members="Sgt. Slaughter; managed by the Grand Wizard",
                 desc="The heel run that built the Cobra Clutch challenge. The Grand Wizard ended the "
                      "May 4, 1981 Alley Fight by throwing in the towel."),
            dict(era="Mid-Atlantic &middot; 1982&ndash;1983",
                 name="Slaughter &amp; Kernodle",
                 members="Sgt. Slaughter, Don Kernodle",
                 desc="Claimed the NWA World Tag Team title in Tokyo in 1982, a disputed claim. Their "
                      "1983 cage loss to Ricky Steamboat and Jay Youngblood was the Observer's Match of "
                      "the Year."),
            dict(era="WWF &middot; 1990&ndash;1991",
                 name="Slaughter, Adnan &amp; Mustafa",
                 members="Sgt. Slaughter, General Adnan, Colonel Mustafa (the Iron Sheik)",
                 desc="The Iraqi-sympathizer group. Adnan was in his corner for the title win and the "
                      "WrestleMania VII loss. The trio lost to Hulk Hogan and the Ultimate Warrior at "
                      "SummerSlam 1991."),
            dict(era="WWF &middot; 1998",
                 name="The McMahon officials",
                 members="Vince McMahon, Gerald Brisco, Pat Patterson, Sgt. Slaughter",
                 desc="The commissioner turned heel in early 1998 and sided with the boss and his "
                      "stooges, including his old Alley Fight opponent."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names before the stripes, then two very different sergeants.",
        cards=[
            dict(mono="BR", era="AWA &middot; 1972", name="&ldquo;Beautiful&rdquo; Bobby Remus",
                 desc="His first ring name, working Portland and Vancouver for Verne Gagne's AWA."),
            dict(mono="BS", era="Kansas City &middot; 1970s", name="Bob Slaughter",
                 desc="Harley Race booked the new drill-sergeant act under this name."),
            dict(mono="SD", era="AWA &middot; 1978", name="Super Destroyer Mark II",
                 desc="Masked, managed by Lord Alfred Hayes and then Bobby Heenan."),
            dict(mono="SS", era="1980&ndash;1989", name="Sgt. Slaughter, the heel drill instructor",
                 desc="The Cobra Clutch challenge, the Alley Fight and the Mid-Atlantic title reigns."),
            dict(mono="GI", era="1984&ndash;1989", name="The patriot",
                 desc="The face turn against the Iron Sheik, PWI's Most Inspirational Wrestler of "
                      "1984, and a G.I. Joe figure."),
            dict(mono="IQ", era="WWF &middot; 1990&ndash;1991", name="The Iraqi sympathizer",
                 desc="Headdress, camel clutch and General Adnan. PWI's Most Hated Wrestler of 1991."),
            dict(mono="CM", era="WWF &middot; 1997&ndash;1998", name="The Commissioner",
                 desc="On-air authority figure from August 4, 1997 until Shawn Michaels took over "
                      "late in 1998."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A Minnesota farm kid who became a toy, a villain and a commissioner.",
        rows=[
            dict(year="1972", title="Starts in the AWA",
                 desc="Trained by Verne Gagne and Billy Robinson, he works as Bobby Remus. WWE.com "
                      "dates his AWA debut to 1974."),
            dict(year="1978", title="Super Destroyer Mark II",
                 desc="Returns to the AWA masked, after building the drill-sergeant character away "
                      "from wrestling."),
            dict(year="1980", title="WWF heel under the Grand Wizard",
                 desc="Offers $5,000 to anyone who can break the Cobra Clutch and challenges Bob "
                      "Backlund for the WWF title."),
            dict(year="1981", title="The Alley Fight",
                 desc="Loses to Pat Patterson at Madison Square Garden on May 4 when the Grand Wizard "
                      "throws in the towel. Wins the vacant NWA United States title over Ricky "
                      "Steamboat on October 4."),
            dict(year="1982", title="Two U.S. title reigns",
                 desc="Trades the title with Wahoo McDaniel and claims the NWA World Tag Team title "
                      "with Don Kernodle in Tokyo."),
            dict(year="1983", title="Cage loss, WWF return",
                 desc="Loses the tag titles in a cage on March 12, then returns to the WWF in March "
                      "to chase Bob Backlund."),
            dict(year="1984", title="Boot Camp at the Garden",
                 desc="Turns face and beats the Iron Sheik in a boot camp match on June 16."),
            dict(year="1985", title="G.I. Joe and the AWA",
                 desc="Leaves the WWF to join Hasbro's G.I. Joe line and wins the AWA America's title "
                      "from Larry Zbyszko."),
            dict(year="1988", title="SuperClash III",
                 desc="Beats Colonel DeBeers in a boot camp match on December 13."),
            dict(year="1990", title="The Iraqi turn",
                 desc="Returns to the WWF in June siding with Iraq, managed by General Adnan."),
            dict(year="1991", title="WWF Champion",
                 desc="Beats the Ultimate Warrior at the Royal Rumble on January 19 and loses to Hulk "
                      "Hogan at WrestleMania VII on March 24."),
            dict(year="1992", title="Country back, ring left",
                 desc="Turns face, wins an eight-man tag at WrestleMania VIII and retires from "
                      "full-time competition late in the year."),
            dict(year="1997", title="Commissioner",
                 desc="Named WWF Commissioner on August 4 and loses a boot camp match to Triple H on "
                      "December 7."),
            dict(year="1998", title="Handcuffed to Chyna",
                 desc="Turns heel with Vince McMahon's officials, is cuffed to Chyna at WrestleMania "
                      "XIV, and gives the job to Shawn Michaels."),
            dict(year="2004", title="Hall of Fame",
                 desc="Inducted by Pat Patterson on March 13 in New York City."),
            dict(year="2012", title="Last WWE match",
                 desc="Loses to Antonio Cesaro for the United States title on December 31."),
            dict(year="2014", title="Last match",
                 desc="Teams with Jeff Starr against Dalton Castle and Jake Manning in Northeast "
                      "Wrestling on March 29."),
            dict(year="2025", title="Hogan tribute",
                 desc="Appears on SmackDown on July 25 during the tribute to Hulk Hogan."),
            dict(year="2026", title="A movie in the works",
                 desc="Announces in September a live-action movie based on his character."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who drew the most out of the sergeant.",
        cards=[
            dict(name="Pat Patterson",
                 desc="Their feud peaked in the May 4, 1981 Alley Fight at the Garden, the Observer's "
                      "Match of the Year. Patterson inducted him into the Hall of Fame in 2004."),
            dict(name="The Iron Sheik", slug="the-iron-sheik",
                 desc="The 1984 boot camp match at the Garden made Slaughter a hero. Seven years later "
                      "the Sheik stood beside him as Colonel Mustafa."),
            dict(name="Ultimate Warrior", slug="ultimate-warrior",
                 desc="Lost the WWF title to Slaughter at the 1991 Royal Rumble after Randy Savage's "
                      "spotlight and scepter attacks. Teamed with Hogan to beat him at SummerSlam."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Took the title from him at WrestleMania VII on March 24, 1991 in 20:26, the "
                      "end of the Iraqi angle. The Observer named it 1991's Worst Feud."),
            dict(name="Ricky Steamboat", slug="ricky-steamboat",
                 desc="Lost the 1981 U.S. title tournament final to Slaughter, then beat him and Don "
                      "Kernodle with Jay Youngblood in the 1983 cage match."),
            dict(name="Wahoo McDaniel",
                 desc="Took the NWA United States title from him twice in 1982, on May 21 and "
                      "August 22."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Toys, Cartoons &amp; Screens",
        lead="He reached more kids through Hasbro than through any arena.",
        rows=[
            dict(when="1980s", title="G.I. Joe", kind="Toy",
                 desc="Four versions of his figure in the 1980s, and a Hasbro spokesman role in 1989 "
                      "and 1990."),
            dict(when="1980s", title="G.I. Joe animated series &amp; movie", kind="TV",
                 desc="Debuted in the five-part &ldquo;Arise, Serpentor, Arise!&rdquo; and appeared in "
                      "G.I. Joe: The Movie and the comics."),
            dict(when="1980s", title="Sgt. Slaughter and Camouflage Rocks America", kind="Album",
                 desc="An LP with &ldquo;The Cobra Clutch&rdquo; and a cover of Neil Diamond's "
                      "&ldquo;America.&rdquo;"),
            dict(when="1989", title="Sgt. Slaughter's Mat Wars", kind="Game",
                 desc="A Mindscape video game, plus a board game of the same era."),
            dict(when="Later", title="Animation guest spots", kind="TV",
                 desc="The Super Mario Bros. Super Show!, Code Monkeys, Teen Titans Go! and Camp WWE."),
            dict(when="2014&ndash;2024", title="Ads &amp; documentaries", kind="Film",
                 desc="A RadioShack Super Bowl XLVIII ad, WWE's Most Wanted Treasures (2021) and "
                      "Biography: WWE Legends (2024)."),
            dict(when="2026", title="Live-action movie", kind="Film",
                 desc="Announced in September 2026 as in development. No title, studio or date was "
                      "given."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("64",  "Day WWF title reign"),
            ("2",   "Observer Matches of the Year"),
            ("5",   "Halls of fame and honors"),
        ],
        rows=[
            dict(name="WWF Champion at the 1991 Royal Rumble",
                 sub="Beat the Ultimate Warrior in 12:47 in Miami on January 19, 1991."),
            dict(name="Main event of WrestleMania VII",
                 sub="Lost the title to Hulk Hogan in 20:26 on March 24, 1991."),
            dict(name="Two Wrestling Observer Matches of the Year",
                 sub="1981 against Pat Patterson and 1983 with Don Kernodle against Ricky Steamboat and "
                     "Jay Youngblood."),
            dict(name="PWI Most Inspirational and Most Hated",
                 sub="Most Inspirational Wrestler of 1984 and Most Hated Wrestler of 1991."),
            dict(name="Two NWA United States title reigns",
                 sub="305 days combined in 1981 and 1982, by the title list's count."),
            dict(name="A G.I. Joe figure while still active",
                 sub="He left the WWF in 1985 to take the Hasbro deal."),
            dict(name="Five honors on his record",
                 sub="WWE Hall of Fame (2004), Cauliflower Alley Club Iron Mike Mazurki Award (2011), "
                     "Professional Wrestling Hall of Fame (2016), Tragos/Thesz (2019), Wrestling Observer "
                     "Hall of Fame (2023)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 1981 MSG "
                  "Alley Fight date comes from WWE.com."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/sgt-slaughter"),
        dict(k="WWE.com", v="Inside the 1981 Alley Fight", href="https://www.wwe.com/classics/slaughter-patterson-alley-fight"),
        dict(k="WWE.com", v="WrestleMania VII main event", href="https://www.wwe.com/shows/wrestlemania/7/mainevent"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Sgt._Slaughter"),
        dict(k="Wikipedia", v="Royal Rumble 1991", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1991)"),
        dict(k="Wikipedia", v="WrestleMania VII", href="https://en.wikipedia.org/wiki/WrestleMania_VII"),
        dict(k="Wikipedia", v="U.S. title reigns", href="https://en.wikipedia.org/wiki/List_of_WWE_United_States_Champions"),
        dict(k="Fightful", v="Live-action movie announced, September 2026",
             href="https://www.fightful.com/wrestling/sgt-slaughter-announces-live-action-movie-about-his-military-character/"),
        dict(k="Fightful", v="The first living G.I. Joe, August 2026",
             href="https://www.fightful.com/wrestling/sgt-slaughter-explains-how-he-became-the-first-living-g-i-joe/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/sgt-slaughter.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Sgt. Slaughter win the WWF Championship?",
            a="Yes, once. He beat the Ultimate Warrior at the Royal Rumble in Miami on January 19, "
              "1991, after Randy Savage hit Warrior with his scepter. He held it for 64 days.",
            q_ld="Did Sgt. Slaughter win the WWF Championship?",
            a_ld="Yes. Sgt. Slaughter won the WWF Championship from the Ultimate Warrior at the Royal "
                 "Rumble on January 19, 1991 in Miami, with help from Randy Savage. He lost it to Hulk "
                 "Hogan at WrestleMania VII on March 24, 1991."),
        dict(
            q="Who beat Sgt. Slaughter at WrestleMania VII?",
            a="Hulk Hogan, by pinfall after the leg drop, in 20:26 at the Los Angeles Memorial Sports "
              "Arena on March 24, 1991. General Adnan was in Slaughter's corner.",
            q_ld="Who beat Sgt. Slaughter at WrestleMania VII?",
            a_ld="Hulk Hogan beat Sgt. Slaughter for the WWF Championship at WrestleMania VII on March "
                 "24, 1991 in Los Angeles, winning by pinfall in 20:26."),
        dict(
            q="Why did Sgt. Slaughter turn into an Iraqi sympathizer?",
            a="It was a storyline. He returned to the WWF in June 1990 siding with Iraq during the "
              "build to the Gulf War, with General Adnan as his manager. It led to his title win and "
              "the WrestleMania VII match with Hogan. He received real death threats and wore a "
              "bulletproof vest in public.",
            q_ld="Why was Sgt. Slaughter an Iraqi sympathizer in the WWF?",
            a_ld="Sgt. Slaughter's Iraqi sympathizer character was a WWF storyline that began in June "
                 "1990, during the lead-up to the Gulf War. Managed by General Adnan, he won the WWF "
                 "Championship and lost it to Hulk Hogan at WrestleMania VII. He received death "
                 "threats during the angle."),
        dict(
            q="Was Sgt. Slaughter really in the military?",
            a="No. The drill sergeant is a character he created in the 1970s. Wikipedia reports he never "
              "served, and that in 2024 he said he would never use Vietnam stories again. WWE.com's bio "
              "still describes the character as based on Marine Corps service.",
            q_ld="Did Sgt. Slaughter serve in the military?",
            a_ld="No. Sgt. Slaughter, whose real name is Robert Remus, never served in the military. "
                 "The drill sergeant was a wrestling character he created in the 1970s."),
        dict(
            q="Why was Sgt. Slaughter a G.I. Joe?",
            a="Hasbro wanted him after his patriotic feud with the Iron Sheik. The WWF's toy deal was "
              "with LJN, so he had to choose, and he left the WWF in 1985 for G.I. Joe. Four versions "
              "of his figure came out, and he appeared in the cartoon, the comics and G.I. Joe: The "
              "Movie.",
            q_ld="How did Sgt. Slaughter become a G.I. Joe?",
            a_ld="Hasbro offered Sgt. Slaughter a place in the G.I. Joe franchise in the mid-1980s. "
                 "Because the WWF had an exclusive toy deal with LJN, he left the WWF in 1985 and "
                 "appeared as a G.I. Joe action figure, in the comics, the animated series and G.I. "
                 "Joe: The Movie."),
        dict(
            q="What was the Sgt. Slaughter vs. Pat Patterson Alley Fight?",
            a="A street fight at Madison Square Garden on May 4, 1981. Slaughter's forehead was split on "
              "the ring post, and his manager, the Grand Wizard, threw in the towel. It was the "
              "Observer's Match of the Year.",
            q_ld="When was the Sgt. Slaughter vs. Pat Patterson Alley Fight?",
            a_ld="Sgt. Slaughter and Pat Patterson fought in an Alley Fight at Madison Square Garden on "
                 "May 4, 1981. Patterson won when the Grand Wizard threw in the towel for Slaughter."),
        dict(
            q="Who won the Sgt. Slaughter vs. Iron Sheik Boot Camp Match?",
            a="Slaughter, by pinfall at Madison Square Garden on June 16, 1984. He hit the Sheik with "
              "the Sheik's own boot.",
            q_ld="Who won the Boot Camp Match between Sgt. Slaughter and the Iron Sheik?",
            a_ld="Sgt. Slaughter beat the Iron Sheik in a Boot Camp Match at Madison Square Garden on "
                 "June 16, 1984."),
        dict(
            q="Was Sgt. Slaughter the WWF Commissioner?",
            a="Yes. He became on-air commissioner on Raw Is War on August 4, 1997, lost a boot camp "
              "match to Triple H on December 7, 1997, and gave the role to Shawn Michaels in late 1998.",
            q_ld="When was Sgt. Slaughter the WWF Commissioner?",
            a_ld="Sgt. Slaughter served as the on-air WWF Commissioner from August 4, 1997 until late "
                 "1998, when Shawn Michaels took over the role."),
        dict(
            q="When did Sgt. Slaughter enter the WWE Hall of Fame?",
            a="Class of 2004. Pat Patterson inducted him on March 13, 2004 at the Hilton Midtown in New "
              "York City.",
            q_ld="When was Sgt. Slaughter inducted into the WWE Hall of Fame?",
            a_ld="Sgt. Slaughter was inducted into the WWE Hall of Fame on March 13, 2004 in New York "
                 "City by Pat Patterson."),
        dict(
            q="What is Sgt. Slaughter doing in 2026?",
            a="He is retired from the ring; his last match was March 29, 2014. In September 2026 he "
              "announced a live-action movie based on his character, with no title or date given. "
              "Fightful also reported a monthly podcast, &ldquo;That's An Order,&rdquo; launching "
              "September 23, 2026.",
            q_ld="What is Sgt. Slaughter doing in 2026?",
            a_ld="As of November 9, 2026, Sgt. Slaughter is retired from wrestling, with his last match "
                 "on March 29, 2014. In September 2026 he announced a live-action movie in development "
                 "based on his character."),
        dict(
            q="What was Sgt. Slaughter's finishing move?",
            a="The Cobra Clutch. In 1980 he offered $5,000 to anyone who could break it. During the "
              "1990 Iraqi angle he also used the camel clutch.",
            q_ld="What was Sgt. Slaughter's finishing move?",
            a_ld="Sgt. Slaughter's signature finishing hold was the Cobra Clutch. He also used the camel "
                 "clutch during his 1990-91 run."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Robert Rudolph Remus"),
        dict(label="Born", value="August 27, 1948", sub="Detroit, Michigan &middot; age 78"),
        dict(label="Billed from", value="Parris Island, South Carolina", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm, as billed per Wikipedia"),
        dict(label="Weight", value="310 lb", sub="141 kg &middot; as billed"),
        dict(label="Trained by", value="Verne Gagne &middot; Billy Robinson"),
        dict(label="Debut", value="1972", sub="AWA, as Bobby Remus; WWE.com says 1974"),
        dict(label="Last WWE match", value="December 31, 2012", sub="L to Antonio Cesaro, Raw"),
        dict(label="Last match", value="March 29, 2014", sub="Northeast Wrestling, with Jeff Starr"),
        dict(label="Finisher", value="Cobra Clutch", sub="camel clutch in 1990&ndash;91"),
        dict(label="Hall of Fame", value="Class of 2004", sub="inducted by Pat Patterson"),
        dict(label="Also known as", value="Bobby Remus &middot; Bob Slaughter &middot; Super Destroyer Mark II"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1948-08-27",
    bornplace="Detroit, Michigan, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=141,
    ld=dict(
        alternateName=["Robert Remus", "Bobby Remus", "Bob Slaughter", "Super Destroyer Mark II",
                       "Sergeant Slaughter"],
        award=["WWF Championship (1 reign, 1991)",
               "NWA United States Heavyweight Championship (2 reigns, 1981-1982)",
               "NWA World Tag Team Championship, Mid-Atlantic (with Don Kernodle)",
               "AWA America's Heavyweight Championship (1 reign, 1985)",
               "WWE Hall of Fame (Class of 2004)",
               "Professional Wrestling Hall of Fame (2016)",
               "Wrestling Observer Newsletter Hall of Fame (2023)"],
        knowsAbout=["Professional wrestling", "WWE", "American Wrestling Association",
                    "Jim Crockett Promotions", "G.I. Joe"],
        description="Sgt. Slaughter is an American retired professional wrestler, born Robert Remus. "
                    "A two-time NWA United States champion in the Mid-Atlantic territory, he "
                    "feuded with Pat Patterson and the Iron Sheik in the WWF, became a G.I. Joe "
                    "action figure, and won the WWF Championship from the Ultimate Warrior at the "
                    "1991 Royal Rumble as an Iraqi sympathizer before losing it to Hulk Hogan at "
                    "WrestleMania VII. He later served as WWF Commissioner and was inducted into "
                    "the WWE Hall of Fame in 2004.",
        sameAs=["https://en.wikipedia.org/wiki/Sgt._Slaughter",
                "https://www.wwe.com/superstars/sgt-slaughter"],
    ),
)
