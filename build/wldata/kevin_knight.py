# -*- coding: utf-8 -*-
"""Kevin Knight - dossier data.

Compiled November 30, 2026, FROM data/kevin-knight.md (every claim is sourced
there). New page, nothing to harvest. Status was searched, not recalled: as of
2026-11-30 he is active in AEW, a member of the Don Callis Family since June 3,
2026 (last confirmed August 30), and 1-1 with 3 points in the Gold League of the
2026 Continental Classic (beat Tommaso Ciampa November 21, lost to Jon Moxley by
submission November 25). All six Gold League entrants were tied on 3 after the
November 26 Collision.

Deliberate omissions:
  * No Signature section, no walk-out band, no x_url / ig_url.
  * No real name: neither Wikipedia copy opened gives one.
  * No world_titles: he has not held a world title.
  * Weight and debut date conflict between Wikipedia copies (flagged in .md);
    the page prints 211 lb and the year 2019 only.
  * The December 20, 2025 win over Okada rests on headlines; the row says so.
  * TNT reign length (140 days) is computed from the win and loss dates.
  * Rows for All In 2025, WrestleDream 2026 and Blood & Guts 2026, and the Double
    or Nothing turn on Darby Allin, come from other site dossiers' cited sources,
    found while checking crosslinks. Listed in the .md.
"""

ROWS = [
    # ---- NJPW
    dict(result="L", date="2020-12-12", promo="NJPW", type="tag", landmark=True,
         event="Super J-Cup", opponent="Hikuleo & Kenta",
         stip="NJPW debut, with Ren Narita, replacing an injured Karl Fredericks", title=""),
    dict(result="W", date="2022-11-20", promo="NJPW", type="tag",
         event="Historic X-Over pre-show", opponent="Fujita, Leube, Oiwa & Nakashima",
         stip="Japan debut, with Clark Connors, Alex Coughlin and Gabe Kidd", title=""),
    dict(result="W", date="2023-04-27", promo="NJPW", type="tag", landmark=True,
         event="NJPW", opponent="Catch 2/2",
         stip="With KUSHIDA. First NJPW title", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2023-06-04", promo="NJPW", type="tag",
         event="Dominion 6.4", opponent="Catch 2/2",
         stip="With KUSHIDA", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2023-08-19", promo="NJPW",
         event="All Star Junior Festival USA", opponent="Mike Bailey",
         stip="Tournament final, after beating Clark Connors in the semifinal", title=""),
    dict(result="L", date="2023-10-09", promo="NJPW", type="tag",
         event="Destruction in Ryogoku", opponent="Bullet Club War Dogs",
         stip="With KUSHIDA", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2025-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom 19", opponent="Four-way ladder field",
         stip="With KUSHIDA. Ichiban Sweet Boys won", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2025-04-11", promo="NJPW", type="tag",
         event="Windy City Riot", opponent="The World Class Wrecking Crew",
         stip="Tag", title="Strong Openweight Tag Team Championship"),
    # ---- TNA
    dict(result="W", date="2023-01-26", promo="TNA", type="tag",
         event="Impact!", opponent="The Good Hands",
         stip="Impact debut, with KUSHIDA", title=""),
    dict(result="L", date="2023-03-30", promo="TNA", type="tag",
         event="Multiverse United", opponent="Six-way field",
         stip="Trey Miguel retained", title="Impact X Division Championship"),
    dict(result="L", date="2023-07-15", promo="TNA", type="tag",
         event="Slammiversary", opponent="Ultimate X field",
         stip="KUSHIDA won", title="Impact X Division Championship"),
    # ---- CMLL
    dict(result="L", date="2023-09-16", promo="IND", type="tag",
         event="CMLL 90th Anniversary Show", opponent="Atlantis Jr., Máscara Dorada & Místico",
         stip="CMLL debut, with Rocky Romero and TJP", title=""),
    dict(result="L", date="2025-06-20", promo="IND",
         event="CMLL Fantasticamania", opponent="Neón",
         stip="Singles", title=""),
    dict(result="L", date="2025-12-19", promo="IND",
         event="CMLL Dream Match Friday", opponent="Soberano Jr.",
         stip="Singles. Soberano replaced Neón", title=""),
    # ---- AEW
    dict(result="L", date="2022-05-10", promo="AEW", type="tag",
         event="AEW Dark", opponent="Aaron Solo & Nick Comoroto",
         stip="AEW Dark debut, with The DKC", title=""),
    dict(result="L", date="2022-06-26", promo="AEW", type="tag",
         event="Forbidden Door Buy-In", opponent="The Gunn Club & Max Caster",
         stip="Tag", title=""),
    dict(result="L", date="2025-03-29", promo="AEW", landmark=True,
         event="Collision", opponent="Jay White",
         stip="AEW singles debut. Tony Khan announced his signing", title=""),
    dict(result="L", date="2025-04-06", promo="AEW",
         event="Dynasty", opponent="Will Ospreay",
         stip="Owen Hart Cup, first round", title=""),
    dict(result="L", date="2025-07-12", promo="AEW", type="tag",
         event="All In: Texas", opponent="The Hurt Syndicate & The Patriarchy",
         stip="Three-way, as JetSpeed with Mike Bailey", title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="Brodido, The Young Bucks, Hechicero & Josh Alexander",
         stip="Four-way ladder match, as JetSpeed with Mike Bailey", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-11-26", promo="AEW",
         event="Dynamite", opponent="Darby Allin",
         stip="2025 Continental Classic, Gold League", title=""),
    dict(result="W", date="2025-12-20", promo="AEW",
         event="Collision: Holiday Bash", opponent="Kazuchika Okada",
         stip="2025 Continental Classic. Result from headlines only", title=""),
    dict(result="W", date="2026-01-14", promo="AEW", type="tag", landmark=True,
         event="Collision: Maximum Carnage", opponent="The Opps",
         stip="Trios with Adam Page and Mike Bailey as Jet Set Rodeo. Taped, aired January 17",
         title="AEW World Trios Championship"),
    dict(result="L", date="2026-03-04", promo="AEW", landmark=True,
         event="Dynamite", opponent="MJF",
         stip="Singles", title="AEW World Championship"),
    dict(result="L", date="2026-03-04", promo="AEW", type="tag",
         event="Dynamite", opponent="The Don Callis Family",
         stip="Trios, same night. MJF interfered", title="AEW World Trios Championship"),
    dict(result="W", date="2026-03-15", promo="AEW", type="tag",
         event="Revolution", opponent="The Don Callis Family",
         stip="Trios with Mike Bailey and Místico", title="AEW World Trios Championship"),
    dict(result="L", date="2026-04-08", promo="AEW", type="tag",
         event="AEW TV taping", opponent="The Dogs",
         stip="Aired April 11", title="AEW World Trios Championship"),
    dict(result="W", date="2026-04-12", promo="AEW", type="tag", landmark=True,
         event="Dynasty", opponent="Casino Gauntlet field",
         stip="Pinned Daniel Garcia after a UFO Splash. First AEW singles title", title="AEW TNT Championship"),
    dict(result="W", date="2026-06-03", promo="AEW", landmark=True,
         event="Dynamite", opponent="Mike Bailey",
         stip="Fifth defense, against his former partner. Joined the Don Callis Family that night",
         title="AEW TNT Championship"),
    dict(result="L", date="2026-07-26", promo="AEW", landmark=True,
         event="Redemption, Montreal", opponent="Kenny Omega",
         stip="Main event. One-Winged Angel", title="AEW World Championship"),
    dict(result="L", date="2026-08-30", promo="AEW", landmark=True,
         event="All In, Wembley Stadium", opponent="Darby Allin",
         stip="Falls Count Anywhere, 15 minutes. Ended a 140-day reign (computed)", title="AEW TNT Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream, Orlando", opponent="The Young Bucks",
         stip="With Kyle Fletcher. Nick Jackson pinned Knight with a BTE Trigger", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-11-04", promo="AEW", type="tag",
         event="Dynamite: Blood & Guts", opponent="Team Ospreay",
         stip="Blood and Guts, for the Don Callis Family. Result via a chain of citations", title=""),
    dict(result="W", date="2026-11-21", promo="AEW",
         event="Collision, Green Bay", opponent="Tommaso Ciampa",
         stip="Continental Classic, Gold League", title=""),
    dict(result="L", date="2026-11-25", promo="AEW",
         event="Dynamite, Omaha", opponent="Jon Moxley",
         stip="Continental Classic, Gold League. Submission", title=""),
]

DATA = dict(
    slug="kevin-knight",
    name="Kevin Knight",
    realname="Real name not confirmed",
    epithet="The Jet",
    hook="Record, Titles & the Continental Classic",
    art="kevin-knight",

    meta_desc=("Kevin Knight: LA Dojo Young Lion, two-time IWGP Junior Tag Champion with KUSHIDA, "
               "two-time AEW World Trios Champion, 2026 TNT Champion, and Don Callis Family "
               "member. Sourced record and his 2026 Continental Classic standing."),
    og_desc=("The Jet: an LA Dojo graduate who won trios gold with Mike Bailey, then turned on him "
             "and took the TNT title into the Don Callis Family."),
    tw_desc="Kevin Knight: 2x IWGP Jr Tag, 2x AEW Trios, 2026 TNT Champion. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2019",
    height_imp="6&#8242;0&#8243;",
    weight_lb="211",
    vitals_tagline="Atlanta, Georgia",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Wikiwand", sub="Biography copy", tag="Read",
             href="https://wikiwand.com/en/Kevin_Knight_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="LA Dojo graduate &middot; two-time IWGP Junior Tag Champion &middot; two-time AEW World Trios Champion &middot; 2026 TNT Champion",
    hero_tag="Atlanta, Georgia &middot; <em>independents 2019, NJPW 2020&ndash;2025, AEW 2025&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, Don Callis Family",
    now_tail=(" &middot; 1-1 with 3 points in the Continental Classic Gold League after the "
              "November 26, 2026 Collision"),
    hstats=[
        dict(value="2",   x=True,  label="AEW Trios Titles"),
        dict(value="2",   x=True,  label="IWGP Jr Tag Titles"),
        dict(value="140", x=False, label="Day TNT Reign"),
        dict(value="10",  x=False, label="TV TNT Defenses by July"),
    ],
    ghost_link="From the LA Dojo to the TNT title and the Don Callis Family",
    vlabel="Est. 2019 &middot; Atlanta, Georgia",
    mono="KK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Kevin Knight</b> is an Atlanta-born wrestler, born January 1, 1997, who came through "
        "New Japan's LA Dojo. He started in 2019 as Jet Knight for Pacific Pro Wrestling, Without "
        "A Cause and DEFY, and joined the Dojo as a Young Lion in July 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2020</span>'
        '<span class="pull-cap">NJPW debut at Super J-Cup, December 12</span></span>'
        "His NJPW debut came at Super J-Cup on December 12, 2020, a tag loss to Hikuleo and Kenta "
        "with Ren Narita.",

        "He worked NJPW Strong and AEW Dark with the Dojo group The DKC, then found a partner in "
        "KUSHIDA. They won the IWGP Junior Heavyweight Tag Team Championship from Catch 2/2 on "
        "April 27, 2023 and won it again at King of Pro-Wrestling on October 14, 2024. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">IWGP Junior Heavyweight Tag title reigns with KUSHIDA</span></span>'
        "They lost it in a four-way ladder match at Wrestle Kingdom 19. Knight also wrestled in "
        "Impact and CMLL in 2023, and lost the All Star Junior Festival USA final to Mike Bailey.",

        "AEW signed him after a loss to Jay White on March 29, 2025. He and Bailey became "
        "JetSpeed, and with Hangman Adam Page they won the AEW World Trios Championship in January "
        "2026 as Jet Set Rodeo. On March 4 he lost to MJF for the AEW World Championship, and the "
        "trio lost its titles that same night. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">AEW World Trios title reigns in 2026</span></span>'
        "Eleven days later he, Bailey and M&iacute;stico won them back at Revolution.",

        "Some details on this page come from conflicting copies of his Wikipedia entry. A March "
        "2026 copy bills him at 211 pounds and dates his debut to May 2019. An older copy says 200 "
        "pounds and August 2, 2019. Neither gives a real name. The 140-day TNT reign is computed "
        "from the win and loss dates, not quoted.",

        "On April 12, 2026 he won the vacant TNT Championship in a Casino Gauntlet at Dynasty, "
        "pinning Daniel Garcia after a UFO Splash while Garcia had Bailey in a hold. He turned on "
        "Darby Allin at Double or Nothing on May 24, attacked Bailey on the May 27 Dynamite, joined "
        "the Don Callis Family on June 3, and beat Bailey that night. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10</span>'
        '<span class="pull-cap">TV defenses of the TNT title between Dynasty and Redemption</span></span>'
        "Kenny Omega beat him for the AEW World Championship at Redemption in Montreal, and Darby "
        "Allin took the TNT title from him at All In on August 30, with help from Sting.",

        "He and Kyle Fletcher lost to The Young Bucks for the AEW tag titles at WrestleDream on "
        "October 17, and the Don Callis Family won Blood and Guts on November 4. "
        "As of November 30, 2026 Knight is in the Continental Classic Gold League. He beat Tommaso "
        "Ciampa on November 21 and lost to Jon Moxley by submission on November 25, leaving him "
        "1-1 with 3 points in a league where all six entrants were level.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["AEW", "NJPW", "TNA", "IND"],
        promo_labels={"AEW": "AEW", "NJPW": "NJPW", "TNA": "Impact", "IND": "CMLL"},
        stats=[
            ("2&times;", "AEW Trios titles"),
            ("1&times;", "TNT title"),
            ("2&times;", "IWGP Jr Tag titles"),
            ("140",      "Day TNT reign"),
            ("2",        "World title matches"),
            ("3",        "Continental Classic points"),
        ],
        lead=("Every row is sourced in the research file, from the 2020 NJPW debut to a "
              "Continental Classic loss to Jon Moxley on November 25, 2026. It is a documented "
              "subset, not a career count. No career win&ndash;loss total is printed because "
              "none was verified. Most TNT title defenses are not listed one by one. Turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "AEW Trios reigns"),
            ("140", "TNT reign (days, computed)"),
            ("10",  "TV TNT defenses by July 26"),
            ("2",   "IWGP Jr Tag reigns"),
        ],
        lead="Tag gold in Japan, trios gold in AEW, and one singles title.",
        rows=[
            dict(ic="TNT", name="AEW TNT Championship", count="1",
                 sub="April 12, 2026, Casino Gauntlet at Dynasty, for the title Kyle Fletcher vacated "
                     "&middot; fifth defense against Mike Bailey on June 3 &middot; 10 TV defenses by "
                     "July 26 &middot; lost to Darby Allin, Falls Count Anywhere, All In, August 30, 2026"),
            dict(ic="T3", name="AEW World Trios Championship", count="2",
                 sub="With Adam Page and Mike Bailey as Jet Set Rodeo, taped January 14, 2026 "
                     "&middot; lost March 4, 46 days by AEW's count &middot; with Mike Bailey and "
                     "M&iacute;stico, March 15, 2026 &middot; lost to The Dogs at an April 8 taping"),
            dict(ic="J", name="IWGP Junior Heavyweight Tag Team Championship", count="2",
                 sub="With KUSHIDA &middot; April 27 to June 4, 2023 &middot; October 14, 2024 to "
                     "January 4, 2025"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Five groups in five years. His longest partner is now his rival: "
              '<a class="opp-link" href="/wrestlers/mike-bailey/">Mike Bailey</a>.'),
        cards=[
            dict(era="NJPW &middot; 2022",
                 name="The DKC",
                 members="Kevin Knight, Clark Connors, Karl Fredericks, Alex Coughlin, others",
                 desc="The LA Dojo group he worked with on AEW Dark and NJPW Strong."),
            dict(era="NJPW &middot; 2022&ndash;2025",
                 name="Knight and KUSHIDA",
                 members="Kevin Knight, KUSHIDA",
                 desc="Two IWGP Junior Heavyweight Tag Team title reigns, ended at Wrestle Kingdom 19."),
            dict(era="AEW &middot; 2025&ndash;2026",
                 name="JetSpeed",
                 members="Kevin Knight, Mike Bailey",
                 desc="Lost tag title matches at All In and All Out 2025. Ended when Knight attacked "
                      "Bailey on May 27, 2026."),
            dict(era="AEW &middot; 2026",
                 name="Jet Set Rodeo",
                 members="Kevin Knight, Mike Bailey, Adam Page",
                 desc="AEW World Trios Champions from January to March 2026."),
            dict(era="AEW &middot; June 2026&ndash;",
                 name="Don Callis Family",
                 members="Kevin Knight, Kyle Fletcher, Jake Doyle, Brian Cage and others",
                 desc="Don Callis introduced him as the newest member on June 3, 2026. Doyle and Cage "
                      "were in his corner at All In."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two names. The second picked up a nickname.",
        cards=[
            dict(mono="JK", era="2019&ndash;2020", name="Jet Knight",
                 desc="His name on the West Coast independents before the LA Dojo."),
            dict(mono="KK", era="2020&ndash;present", name="Kevin Knight",
                 desc="The Dojo and NJPW name, kept in AEW."),
            dict(mono="TJ", era="AEW", name="The Jet",
                 desc="His billing on AEW cards, from the old Jet Knight name."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="The independents, the LA Dojo, Tokyo, and AEW.",
        rows=[
            dict(year="2019", title="Jet Knight",
                 desc="Debuts on the West Coast independents."),
            dict(year="2020", title="LA Dojo",
                 desc="Joins the Dojo in July and debuts for NJPW at Super J-Cup on December 12."),
            dict(year="2022", title="The DKC",
                 desc="Debuts on AEW Dark on May 10 and in Japan on November 20."),
            dict(year="2023", title="Junior Tag Champion",
                 desc="Wins the IWGP Junior Tag title with KUSHIDA on April 27, debuts in Impact and "
                      "CMLL, and loses the All Star Jr. USA final to Mike Bailey."),
            dict(year="2024", title="Second reign",
                 desc="Regains the Junior Tag title on October 14 and debuts for ROH."),
            dict(year="2025", title="AEW signing",
                 desc="Loses the title at Wrestle Kingdom 19, signs with AEW in March, forms JetSpeed, "
                      "and beats Darby Allin in the Continental Classic."),
            dict(year="2026", title="Gold and a turn",
                 desc="Two trios reigns, a world title match with MJF, the TNT title at Dynasty, the "
                      "turn on Bailey, and losses to Kenny Omega and Darby Allin."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Mike Bailey", slug="mike-bailey",
                 desc="Beat him in the 2023 All Star Jr. USA final, then teamed with him for two years. "
                      "Knight turned on him in May 2026 and beat him for the TNT title on June 3."),
            dict(name="Darby Allin",
                 desc="Knight beat him in the 2025 Continental Classic and turned on him at Double or "
                      "Nothing 2026. Allin took the TNT title from him at All In 2026 in a Falls Count "
                      "Anywhere match."),
            dict(name="Kenny Omega",
                 desc="Knight left him bloody on the July 22, 2026 Dynamite. Omega beat him for the "
                      "AEW World Championship at Redemption four days later."),
            dict(name="MJF",
                 desc="Beat Knight for the AEW World Championship on March 4, 2026 and cost Jet Set "
                      "Rodeo the trios titles that night."),
            dict(name="Catch 2/2",
                 desc="Francesco Akira and TJP. Knight and KUSHIDA took the Junior Tag title from them "
                      "in April 2023 and lost it back in June."),
            dict(name="Jon Moxley",
                 desc="Made Knight submit in the 2026 Continental Classic on November 25."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Recognition",
        lead="Little outside the ring is documented in the sources opened.",
        rows=[
            dict(when="2025", title="PWI 500", kind="Press",
                 desc="Listed in the 2025 PWI 500. The rank was not given in the source."),
            dict(when="2026", title="Dynasty interview", kind="Press",
                 desc="Spoke to Sports Illustrated about proving himself as TNT Champion."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="March 2026 snapshot",
             href="https://wiki.krisyotam.com/content/wikipedia_en_all_nopic_2026-03/Kevin_Knight"),
        dict(k="Sports Illustrated", v="Knight wins the vacant TNT title at Dynasty",
             href="https://www.si.com/fannation/wrestling/aew/kevin-knight-wins-the-vacant-tnt-championship-at-aew-dynasty"),
        dict(k="Wrestling Inc", v="Knight joins the Don Callis Family",
             href="https://www.wrestlinginc.com/2187196/kevin-knight-don-callis-family-retains-aew-tnt-title/"),
        dict(k="POST Wrestling", v="Darby Allin takes the TNT title at All In 2026",
             href="https://www.postwrestling.com/?p=140245"),
        dict(k="Wrestling Attitude", v="Continental Classic standings after November 26",
             href="https://www.wrestlingattitude.com/2026/11/continental-classic-2026-standings-collision-2.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/kevin-knight.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How is Kevin Knight doing in the 2026 Continental Classic?",
            a="He is <b>1-1 with 3 points</b> in the Gold League. He beat Tommaso Ciampa on November 21 "
              "and lost to Jon Moxley by submission on November 25. All six Gold League entrants had "
              "3 points after the November 26 Collision.",
            q_ld="How is Kevin Knight doing in the 2026 AEW Continental Classic?",
            a_ld="As of November 30, 2026, Kevin Knight is 1-1 with 3 points in the Continental Classic "
                 "Gold League, after beating Tommaso Ciampa and losing to Jon Moxley."),
        dict(
            q="Is Kevin Knight still TNT Champion?",
            a="No. He won the vacant title at Dynasty on April 12, 2026 and lost it to Darby Allin in a "
              "Falls Count Anywhere match at <b>All In on August 30, 2026</b>.",
            q_ld="Is Kevin Knight still AEW TNT Champion?",
            a_ld="No. Kevin Knight won the vacant AEW TNT Championship at Dynasty on April 12, 2026 and "
                 "lost it to Darby Allin at All In on August 30, 2026."),
        dict(
            q="Why did Kevin Knight turn on Mike Bailey?",
            a="He turned on Darby Allin at Double or Nothing on May 24, 2026, then attacked Bailey on the "
              "May 27 Dynamite and explained the turn on that show. On "
              "June 3 Don Callis introduced him as the newest member of the Don Callis Family, and he "
              "beat Bailey for the TNT title after Callis interfered.",
            q_ld="When did Kevin Knight turn on Mike Bailey?",
            a_ld="Kevin Knight attacked Mike Bailey on AEW Dynamite on May 27, 2026, ending JetSpeed. He "
                 "joined the Don Callis Family on June 3, 2026."),
        dict(
            q="Is Kevin Knight in the Don Callis Family?",
            a="Yes. He joined on June 3, 2026, held the TNT title for the group until All In, teamed with "
              "Kyle Fletcher at WrestleDream, and was on the Family's winning Blood and Guts team on "
              "November 4. No later change was found.",
            q_ld="Is Kevin Knight a member of the Don Callis Family?",
            a_ld="Yes. Kevin Knight joined the Don Callis Family in AEW on June 3, 2026."),
        dict(
            q="How many trios titles has Kevin Knight won?",
            a="<b>Two</b>, both in 2026. The first with Adam Page and Mike Bailey as Jet Set Rodeo, the "
              "second with Bailey and M&iacute;stico at Revolution on March 15.",
            q_ld="How many times has Kevin Knight won the AEW World Trios Championship?",
            a_ld="Kevin Knight has won the AEW World Trios Championship twice, both in 2026: with Adam "
                 "Page and Mike Bailey, and with Mike Bailey and Mistico."),
        dict(
            q="Has Kevin Knight challenged for the AEW World Championship?",
            a="Twice. He lost to MJF on March 4, 2026 and to Kenny Omega in the main event of "
              "Redemption in Montreal on July 26, 2026.",
            q_ld="Has Kevin Knight challenged for the AEW World Championship?",
            a_ld="Yes. Kevin Knight lost AEW World Championship matches to MJF on March 4, 2026 and to "
                 "Kenny Omega at Redemption on July 26, 2026."),
        dict(
            q="Where did Kevin Knight train?",
            a="At New Japan's LA Dojo, which he joined as a Young Lion in July 2020. Before that he "
              "wrestled as Jet Knight on the West Coast independents.",
            q_ld="Where did Kevin Knight train as a wrestler?",
            a_ld="Kevin Knight trained at New Japan Pro-Wrestling's LA Dojo, joining as a Young Lion in "
                 "July 2020."),
        dict(
            q="What titles did Kevin Knight win in NJPW?",
            a="The IWGP Junior Heavyweight Tag Team Championship, twice, with KUSHIDA: in April 2023 and "
              "in October 2024.",
            q_ld="What titles did Kevin Knight win in New Japan Pro-Wrestling?",
            a_ld="Kevin Knight won the IWGP Junior Heavyweight Tag Team Championship twice with KUSHIDA, "
                 "in 2023 and 2024."),
        dict(
            q="What is Kevin Knight's finisher?",
            a="The <b>UFO Splash</b>. It won him the TNT title at Dynasty 2026.",
            q_ld="What is Kevin Knight's finishing move?",
            a_ld="Kevin Knight's finisher is the UFO Splash, which he used to win the AEW TNT "
                 "Championship at Dynasty 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Born", value="January 1, 1997", sub="Atlanta, Georgia &middot; age 29"),
        dict(label="Billed from", value="Atlanta, Georgia"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, billed"),
        dict(label="Weight", value="211 lb", sub="96 kg &middot; an older listing says 200 lb"),
        dict(label="Trained at", value="NJPW LA Dojo", sub="from July 2020"),
        dict(label="Debut", value="2019", sub="as Jet Knight &middot; sources give May or August 2"),
        dict(label="NJPW debut", value="December 12, 2020", sub="Super J-Cup"),
        dict(label="AEW signing", value="March 29, 2025", sub="after a loss to Jay White"),
        dict(label="Last match", value="November 25, 2026", sub="L, Jon Moxley, Continental Classic"),
        dict(label="Finisher", value="UFO Splash"),
        dict(label="Faction", value="Don Callis Family", sub="since June 3, 2026 &middot; confirmed November 4"),
        dict(label="Also known as", value="Jet Knight &middot; The Jet"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1997-01-01",
    bornplace="Atlanta, Georgia, USA",
    nationality="United States",
    height_cm=183,
    weight_kg=96,
    ld=dict(
        alternateName=["Jet Knight", "The Jet"],
        award=["AEW TNT Championship (1 reign, 2026)",
               "AEW World Trios Championship (2 reigns, 2026)",
               "IWGP Junior Heavyweight Tag Team Championship (2 reigns, with KUSHIDA)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "New Japan Pro-Wrestling"],
        description="Kevin Knight is an American professional wrestler from Atlanta, Georgia, signed "
                    "to All Elite Wrestling. A graduate of the NJPW LA Dojo, he is a two-time IWGP "
                    "Junior Heavyweight Tag Team Champion with KUSHIDA, a two-time AEW World Trios "
                    "Champion, and a former AEW TNT Champion.",
        sameAs=["https://wikiwand.com/en/Kevin_Knight_(wrestler)"],
    ),
)
