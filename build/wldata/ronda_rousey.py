# -*- coding: utf-8 -*-
"""Ronda Rousey - dossier data.

Compiled November 9, 2026, FROM data/ronda-rousey.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 she is retired from MMA for
the second time, after a 17-second armbar win over Gina Carano at MVP MMA 1 on
Netflix (May 16, 2026). She appeared at AEW Revolution on March 15, 2026 but is
not signed to AEW (Fightful Select via F4W). Her last documented wrestling match
was ROH on HonorClub, aired November 23, 2023. No later development was found in
searches run on 2026-11-09.

Sections and deliberate omissions:
  * Slot 5 is "factions": the MMA Four Horsewomen, the Baszler team, the Shafir
    team. The Four Horsewomen member list is headline-sourced and flagged in the .md.
  * Slot 10 is "mma": 15 professional fights, 13-2. She did fight in the UFC,
    so the heading is simply "MMA Record".
  * No Signature section: no Meltzer or Cagematch rating was verified this pass.
    The site's own WM35 match page quotes an unsourced Meltzer range.
  * Walk-out theme band ships links-only: "Bad Reputation" by Joan Jett is
    confirmed by several headlines (Joan Jett played it live at WrestleMania 35),
    flagged as headline-level in the .md. No Spotify id was verified.
  * No weight in the identity bar: WWE.com bills none.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total for wrestling. record.total is the honest row count.
  * World-title count "3" follows the site's women's-division rule (Raw and
    SmackDown Women's titles count; the tag title does not).
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- WWE, first run (2018-2019)
    dict(result="W", date="2018-04-08", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 34", opponent="Triple H & Stephanie McMahon",
         stip="Mixed tag, with Kurt Angle. In-ring debut; armbar on McMahon", title=""),
    dict(result="W", date="2018-06-17", promo="WWE",
         event="Money in the Bank", opponent="Nia Jax",
         stip="Won by disqualification when Alexa Bliss attacked; Bliss cashed in on Jax",
         title="WWE Raw Women's Championship"),
    dict(result="W", date="2018-08-19", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Alexa Bliss",
         stip="Singles. First WWE title", title="WWE Raw Women's Championship"),
    dict(result="W", date="2018-09-16", promo="WWE",
         event="Hell in a Cell", opponent="Alexa Bliss",
         stip="Singles. Retained by submission", title="WWE Raw Women's Championship"),
    dict(result="W", date="2018-10-28", promo="WWE", landmark=True,
         event="Evolution", opponent="Nikki Bella",
         stip="Main event of WWE's first all-women's PPV", title="WWE Raw Women's Championship"),
    dict(result="W", date="2018-11-18", promo="WWE",
         event="Survivor Series", opponent="Charlotte Flair",
         stip="Champion vs. champion. Won by disqualification after kendo stick and chair attacks",
         title=""),
    dict(result="W", date="2018-12-16", promo="WWE",
         event="TLC", opponent="Nia Jax",
         stip="Singles. Retained by armbar", title="WWE Raw Women's Championship"),
    dict(result="W", date="2018-12-24", promo="WWE",
         event="Raw", opponent="Natalya",
         stip="Singles, against her friend and training partner", title="WWE Raw Women's Championship"),
    dict(result="W", date="2019-01-27", promo="WWE",
         event="Royal Rumble", opponent="Sasha Banks",
         stip="Singles", title="WWE Raw Women's Championship"),
    dict(result="W", date="2019-01-28", promo="WWE",
         event="Raw", opponent="Bayley",
         stip="Singles", title="WWE Raw Women's Championship"),
    dict(result="W", date="2019-02-17", promo="WWE",
         event="Elimination Chamber", opponent="Ruby Riott",
         stip="Singles. Retained by submission", title="WWE Raw Women's Championship"),
    dict(result="L", date="2019-04-07", promo="WWE", landmark=True,
         event="WrestleMania 35", opponent="Becky Lynch & Charlotte Flair",
         stip="Winner Takes All triple threat, main event. Lynch pinned her; first WWE pinfall loss; 231-day reign ends",
         title="WWE Raw Women's Championship"),
    # ---- WWE, return (2022-2023)
    dict(result="W", date="2022-01-29", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2022 women's Rumble field",
         stip="Entered at No. 28; last eliminated Charlotte Flair", title="Women's Royal Rumble"),
    dict(result="W", date="2022-02-19", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Charlotte Flair & Sonya Deville",
         stip="Tag, with Naomi", title=""),
    dict(result="L", date="2022-04-02", promo="WWE",
         event="WrestleMania 38", opponent="Charlotte Flair",
         stip="Singles. Ended her undefeated singles streak", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-05-08", promo="WWE", landmark=True,
         event="WrestleMania Backlash", opponent="Charlotte Flair",
         stip="I Quit match. First SmackDown title", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-05-13", promo="WWE",
         event="SmackDown", opponent="Raquel Rodriguez",
         stip="Open challenge", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-07-02", promo="WWE",
         event="Money in the Bank", opponent="Natalya",
         stip="Singles. Liv Morgan cashed in afterward and won the title", title="WWE SmackDown Women's Championship"),
    dict(result="L", date="2022-07-30", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Liv Morgan",
         stip="Pinned while Morgan tapped to the armbar; attacked Morgan and the referee after",
         title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-09-09", promo="WWE", type="tag",
         event="SmackDown", opponent="The fatal five-way field",
         stip="Fatal five-way elimination for a title shot", title=""),
    dict(result="W", date="2022-10-08", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Liv Morgan",
         stip="Extreme Rules match. Second SmackDown title", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-10-28", promo="WWE",
         event="SmackDown", opponent="Emma",
         stip="Open challenge", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-11-26", promo="WWE",
         event="Survivor Series WarGames", opponent="Shotzi",
         stip="Singles. Shayna Baszler helped", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2022-12-30", promo="WWE",
         event="SmackDown", opponent="Raquel Rodriguez",
         stip="Singles", title="WWE SmackDown Women's Championship"),
    dict(result="L", date="2022-12-30", promo="WWE", landmark=True,
         event="SmackDown", opponent="Charlotte Flair",
         stip="Impromptu match, under a minute. 83-day reign ends", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2023-04-02", promo="WWE", type="tag",
         event="WrestleMania 39 Night 2", opponent="Rodriguez & Morgan, Natalya & Shotzi, Green & Deville",
         stip="Showcase four-way tag, with Shayna Baszler. Armbar on Shotzi; wrestled with a fractured elbow",
         title=""),
    dict(result="W", date="2023-05-29", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Rodriguez & Shotzi, Bayley & Iyo Sky, Green & Deville",
         stip="Four-way tag for the vacant titles, with Baszler. Women's Triple Crown",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2023-06-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Alba Fyre & Isla Dawn",
         stip="Tag, with Baszler. Unified the WWE and NXT women's tag titles",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-07-01", promo="WWE", type="tag",
         event="Money in the Bank, London", opponent="Liv Morgan & Raquel Rodriguez",
         stip="Tag, with Baszler, who turned on her", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-08-05", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Shayna Baszler",
         stip="MMA Rules match. Technical submission; last WWE match", title=""),
    # ---- After WWE (2023)
    dict(result="W", date="2023-10-27", promo="IND", type="tag", landmark=True,
         event="Lucha VaVoom, Los Angeles", opponent="Brian Kendrick & Taya Valkyrie",
         stip="Mixed tag, with Marina Shafir. First match after WWE", title=""),
    dict(result="NC", date="2023-11-16", promo="IND", type="tag",
         event="Wrestling REVOLVER Unreal", opponent="Athena & Billie Starkz",
         stip="Tag, with Shafir. No contest", title=""),
    dict(result="W", date="2023-11-23", promo="ROH", type="tag", landmark=True,
         event="ROH on HonorClub", opponent="Athena & Billie Starkz",
         stip="Tag, with Shafir. ROH debut; tapped Starkz. Most recent documented match",
         title=""),
]

DATA = dict(
    slug="ronda-rousey",
    name="Ronda Rousey",
    realname="Ronda Jean Rousey",
    epithet="Rowdy",
    hook="Record, Titles & MMA",
    art="ronda-rousey",

    meta_desc=("Ronda Rousey: 2008 Olympic judo bronze, first UFC women's champion, Raw and "
               "SmackDown Women's Champion and the WrestleMania 35 main event. Sourced record, "
               "13-2 MMA ledger and her 2026 status."),
    og_desc=("Rowdy Ronda Rousey: Olympic bronze, UFC champion, the Holly Holm upset, "
             "WrestleMania 34 and 35, the 2022 Royal Rumble, and a 17-second win in 2026."),
    tw_desc="Ronda Rousey: Olympic medal, UFC title, 3 WWE world titles, 13-2 in MMA. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2018",
    height_imp="5&#8242;7&#8243;",
    world_titles="3",
    vitals_tagline="The Baddest Woman on the Planet",
    support_note="Books &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/ronda-rousey"),
        dict(ic="BK", title="Our Fight", sub="Memoir, 2024", tag="Read",
             href="https://www.hachettebookgroup.com/titles/ronda-rousey/our-fight/9781668637197/"),
        dict(ic="WM", title="WrestleMania 35 Review", sub="Wrestle Lore", tag="Read",
             href="/matches/rousey-charlotte-becky-wm35-2019/"),
        dict(ic="MMA", title="The Carano Fight", sub="theScore, May 2026", tag="Read",
             href="https://www.thescore.com/mma/news/3541672"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Olympic bronze &middot; first UFC women's champion &middot; Raw and SmackDown Women's Champion &middot; 13&ndash;2 in MMA",
    hero_tag="Riverside, California &middot; <em>WWE hometown Venice, California &middot; judo "
             "2004&ndash;2008, MMA 2010&ndash;2016 and 2026, WWE 2018&ndash;2019 and 2022&ndash;2023</em>",
    now_label="NOW",
    now_bold="Retired from MMA, not signed to AEW",
    now_tail=(" &middot; beat Gina Carano in 17 seconds on May 16, 2026 and retired again; "
              "appeared at AEW Revolution in March without signing. Last wrestling match: November 2023"),
    hstats=[
        dict(value="6",   x=False, label="UFC Title Defenses"),
        dict(value="231", x=False, label="Day Raw Title Reign"),
        dict(value="4",   x=True,  label="WWE Title Reigns"),
        dict(value="13",  x=False, label="Pro MMA Wins"),
    ],
    ghost_link="From Beijing bronze to the WrestleMania main event",
    vlabel="Est. 2018 &middot; Riverside, California",
    mono="RR",

    # ---------------------------------------------------------------- theme band
    theme=dict(
        kicker="Entrance theme",
        since="WWE &middot; 2018&ndash;2023",
        track="Bad Reputation",
        artist="Joan Jett",
        meta="Played live by Joan Jett at WrestleMania 35",
        note=("<b>Bad Reputation</b> was Rousey's WWE entrance music. At WrestleMania 35 on "
              "April 7, 2019, Joan Jett performed it live as Rousey walked out for the first "
              "women's main event in WrestleMania history."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Bleacher Report", sub="Joan Jett at WrestleMania 35",
                 href="https://bleacherreport.com/articles/2827886-joan-jett-to-perform-ronda-rouseys-entrance-theme-at-wwe-wrestlemania-35"),
            dict(svc="Kerrang!", sub="Watch the performance",
                 href="https://kerrang.com/watch-joan-jett-play-bad-reputation-at-wrestlemania"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Joan+Jett+Bad+Reputation"),
        ],
        lineage=[
            dict(date="2018", title="Bad Reputation", who="Joan Jett &middot; WWE", now=True),
        ],
        foot=("Sources: Bleacher Report and Fightful, March 2019. Confirmed at headline level; "
              "no Spotify id was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ronda Rousey</b> was famous twice before she ever wrestled. She started judo at 11 "
        "under her mother, AnnMaria De Mars, and at 17 was the youngest judoka to qualify for the "
        "2004 Athens Olympics. She won world silver in 2007. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2008</span>'
        '<span class="pull-cap">Olympic bronze, 70 kg, Beijing. The first American Olympic medal in women\'s judo</span></span>'
        "At the 2008 Beijing Games she took bronze at 70 kg, the first Olympic medal by an "
        "American woman in judo. She retired from the sport at 21.",

        "In MMA she finished almost everyone, mostly with one move. She turned pro in March 2011, "
        "won the Strikeforce bantamweight title from Miesha Tate in March 2012, and became the "
        "UFC's first women's champion. On February 23, 2013 she armbarred Liz Carmouche in the "
        "first women's fight in UFC history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">0:14</span>'
        '<span class="pull-cap">Cat Zingano, UFC 184, armbar. Her fastest UFC win</span></span>'
        "Six title wins followed in the UFC, including a 14-second armbar of Cat Zingano and a "
        "16-second knockout of Alexis Davis.",

        "Then it turned. Holly Holm knocked her out with a head kick in the second round at UFC "
        "193 in Melbourne on November 15, 2015. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">12&ndash;0</span>'
        '<span class="pull-cap">her pro record before Holly Holm, November 15, 2015</span></span>'
        "She was 12&ndash;0 going in. Amanda Nunes stopped her in 48 seconds at UFC 207 on "
        "December 30, 2016, and she did not fight again for almost ten years. The UFC made her "
        "the first woman in its Hall of Fame in 2018.",

        "One point needs care. Her first WrestleMania was not WrestleMania 34. At WrestleMania 31 "
        "on March 29, 2015 she stood at ringside with The Rock in his segment with The Authority "
        "and threw Stephanie McMahon out of the ring. That was a segment, not a match. Her WWE "
        "debut came at the Royal Rumble on January 28, 2018, in Roddy Piper's leather jacket, "
        "and her first match was the WrestleMania 34 mixed tag on April 8, 2018.",

        "That mixed tag, with Kurt Angle against Triple H and Stephanie McMahon, ended with "
        "McMahon tapping to the armbar. Four months later she beat Alexa Bliss at SummerSlam for "
        "the Raw Women's Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">231</span>'
        '<span class="pull-cap">days as Raw Women\'s Champion, August 19, 2018 to April 7, 2019</span></span>'
        "She held it 231 days, headlining Evolution against Nikki Bella along the way. On April "
        "7, 2019 she lost it to Becky Lynch in the WrestleMania 35 main event, a Winner Takes All "
        "triple threat with Charlotte Flair and the first women's match to close WrestleMania. "
        "It was her first pinfall loss in WWE.",

        "She came back as the No. 28 entrant in the 2022 Royal Rumble and won it. She lost to "
        "Flair at WrestleMania 38, then beat her in an I Quit match at WrestleMania Backlash for "
        "the SmackDown Women's Championship. Liv Morgan cashed in on her that July. Rousey took "
        "the belt back at Extreme Rules and lost it to Flair in under a minute on December 30, "
        "2022. With Shayna Baszler she won the WWE Women's Tag Team Championship on May 29, 2023, "
        "which made her a Women's Triple Crown Champion. Baszler turned on her at Money in the "
        "Bank and beat her in an MMA Rules match at SummerSlam. That was her last WWE match.",

        "After WWE she wrestled three times in late 2023 with Marina Shafir, ending with an ROH "
        "debut win aired on November 23. She appeared at AEW Revolution on March 15, 2026 without "
        "signing. On May 16, 2026 she armbarred Gina Carano in 17 seconds on Netflix and retired "
        "from MMA again, at 13&ndash;2. As of November 9, 2026 no new match is booked.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "IND", "ROH"],
        promo_labels={"WWE": "WWE", "IND": "Indies", "ROH": "ROH"},
        stats=[
            ("1&times;", "Raw Women's title"),
            ("2&times;", "SmackDown Women's titles"),
            ("1&times;", "Women's tag title"),
            ("2022",     "Royal Rumble winner"),
            ("231",      "Day Raw reign"),
            ("2023",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the WrestleMania 34 debut to "
              "an ROH tag win aired November 23, 2023. It is a documented subset of her matches, "
              "weighted to title matches and premium events. No career win&ndash;loss total is "
              "printed because none was verified. Her MMA fights have their own table further "
              "down. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",   "WWE world title reigns"),
            ("231", "Longest WWE reign (days)"),
            ("2",   "MMA world titles"),
            ("1",   "Olympic medal"),
        ],
        lead=("Gold in three sports. The WWE count follows this site's rule for the women's "
              "division: the Raw and SmackDown Women's titles are world titles, the tag title is not."),
        rows=[
            dict(ic="R", name="WWE Raw Women's Championship", count="1",
                 sub="August 19, 2018, beat Alexa Bliss at SummerSlam &middot; retained against "
                     "Bliss, Nikki Bella, Nia Jax, Natalya, Sasha Banks, Bayley and Ruby Riott "
                     "&middot; <b>231 days</b>, lost to Becky Lynch at WrestleMania 35 on April 7, 2019"),
            dict(ic="S", name="WWE SmackDown Women's Championship", count="2",
                 sub="May 8, 2022, beat Charlotte Flair in an I Quit match &middot; 55 days, lost to "
                     "Liv Morgan's cash-in on July 2 &middot; October 8, 2022, beat Morgan at Extreme "
                     "Rules &middot; 83 days, lost to Flair on December 30. The lineage continues as "
                     'the <a href="/titles/wwe-womens-championship/">WWE Women\'s Championship</a>'),
            dict(ic="TT", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Shayna Baszler &middot; May 29, 2023, won the vacant titles in a four-way "
                     "on Raw &middot; unified with the NXT titles June 23 &middot; lost to Liv Morgan "
                     "and Raquel Rodriguez at Money in the Bank, 32 days per Wikipedia"),
            dict(ic="U", name="UFC Women's Bantamweight Championship", count="1",
                 sub="Inaugural champion &middot; six title wins from February 23, 2013 (Liz "
                     "Carmouche) to August 1, 2015 (Bethe Correia) &middot; lost to Holly Holm at "
                     "UFC 193 on November 15, 2015"),
            dict(ic="SF", name="Strikeforce Women's Bantamweight Championship", count="1",
                 sub="March 3, 2012, armbarred Miesha Tate in Columbus, Ohio &middot; retained "
                     "against Sarah Kaufman in 54 seconds on August 18, 2012"),
            dict(ic="J", name="Olympic bronze, judo (70 kg)", count="1",
                 sub="Beijing 2008, won by yuko over Annett Boehm in the repechage &middot; also "
                     "2007 world silver, 2007 Pan American Games gold, 2004 World Junior gold"),
            dict(ic="&#9733;", name="Women's Royal Rumble", count="1",
                 sub="January 29, 2022, from No. 28, last eliminating Charlotte Flair &middot; "
                     "eighth Women's Triple Crown Champion &middot; UFC Hall of Fame 2018, the "
                     "first woman inducted"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Her teams came from the MMA gym, not the locker room.",
        cards=[
            dict(era="MMA &middot; WWE 2018",
                 name="The Four Horsewomen",
                 members="Ronda Rousey, Shayna Baszler, Marina Shafir, Jessamyn Duke",
                 desc="Her MMA training group. WWE signed Shafir and Duke in May 2018 to join "
                      "Rousey and Baszler, and Baszler debuted the group's WWE version at Evolution "
                      "that October."),
            dict(era="WWE &middot; 2022&ndash;2023",
                 name="Rousey and Baszler",
                 members="Ronda Rousey, Shayna Baszler",
                 desc="Won the WrestleMania 39 Showcase and the WWE Women's Tag Team Championship "
                      "in May 2023. Baszler turned on her at Money in the Bank and beat her at "
                      "SummerSlam."),
            dict(era="Indies and ROH &middot; 2023",
                 name="Rousey and Shafir",
                 members="Ronda Rousey, Marina Shafir",
                 desc="Her post-WWE partner at Lucha VaVoom, Wrestling REVOLVER and ROH. Rousey "
                      "was at AEW Revolution in 2026 in support of Shafir."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name throughout. Four versions of it.",
        cards=[
            dict(mono="JD", era="2004&ndash;2008", name="The judoka",
                 desc="Two Olympics, a world silver and the 2008 bronze. Retired from judo at 21."),
            dict(mono="RW", era="MMA &middot; 2010&ndash;2016", name="Rowdy",
                 desc="The nickname came from friends and Roddy Piper approved it. Ten of her 13 "
                      "pro wins came by submission, nearly all by armbar."),
            dict(mono="BW", era="WWE &middot; 2018&ndash;2019", name="The Baddest Woman on the Planet",
                 desc="The crossover star in Piper's jacket, walking out to Bad Reputation. Raw "
                      "Women's Champion and a WrestleMania main eventer inside 13 months."),
            dict(mono="RR", era="WWE &middot; 2022&ndash;2023", name="The return",
                 desc="Royal Rumble winner and two-time SmackDown champion. After SummerSlam 2022 "
                      "she attacked Liv Morgan and the referee and was suspended in the storyline."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Judo mat, cage, Hollywood, WWE, the indies and one last fight.",
        rows=[
            dict(year="2004", title="Athens at 17",
                 desc="Youngest judoka to qualify for the Olympics; loses her first match. Wins "
                      "World Junior gold in Budapest."),
            dict(year="2007", title="World silver",
                 desc="Silver at the World Championships and gold at the Pan American Games."),
            dict(year="2008", title="Olympic bronze",
                 desc="Bronze at 70 kg in Beijing, the first Olympic medal by an American woman in judo."),
            dict(year="2011", title="Pro MMA debut",
                 desc="Armbars Ediane Gomes in 25 seconds on March 27, then wins three Strikeforce fights."),
            dict(year="2012", title="Strikeforce champion",
                 desc="Armbars Miesha Tate for the title on March 3 and Sarah Kaufman in 54 seconds on August 18."),
            dict(year="2013", title="First UFC women's champion",
                 desc="Beats Liz Carmouche at UFC 157 on February 23 and Tate again at UFC 168 on December 28."),
            dict(year="2014", title="Films and fast finishes",
                 desc="Stops Sara McMann and knocks out Alexis Davis in 16 seconds. Appears in The Expendables 3."),
            dict(year="2015", title="WrestleMania 31, then Holly Holm",
                 desc="Joins The Rock at WrestleMania 31 on March 29 and publishes My Fight / Your "
                      "Fight. Loses the title to Holm by head kick on November 15."),
            dict(year="2016", title="Nunes, then retirement",
                 desc="Hosts Saturday Night Live on January 23. Loses to Amanda Nunes in 48 seconds on December 30."),
            dict(year="2017", title="Married",
                 desc="Marries Travis Browne on August 28 in Hawaii."),
            dict(year="2018", title="WWE debut and Raw champion",
                 desc="UFC Hall of Fame. Debuts at the Royal Rumble, wins the WrestleMania 34 "
                      "mixed tag, and beats Alexa Bliss for the Raw title at SummerSlam."),
            dict(year="2019", title="WrestleMania 35 main event",
                 desc="Loses the title to Becky Lynch on April 7 after 231 days, then steps away "
                      "to heal a broken hand."),
            dict(year="2022", title="Rumble winner, two SmackDown titles",
                 desc="Wins the Royal Rumble, beats Charlotte Flair for the title in May, loses it "
                      "to Liv Morgan's cash-in, and wins it back at Extreme Rules."),
            dict(year="2023", title="Triple Crown and exit",
                 desc="Wins the tag titles with Shayna Baszler, loses to her at SummerSlam, leaves "
                      "WWE, and wrestles three indie and ROH tags with Marina Shafir."),
            dict(year="2024", title="Our Fight",
                 desc="Publishes her second memoir in April."),
            dict(year="2025", title="Graphic novel",
                 desc="Expecting the Unexpected, with art by Mike Deodato, comes out in October."),
            dict(year="2026", title="AEW cameo, 17-second win",
                 desc="Appears at AEW Revolution on March 15. Armbars Gina Carano at MVP MMA 1 on "
                      "May 16 and retires from MMA again."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names her record keeps returning to, in the ring and in the cage.",
        cards=[
            dict(name="Charlotte Flair",
                 desc="Six meetings on this page. Rousey won at Survivor Series 2018 by "
                      "disqualification and at WrestleMania Backlash 2022 in an I Quit match. "
                      "Flair beat her at WrestleMania 38 and took her title in under a minute on "
                      "December 30, 2022. Rousey last eliminated her to win the 2022 Rumble."),
            dict(name="Becky Lynch",
                 desc="One night that defined both careers. Lynch pinned her in the WrestleMania "
                      "35 main event for both women's world titles. Rousey had attacked Lynch at "
                      "Fastlane a month earlier."),
            dict(name="Liv Morgan",
                 desc="Morgan cashed in on her at Money in the Bank 2022 and beat her at "
                      "SummerSlam while tapping to the armbar. Rousey won the title back at "
                      "Extreme Rules. Morgan and Raquel Rodriguez took her tag titles in 2023."),
            dict(name="Shayna Baszler",
                 desc="A friend from the Four Horsewomen and her tag partner in 2023. Baszler "
                      "turned on her at Money in the Bank and beat her in the MMA Rules match at "
                      "SummerSlam 2023, her last WWE match."),
            dict(name="Alexa Bliss",
                 desc="Bliss cashed in to keep the Raw title away from her in June 2018. Rousey "
                      "beat her for it at SummerSlam and again at Hell in a Cell."),
            dict(name="Triple H",
                 desc="With Stephanie McMahon, the opponent in her first match: the WrestleMania "
                      "34 mixed tag, which Rousey and Kurt Angle won."),
            dict(name="Miesha Tate",
                 desc="Her MMA rival. Rousey armbarred her for the Strikeforce title in 2012 and "
                      "again in the third round at UFC 168 in 2013."),
            dict(name="Holly Holm",
                 desc="The upset. Holm ended a 12&ndash;0 run and the UFC title reign with a "
                      "second-round head kick at UFC 193 in Melbourne."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books, Film &amp; TV",
        lead="Three books, four films, a Saturday Night Live hosting job and a Mortal Kombat role.",
        rows=[
            dict(when="2014", title="The Expendables 3", kind="Film", desc="As Luna."),
            dict(when="2015", title="Furious 7 and Entourage", kind="Film",
                 desc="Kara in Furious 7; herself in Entourage."),
            dict(when="2015", title="My Fight / Your Fight", kind="Book", desc="Her first book."),
            dict(when="2016", title="Saturday Night Live", kind="TV", desc="Hosted on January 23."),
            dict(when="2018", title="Mile 22", kind="Film", desc="As Sam Snow."),
            dict(when="2019", title="9-1-1", kind="TV", desc="Recurring role as Lena Bosko in season 3."),
            dict(when="2019", title="Mortal Kombat 11", kind="Game", desc="Voiced Sonya Blade."),
            dict(when="2024", title="Our Fight", kind="Book",
                 desc="Her second memoir, from Grand Central Publishing, released in April."),
            dict(when="2025", title="Expecting the Unexpected", kind="Book",
                 desc="Graphic novel from AWA Studios with art by Mike Deodato, October 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record",
        lead=("Fifteen professional fights: 13 wins (10 submissions, 3 knockouts) and 2 losses. "
              "She went 3&ndash;0 as an amateur, all by armbar. The 2026 Carano fight was a "
              "featherweight bout on Netflix; everything before it was at bantamweight. Some days "
              "in 2011 are given as months because the opened source did not state them."),
        stats=[
            ("13&ndash;2", "Pro record"),
            ("10", "Submission wins"),
            ("6", "UFC title wins"),
            ("0:14", "Fastest UFC win"),
        ],
        rows=[
            dict(result="W", date="2011-03-27", event="KOTC: Turning Point", opponent="Ediane Gomes",
                 method="Submission (armbar), R1 0:25", notes="Pro debut"),
            dict(result="W", date="2011-06", event="Strikeforce, Calgary", opponent="Charmaine Tweet",
                 method="Submission (armbar), R1", notes=""),
            dict(result="W", date="2011-08", event="Strikeforce", opponent="Sarah D'Alelio",
                 method="Submission (armbar), R1", notes=""),
            dict(result="W", date="2011-11", event="Strikeforce", opponent="Julia Budd",
                 method="Submission (armbar), R1 0:39", notes=""),
            dict(result="W", date="2012-03-03", event="Strikeforce, Columbus", opponent="Miesha Tate",
                 method="Submission (armbar), R1 4:27", notes="Won Strikeforce title"),
            dict(result="W", date="2012-08-18", event="Strikeforce: Rousey vs. Kaufman", opponent="Sarah Kaufman",
                 method="Submission (armbar), R1 0:54", notes="Title defense"),
            dict(result="W", date="2013-02-23", event="UFC 157", opponent="Liz Carmouche",
                 method="Submission (armbar), R1 4:49", notes="First women's fight in the UFC"),
            dict(result="W", date="2013-12-28", event="UFC 168", opponent="Miesha Tate",
                 method="Submission (armbar), R3 0:58", notes="Title defense"),
            dict(result="W", date="2014-02-22", event="UFC 170", opponent="Sara McMann",
                 method="TKO (knee to the body), R1 1:06", notes="Title defense"),
            dict(result="W", date="2014-07-05", event="UFC 175", opponent="Alexis Davis",
                 method="KO (punches), R1 0:16", notes="Title defense"),
            dict(result="W", date="2015-02-28", event="UFC 184", opponent="Cat Zingano",
                 method="Submission (armbar), R1 0:14", notes="Title defense"),
            dict(result="W", date="2015-08-01", event="UFC 190", opponent="Bethe Correia",
                 method="KO (punch), R1 0:34", notes="Title defense"),
            dict(result="L", date="2015-11-15", event="UFC 193, Melbourne", opponent="Holly Holm",
                 method="KO (head kick and punches), R2 0:59", notes="Lost title; first loss"),
            dict(result="L", date="2016-12-30", event="UFC 207, Las Vegas", opponent="Amanda Nunes",
                 method="TKO (punches), R1 0:48", notes="Title challenge"),
            dict(result="W", date="2026-05-16", event="MVP MMA 1, Inglewood", opponent="Gina Carano",
                 method="Submission (armbar), R1 0:17", notes="Featherweight; retired after"),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ronda_Rousey"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/ronda-rousey"),
        dict(k="WWE.com", v="WrestleMania 39 Showcase result",
             href="https://wwe.com/shows/wrestlemania/womens-wrestlemania-showcase-results"),
        dict(k="Sherdog", v="Kaufman, 54 seconds, 2012",
             href="https://m.sherdog.com/news/news/Ronda-Rousey-Armbars-Sarah-Kaufman-Retains-Strikeforce-Crown-in-54-Seconds-44993"),
        dict(k="theScore", v="Carano fight and retirement, May 2026",
             href="https://www.thescore.com/mma/news/3541672"),
        dict(k="F4W", v="AEW status, 2026",
             href="https://www.f4wonline.com/news/aew/report-ronda-rousey-not-expected-back-in-aew"),
        dict(k="Fightful", v="ROH debut, November 2023", href="https://www.fightful.com/?p=140666"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ronda-rousey.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Ronda Rousey still wrestling in 2026?",
            a="No match is booked as of November 9, 2026. Her last documented wrestling match was "
              "an ROH tag win with Marina Shafir aired on <b>November 23, 2023</b>. She appeared at "
              "AEW Revolution on March 15, 2026, but reports say she did not sign. On May 16, 2026 "
              "she beat Gina Carano in an MMA fight and said she was done competing.",
            q_ld="Is Ronda Rousey still wrestling in 2026?",
            a_ld="As of November 9, 2026, Ronda Rousey has no wrestling match booked. Her last "
                 "documented match was a Ring of Honor tag win with Marina Shafir aired November 23, "
                 "2023. She appeared at AEW Revolution on March 15, 2026 without signing a contract, "
                 "and after beating Gina Carano in MMA on May 16, 2026 she said she was retiring "
                 "from competition."),
        dict(
            q="Did Ronda Rousey fight Gina Carano?",
            a="Yes. She armbarred Carano in <b>17 seconds</b> of the first round at MVP MMA 1, "
              "Netflix's first MMA event, at the Intuit Dome in Inglewood, California on May 16, "
              "2026. It was her first fight since 2016 and left her pro record at 13&ndash;2. She "
              "retired again afterward, saying she wants more children.",
            q_ld="Did Ronda Rousey fight Gina Carano?",
            a_ld="Yes. Ronda Rousey beat Gina Carano by armbar 17 seconds into the first round at "
                 "MVP MMA 1 on Netflix, held at the Intuit Dome in Inglewood, California on May 16, "
                 "2026. It was her first fight since 2016, made her professional record 13-2, and "
                 "she announced her retirement from MMA afterward."),
        dict(
            q="What is Ronda Rousey's MMA record?",
            a="<b>13&ndash;2</b> as a professional: 10 wins by submission, 3 by knockout or TKO, "
              "and knockout losses to Holly Holm (2015) and Amanda Nunes (2016). She went 12&ndash;0 "
              "before Holm and added the 2026 win over Gina Carano. She was also 3&ndash;0 as an amateur.",
            q_ld="What is Ronda Rousey's MMA record?",
            a_ld="Ronda Rousey's professional MMA record is 13-2, with 10 submission wins and 3 "
                 "knockout or TKO wins. Her losses were to Holly Holm at UFC 193 in 2015 and Amanda "
                 "Nunes at UFC 207 in 2016. Her 13th win came against Gina Carano on May 16, 2026."),
        dict(
            q="How did Ronda Rousey lose to Holly Holm?",
            a="Holm knocked her out with a head kick followed by punches, 59 seconds into the "
              "second round at UFC 193 in Melbourne on <b>November 15, 2015</b>. Rousey was "
              "12&ndash;0 and had made six UFC title wins. It ended her bantamweight reign.",
            q_ld="How did Ronda Rousey lose to Holly Holm?",
            a_ld="Holly Holm knocked out Ronda Rousey with a head kick and punches at 0:59 of the "
                 "second round at UFC 193 in Melbourne, Australia on November 15, 2015, taking the "
                 "UFC Women's Bantamweight Championship and handing Rousey her first loss."),
        dict(
            q="Did Ronda Rousey win an Olympic medal?",
            a="Yes. She won <b>bronze in judo at 70 kg</b> at the 2008 Beijing Olympics, through the "
              "repechage after a quarterfinal loss to Edith Bosch. It was the first Olympic medal by "
              "an American woman in judo. She had also competed at the 2004 Athens Games at 17.",
            q_ld="Did Ronda Rousey win an Olympic medal?",
            a_ld="Yes. Ronda Rousey won a bronze medal in judo in the 70 kg division at the 2008 "
                 "Beijing Olympics, becoming the first American woman to win an Olympic medal in "
                 "judo. She also competed at the 2004 Athens Olympics."),
        dict(
            q="Was Ronda Rousey at WrestleMania 31?",
            a="Yes, but not in a match. On March 29, 2015 she stood at ringside with The Rock during "
              "his segment with Triple H and Stephanie McMahon, and threw McMahon out of the ring. "
              "Her first match was the <b>WrestleMania 34</b> mixed tag on April 8, 2018.",
            q_ld="Was Ronda Rousey at WrestleMania 31?",
            a_ld="Ronda Rousey appeared at WrestleMania 31 on March 29, 2015 alongside The Rock in a "
                 "segment with Triple H and Stephanie McMahon, but did not wrestle. Her in-ring "
                 "debut was a mixed tag match at WrestleMania 34 on April 8, 2018."),
        dict(
            q="Who did Ronda Rousey team with at WrestleMania 34?",
            a="Kurt Angle. They beat Triple H and Stephanie McMahon on April 8, 2018, and Rousey "
              "made McMahon tap to the armbar. It was her first professional wrestling match.",
            q_ld="Who did Ronda Rousey team with at WrestleMania 34?",
            a_ld="Ronda Rousey teamed with Kurt Angle at WrestleMania 34 on April 8, 2018. They "
                 "defeated Triple H and Stephanie McMahon when Rousey forced McMahon to submit to "
                 "an armbar, in her professional wrestling debut."),
        dict(
            q="Did Ronda Rousey main event WrestleMania?",
            a="Yes. WrestleMania 35 on April 7, 2019 closed with Rousey defending the Raw Women's "
              "title against Becky Lynch and Charlotte Flair in a Winner Takes All triple threat, "
              "the first women's match to main event WrestleMania. Lynch pinned Rousey, ending her "
              "<b>231-day</b> reign. WWE.com calls it her first pinfall loss in WWE.",
            q_ld="Did Ronda Rousey main event WrestleMania?",
            a_ld="Yes. Ronda Rousey, Becky Lynch and Charlotte Flair main evented WrestleMania 35 on "
                 "April 7, 2019 in the first women's match to close WrestleMania. Lynch pinned "
                 "Rousey to win the Raw and SmackDown Women's Championships, ending Rousey's "
                 "231-day Raw Women's title reign."),
        dict(
            q="How many championships did Ronda Rousey win in WWE?",
            a="Four reigns: the Raw Women's Championship once (2018&ndash;2019), the SmackDown "
              "Women's Championship twice (2022) and the WWE Women's Tag Team Championship once "
              "with Shayna Baszler (2023). She also won the 2022 women's Royal Rumble and is the "
              "eighth Women's Triple Crown Champion.",
            q_ld="How many championships did Ronda Rousey win in WWE?",
            a_ld="Ronda Rousey held four championship reigns in WWE: one Raw Women's Championship, "
                 "two SmackDown Women's Championships and one WWE Women's Tag Team Championship "
                 "with Shayna Baszler. She also won the 2022 women's Royal Rumble match."),
        dict(
            q="Why did Ronda Rousey leave WWE?",
            a="Her last WWE match was a loss to Shayna Baszler in an MMA Rules match at SummerSlam "
              "on August 5, 2023, after Baszler turned on her. She announced her retirement on "
              "Instagram on October 11, 2023, and WWE moved her to its alumni section on October 28. "
              "She wrestled three indie and ROH tag matches with Marina Shafir that fall.",
            q_ld="When did Ronda Rousey leave WWE?",
            a_ld="Ronda Rousey's last WWE match was a loss to Shayna Baszler at SummerSlam on August "
                 "5, 2023. She announced her retirement from WWE on October 11, 2023 and was moved "
                 "to WWE's alumni list on October 28, 2023."),
        dict(
            q="Did Ronda Rousey sign with AEW?",
            a="Reports say no. She appeared at AEW Revolution on March 15, 2026 and confronted Toni "
              "Storm after Storm beat Marina Shafir. Fightful Select reported she had not signed, "
              "and PWInsider and Bryan Alvarez said there were no plans for her to return soon. The "
              "appearance promoted her May fight with Gina Carano.",
            q_ld="Did Ronda Rousey sign with AEW?",
            a_ld="According to Fightful Select, PWInsider and the Wrestling Observer, Ronda Rousey "
                 "did not sign with AEW. She made a one-off appearance at AEW Revolution on March "
                 "15, 2026, confronting Toni Storm, to help promote her MMA fight with Gina Carano."),
        dict(
            q="What books has Ronda Rousey written?",
            a="My Fight / Your Fight (2015), the memoir <b>Our Fight</b> (Grand Central Publishing, "
              "April 2024), and the graphic novel Expecting the Unexpected (AWA Studios, October "
              "2025, art by Mike Deodato).",
            q_ld="What books has Ronda Rousey written?",
            a_ld="Ronda Rousey has published My Fight / Your Fight (2015), the memoir Our Fight "
                 "(2024), and the graphic novel Expecting the Unexpected (2025) with art by Mike "
                 "Deodato."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Ronda Jean Rousey"),
        dict(label="Born", value="February 1, 1987", sub="Riverside, California &middot; age 39"),
        dict(label="Hometown", value="Venice, California", sub="WWE.com billing"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="WWE.com &middot; 5&#8242;6&#8243; per her MMA listing"),
        dict(label="Judo", value="Olympic bronze, 2008", sub="70 kg &middot; 2007 world silver"),
        dict(label="MMA", value="13&ndash;2", sub="UFC bantamweight champion 2013&ndash;2015"),
        dict(label="Debut", value="April 8, 2018", sub="WrestleMania 34, mixed tag with Kurt Angle"),
        dict(label="Last match", value="November 23, 2023", sub="W with Marina Shafir, ROH on HonorClub"),
        dict(label="Finishers", value="Armbar &middot; Piper's Pit"),
        dict(label="Trained by", value="Brian Kendrick &middot; Natalya",
             sub="also Kurt Angle, Goldust, WWE Performance Center"),
        dict(label="World titles", value="3", sub="1 Raw + 2 SmackDown Women's"),
        dict(label="Also known as", value="Rowdy &middot; The Baddest Woman on the Planet"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-02-01",
    bornplace="Riverside, California, USA",
    nationality="United States",
    height_cm=170,
    ld=dict(
        alternateName=["Ronda Jean Rousey", "Rowdy Ronda Rousey", "The Baddest Woman on the Planet"],
        award=["Olympic bronze medal, judo, 70 kg (2008)",
               "UFC Women's Bantamweight Championship (1 reign, 2013-2015)",
               "Strikeforce Women's Bantamweight Championship (1 reign, 2012)",
               "UFC Hall of Fame (2018)",
               "WWE Raw Women's Championship (1 reign, 2018-2019)",
               "WWE SmackDown Women's Championship (2 reigns, 2022)",
               "WWE Women's Tag Team Championship (1 reign, with Shayna Baszler, 2023)",
               "Women's Royal Rumble (2022)"],
        knowsAbout=["Professional wrestling", "Judo", "Mixed martial arts", "WWE", "UFC"],
        description="Ronda Rousey is an American judoka, mixed martial artist and professional "
                    "wrestler. She won Olympic bronze in judo in 2008, was the first UFC women's "
                    "bantamweight champion, and in WWE held the Raw Women's Championship once, the "
                    "SmackDown Women's Championship twice and the Women's Tag Team Championship "
                    "once. Her professional MMA record is 13-2 after a May 2026 win over Gina Carano.",
        sameAs=["https://en.wikipedia.org/wiki/Ronda_Rousey",
                "https://www.wwe.com/superstars/ronda-rousey"],
    ),
)
