# -*- coding: utf-8 -*-
"""Big John Studd - dossier data.

Compiled November 9, 2026, from data/big-john-studd.md (every fact there carries a URL).
New page: no old Wrestle Lore page existed to harvest.

Memorial page. John William Minton died on March 20, 1995 in Burke, Virginia, aged 47,
after a battle with liver cancer and Hodgkin's disease (Wikipedia). The death is stated
once in the overview, once in the timeline and once in the FAQ. The status line describes
legacy only: WCW Hall of Fame 1995, WWE Hall of Fame 2004.

Deliberate omissions:
  * Thin record table (five rows). Only bouts with a day-precision date and a known
    result made the table. Month-only events (the March 1980 Masked Superstars title win,
    the April 1980 unmasking, the June 4, 1989 last WWF match with no opponent named, the
    October 1993 last match) are in prose and the timeline. WrestleMania V is not a row:
    he refereed it.
  * No Signature section. No star rating for any Studd match was verified.
  * No walk-out band. No entrance theme was confirmed.
  * No social links or pulse. He died in 1995.
  * No career win-loss total. None verified anywhere.
  * Captain USA appears only as a listed ring name. No territory, year or match was
    confirmed in any source opened, so it is not on the timeline.
  * The research web budget ran out mid-session. The Mike Mooneyham 1995 obituary and the
    Washington Post 1988 profile could not be opened, so the illness and film details rest
    on Wikipedia, which cites both.
"""

ROWS = [
    dict(result="L", date="1972-09-12", promo="WWF",
         event="WWWF", opponent="Pedro Morales",
         stip="Title challenge as Chuck O'Connor, without success; finish not recorded in the source",
         title="WWWF Championship"),
    dict(result="W", date="1976-05-11", promo="WWF", type="tag", landmark=True,
         event="WWWF", opponent="Louis Cerdan & Tony Parisi",
         stip="The Executioners, masked, with Killer Kowalski",
         title="WWWF World Tag Team Championship"),
    dict(result="L", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="Andre the Giant",
         stip="$15,000 Body Slam Challenge vs Andre's career; slammed at 5:53",
         title=""),
    dict(result="L", date="1986-04-07", promo="WWF",
         event="WrestleMania 2", opponent="WWF vs NFL battle royal",
         stip="20-man battle royal in Rosemont; 16th man eliminated; Andre won",
         title=""),
    dict(result="W", date="1989-01-15", promo="WWF", landmark=True,
         event="Royal Rumble", opponent="The 1989 Rumble field",
         stip="Entered No. 27; eliminated Akeem, then Ted DiBiase last, after 12:21",
         title="Royal Rumble winner"),
]

DATA = dict(
    slug="big-john-studd",
    name="Big John Studd",
    realname="John William Minton",
    epithet="The True Giant",
    hook="Record, Andre & the Rumble",
    art="big-john-studd",

    meta_desc=("Big John Studd: WWWF tag champion as an Executioner, Masked Superstar #2, the "
               "Bodyslam Challenge and the $15,000 WrestleMania I match with Andre the Giant, "
               "1989 Royal Rumble winner, Hollywood roles, WWE Hall of Fame 2004. Sourced "
               "record and career."),
    og_desc=("The 6-foot-10 Heenan Family giant who dared anyone to slam him, lost the bet to "
             "Andre at WrestleMania I, and won the 1989 Royal Rumble. All sourced."),
    tw_desc="Big John Studd: the Bodyslam Challenge, WrestleMania I, the 1989 Rumble, and a Hall of Fame plaque in 2004.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1972",
    height_imp="6&#8242;10&#8243;",
    weight_lb="364",
    vitals_tagline="Slam me and the money is yours",
    support_note="Hall of Fame &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="HOF", title="WWE Hall of Fame", sub="Class of 2004 profile on WWE.com",
             tag="Read", href="https://www.wwe.com/superstars/bigjohnstudd"),
        dict(ic="HD", title="Harley Davidson and the Marlboro Man", sub="Jack Daniels, 1991",
             tag="Watch", href="https://en.wikipedia.org/wiki/Harley_Davidson_and_the_Marlboro_Man"),
        dict(ic="WM", title="WrestleMania I", sub="The $15,000 Body Slam Challenge", tag="Read",
             href="https://en.wikipedia.org/wiki/WrestleMania_I"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Executioner #2 &middot; Masked Superstar #2 &middot; 1989 Royal Rumble winner &middot; Hall of Fame 2004",
    hero_tag="Butler, Pennsylvania &middot; billed from Los Angeles &middot; <em>NWA Hollywood &middot; "
             "WWWF &middot; Mid-Atlantic &middot; AWA &middot; WWF &middot; 1972&ndash;1993</em>",
    now_label="1948&ndash;1995",
    now_bold="Died March 20, 1995, at 47",
    now_tail=(" &middot; in Burke, Virginia &middot; WCW Hall of Fame 1995 &middot; WWE Hall of Fame "
              "2004, inducted by Big Show"),
    hstats=[
        dict(value="1989", x=False, label="Royal Rumble Winner"),
        dict(value="15K",  x=False, label="Dollar Bodyslam Bet"),
        dict(value="4",    x=True,  label="Mid-Atlantic Tag Titles"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Butler High basketball court to the second Royal Rumble",
    vlabel="Est. 1972 &middot; Butler, Pennsylvania",
    mono="BJS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Big John Studd</b> built his WWF run on one dare. Billed at 6 feet 10 and managed "
        "first by Freddie Blassie and then by Bobby Heenan, he offered money to anyone who could "
        "body slam him and called himself the True Giant of Wrestling. Andre the Giant took the "
        "dare. Their feud ran from 1983 to 1986, through cage matches, a slam that collapsed the "
        "ring, and a December 1984 tag match where Studd and Ken Patera cut Andre's hair. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">$15K</span>'
        '<span class="pull-cap">Body Slam Challenge at WrestleMania I, March 31, 1985, against Andre&rsquo;s career</span></span>'
        "It ended in the seventh match of the first WrestleMania, at Madison Square Garden on "
        "March 31, 1985. Andre had to slam Studd for $15,000 or retire. He slammed him at 5:53, "
        "threw the cash to the crowd, and watched Heenan run off with the rest of the bag.",

        "He was born John William Minton in Butler, Pennsylvania on February 19, 1948. He played "
        "basketball at Butler High School and served as a military police officer in Vietnam. "
        "Killer Kowalski and Charlie Moto trained him in Los Angeles, and he debuted in 1972 as "
        "The Mighty Minton, teaming with Superstar Billy Graham. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1976</span>'
        '<span class="pull-cap">WWWF World Tag Team champions as The Executioners, with Killer Kowalski</span></span>'
        "The WWWF called him Chuck O'Connor and gave him a title shot at Pedro Morales that "
        "September. In 1976 he wore a hood as Executioner #2 beside Kowalski, and they won the "
        "WWWF tag titles on May 11. In Mid-Atlantic he won that territory's tag titles four "
        "times, with Ric Flair, Ken Patera, Roddy Piper and Bill Eadie. The Eadie reign came under "
        "masks: as the Masked Superstars they beat Dino Bravo and Ricky Steamboat in March 1980. "
        "A loss to Blackjack Mulligan cost Masked Superstar #2 his hood in April, and he left "
        "the territory.",

        "The second WWF act reversed the first. Studd and King Kong Bundy were Heenan's giant tag "
        "team in 1985 and 1986, and they hurt Andre's sternum in August 1985. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 27</span>'
        '<span class="pull-cap">his entry number in the 1989 Royal Rumble, the first one on pay-per-view</span></span>'
        "He left in 1986 and came back in December 1988 on the Brother Love Show, where he "
        "ran Heenan off the set. On January 15, 1989 in Houston he entered the Royal Rumble at "
        "No. 27 and threw out Ted DiBiase last to win it. At WrestleMania V he refereed Andre "
        "against Jake Roberts, and Andre attacked him. His last WWF match was on June 4, 1989, "
        "after a money dispute with Vince McMahon. He also worked in Hollywood, from a cameo "
        "in Micki &amp; Maude in 1984 to Jack Daniels in Harley Davidson and the Marlboro Man in "
        "1991.",

        "Two details are often printed wrong. Sources disagree on when he became Big John Studd: "
        "Wikipedia says promoter Paul Boesch gave him the name in 1977, and WWE.com says he took "
        "it after the Masked Superstar unmasking in 1980. Captain USA, also listed among his ring "
        "names, could not be tied to a territory or a year in any source checked for this page. "
        "The 1989 Rumble results table on Wikipedia also misnumbers some entrants; the article "
        "text and WWE.com both give Studd No. 27.",

        "He wrestled his last match in October 1993 against The Honky Tonk Man, on a Killer "
        "Kowalski show, filling in for Jimmy Snuka. That fall he found a lump. The cancer went "
        "into remission after chemotherapy and returned in 1994. John Minton died on March 20, "
        "1995 in Burke, Virginia, aged 47, after a battle with liver cancer and Hodgkin's "
        "disease. WCW put him in its Hall of Fame that year. WWE inducted him in 2004, the night "
        "before WrestleMania XX. Big Show gave the speech and his son accepted. Another son, "
        "Sean, wrestles as Big Sean Studd.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF"],
        promo_labels={"WWF": "WWWF / WWF"},
        stats=[
            ("1989",  "Rumble winner"),
            ("5:53",  "Andre's slam, WM I"),
            ("1976",  "WWWF tag title"),
            ("27",    "Rumble entry"),
            ("4&times;", "Mid-Atlantic tag"),
            ("1993",  "Last match"),
        ],
        lead=("Five documented bouts from 1972 to 1989, a highlight subset and not a career count. "
              "Only bouts with an exact date and a known result are listed. Month-only events, "
              "like the March 1980 Masked Superstars title win and his October 1993 last match, "
              "are in the timeline. He refereed WrestleMania V, so it is not a row. No career "
              "win&ndash;loss total is published because none was verified."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",        "WWWF Tag Team"),
            ("4&times;", "Mid-Atlantic Tag"),
            ("1989",     "Royal Rumble"),
            ("2004",     "WWE Hall of Fame"),
        ],
        lead=("He never held a singles world title in a major promotion. He was a tag team "
              "champion in two territories, a Royal Rumble winner, and a Hall of Famer twice over."),
        rows=[
            dict(ic="T", name="WWWF World Tag Team Championship", count="1",
                 sub="With Killer Kowalski as The Executioners &middot; won May 11, 1976 from Louis "
                     "Cerdan and Tony Parisi &middot; stripped October 26, 1976 after Nikolai Volkoff "
                     "interfered in a defense (a source note dates the announcement November 6)"),
            dict(ic="MA", name="NWA Mid-Atlantic Tag Team Championship", count="4",
                 sub="One reign each with Ric Flair, Ken Patera (1978), Masked Superstar #1 (Bill "
                     "Eadie; won March 1980 from Dino Bravo and Ricky Steamboat, vacated April 1980) "
                     "and Roddy Piper"),
            dict(ic="RR", name="Royal Rumble", count="1",
                 sub="January 15, 1989, The Summit, Houston &middot; entered No. 27, eliminated Ted "
                     "DiBiase last"),
            dict(ic="EW", name="European Wrestling Union World Super Heavyweight Championship", count="1",
                 sub="Listed by Wikipedia; no date found"),
            dict(ic="NA", name="NAWA Championship", count="1",
                 sub="The first champion, in the 1990s; no date found"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="2004, posthumous &middot; the night before WrestleMania XX &middot; inducted by "
                     "Big Show, accepted by his son"),
            dict(ic="WCW", name="WCW Hall of Fame", count="1",
                 sub="1995, posthumous"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Two masks, two managers and one giant partner.",
        cards=[
            dict(era="WWWF &middot; 1976",
                 name="The Executioners",
                 members="Executioner #1 (Killer Kowalski), Executioner #2 (John Minton)",
                 desc="His trainer and a hood. They won the WWWF World Tag Team Championship on "
                      "May 11, 1976 and were PWI's Tag Team of the Year. The titles were stripped "
                      "that fall after Nikolai Volkoff interfered."),
            dict(era="Mid-Atlantic &middot; 1980",
                 name="The Masked Superstars",
                 members="Masked Superstar #1 (Bill Eadie), Masked Superstar #2 (John Minton)",
                 desc="They beat Dino Bravo and Ricky Steamboat for the Mid-Atlantic tag titles in "
                      "March 1980. Number 2 was unmasked in April and left; the titles were "
                      "vacated. Eadie later became Ax of Demolition."),
            dict(era="WWF &middot; 1984&ndash;1986",
                 name="The Heenan Family",
                 members="Bobby Heenan (manager), Big John Studd, King Kong Bundy, Ken Patera",
                 desc="Heenan took over from Freddie Blassie. He was in Studd's corner at "
                      "WrestleMania I and ran off with the leftover prize money."),
            dict(era="WWF &middot; 1985&ndash;1986",
                 name="Studd and King Kong Bundy",
                 members="Big John Studd, King Kong Bundy; managed by Bobby Heenan",
                 desc="Heenan's giant tag team after WrestleMania I. They faced Andre and Hulk "
                      "Hogan, hurt Andre's sternum in August 1985, and spent 1986 accusing the "
                      "masked Giant Machine of being Andre."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names under one man. Two of them wore masks.",
        cards=[
            dict(mono="MM", era="NWA Hollywood &middot; 1972", name="The Mighty Minton",
                 desc="His debut name, teaming with Superstar Billy Graham against the Tolos "
                      "Brothers."),
            dict(mono="CO", era="WWWF &middot; Mid-Atlantic &middot; 1972&ndash;1977", name="Chuck O'Connor",
                 desc="Challenged Pedro Morales for the WWWF title on September 12, 1972, then "
                      "worked Mid-Atlantic from January 1974."),
            dict(mono="E2", era="WWWF &middot; 1976&ndash;1977", name="Executioner #2",
                 desc="Killer Kowalski's masked partner and a WWWF tag champion."),
            dict(mono="M2", era="Mid-Atlantic &middot; 1980", name="Masked Superstar #2",
                 desc="Bill Eadie's partner in the Masked Superstars. Unmasked after a loss to "
                      "Blackjack Mulligan."),
            dict(mono="US", era="Year not confirmed", name="Captain USA",
                 desc="Listed among his ring names by Wikipedia. No territory, year or match "
                      "could be confirmed."),
            dict(mono="BJS", era="1977 or 1980 &ndash; 1993", name="Big John Studd",
                 desc="The name Paul Boesch gave him in 1977 per Wikipedia, or the one he took "
                      "after the 1980 unmasking per WWE.com. The True Giant of the Bodyslam "
                      "Challenge and the 1989 Rumble winner."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Vietnam military policeman to Royal Rumble winner.",
        rows=[
            dict(year="1972", title="Debut as The Mighty Minton",
                 desc="Trained by Killer Kowalski and Charlie Moto, he debuts for NWA Hollywood, then "
                      "joins the WWWF as Chuck O'Connor and challenges Pedro Morales on September 12."),
            dict(year="1974", title="Mid-Atlantic",
                 desc="Starts in Mid-Atlantic Championship Wrestling in January as Chuck O'Connor. "
                      "AWA dates follow in 1975 and 1976."),
            dict(year="1976", title="The Executioners",
                 desc="Under a hood with Kowalski, wins the WWWF tag titles on May 11. They are "
                      "stripped that fall."),
            dict(year="1978", title="Tag champion with Patera",
                 desc="Wins the Mid-Atlantic tag titles with Ken Patera, one of four reigns in "
                      "that territory."),
            dict(year="1980", title="The Masked Superstars",
                 desc="With Bill Eadie, beats Dino Bravo and Ricky Steamboat for the Mid-Atlantic "
                      "tag titles in March. Unmasked in April after a loss to Blackjack Mulligan."),
            dict(year="1981", title="Title shots at Dusty Rhodes",
                 desc="Back in the AWA against Mad Dog Vachon and The Crusher, and several "
                      "unsuccessful NWA World title shots at Dusty Rhodes."),
            dict(year="1982", title="Into the WWF",
                 desc="Jumps to the WWF late in the year with Freddie Blassie as his manager."),
            dict(year="1984", title="Heenan and the haircut",
                 desc="Joins the Heenan Family. In a December tag match he and Ken Patera cut Andre "
                      "the Giant's hair."),
            dict(year="1985", title="WrestleMania I",
                 desc="Andre slams him on March 31 at Madison Square Garden to win the $15,000 "
                      "challenge. He teams with King Kong Bundy after."),
            dict(year="1986", title="WrestleMania 2 and the Machines",
                 desc="16th man out of the WWF vs NFL battle royal on April 7. The Machines angle "
                      "follows, and he leaves the WWF."),
            dict(year="1989", title="Royal Rumble winner",
                 desc="Back since December 1988 as a fan favorite, he wins the Rumble on January 15, "
                      "referees WrestleMania V on April 2, and wrestles his last WWF match on June 4."),
            dict(year="1991", title="Hollywood",
                 desc="Plays Dante in The Marrying Man and Jack Daniels in Harley Davidson and the "
                      "Marlboro Man."),
            dict(year="1993", title="Last match",
                 desc="Faces The Honky Tonk Man in October on a Kowalski show. That fall he finds a "
                      "lump."),
            dict(year="1995", title="Dies at 47",
                 desc="John Minton dies on March 20 in Burke, Virginia, after a battle with liver "
                      "cancer and Hodgkin's disease. WCW inducts him into its Hall of Fame."),
            dict(year="2004", title="WWE Hall of Fame",
                 desc="Inducted the night before WrestleMania XX by Big Show. His son accepts."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The giant he could not stop, and the manager he turned on.",
        cards=[
            dict(name="Andre the Giant", slug="andre-the-giant",
                 desc="The Bodyslam Challenge, the 1984 haircut, the ring-collapsing slam, cage "
                      "matches, the $15,000 match at WrestleMania I, and the Machines. In 1989 the "
                      "roles flipped: Andre was the heel, and Studd refereed his WrestleMania V match."),
            dict(name="Bobby Heenan",
                 desc="His manager from 1984 to 1986 and the man who ran off with the WrestleMania I "
                      "money. Studd ran him off the Brother Love Show in December 1988 and fought his "
                      "family, including Haku, into 1989."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="Studd and King Kong Bundy faced Hogan and Andre several times after "
                      "WrestleMania I."),
            dict(name="Ted DiBiase", slug="ted-dibiase",
                 desc="Bought the last spot in the 1989 Royal Rumble and was the last man Studd "
                      "threw out to win it."),
            dict(name="Blackjack Mulligan",
                 desc="Beat Masked Superstar #2 and took the mask in Mid-Atlantic in 1980."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film &amp; Television",
        lead="Hollywood used him the way the WWF did: as the biggest man in the room.",
        rows=[
            dict(when="1984", title="Micki &amp; Maude", kind="Film",
                 desc="Blake Edwards comedy with Dudley Moore. A wrestler cameo; Andre also appears."),
            dict(when="1985", title="The Protector", kind="Film",
                 desc="James Glickenhaus action film with Jackie Chan. Credited as Huge Hood."),
            dict(when="1985", title="The A-Team", kind="TV",
                 desc="Episode &ldquo;Body Slam,&rdquo; as himself."),
            dict(when="1987", title="Double Agent", kind="Film", desc="As Igor."),
            dict(when="1987", title="Hunter", kind="TV", desc="As Randy, in a 1987 episode."),
            dict(when="1988", title="Beauty and the Beast", kind="TV",
                 desc="Episode &ldquo;To Reign in Hell,&rdquo; as Erlick."),
            dict(when="1989", title="Hyper Space", kind="Film", desc="As Psycho."),
            dict(when="1990", title="Caged in Paradiso", kind="Film", desc="As Big Man."),
            dict(when="1991", title="The Marrying Man", kind="Film",
                 desc="Neil Simon comedy with Kim Basinger and Alec Baldwin. As Dante."),
            dict(when="1991", title="Harley Davidson and the Marlboro Man", kind="Film",
                 desc="MGM action film with Mickey Rourke and Don Johnson. As Jack Daniels."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1989", "Rumble winner"),
            ("2",    "Halls of fame"),
            ("No. 60", "PWI Years 500"),
        ],
        rows=[
            dict(name="Won the 1989 Royal Rumble",
                 sub="The second Rumble and the first on pay-per-view. Entered No. 27 and last "
                     "eliminated Ted DiBiase."),
            dict(name="Half of the first WrestleMania's Body Slam Challenge",
                 sub="March 31, 1985, Madison Square Garden, 19,121 fans. Andre won at 5:53."),
            dict(name="WWWF tag champion under a hood",
                 sub="May 11, 1976, with Killer Kowalski as The Executioners."),
            dict(name="PWI Tag Team of the Year, 1976",
                 sub="With Killer Kowalski."),
            dict(name="Four Mid-Atlantic tag title reigns",
                 sub="With Ric Flair, Ken Patera, Bill Eadie and Roddy Piper."),
            dict(name="No. 60 in PWI's top 500 of the PWI Years",
                 sub="Published in 2003."),
            dict(name="Two halls of fame",
                 sub="WCW in 1995 and WWE in 2004, both after his death."),
        ],
        footnote=("The Wrestling Observer Newsletter named him Most Overrated in 1984 and gave his "
                  "Andre feud (1984) and his Bundy feud with the Machines (1986) Worst Feud of the "
                  "Year. No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/bigjohnstudd"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Big_John_Studd"),
        dict(k="Wikipedia", v="WrestleMania I", href="https://en.wikipedia.org/wiki/WrestleMania_I"),
        dict(k="Wikipedia", v="Royal Rumble (1989)", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1989)"),
        dict(k="Wikipedia", v="Bill Eadie and the Masked Superstars", href="https://en.wikipedia.org/wiki/Ax_(wrestler)"),
        dict(k="Wikipedia", v="Harley Davidson and the Marlboro Man", href="https://en.wikipedia.org/wiki/Harley_Davidson_and_the_Marlboro_Man"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/big-john-studd.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What was the Bodyslam Challenge?",
            a="Big John Studd's standing dare in the WWF: money to anyone who could body slam him. "
              "Andre the Giant accepted. At WrestleMania I on March 31, 1985, the match was Andre's "
              "career against $15,000. Andre slammed him at 5:53, threw money to the crowd, and "
              "Bobby Heenan ran off with the rest of the bag.",
            q_ld="What was Big John Studd's Bodyslam Challenge?",
            a_ld="Big John Studd offered money to anyone who could body slam him. Andre the Giant "
                 "accepted, and at WrestleMania I on March 31, 1985 they wrestled a $15,000 Body "
                 "Slam Challenge in which Andre would have had to retire if he failed. Andre slammed "
                 "Studd at 5:53 to win."),
        dict(
            q="Who won the 1989 Royal Rumble?",
            a="Big John Studd. On January 15, 1989 at The Summit in Houston he entered at No. 27, "
              "eliminated Akeem and then Ted DiBiase last, and won after 12:21 in the ring.",
            q_ld="Who won the 1989 Royal Rumble?",
            a_ld="Big John Studd won the 1989 Royal Rumble on January 15, 1989 in Houston, Texas. He "
                 "entered at number 27 and last eliminated Ted DiBiase."),
        dict(
            q="Was Big John Studd the Masked Superstar?",
            a="He was Masked Superstar #2. Bill Eadie was Masked Superstar #1. As the Masked "
              "Superstars they won the Mid-Atlantic tag titles from Dino Bravo and Ricky Steamboat in "
              "March 1980. Number 2 lost his mask to Blackjack Mulligan and left the territory in "
              "April.",
            q_ld="Was Big John Studd the Masked Superstar?",
            a_ld="Big John Studd wrestled as Masked Superstar number 2 in Mid-Atlantic Championship "
                 "Wrestling in 1980, partnering Bill Eadie, the original Masked Superstar. He was "
                 "unmasked after losing to Blackjack Mulligan."),
        dict(
            q="Who were The Executioners?",
            a="Killer Kowalski and John Minton under hoods. They won the WWWF World Tag Team "
              "Championship from Louis Cerdan and Tony Parisi on May 11, 1976 and were stripped of it "
              "that fall after Nikolai Volkoff interfered in a defense.",
            q_ld="Who were The Executioners in the WWWF?",
            a_ld="The Executioners were Killer Kowalski and John Minton, later Big John Studd, "
                 "wrestling masked. They won the WWWF World Tag Team Championship on May 11, 1976 "
                 "and were stripped of the titles later that year."),
        dict(
            q="Who managed Big John Studd?",
            a="Freddie Blassie from 1982, then Bobby Heenan from 1984 to 1986. When Studd returned "
              "in December 1988 he rejected Heenan on the Brother Love Show and turned fan favorite.",
            q_ld="Who managed Big John Studd in the WWF?",
            a_ld="Freddie Blassie managed Big John Studd from 1982, and Bobby Heenan managed him "
                 "from 1984 to 1986 as part of the Heenan Family."),
        dict(
            q="What movies was Big John Studd in?",
            a="Micki &amp; Maude (1984), The Protector (1985, with Jackie Chan), Double Agent (1987), "
              "Hyper Space (1989), Caged in Paradiso (1990), The Marrying Man (1991) and Harley "
              "Davidson and the Marlboro Man (1991), plus TV roles on The A-Team, Hunter and Beauty "
              "and the Beast.",
            q_ld="What movies was Big John Studd in?",
            a_ld="Big John Studd appeared in Micki and Maude (1984), The Protector (1985), Double "
                 "Agent (1987), Hyper Space (1989), Caged in Paradiso (1990), The Marrying Man (1991) "
                 "and Harley Davidson and the Marlboro Man (1991), and on The A-Team, Hunter and "
                 "Beauty and the Beast."),
        dict(
            q="How did Big John Studd die?",
            a="John Minton died on March 20, 1995 in Burke, Virginia, aged 47, after a battle with "
              "liver cancer and Hodgkin's disease. He had found a lump in the fall of 1993.",
            q_ld="How did Big John Studd die?",
            a_ld="Big John Studd, John Minton, died on March 20, 1995 in Burke, Virginia at age 47 "
                 "after a battle with liver cancer and Hodgkin's disease."),
        dict(
            q="When was Big John Studd inducted into the WWE Hall of Fame?",
            a="In 2004, the night before WrestleMania XX. Big Show inducted him and his son accepted. "
              "WCW had put him in its own Hall of Fame in 1995.",
            q_ld="When was Big John Studd inducted into the WWE Hall of Fame?",
            a_ld="Big John Studd was inducted into the WWE Hall of Fame posthumously in 2004, the "
                 "night before WrestleMania XX. Big Show inducted him."),
        dict(
            q="What did Big John Studd do at WrestleMania V?",
            a="He was the special guest referee for Jake Roberts against Andre the Giant on April 2, "
              "1989. Andre attacked him, and Roberts won by disqualification at 9:44.",
            q_ld="What did Big John Studd do at WrestleMania V?",
            a_ld="Big John Studd was the special guest referee for Jake Roberts versus Andre the "
                 "Giant at WrestleMania V on April 2, 1989. Roberts won by disqualification after "
                 "Andre attacked Studd."),
        dict(
            q="How tall was Big John Studd?",
            a="Billed at 6 feet 10 inches. WWE.com bills him at 364 pounds; Wikipedia lists 365.",
            q_ld="How tall was Big John Studd?",
            a_ld="Big John Studd was billed at 6 feet 10 inches (208 cm) and about 364 pounds."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="John William Minton"),
        dict(label="Born", value="February 19, 1948", sub="Butler, Pennsylvania"),
        dict(label="Died", value="March 20, 1995", sub="Burke, Virginia &middot; aged 47"),
        dict(label="Billed from", value="Los Angeles, California"),
        dict(label="Height", value="6&#8242;10&#8243;", sub="208 cm &middot; as billed"),
        dict(label="Weight", value="364 lb", sub="165 kg per WWE.com &middot; Wikipedia lists 365 lb"),
        dict(label="Trained by", value="Killer Kowalski &middot; Charlie Moto"),
        dict(label="Debut", value="1972", sub="NWA Hollywood, as The Mighty Minton"),
        dict(label="Last WWF match", value="June 4, 1989"),
        dict(label="Last match", value="October 1993", sub="vs The Honky Tonk Man"),
        dict(label="Signature", value="Reverse bear hug &middot; backbreaker", sub="per WWE.com"),
        dict(label="Hall of Fame", value="WWE 2004 &middot; WCW 1995"),
        dict(label="Also known as", value="Chuck O'Connor &middot; Executioner #2 &middot; Masked Superstar #2 &middot; Captain USA"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1948-02-19",
    bornplace="Butler, Pennsylvania, United States",
    nationality="United States",
    height_cm=208,
    weight_kg=165,
    ld=dict(
        alternateName=["John Minton", "John William Minton", "Chuck O'Connor", "Executioner #2",
                       "Masked Superstar #2", "Captain USA", "The Mighty Minton"],
        award=["Royal Rumble winner (1989)",
               "WWWF World Tag Team Championship (1 reign, with Killer Kowalski, 1976)",
               "NWA Mid-Atlantic Tag Team Championship (4 reigns)",
               "European Wrestling Union World Super Heavyweight Championship (1 reign)",
               "PWI Tag Team of the Year (1976, with Killer Kowalski)",
               "WCW Hall of Fame (1995)",
               "WWE Hall of Fame (2004)"],
        knowsAbout=["Professional wrestling", "WWF", "Mid-Atlantic Championship Wrestling", "Acting"],
        description="Big John Studd (John William Minton, 1948-1995) was an American professional "
                    "wrestler and actor billed at 6 feet 10 inches. He won the WWWF tag titles as "
                    "an Executioner with Killer Kowalski in 1976, wrestled as Masked Superstar #2 "
                    "in Mid-Atlantic, faced Andre the Giant in the $15,000 Body Slam Challenge at "
                    "WrestleMania I, and won the 1989 Royal Rumble. He died on March 20, 1995 and "
                    "was inducted into the WWE Hall of Fame in 2004.",
        sameAs=["https://en.wikipedia.org/wiki/Big_John_Studd",
                "https://www.wwe.com/superstars/bigjohnstudd"],
    ),
)
