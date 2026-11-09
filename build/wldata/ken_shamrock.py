# -*- coding: utf-8 -*-
"""Ken Shamrock - dossier data.

Compiled November 9, 2026, FROM data/ken-shamrock.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Status was
searched, not recalled: as of 2026-11-09 he is retired from competition. His last
MMA fight was Bellator 149 on February 19, 2016; his last documented wrestling
match was a win over Harry Smith in Philadelphia on August 6, 2022. In 2026 he
is in the EA Sports UFC 6 Fighter Pass (Wrestling Inc, May 6, 2026) and doing
interviews (Fightful).

Sections and deliberate omissions:
  * Slot 5 is "before" (Before WWE): Japan, Pancrase, the UFC and the Lion's
    Den all came before his 1997 WWF debut and define him. The Corporation and
    The Union are covered in personas, career and FAQ instead.
  * Slot 10 is "mma": all 47 Sherdog bouts (28-17-2), 15 of them in the UFC.
  * No Signature section: no sourced star ratings were found for his matches.
  * No walk-out theme band: his entrance theme was not verified this pass.
  * No x_url / ig_url: handles not verified, omitted rather than guessed.
  * No weight in the vitals: only an MMA listing (212 lb) was sourced, no
    WWF billing. Height 6 ft 1 in per Wikipedia.
  * No pro-wrestling win-loss total: none verified. record.total is the honest
    row count. Undated matches (the FMW Vader bout, NJPW 2003, the 2018 BCW
    tag-title win, the 2019 Joey Ryan match) are in the career text, not rows.
  * WrestleMania 13 is not a record row because he refereed it.
  * Chris Benoit: not relevant to this subject; not mentioned.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Japan (shoot-style) and independents
    dict(result="W", date="1992-10-04", promo="IND", landmark=True,
         event="PWFG Stack of Arms, Tokyo Dome", opponent="Don Nakaya Nielsen",
         stip="Shoot-style bout for Pro Wrestling Fujiwara Gumi. Submission in under a minute", title=""),
    # ---- WWF (1997-1999)
    dict(result="L", date="1997-07-06", promo="WWF", type="tag",
         event="Canadian Stampede, Calgary", opponent="The Hart Foundation",
         stip="Ten-man tag, with Steve Austin, Goldust and the Legion of Doom. Owen Hart pinned Austin", title=""),
    dict(result="L", date="1997-08-03", promo="WWF",
         event="SummerSlam", opponent="British Bulldog",
         stip="Singles. Lost by disqualification", title="WWF European Championship"),
    dict(result="W", date="1997-12-07", promo="WWF", landmark=True,
         event="D-Generation X: In Your House", opponent="Shawn Michaels",
         stip="Won by disqualification after Triple H interfered. Title does not change on a DQ",
         title="WWF Championship"),
    dict(result="L", date="1998-01-18", promo="WWF",
         event="Royal Rumble", opponent="The Rock",
         stip="Singles. Lost by disqualification, brass knuckles", title="WWF Intercontinental Championship"),
    dict(result="L", date="1998-03-29", promo="WWF", landmark=True,
         event="WrestleMania XIV", opponent="The Rock",
         stip="The Rock tapped to the ankle lock. Shamrock would not let go, and the decision was reversed to a DQ",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1998-06-28", promo="WWF",
         event="King of the Ring", opponent="Jeff Jarrett",
         stip="Tournament semifinal. Ankle lock, 5:29", title="King of the Ring"),
    dict(result="W", date="1998-06-28", promo="WWF", landmark=True,
         event="King of the Ring", opponent="The Rock",
         stip="Tournament final. Ankle lock, 14:09", title="King of the Ring"),
    dict(result="L", date="1998-07-26", promo="WWF",
         event="Fully Loaded", opponent="Owen Hart",
         stip="Hart Family Dungeon match", title=""),
    dict(result="W", date="1998-08-30", promo="WWF", landmark=True,
         event="SummerSlam, Madison Square Garden", opponent="Owen Hart",
         stip="Lion's Den match", title=""),
    dict(result="W", date="1998-10-12", promo="WWF", landmark=True,
         event="Raw is War", opponent="X-Pac",
         stip="Final of an eight-man tournament for the vacant title", title="WWF Intercontinental Championship"),
    dict(result="W", date="1998-10-18", promo="WWF",
         event="Judgment Day", opponent="Mankind",
         stip="Singles. First defense", title="WWF Intercontinental Championship"),
    dict(result="W", date="1998-11-15", promo="WWF",
         event="Survivor Series", opponent="Goldust",
         stip="Deadly Games tournament, first round", title="WWF Championship tournament"),
    dict(result="L", date="1998-11-15", promo="WWF",
         event="Survivor Series", opponent="The Rock",
         stip="Deadly Games quarterfinal. Joined The Corporation the next night", title="WWF Championship tournament"),
    dict(result="L", date="1998-12-13", promo="WWF", type="tag",
         event="Rock Bottom", opponent="New Age Outlaws",
         stip="Tag, with Big Boss Man", title="WWF Tag Team Championship"),
    dict(result="W", date="1998-12-14", promo="WWF", type="tag", landmark=True,
         event="Raw is War", opponent="New Age Outlaws",
         stip="Tag, with Big Boss Man. Held the IC and tag titles at once", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-01-24", promo="WWF",
         event="Royal Rumble", opponent="Billy Gunn",
         stip="Singles", title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-01-25", promo="WWF", type="tag",
         event="Raw is War, Phoenix", opponent="Jeff Jarrett & Owen Hart",
         stip="Tag, with Big Boss Man", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-02-14", promo="WWF",
         event="St. Valentine's Day Massacre", opponent="Val Venis",
         stip="Singles. Billy Gunn was guest referee", title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-03-28", promo="WWF",
         event="WrestleMania XV", opponent="Road Dogg, Goldust & Val Venis",
         stip="Four-corners elimination. Road Dogg retained, 9:47", title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-04-25", promo="WWF",
         event="Backlash", opponent="The Undertaker",
         stip="Singles", title=""),
    dict(result="W", date="1999-05-23", promo="WWF", type="tag",
         event="Over the Edge", opponent="The Corporate Ministry",
         stip="The Union, with Big Show, Mankind and Test", title=""),
    dict(result="L", date="1999-06-27", promo="WWF",
         event="King of the Ring", opponent="Billy Gunn",
         stip="Tournament quarterfinal, 3:37", title="King of the Ring"),
    dict(result="W", date="1999-08-22", promo="WWF",
         event="SummerSlam", opponent="Steve Blackman",
         stip="Lion's Den weapons match", title=""),
    # ---- NWA-TNA and Impact
    dict(result="W", date="2002-06-19", promo="TNA", landmark=True,
         event="NWA-TNA weekly PPV #1, Huntsville", opponent="The Gauntlet for the Gold field",
         stip="Gauntlet for the Gold for the vacant title. First world champion of the TNA era",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="2002-08-07", promo="TNA", landmark=True,
         event="NWA-TNA weekly PPV #8, Nashville", opponent="Ron Killings",
         stip="Singles. Ended a 49-day reign", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2019-10-20", promo="TNA",
         event="Bound for Glory", opponent="Moose",
         stip="Singles, 10:35. Impact return match", title=""),
    dict(result="W", date="2020-04-21", promo="TNA",
         event="Rebellion Night 1", opponent="Sami Callihan",
         stip="Unsanctioned match, main event. Taped April 8-10 in Nashville", title=""),
    # ---- independents
    dict(result="W", date="2022-08-06", promo="IND", landmark=True,
         event="BCW, Philadelphia", opponent="Harry Smith",
         stip="Singles. Last documented match", title=""),
]

DATA = dict(
    slug="ken-shamrock",
    name="Ken Shamrock",
    realname="Kenneth Wayne Kilpatrick",
    epithet="The World's Most Dangerous Man",
    hook="Pancrase, UFC & the Ankle Lock",
    art="ken-shamrock",

    meta_desc=("Ken Shamrock: first King of Pancrase, first UFC Superfight Champion, UFC Hall of "
               "Famer, 1998 King of the Ring, WWF Intercontinental and tag champion, and the first "
               "TNA-era NWA world champion. Full sourced record and all 47 MMA fights."),
    og_desc=("The World's Most Dangerous Man: UFC 1, the Superfight title, the Lion's Den, the "
             "ankle lock, King of the Ring 1998 and the first TNA-era world title."),
    tw_desc="Ken Shamrock: 28-17-2 in MMA, UFC Hall of Fame, King of the Ring 1998, NWA world champion 2002.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    height_imp="6&#8242;1&#8243;",
    world_titles="1",
    vitals_tagline="World's Most Dangerous Man",
    support_note="Watch &middot; Fight record &middot; Games",
    sp_items=[
        dict(ic="MMA", title="Sherdog Fight Record", sub="28-17-2, all 47 bouts", tag="Read",
             href="https://www.sherdog.com/fighter/Ken-Shamrock-4"),
        dict(ic="UFC", title="EA Sports UFC 6", sub="Fighter Pass, 2026", tag="Play",
             href="https://www.ea.com/games/ufc/ufc-6"),
        dict(ic="WWE", title="Immortal Moment, 2025", sub="WWE.com", tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/article/bret-hart-stone-cold-steve-austin-immortal-moment-hall-of-fame-2025"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick=("First King of Pancrase &middot; First UFC Superfight Champion &middot; King of the Ring 1998 "
               "&middot; First TNA-era world champion"),
    hero_tag=("Warner Robins, Georgia &middot; <em>Pancrase and UFC 1993&ndash;1996, WWF 1997&ndash;1999, "
              "Pride and UFC 2000&ndash;2006, NWA-TNA 2002, Impact 2019&ndash;2020</em>"),
    now_label="NOW",
    now_bold="Retired from competition",
    now_tail=(" &middot; last MMA fight 2016, last match 2022; in the EA Sports UFC 6 Fighter Pass "
              "in 2026 and still giving interviews"),
    hstats=[
        dict(value="1",  x=True,  label="NWA World Title"),
        dict(value="28", x=False, label="Pro MMA Wins"),
        dict(value="1",  x=True,  label="UFC Superfight Title"),
        dict(value="1",  x=True,  label="King of the Ring"),
    ],
    ghost_link="From the first UFC to the first TNA world title",
    vlabel="Est. 1989 &middot; Warner Robins, Georgia",
    mono="KS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ken Shamrock</b> was a real fighter in two sports when that was rare. Born Kenneth "
        "Wayne Kilpatrick at Robins Air Force Base in Georgia in 1964, he landed at 14 in Bob "
        "Shamrock's boys' home in Susanville, California, and Bob later adopted him. He played "
        "football at Shasta College, turned down a San Diego Chargers tryout, and debuted as a "
        "wrestler in 1989 as Wayne Shamrock. By late 1990 he was in Japan, working the "
        "shoot-style UWF and then Pro Wrestling Fujiwara Gumi.",

        "When Masakatsu Funaki and Minoru Suzuki founded Pancrase in 1993, Shamrock beat Funaki "
        "on the first show, on September 21. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">King of Pancrase, December 1994, the first foreign MMA champion in Japan</span></span>'
        "Seven weeks later he was in Denver for UFC 1, where he heel-hooked Patrick Smith and "
        "lost to Royce Gracie in the semifinal. In December 1994 he won the tournament that made "
        "him the first King of Pancrase. He left Pancrase in 1996 at 17&ndash;3 and built his "
        "own camp, the Lion's Den.",

        "In the UFC he became the first Superfight Champion. He drew with Gracie for 36 minutes "
        "at UFC 5, then choked out Dan Severn in 2:14 at UFC 6 on July 14, 1995. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2:14</span>'
        '<span class="pull-cap">guillotine over Dan Severn at UFC 6, the first UFC Superfight title</span></span>'
        "He kept the belt through a draw with Oleg Taktarov and a kneebar on Kimo Leopoldo, then "
        "lost it to Severn on a split decision at UFC 9. In 2003 he was announced with Gracie as "
        "the first members of the UFC Hall of Fame.",

        "One Hall of Fame line needs care. Some lists call him a 2025 WWE Hall of Famer. He was "
        "honored as the special referee inside WWE's first Immortal Moment award, which went to "
        "Bret Hart vs. Steve Austin at WrestleMania 13. That is not an individual induction, and "
        "as of November 2026 WWE has not inducted him on his own. He is in the Impact Hall of "
        "Fame, class of 2020.",

        "The WWF signed him in 1997 as The World's Most Dangerous Man. He debuted on February "
        "24, refereed Hart vs. Austin a month later, and made the ankle lock his finish. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">KOTR 98</span>'
        '<span class="pull-cap">beat Jeff Jarrett and The Rock on one night, both by ankle lock</span></span>'
        "At WrestleMania XIV he made The Rock tap and lost the match anyway, because he would not "
        "let go. He won King of the Ring in June 1998, beat Owen Hart in the Lion's Den at "
        "SummerSlam, won the Intercontinental title in October, joined The Corporation, and "
        "held the tag titles with Big Boss Man that December. He left the company in late 1999.",

        "He went back to fighting in 2000 and won the NWA World Heavyweight Championship in the "
        "Gauntlet for the Gold at NWA-TNA's first pay-per-view on June 19, 2002, the first world "
        "champion of the TNA era. That November he lost to Tito Ortiz at UFC 40, the first of "
        "three losses in a rivalry the Wrestling Observer named Feud of the Year twice. He "
        "finished 28&ndash;17&ndash;2 in MMA per Sherdog, with a last fight against Gracie in "
        "2016. As of November 9, 2026 he is retired from competition, appears in the EA Sports "
        "UFC 6 Fighter Pass, and still gives interviews about his career.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWF", "TNA", "IND"],
        promo_labels={"WWF": "WWF", "TNA": "NWA-TNA / Impact", "IND": "Japan &amp; Indies"},
        stats=[
            ("1&times;", "NWA world title"),
            ("1&times;", "IC title"),
            ("1&times;", "WWF tag title"),
            ("1998",     "King of the Ring"),
            ("49",       "Day NWA reign"),
            ("2022",     "Last match"),
        ],
        lead=("Every row is sourced in the research file, from a 1992 shoot-style bout at the "
              "Tokyo Dome to his 2022 win over Harry Smith. It is a documented subset of his "
              "wrestling career, not a full count, and no career win&ndash;loss total is printed "
              "because none was verified. His 47 MMA fights have their own table further down. "
              "Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",  "Firsts: Pancrase, UFC, TNA era"),
            ("1",  "World title in wrestling"),
            ("3",  "Halls of fame and honors"),
            ("2",  "WWF titles at once"),
        ],
        lead=("Belts in MMA and in wrestling. Three of them he was the first person ever to hold."),
        rows=[
            dict(ic="P", name="King of Pancrase", count="1",
                 sub="December 1994, won the King of Pancrase tournament over Alex Cook, Maurice "
                     "Smith, Masakatsu Funaki and Manabu Yamada &middot; <b>first champion</b> "
                     "&middot; beat Bas Rutten by kneebar March 10, 1995 &middot; lost to Minoru "
                     "Suzuki by kneebar May 13, 1995"),
            dict(ic="U", name="UFC Superfight Championship", count="1",
                 sub="July 14, 1995, guillotine over Dan Severn at UFC 6 &middot; <b>first "
                     "champion</b> &middot; drew with Oleg Taktarov at UFC 7, beat Kimo Leopoldo at "
                     "UFC 8 &middot; lost to Severn by split decision at UFC 9, May 17, 1996"),
            dict(ic="N", name="NWA World Heavyweight Championship", count="1",
                 sub="June 19, 2002, Gauntlet for the Gold at NWA-TNA's first weekly pay-per-view in "
                     "Huntsville &middot; the first world champion of the TNA era &middot; lost to "
                     "Ron Killings in Nashville on August 7, 2002, after 49 days. See the "
                     '<a href="/promotions/nwa/">NWA</a> and <a href="/promotions/tna/">TNA</a> '
                     "promotion pages"),
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="October 12, 1998, beat X-Pac in a tournament final on Raw is War &middot; "
                     "beat Mankind and Billy Gunn &middot; lost to Val Venis at St. Valentine's Day "
                     "Massacre, February 14, 1999"),
            dict(ic="TT", name="WWF Tag Team Championship", count="1",
                 sub="With Big Boss Man &middot; December 14, 1998, beat the New Age Outlaws "
                     "&middot; lost to Jeff Jarrett and Owen Hart on January 25, 1999"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="June 28, 1998, Pittsburgh &middot; beat Jeff Jarrett and The Rock on the "
                     "pay-per-view, both by ankle lock"),
            dict(ic="W", name="WMMAA Heavyweight Championship (MMA)", count="1",
                 sub="August 10, 2001, kimura over Sam Adkins &middot; first champion"),
            dict(ic="B", name="BCW Tag Team Championship", count="1",
                 sub="With Carlo Cannon &middot; November 30, 2018 &middot; held about nine months"),
            dict(ic="&#9733;", name="Halls of fame", count="3",
                 sub="UFC Hall of Fame, announced November 21, 2003 &middot; Impact Hall of Fame, "
                     "February 2020 &middot; WWE's 2025 Immortal Moment, as referee of Hart vs. "
                     "Austin &middot; also the 2020 George Tragos Award"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before WWE
    slot5=dict(
        id="before",
        lead="Six years of shoot-style wrestling and real fights before the WWF called.",
        cards=[
            dict(era="1989&ndash;1990",
                 name="Wayne Shamrock and Vince Torelli",
                 members="Atlantic Coast Wrestling, South Atlantic Pro Wrestling",
                 desc="Trained in 1988 by Buzz Sawyer, Nelson Royal and Gene Anderson. Debuted "
                      "in 1989 as Wayne Shamrock and also worked as Vince Torelli."),
            dict(era="Japan &middot; 1990&ndash;1993",
                 name="UWF and Fujiwara Gumi",
                 members="Shoot-style wrestling with Masakatsu Funaki",
                 desc="Debuted for the UWF in October 1990 against Yoji Anjo, then followed Funaki "
                      "to Pro Wrestling Fujiwara Gumi. Submitted Don Nakaya Nielsen at the Tokyo "
                      "Dome in 1992."),
            dict(era="Japan &middot; 1993&ndash;1996",
                 name="Pancrase",
                 members="Founded by Masakatsu Funaki and Minoru Suzuki",
                 desc="Beat Funaki on the first show. Became the first King of Pancrase in "
                      "December 1994 and left in early 1996 with a 17-3 record."),
            dict(era="USA &middot; 1993&ndash;1996",
                 name="The UFC",
                 members="UFC 1, 3, 5, 6, 7, 8, 9 and Ultimate Ultimate 1996",
                 desc="Fought at UFC 1 in November 1993. Won the first UFC Superfight "
                      "Championship from Dan Severn in 1995 and lost it back to him in 1996."),
            dict(era="Fight camp",
                 name="The Lion's Den",
                 members="Shamrock's fight camp",
                 desc="His own MMA training camp. Sherdog still lists Lion's Den as his "
                      "association."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One fighter, a few names, and one hold everyone remembers.",
        cards=[
            dict(mono="WT", era="1989&ndash;1990", name="Wayne Shamrock / Vince Torelli",
                 desc="His first ring names, in Atlantic Coast Wrestling and South Atlantic Pro "
                      "Wrestling."),
            dict(mono="SH", era="1990&ndash;1996", name="The shooter",
                 desc="Leglocks and chokes in Japan. Most of his 22 MMA submission wins came in "
                      "this era."),
            dict(mono="DM", era="WWF &middot; 1997&ndash;1999", name="The World's Most Dangerous Man",
                 desc="A label first used by ABC News. The ankle lock was his finish, he joined The "
                      "Corporation in 1998 and formed The Union in 1999."),
            dict(mono="MW", era="Later", name="Mr. Wrestling",
                 desc="A name he took on later in his wrestling career, per Wikipedia."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Group homes, Japan, the octagon, the WWF, TNA and back to the cage.",
        rows=[
            dict(year="1978", title="Bob Shamrock's boys' home",
                 desc="Placed at age 14 in Susanville, California. Bob Shamrock later adopted him."),
            dict(year="1989", title="Wrestling debut",
                 desc="Debuts in Atlantic Coast Wrestling as Wayne Shamrock after training with Buzz Sawyer, Nelson Royal and Gene Anderson."),
            dict(year="1990", title="Japan",
                 desc="Passes a UWF tryout and debuts in October by beating Yoji Anjo."),
            dict(year="1993", title="Pancrase and UFC 1",
                 desc="Beats Funaki on the first Pancrase show on September 21. Loses to Royce Gracie at UFC 1 on November 12."),
            dict(year="1994", title="First King of Pancrase",
                 desc="Wins two UFC 3 fights in September, then the King of Pancrase tournament in December."),
            dict(year="1995", title="First UFC Superfight Champion",
                 desc="Draws with Gracie at UFC 5, beats Severn at UFC 6 on July 14, draws with Taktarov at UFC 7."),
            dict(year="1996", title="Title lost, Pancrase left",
                 desc="Beats Kimo at UFC 8, loses to Severn at UFC 9, and leaves Pancrase at 17-3."),
            dict(year="1997", title="WWF debut",
                 desc="Debuts on Raw on February 24 and referees Hart vs. Austin at WrestleMania 13 on March 23."),
            dict(year="1998", title="King of the Ring, IC and tag champion",
                 desc="Wins King of the Ring on June 28, the IC title on October 12, and the tag titles with Big Boss Man on December 14."),
            dict(year="1999", title="The Union, then out",
                 desc="Loses the IC title in February, forms The Union, wins the SummerSlam Lion's Den match, and leaves late in the year."),
            dict(year="2000", title="Pride",
                 desc="Knocks out Alexander Otsuka on May 1, then loses to Kazuyuki Fujita in August after heart palpitations."),
            dict(year="2002", title="NWA champion, then Ortiz",
                 desc="Wins the NWA world title at TNA's first PPV on June 19. Loses to Tito Ortiz at UFC 40 on November 22 with a torn ACL."),
            dict(year="2003", title="UFC Hall of Fame",
                 desc="Announced at UFC 45 on November 21 as an inaugural inductee."),
            dict(year="2004", title="Kimo again",
                 desc="Knocks out Kimo Leopoldo with a knee at UFC 48 on June 19."),
            dict(year="2006", title="Ortiz two and three",
                 desc="Loses to Ortiz at UFC 61 in July and again in October. Feud of the Year for the second time."),
            dict(year="2007", title="Out of the UFC",
                 desc="Released. He sued and lost and was ordered to pay $175,000 in attorney fees. Coaches the IFL's Nevada Lions."),
            dict(year="2009", title="Suspension",
                 desc="Beats Ross Clifton in February, then tests positive for steroids and is suspended for a year."),
            dict(year="2015&ndash;16", title="Bellator, last fights",
                 desc="Loses to Kimbo Slice in 2015 and to Royce Gracie on February 19, 2016. A failed pre-fight drug test costs him his license."),
            dict(year="2019", title="Valor and Impact",
                 desc="Founds Valor Bare Knuckle, returns to Impact in September, and loses to Moose at Bound for Glory on October 20."),
            dict(year="2020", title="Impact Hall of Fame",
                 desc="Inducted in February. Beats Sami Callihan at Rebellion in April, then turns heel."),
            dict(year="2022", title="Last match",
                 desc="Beats Harry Smith in Philadelphia on August 6."),
            dict(year="2025&ndash;26", title="Immortal Moment and UFC 6",
                 desc="Honored as referee of WWE's first Immortal Moment in 2025. Added to the EA Sports UFC 6 Fighter Pass in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Two sports, the same pattern: the fights he could not forget.",
        cards=[
            dict(name="Tito Ortiz",
                 desc="Three UFC fights, three losses: UFC 40 in 2002 for the light heavyweight "
                      "title, UFC 61 in July 2006 and a third fight that October. The Wrestling "
                      "Observer named it Feud of the Year in 2002 and 2006."),
            dict(name="Royce Gracie",
                 desc="Gracie choked him in 57 seconds at UFC 1, they drew for 36 minutes at UFC 5, "
                      "and Gracie stopped him at Bellator 149 in 2016 in Shamrock's last fight."),
            dict(name="Dan Severn",
                 desc="Shamrock choked him in 2:14 for the first Superfight title at UFC 6. Severn "
                      "took it back on a 30-minute split decision at UFC 9."),
            dict(name="The Rock",
                 desc="Four big 1998 matches: a DQ loss at the Royal Rumble, the reversed decision "
                      "at WrestleMania XIV, the King of the Ring final win and the Survivor Series "
                      "quarterfinal loss."),
            dict(name="Owen Hart",
                 desc="Owen turned on him in spring 1998. Owen won the Hart Family Dungeon match at "
                      "Fully Loaded, and Shamrock won the Lion's Den match at SummerSlam."),
            dict(name="Minoru Suzuki",
                 desc="The Pancrase co-founder beat him twice by kneebar, in January 1994 and for "
                      "the King of Pancrase title in May 1995."),
            dict(name="Kimo Leopoldo",
                 desc="Shamrock beat him twice in the UFC, by kneebar at UFC 8 in 1996 and by knee "
                      "knockout at UFC 48 in 2004."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Ventures",
        lead="Games, TV and the businesses he ran after he stopped competing.",
        rows=[
            dict(when="2026", title="EA Sports UFC 6", kind="Game",
                 desc="In the reveal trailer against Khamzat Chimaev and playable through the paid Fighter Pass. His first UFC game since 2004, per Wrestling Inc."),
            dict(when="2026", title="UFC Rivals (A&E)", kind="TV",
                 desc="Announced for a roundtable with CM Punk, per a Fightful headline."),
            dict(when="2019", title="Valor Bare Knuckle", kind="Business",
                 desc="His bare-knuckle promotion. The first event was September 21, 2019 in New Town, North Dakota."),
            dict(when="2007", title="Nevada Lions, IFL", kind="Coach",
                 desc="Coached a team in the International Fight League."),
            dict(when="Camp", title="The Lion's Den", kind="Gym",
                 desc="His MMA camp, still listed as his association on Sherdog."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record",
        lead=("Forty-seven professional fights, 1993&ndash;2016, per Sherdog: 28 wins (22 by "
              "submission, 3 by KO or TKO, 3 by decision), 17 losses and 2 draws. Fifteen were in "
              "the UFC, where he went 7&ndash;6&ndash;2. Pancrase bouts are included. Sources "
              "differ on a few details, flagged in the research file."),
        stats=[
            ("28&ndash;17&ndash;2", "Pro record"),
            ("22", "Submission wins"),
            ("7&ndash;6&ndash;2", "In the UFC"),
            ("17&ndash;3", "In Pancrase"),
        ],
        cards=[
            dict(era="Per Sherdog", name="Lion's Den",
                 members="Team affiliation per Sherdog",
                 desc="Sherdog lists him with the Lion's Den and the nickname The World's Most Dangerous Man."),
        ],
        rows=[
            dict(result="W", date="1993-09-21", event="Pancrase: Yes, We Are Hybrid Wrestlers 1", opponent="Masakatsu Funaki",
                 method="Submission (arm-triangle choke), R1 6:15", notes="MMA debut, first Pancrase show"),
            dict(result="W", date="1993-10-14", event="Pancrase: Yes, We Are Hybrid Wrestlers 2", opponent="Kazuo Takahashi",
                 method="Submission (heel hook), R1 12:23", notes="Wikipedia lists Yoshiki Takahashi"),
            dict(result="W", date="1993-11-08", event="Pancrase: Yes, We Are Hybrid Wrestlers 3", opponent="Takaku Fuke",
                 method="Technical submission (rear-naked choke), R1 0:44", notes=""),
            dict(result="W", date="1993-11-12", event="UFC 1", opponent="Patrick Smith",
                 method="Submission (heel hook), R1 1:49", notes="UFC debut, quarterfinal"),
            dict(result="L", date="1993-11-12", event="UFC 1", opponent="Royce Gracie",
                 method="Submission (lapel choke), R1 0:57", notes="Semifinal"),
            dict(result="W", date="1993-12-08", event="Pancrase: Yes, We Are Hybrid Wrestlers 4", opponent="Andre Van Den Oetelaar",
                 method="Submission (achilles lock), R1 1:04", notes=""),
            dict(result="L", date="1994-01-19", event="Pancrase: Pancrash! 1", opponent="Minoru Suzuki",
                 method="Submission (kneebar), R1 7:37", notes="First loss"),
            dict(result="W", date="1994-04-21", event="Pancrase: Pancrash! 3", opponent="Ryushi Yanagisawa",
                 method="Submission (inverted heel hook), R1 7:30", notes=""),
            dict(result="W", date="1994-07-06", event="Pancrase: Road to the Championship 2", opponent="Matt Hume",
                 method="Submission (kimura), R1 5:50", notes=""),
            dict(result="W", date="1994-07-26", event="Pancrase: Road to the Championship 3", opponent="Bas Rutten",
                 method="Submission (rear-naked choke), R1 16:42", notes=""),
            dict(result="L", date="1994-09-01", event="Pancrase: Road to the Championship 4", opponent="Masakatsu Funaki",
                 method="Submission (rear-naked choke), R1 2:30", notes=""),
            dict(result="W", date="1994-09-09", event="UFC 3", opponent="Christophe Leininger",
                 method="TKO (submission to punches), R1 4:49", notes="Quarterfinal"),
            dict(result="W", date="1994-09-09", event="UFC 3", opponent="Felix Mitchell",
                 method="Submission (rear-naked choke), R1 4:34", notes="Semifinal; withdrew from the final"),
            dict(result="W", date="1994-10-15", event="Pancrase: Road to the Championship 5", opponent="Takaku Fuke",
                 method="Submission (rear-naked choke), R1 3:13", notes=""),
            dict(result="W", date="1994-12-16", event="King of Pancrase Tournament, opening round", opponent="Alex Cook",
                 method="Submission (heel hook), R1 1:31", notes=""),
            dict(result="W", date="1994-12-16", event="King of Pancrase Tournament, opening round", opponent="Maurice Smith",
                 method="Submission (arm-triangle choke), R1 4:23", notes=""),
            dict(result="W", date="1994-12-17", event="King of Pancrase Tournament, second round", opponent="Masakatsu Funaki",
                 method="Submission (arm-triangle choke), R1 5:50", notes=""),
            dict(result="W", date="1994-12-17", event="King of Pancrase Tournament, second round", opponent="Manabu Yamada",
                 method="Decision (unanimous), 30:00", notes="First King of Pancrase"),
            dict(result="W", date="1995-01-26", event="Pancrase: Eyes of Beast 1", opponent="Leon van Dijk",
                 method="Submission (inverted heel hook), R1 4:45", notes=""),
            dict(result="W", date="1995-03-10", event="Pancrase: Eyes of Beast 2", opponent="Bas Rutten",
                 method="Submission (kneebar), R1 1:01", notes="Title defense"),
            dict(result="D", date="1995-04-07", event="UFC 5", opponent="Royce Gracie",
                 method="Draw (time limit), 36:00", notes="Inaugural Superfight title bout"),
            dict(result="L", date="1995-05-13", event="Pancrase: Eyes of Beast 4", opponent="Minoru Suzuki",
                 method="Submission (kneebar), R1 2:14", notes="Lost King of Pancrase title"),
            dict(result="W", date="1995-07-14", event="UFC 6", opponent="Dan Severn",
                 method="Submission (guillotine choke), R1 2:14", notes="Won UFC Superfight title"),
            dict(result="W", date="1995-07-22", event="Pancrase: 1995 Neo-Blood Tournament", opponent="Larry Papadopoulos",
                 method="Submission (achilles lock), R1 2:18", notes=""),
            dict(result="D", date="1995-09-08", event="UFC 7", opponent="Oleg Taktarov",
                 method="Draw (time limit), 33:00", notes="Kept Superfight title"),
            dict(result="W", date="1995-12-14", event="Pancrase: Eyes of Beast 7", opponent="Katsuomi Inagaki",
                 method="Submission (arm-triangle choke), R1 3:19", notes=""),
            dict(result="W", date="1996-01-28", event="Pancrase: Truth 1", opponent="Kazuo Takahashi",
                 method="Decision (lost points), 20:00", notes="Last Pancrase fight"),
            dict(result="W", date="1996-02-16", event="UFC 8", opponent="Kimo Leopoldo",
                 method="Submission (kneebar), R1 4:24", notes="Kept Superfight title"),
            dict(result="L", date="1996-05-17", event="UFC 9", opponent="Dan Severn",
                 method="Decision (split), 30:00", notes="Lost Superfight title"),
            dict(result="W", date="1996-12-07", event="Ultimate Ultimate 1996", opponent="Brian Johnston",
                 method="Submission (forearm choke), R1 5:48", notes="Withdrew after, broken hand"),
            dict(result="W", date="2000-05-01", event="Pride Grand Prix 2000 Finals", opponent="Alexander Otsuka",
                 method="KO (punches), R1 9:43", notes="Superfight"),
            dict(result="L", date="2000-08-27", event="Pride 10", opponent="Kazuyuki Fujita",
                 method="TKO (corner stoppage), R1 6:46", notes="Heart palpitations"),
            dict(result="W", date="2001-08-10", event="WMMAA 1: MegaFights", opponent="Sam Adkins",
                 method="Submission (kimura), R1 1:26", notes="WMMAA heavyweight title"),
            dict(result="L", date="2002-02-24", event="Pride 19", opponent="Don Frye",
                 method="Decision (split), R3 5:00", notes=""),
            dict(result="L", date="2002-11-22", event="UFC 40", opponent="Tito Ortiz",
                 method="TKO (corner stoppage), R3 5:00", notes="UFC light heavyweight title; torn ACL"),
            dict(result="W", date="2004-06-19", event="UFC 48", opponent="Kimo Leopoldo",
                 method="KO (knee), R1 1:26", notes=""),
            dict(result="L", date="2005-04-09", event="The Ultimate Fighter 1 Finale", opponent="Rich Franklin",
                 method="TKO (punches), R1 2:42", notes=""),
            dict(result="L", date="2005-10-23", event="Pride 30", opponent="Kazushi Sakuraba",
                 method="TKO (punches), R1 2:27", notes=""),
            dict(result="L", date="2006-07-08", event="UFC 61", opponent="Tito Ortiz",
                 method="TKO (elbows), R1 1:18", notes=""),
            dict(result="L", date="2006-10-10", event="UFC: Ortiz vs. Shamrock 3", opponent="Tito Ortiz",
                 method="TKO (punches), R1 2:23", notes="Last UFC fight"),
            dict(result="L", date="2008-03-08", event="Cage Rage 25", opponent="Robert Berry",
                 method="KO (punches), R1 3:26", notes=""),
            dict(result="W", date="2009-02-13", event="Wargods: Valentine's Eve Massacre", opponent="Ross Clifton",
                 method="Submission (armbar), R1 1:00", notes="Later suspended after a positive steroid test"),
            dict(result="L", date="2010-07-18", event="Impact FC 2, Sydney", opponent="Pedro Rizzo",
                 method="TKO (leg kicks and punches), R1 3:33", notes=""),
            dict(result="W", date="2010-10-16", event="USA MMA: Return of the Champions", opponent="Johnathan Ivey",
                 method="Decision (unanimous), R3 5:00", notes=""),
            dict(result="L", date="2010-11-25", event="KOTC: Platinum, Durban", opponent="Mike Bourke",
                 method="TKO (punches), R1 2:00", notes=""),
            dict(result="L", date="2015-06-19", event="Bellator 138", opponent="Kimbo Slice",
                 method="TKO (punches), R1 2:22", notes="Sherdog lists him as Kevin Ferguson"),
            dict(result="L", date="2016-02-19", event="Bellator 149", opponent="Royce Gracie",
                 method="TKO (knee and punches), R1 2:22", notes="Last fight"),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ken_Shamrock"),
        dict(k="Sherdog", v="MMA record, 28-17-2", href="https://www.sherdog.com/fighter/Ken-Shamrock-4"),
        dict(k="Wikipedia", v="King of the Ring 1998", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1998)"),
        dict(k="Wikipedia", v="WrestleMania XIV", href="https://en.wikipedia.org/wiki/WrestleMania_XIV"),
        dict(k="Wikipedia", v="NWA World Heavyweight Champions list",
             href="https://en.wikipedia.org/wiki/List_of_NWA_World_Heavyweight_Champions"),
        dict(k="WWE.com", v="2025 Immortal Moment: Hart vs. Austin",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/article/bret-hart-stone-cold-steve-austin-immortal-moment-hall-of-fame-2025"),
        dict(k="Wrestling Inc", v="EA Sports UFC 6 trailer, May 2026",
             href="https://www.wrestlinginc.com/2166696/mma-ea-sports-ufc-6-reveal-trailer-features-wwe-legend-ken-shamrock/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ken-shamrock.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Ken Shamrock still wrestling or fighting in 2026?",
            a="No. As of November 9, 2026 he is retired from competition. His last MMA fight was a "
              "loss to Royce Gracie at Bellator 149 on February 19, 2016, and his last documented "
              "wrestling match was a win over Harry Smith in Philadelphia on <b>August 6, 2022</b>. "
              "He has said he will not get back in the cage or the ring. In 2026 he is in the EA "
              "Sports UFC 6 Fighter Pass and still gives interviews.",
            q_ld="Is Ken Shamrock still wrestling or fighting in 2026?",
            a_ld="No. As of November 9, 2026, Ken Shamrock is retired from competition. His last MMA "
                 "fight was at Bellator 149 on February 19, 2016, and his last documented wrestling "
                 "match was a win over Harry Smith in Philadelphia on August 6, 2022. In 2026 he "
                 "appears in the EA Sports UFC 6 Fighter Pass."),
        dict(
            q="What was Ken Shamrock's MMA record?",
            a="<b>28&ndash;17&ndash;2</b>, per Sherdog, from 1993 to 2016: 22 wins by submission, 3 "
              "by KO or TKO and 3 by decision. He went 17&ndash;3 in Pancrase and "
              "7&ndash;6&ndash;2 in the UFC.",
            q_ld="What was Ken Shamrock's MMA record?",
            a_ld="Ken Shamrock finished his professional MMA career 28-17-2, according to Sherdog, "
                 "with 22 submission wins, 3 KO or TKO wins and 3 decision wins between 1993 and "
                 "2016. He went 17-3 in Pancrase and 7-6-2 in the UFC."),
        dict(
            q="Did Ken Shamrock fight at UFC 1?",
            a="Yes. At UFC 1 in Denver on November 12, 1993, he beat Patrick Smith with a heel hook "
              "in 1:49 and then lost to Royce Gracie by choke in 57 seconds in the semifinal. He "
              "fought Gracie twice more, a 36-minute draw at UFC 5 and a loss at Bellator 149 in 2016.",
            q_ld="Did Ken Shamrock fight at UFC 1?",
            a_ld="Yes. Ken Shamrock fought at UFC 1 on November 12, 1993 in Denver. He beat Patrick "
                 "Smith by heel hook and lost to Royce Gracie by choke in the semifinal."),
        dict(
            q="Was Ken Shamrock a UFC champion?",
            a="Yes. He was the first <b>UFC Superfight Champion</b>. He won the title by guillotine "
              "over Dan Severn at UFC 6 on July 14, 1995, kept it against Oleg Taktarov and Kimo "
              "Leopoldo, and lost it to Severn by split decision at UFC 9 on May 17, 1996. He also "
              "fought Tito Ortiz for the UFC light heavyweight title at UFC 40 in 2002 and lost.",
            q_ld="Was Ken Shamrock a UFC champion?",
            a_ld="Yes. Ken Shamrock was the first UFC Superfight Champion, winning the title from Dan "
                 "Severn at UFC 6 on July 14, 1995 and losing it back to Severn at UFC 9 on May 17, "
                 "1996."),
        dict(
            q="Is Ken Shamrock in the WWE Hall of Fame?",
            a="Not as an individual. In 2025 WWE gave its first Immortal Moment award to Bret Hart "
              "vs. Steve Austin at WrestleMania 13, and Shamrock was honored as that match's special "
              "referee. He is in the UFC Hall of Fame, announced in 2003, and the Impact Hall of "
              "Fame, class of 2020.",
            q_ld="Is Ken Shamrock in the WWE Hall of Fame?",
            a_ld="Not as an individual inductee. Ken Shamrock was honored in 2025 as the special "
                 "referee of Bret Hart vs. Steve Austin at WrestleMania 13, the first WWE Hall of "
                 "Fame Immortal Moment. He is an inaugural UFC Hall of Fame inductee, announced in "
                 "2003, and an Impact Hall of Fame inductee from 2020."),
        dict(
            q="Did Ken Shamrock win King of the Ring?",
            a="Yes. He won the 1998 King of the Ring on June 28 in Pittsburgh, beating Jeff Jarrett "
              "in the semifinal and The Rock in the final, both with the ankle lock.",
            q_ld="Did Ken Shamrock win King of the Ring?",
            a_ld="Yes. Ken Shamrock won the 1998 King of the Ring tournament on June 28, 1998 in "
                 "Pittsburgh, beating Jeff Jarrett and then The Rock with the ankle lock."),
        dict(
            q="What titles did Ken Shamrock win in the WWF?",
            a="The Intercontinental Championship, won October 12, 1998 in a tournament final over "
              "X-Pac and lost to Val Venis on February 14, 1999. The WWF Tag Team Championship with "
              "Big Boss Man, won December 14, 1998 from the New Age Outlaws and lost to Jeff Jarrett "
              "and Owen Hart on January 25, 1999. Plus the 1998 King of the Ring.",
            q_ld="What titles did Ken Shamrock win in the WWF?",
            a_ld="Ken Shamrock won the WWF Intercontinental Championship once, on October 12, 1998, "
                 "and the WWF Tag Team Championship once with Big Boss Man, on December 14, 1998. "
                 "He also won the 1998 King of the Ring tournament."),
        dict(
            q="Was Ken Shamrock the first TNA world champion?",
            a="Yes. He won the vacant NWA World Heavyweight Championship in the Gauntlet for the "
              "Gold at NWA-TNA's first weekly pay-per-view in Huntsville, Alabama on <b>June 19, "
              "2002</b>, making him the first world champion of the TNA era. Ron Killings, now "
              "R-Truth, beat him for it on August 7, 2002.",
            q_ld="Was Ken Shamrock the first TNA world champion?",
            a_ld="Yes. Ken Shamrock won the vacant NWA World Heavyweight Championship at NWA-TNA's "
                 "first weekly pay-per-view on June 19, 2002 in Huntsville, Alabama, and is "
                 "recognized as the first world champion of the TNA era. He lost it to Ron Killings "
                 "on August 7, 2002."),
        dict(
            q="Why did Ken Shamrock lose at WrestleMania XIV?",
            a="He made The Rock tap to the ankle lock on March 29, 1998 and won the Intercontinental "
              "title, but he would not release the hold. The decision was reversed to a "
              "disqualification, so The Rock kept the belt.",
            q_ld="Why did Ken Shamrock lose at WrestleMania XIV?",
            a_ld="At WrestleMania XIV on March 29, 1998, Ken Shamrock made The Rock submit to the "
                 "ankle lock but refused to release it, so the decision was reversed to a "
                 "disqualification win for The Rock, who kept the Intercontinental Championship."),
        dict(
            q="How many times did Ken Shamrock fight Tito Ortiz?",
            a="Three times, all in the UFC, and Ortiz won all three: UFC 40 on November 22, 2002, "
              "UFC 61 on July 8, 2006, and a third fight on October 10, 2006. The Wrestling Observer "
              "named the rivalry Feud of the Year in 2002 and 2006.",
            q_ld="How many times did Ken Shamrock fight Tito Ortiz?",
            a_ld="Ken Shamrock fought Tito Ortiz three times in the UFC, in 2002 and twice in 2006, "
                 "and lost all three. The Wrestling Observer named it Feud of the Year in 2002 and "
                 "2006."),
        dict(
            q="Who refereed Bret Hart vs. Steve Austin at WrestleMania 13?",
            a="Ken Shamrock, a month after his WWF debut. Austin passed out in the Sharpshooter "
              "and Shamrock stopped the match. Austin never submitted.",
            q_ld="Who refereed Bret Hart vs. Steve Austin at WrestleMania 13?",
            a_ld="Ken Shamrock was the special guest referee for Bret Hart vs. Steve Austin at "
                 "WrestleMania 13 on March 23, 1997. He stopped the match when Austin passed out in "
                 "the Sharpshooter."),
        dict(
            q="What is Ken Shamrock's real name?",
            a="He was born Kenneth Wayne Kilpatrick on February 11, 1964. He later went by Nance, "
              "his stepfather's name, and took Shamrock when Bob Shamrock adopted him.",
            q_ld="What is Ken Shamrock's real name?",
            a_ld="Ken Shamrock was born Kenneth Wayne Kilpatrick on February 11, 1964 at Robins Air "
                 "Force Base in Georgia. He took the Shamrock name when Bob Shamrock adopted him."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kenneth Wayne Kilpatrick", sub="took the Shamrock name on adoption"),
        dict(label="Born", value="February 11, 1964", sub="Robins AFB, Warner Robins, Georgia &middot; age 62"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; Wikipedia"),
        dict(label="College", value="Shasta College", sub="football team captain"),
        dict(label="Debut", value="1989", sub="Atlantic Coast Wrestling, as Wayne Shamrock"),
        dict(label="MMA", value="28&ndash;17&ndash;2", sub="Sherdog &middot; 1993&ndash;2016 &middot; 7&ndash;6&ndash;2 in the UFC"),
        dict(label="Finisher", value="Ankle lock"),
        dict(label="Camp", value="The Lion's Den", sub="founder"),
        dict(label="Last match", value="August 6, 2022", sub="W over Harry Smith, BCW, Philadelphia"),
        dict(label="Halls of fame", value="UFC 2003 &middot; Impact 2020",
             sub="plus WWE's 2025 Immortal Moment, as referee"),
        dict(label="Also known as", value="The World's Most Dangerous Man &middot; Wayne Shamrock &middot; Vince Torelli"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1964-02-11",
    bornplace="Warner Robins, Georgia, USA",
    nationality="United States",
    alumni="Shasta College",
    height_cm=185,
    ld=dict(
        alternateName=["Kenneth Wayne Kilpatrick", "The World's Most Dangerous Man",
                       "Wayne Shamrock", "Vince Torelli", "Mr. Wrestling"],
        award=["King of Pancrase (first champion, 1994-1995)",
               "UFC Superfight Championship (first champion, 1995-1996)",
               "WMMAA Heavyweight Championship (2001)",
               "NWA World Heavyweight Championship (1 reign, 2002)",
               "WWF Intercontinental Championship (1 reign, 1998-1999)",
               "WWF Tag Team Championship (1 reign, with Big Boss Man, 1998-1999)",
               "King of the Ring (1998)",
               "UFC Hall of Fame (announced 2003)",
               "Impact Hall of Fame (2020)",
               "Wrestling Observer Feud of the Year (2002, 2006, vs. Tito Ortiz)"],
        knowsAbout=["Professional wrestling", "Mixed martial arts", "Shoot wrestling",
                    "Submission grappling", "UFC", "WWE", "TNA Wrestling", "Pancrase"],
        description="Ken Shamrock is an American former mixed martial artist and professional "
                    "wrestler. He was the first King of Pancrase and the first UFC Superfight "
                    "Champion, an inaugural UFC Hall of Fame inductee, the 1998 WWF King of the "
                    "Ring, a WWF Intercontinental and Tag Team Champion, and the first world "
                    "champion of the TNA era as NWA World Heavyweight Champion in 2002. He went "
                    "28-17-2 in MMA. As of November 2026 he is retired from competition.",
        sameAs=["https://en.wikipedia.org/wiki/Ken_Shamrock",
                "https://www.sherdog.com/fighter/Ken-Shamrock-4"],
    ),
)
