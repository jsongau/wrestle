# -*- coding: utf-8 -*-
"""Roxanne Perez - dossier data.

Compiled November 9, 2026, FROM data/roxanne-perez.md (every claim is sourced
there). New page: there was no old page to harvest. Status was searched, not
recalled: as of 2026-11-09 she is on Raw as a member of The Judgment Day with no
championship. Her most recent documented match is a WWE Women's Championship
loss to Chelsea Green on SmackDown, October 23, 2026 (Wrestling Inc). No Crown
Jewel (November 7, 2026) match or result involving her was found.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings for her matches.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No weight: Wikipedia lists none and the WWE.com profile was not opened.
  * No world_titles in the identity bar. The ROH Women's World Championship is
    her only title with "World" in the name; NXT titles are not counted as world
    titles on this site (same rule as the Lyra Valkyria page). Printing "1x
    WORLD" next to two NXT reigns would mislead, so the bar leaves it out.
  * No career win-loss total. SEScoops, citing Cagematch, gives 4 wins in 25
    matches for 2026 only; undated and unverified, so it is not printed.
  * Money in the Bank 2026 and Queen of the Ring 2025/2026 have no record rows:
    no opened source gave an exact date. They appear in prose.
  * Slot 10 is "feats" (records she holds), not "mma".
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- ROH (as Rok-C)
    dict(result="W", date="2021-09-12", promo="ROH", landmark=True,
         event="Death Before Dishonor XVIII, Philadelphia", opponent="Miranda Alize",
         stip="Tournament final, 18:13. Inaugural champion at 19",
         title="ROH Women's World Championship"),
    dict(result="W", date="2021-12-11", promo="ROH",
         event="Final Battle", opponent="Willow Nightingale",
         stip="Singles. Title retained", title="ROH Women's World Championship"),
    dict(result="L", date="2022-01-13", promo="ROH",
         event="Impact! (air date)", opponent="Deonna Purrazzo",
         stip="Title vs. title with Purrazzo's AAA Reina de Reinas belt. Ended a 123-day reign",
         title="ROH Women's World Championship"),
    # ---- NXT
    dict(result="W", date="2022-04-15", promo="NXT", landmark=True,
         event="NXT Level Up", opponent="Sloane Jacobs",
         stip="Singles. WWE debut", title=""),
    dict(result="W", date="2022-04-19", promo="NXT",
         event="NXT", opponent="Jacy Jayne",
         stip="Singles. NXT television debut", title=""),
    dict(result="W", date="2022-06-07", promo="NXT", landmark=True,
         event="NXT", opponent="Tiffany Stratton",
         stip="Tournament final. Earned a title-shot contract",
         title="NXT Women's Breakout Tournament"),
    dict(result="W", date="2022-07-05", promo="NXT", type="tag", landmark=True,
         event="The Great American Bash", opponent="Toxic Attraction (Gigi Dolin & Jacy Jayne)",
         stip="Tag, with Cora Jade", title="NXT Women's Tag Team Championship"),
    dict(result="L", date="2022-08-16", promo="NXT",
         event="Heatwave", opponent="Cora Jade",
         stip="Singles, after Jade's turn", title=""),
    dict(result="W", date="2022-10-22", promo="NXT",
         event="Halloween Havoc", opponent="Cora Jade",
         stip="Weapons Wild match", title=""),
    dict(result="W", date="2022-12-10", promo="NXT", type="tag", landmark=True,
         event="Deadline", opponent="The Iron Survivor field",
         stip="First Women's Iron Survivor Challenge", title="Women's Iron Survivor Challenge"),
    dict(result="W", date="2022-12-13", promo="NXT", landmark=True,
         event="NXT", opponent="Mandy Rose",
         stip="Breakout contract match. Ended Rose's 413-day reign",
         title="NXT Women's Championship"),
    dict(result="L", date="2023-04-01", promo="NXT", type="tag",
         event="Stand & Deliver", opponent="The ladder match field",
         stip="Ladder match. Indi Hartwell won the title; ended a 109-day reign",
         title="NXT Women's Championship"),
    dict(result="L", date="2024-02-04", promo="NXT", type="tag",
         event="Vengeance Day", opponent="Lyra Valkyria & Lola Vice",
         stip="Became a triple threat when Vice cashed in her Breakout contract",
         title="NXT Women's Championship"),
    dict(result="W", date="2024-04-06", promo="NXT", landmark=True,
         event="Stand & Deliver", opponent="Lyra Valkyria",
         stip="Singles. Won by submission; second reign", title="NXT Women's Championship"),
    dict(result="W", date="2024-06-09", promo="NXT",
         event="Battleground", opponent="Jordynne Grace",
         stip="Singles. Retained with help", title="NXT Women's Championship"),
    dict(result="W", date="2024-07-07", promo="NXT",
         event="Heatwave", opponent="Lola Vice",
         stip="Singles. Retained", title="NXT Women's Championship"),
    dict(result="W", date="2024-09-01", promo="NXT",
         event="No Mercy", opponent="Jaida Parker",
         stip="Singles. Retained", title="NXT Women's Championship"),
    dict(result="W", date="2024-10-01", promo="NXT",
         event="NXT, CW premiere", opponent="Giulia",
         stip="Singles. Retained", title="NXT Women's Championship"),
    dict(result="L", date="2025-01-07", promo="NXT", landmark=True,
         event="New Year's Evil", opponent="Giulia",
         stip="Singles. Ended a 276-day reign", title="NXT Women's Championship"),
    # ---- WWE main roster
    dict(result="L", date="2025-02-01", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2025 Rumble field",
         stip="Entered No. 3, lasted 1:07:45, a women's Rumble record. Runner-up; Charlotte Flair eliminated her last",
         title=""),
    dict(result="W", date="2025-02-17", promo="WWE",
         event="Raw", opponent="Raquel Rodriguez",
         stip="Elimination Chamber qualifier", title=""),
    dict(result="L", date="2025-03-01", promo="WWE", type="tag",
         event="Elimination Chamber, Toronto", opponent="The Chamber field",
         stip="Eliminated by Alexa Bliss. Bianca Belair won", title=""),
    dict(result="W", date="2025-05-19", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Becky Lynch & Natalya",
         stip="Triple threat Money in the Bank qualifier, the night she joined Raw", title=""),
    dict(result="L", date="2025-06-07", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The ladder match field",
         stip="Ladder match. Naomi won", title=""),
    dict(result="W", date="2025-07-13", promo="WWE", type="tag", landmark=True,
         event="Evolution", opponent="Flair & Bliss, Asuka & Kairi Sane, Sol Ruca & Zaria",
         stip="Fatal four-way tag, with Raquel Rodriguez. Rodriguez chokeslammed Ruca for the pin",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-08-02", promo="WWE", type="tag", landmark=True,
         event="SummerSlam Night 1", opponent="Charlotte Flair & Alexa Bliss",
         stip="Tag, with Raquel Rodriguez. Ended a 33-day reign",
         title="WWE Women's Tag Team Championship"),
    # ---- 2026
    dict(result="W", date="2026-09-11", promo="AAA", type="tag", landmark=True,
         event="Triplemania 34 Night 1, Las Vegas", opponent="Natalya, La Hiedra & Faby Apache",
         stip="Four-way. Pinned La Hiedra to become No. 1 contender",
         title="AAA Reina de Reinas Championship"),
    dict(result="W", date="2026-09-21", promo="WWE", type="tag",
         event="Raw", opponent="La Catalina & Iyo Sky",
         stip="Triple threat Money in the Bank qualifier", title=""),
    dict(result="L", date="2026-09-26", promo="AAA",
         event="Worlds Collide, Chicago (taping)", opponent="La Catalina",
         stip="Singles. La Catalina dodged Pop Rox and pinned her",
         title="AAA Reina de Reinas Championship"),
    dict(result="W", date="2026-10-12", promo="WWE",
         event="Raw", opponent="Chelsea Green",
         stip="Non-title. Liv Morgan and Raquel Rodriguez at ringside", title=""),
    dict(result="L", date="2026-10-23", promo="WWE", landmark=True,
         event="SmackDown", opponent="Chelsea Green",
         stip="Green reversed Pop Rox into the Unprettier. Most recent documented match",
         title="WWE Women's Championship"),
]

DATA = dict(
    slug="roxanne-perez",
    name="Roxanne Perez",
    realname="Carla Gonzalez",
    epithet="The Prodigy",
    hook="Record, Titles & Rok-C",
    art="roxanne-perez",

    meta_desc=("Roxanne Perez: inaugural ROH Women's World Champion as Rok-C, two-time NXT "
               "Women's Champion, 2025 Royal Rumble record holder and Judgment Day member. "
               "Full sourced record, titles and 2026 status."),
    og_desc=("The Prodigy: ROH champion at 19, two NXT Women's titles, 67 minutes in the 2025 "
             "Rumble, and The Judgment Day on Raw."),
    tw_desc="Roxanne Perez: ROH champ at 19, 2x NXT Women's Champion, Judgment Day. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2018",
    height_imp="5&#8242;1&#8243;",
    weight_lb="",
    vitals_tagline="The Prodigy",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Superstar Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/roxanne-perez"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Roxanne_Perez"),
        dict(ic="2K", title="WWE 2K", sub="Playable in 2K23 through 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Rok-C &middot; ROH champion at 19 &middot; two-time NXT Women's Champion &middot; The Judgment Day",
    hero_tag="Laredo, Texas &middot; <em>trained at Booker T's Reality of Wrestling &middot; "
             "ROH 2021&ndash;2022, NXT 2022&ndash;2025, Raw 2025&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw, The Judgment Day, no championship",
    now_tail=(" &middot; lost a WWE Women's Championship match to Chelsea Green on the "
              "October 23, 2026 SmackDown"),
    hstats=[
        dict(value="2",    x=True,  label="NXT Women's Titles"),
        dict(value="276",  x=False, label="Day NXT Title Reign"),
        dict(value="67",   x=False, label="Rumble Minutes, 2025"),
        dict(value="19",   x=False, label="Age as ROH Champion"),
    ],
    ghost_link="From Booker T's school to the longest women's Royal Rumble run",
    vlabel="Est. 2018 &middot; Laredo, Texas",
    mono="RP",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Roxanne Perez</b> was born Carla Gonzalez in Laredo, Texas, on November 5, 2001. She "
        "started training at 13 with the Laredo Wrestling Alliance and moved to Booker T's "
        "Reality of Wrestling school at 16. She debuted there in December 2018 as Rok-C, a name "
        "built from The Rock and Carla. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">19</span>'
        '<span class="pull-cap">her age when she became the first ROH Women\'s World Champion</span></span>'
        "Ring of Honor brought her in during 2021. She won its Women's World Championship "
        "tournament on September 12, 2021, beating Miranda Alize in the final at Death Before "
        "Dishonor XVIII in Philadelphia. That made her the inaugural champion and the youngest "
        "woman to hold an ROH title. Deonna Purrazzo took the belt on Impact! in January 2022.",

        "WWE signed her that spring and renamed her Roxanne Perez. She won the first NXT Women's "
        "Breakout Tournament on June 7, 2022 over Tiffany Stratton. A month later she and Cora "
        "Jade won the NXT Women's Tag Team Championship from Toxic Attraction. Jade turned on her "
        "within weeks, and the titles were vacated. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">413</span>'
        '<span class="pull-cap">days of Mandy Rose\'s reign, ended by Perez on December 13, 2022</span></span>'
        "Perez won the first Women's Iron Survivor Challenge on December 10, 2022. Three days "
        "later she used her Breakout contract to beat Mandy Rose for the NXT Women's "
        "Championship. Indi Hartwell won it from her in a ladder match at Stand &amp; Deliver "
        "2023, 109 days later.",

        "Two facts get mixed up. Her first ROH run was as Rok-C, not under her WWE name, so ROH "
        "records list Rok-C. And her two NXT Women's Championships are developmental titles. "
        "This page does not count them as world titles, which is why the identity bar shows no "
        "world-title figure. Her one title with World in its name is the ROH Women's World "
        "Championship.",

        "The second NXT reign was the long one. She submitted Lyra Valkyria at Stand &amp; "
        "Deliver on April 6, 2024 and held the title 276 days. She beat Jordynne Grace, Lola "
        "Vice, Jaida Parker and Giulia along the way before Giulia beat her at New Year's Evil on "
        "January 7, 2025. By then she was billed as The Prodigy. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1:07:45</span>'
        '<span class="pull-cap">her time in the 2025 Royal Rumble, a women\'s record</span></span>'
        "Three weeks later she entered the 2025 Royal Rumble at No. 3 and lasted 1:07:45, a "
        "women's Rumble record. Charlotte Flair eliminated her last.",

        "Raw made her a full roster member on May 19, 2025. On June 30 she joined The Judgment "
        "Day and replaced the injured Liv Morgan as WWE Women's Tag Team Champion alongside "
        "Raquel Rodriguez. They retained in a four-way at Evolution and lost the belts to "
        "Charlotte Flair and Alexa Bliss at SummerSlam, 33 days after she was named champion.",

        "Her 2026 started with surgery to remove a benign mass from her back. She returned on "
        "March 30. A week later a backstage collision with Liv Morgan put both women in "
        "concussion protocol. In September she won a four-way at Triplemania 34 to earn an AAA "
        "Reina de Reinas title shot and lost it to La Catalina at Worlds Collide. She qualified "
        "for Money in the Bank, which Tiffany Stratton won. As of November 9, 2026 she is on Raw "
        "with The Judgment Day. Her most recent documented match was a WWE Women's Championship "
        "loss to Chelsea Green on the October 23 SmackDown.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["ROH", "NXT", "WWE", "AAA"],
        promo_labels={"ROH": "ROH", "NXT": "NXT", "WWE": "WWE", "AAA": "AAA x WWE"},
        stats=[
            ("2&times;", "NXT Women's titles"),
            ("1&times;", "ROH Women's World title"),
            ("1&times;", "WWE Women's tag title"),
            ("1&times;", "NXT Women's tag title"),
            ("276",      "Day NXT reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from the 2021 ROH tournament final to "
              "an October 23, 2026 title match on SmackDown. It is a documented subset, not a "
              "career count, and no win&ndash;loss total is printed because none was verified. "
              "Money in the Bank 2026 and both Queen of the Ring runs are left out because no "
              "source gave an exact date. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5",   "Championship reigns in ROH and WWE"),
            ("276", "Longest reign (days)"),
            ("3",   "Promotions with gold"),
            ("2",   "Inaugural NXT events won"),
        ],
        lead="Gold in ROH, NXT and on Raw, plus two NXT tournament wins in her first year with WWE.",
        rows=[
            dict(ic="N", name="NXT Women's Championship", count="2",
                 sub="December 13, 2022, beat Mandy Rose with her Breakout contract &middot; lost "
                     "in the Stand &amp; Deliver ladder match won by Indi Hartwell, April 1, 2023, "
                     "<b>109 days</b> &middot; April 6, 2024, submitted Lyra Valkyria at Stand "
                     "&amp; Deliver &middot; lost to Giulia at New Year's Evil, January 7, 2025, "
                     "<b>276 days</b>. The youngest two-time holder"),
            dict(ic="R", name="ROH Women's World Championship", count="1",
                 sub="As Rok-C. Inaugural champion: won the tournament final over Miranda Alize, "
                     "September 12, 2021 &middot; beat Willow Nightingale at Final Battle &middot; "
                     "lost to Deonna Purrazzo on Impact!, aired January 13, 2022, 123 days"),
            dict(ic="TT", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Raquel Rodriguez &middot; named to replace the injured Liv Morgan on "
                     "Raw, June 30, 2025 &middot; retained at Evolution &middot; lost to Charlotte "
                     "Flair and Alexa Bliss at SummerSlam, August 2, 2025, <b>33 days</b>"),
            dict(ic="NT", name="NXT Women's Tag Team Championship", count="1",
                 sub="With Cora Jade &middot; beat Toxic Attraction at The Great American Bash, "
                     "July 5, 2022 &middot; vacated in late July 2022 after Jade turned on her"),
            dict(ic="&#9733;", name="NXT Women's Breakout Tournament", count="1",
                 sub="The first one, 2022. Beat Tiffany Stratton in the final on June 7"),
            dict(ic="&#9733;", name="Women's Iron Survivor Challenge", count="1",
                 sub="The first one, NXT Deadline, December 10, 2022"),
            dict(ic="I", name="Independent titles", count="4",
                 sub="ROW Diamonds Division, Sabotage War of the Genders, New Texas Pro Women's "
                     "and RWR Vixens championships"),
            dict(ic="A", name="Awards", count="",
                 sub="ROH 2021 Female Wrestler of the Year and Best New Star &middot; ESPN Women's "
                     "Wrestler of the Year 2024, tied with Toni Storm &middot; PWI Women's 250 No. "
                     "11 in 2024 &middot; one Slammy and one NXT Year-End Award"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="One stable and two tag partners, one of whom turned on her.",
        cards=[
            dict(era="Raw &middot; 2025&ndash;present",
                 name="The Judgment Day",
                 members="Liv Morgan, Raquel Rodriguez, Roxanne Perez and the men's side",
                 desc="She joined on Raw on June 30, 2025, the same night WWE named her Women's "
                      "Tag Team Champion in Liv Morgan's place. In October 2026 Morgan and "
                      "Rodriguez were at ringside for both of her matches with Chelsea Green. "
                      'See <a href="/factions/judgment-day/">The Judgment Day</a>.'),
            dict(era="Raw &middot; 2025",
                 name="Perez &amp; Raquel Rodriguez",
                 members="Roxanne Perez, Raquel Rodriguez",
                 desc="WWE Women's Tag Team Champions for 33 days. They beat three teams at "
                      "Evolution and lost to Charlotte Flair and Alexa Bliss at SummerSlam."),
            dict(era="NXT &middot; 2022",
                 name="Perez &amp; Cora Jade",
                 members="Roxanne Perez, Cora Jade",
                 desc="NXT Women's Tag Team Champions from July 5, 2022. Jade turned on Perez "
                      "weeks later, and the titles were vacated."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two names. The second one has worn both sides of the crowd.",
        cards=[
            dict(mono="RC", era="2018&ndash;2022", name="Rok-C",
                 desc="The Rock plus Carla. She debuted under it for Reality of Wrestling and "
                      "won the ROH Women's World Championship with it at 19."),
            dict(mono="RX", era="NXT &middot; 2022", name="Roxanne Perez",
                 desc="The WWE name from April 2022. The Breakout winner, Cora Jade's partner "
                      "and then Jade's target."),
            dict(mono="PR", era="NXT and Raw", name="The Prodigy",
                 desc="Billed as The Prodigy since developmental. Her heel work draws on Eddie "
                      "Guerrero, CM Punk, Alexa Bliss and AJ Lee. The finisher is Pop Rox, a "
                      "sunset flip powerbomb."),
            dict(mono="JD", era="Raw &middot; 2025&ndash;present", name="Judgment Day",
                 desc="The Raw version: a stable member who arrived with a championship and "
                      "spent 2026 chasing singles gold."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Laredo, Booker T's school, ROH, NXT, Raw.",
        rows=[
            dict(year="2014&ndash;18", title="Training",
                 desc="Starts at 13 with the Laredo Wrestling Alliance and joins Booker T's "
                      "Reality of Wrestling school at 16."),
            dict(year="2018", title="Debut as Rok-C",
                 desc="Debuts for Reality of Wrestling in December."),
            dict(year="2021", title="ROH Women's World Champion",
                 desc="Debuts in ROH in April and wins the title tournament final over Miranda "
                      "Alize on September 12. Named ROH's Female Wrestler of the Year."),
            dict(year="2022", title="NXT arrival",
                 desc="Loses the ROH title to Deonna Purrazzo in January, signs with WWE, wins "
                      "the Breakout Tournament and the tag titles with Cora Jade, then the Iron "
                      "Survivor Challenge and the NXT Women's Championship in December."),
            dict(year="2023", title="First Rumble, first title loss",
                 desc="Makes her Royal Rumble debut and loses the NXT title in the Stand &amp; "
                      "Deliver ladder match won by Indi Hartwell."),
            dict(year="2024", title="Second NXT reign",
                 desc="Beats Lyra Valkyria at Stand &amp; Deliver on April 6 and defends through "
                      "the NXT CW premiere. ESPN names her Women's Wrestler of the Year."),
            dict(year="2025", title="Rumble record, Raw, Judgment Day",
                 desc="Loses the NXT title to Giulia, lasts 1:07:45 in the Rumble, joins Raw on "
                      "May 19 and The Judgment Day on June 30, and holds the WWE Women's Tag "
                      "titles until SummerSlam."),
            dict(year="2026", title="Surgery, AAA and title shots",
                 desc="Has a benign mass removed, returns March 30, earns and loses an AAA Reina "
                      "de Reinas shot in September, and loses to Chelsea Green for the WWE "
                      "Women's Championship on October 23."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents her record keeps returning to.",
        cards=[
            dict(name="Cora Jade",
                 desc="Tag champions together in July 2022 until Jade turned on her. Jade won at "
                      "Heatwave, and Perez won the Weapons Wild rematch at Halloween Havoc."),
            dict(name="Lyra Valkyria",
                 desc="Valkyria beat her at Vengeance Day 2024. Perez submitted her for the title "
                      "at Stand &amp; Deliver two months later, then retained against her and "
                      "Tatum Paxley at Spring Breakin'."),
            dict(name="Giulia",
                 desc="Perez retained against her at the NXT CW premiere in October 2024. Giulia "
                      "took the title at New Year's Evil, and Perez fell short again in a "
                      "Vengeance Day 2025 four-way."),
            dict(name="Mandy Rose",
                 desc="Perez ended Rose's 413-day NXT Women's Championship reign on December 13, "
                      "2022 with her Breakout contract."),
            dict(name="Charlotte Flair",
                 desc="Flair eliminated her last in the 2025 Royal Rumble after 67 minutes, then "
                      "took the Women's Tag titles from her with Alexa Bliss at SummerSlam 2025."),
            dict(name="Chelsea Green",
                 desc="Perez pinned the WWE Women's Champion in a non-title match on Raw on "
                      "October 12, 2026. Green retained against her on SmackDown 11 days later."),
            dict(name="La Catalina",
                 desc="Perez earned a shot at La Catalina's AAA Reina de Reinas title at "
                      "Triplemania 34 and lost at Worlds Collide, then attacked her after the bell."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Her media credits so far are video games.",
        rows=[
            dict(when="2023", title="WWE 2K23", kind="Game",
                 desc="Her video game debut."),
            dict(when="2024&ndash;26", title="WWE 2K24, 2K25 and 2K26", kind="Game",
                 desc="Playable in every edition since."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records she set, each sourced in the research file.",
        stats=[
            ("1:07:45", "Women's Rumble record"),
            ("19", "Age as ROH champion"),
            ("2", "NXT Women's titles"),
            ("1st", "Breakout winner"),
        ],
        rows=[
            dict(name="Longest women's Royal Rumble run",
                 sub="1 hour, 7 minutes, 45 seconds from the No. 3 spot in 2025. She finished "
                     "runner-up to Charlotte Flair."),
            dict(name="Youngest woman to hold an ROH title",
                 sub="19 when she won the inaugural ROH Women's World Championship on September "
                     "12, 2021."),
            dict(name="Youngest two-time NXT Women's Champion",
                 sub="Reigns of 109 days (2022-2023) and 276 days (2024-2025)."),
            dict(name="First NXT Women's Breakout Tournament winner",
                 sub="Beat Tiffany Stratton in the 2022 final."),
            dict(name="First Women's Iron Survivor Challenge winner",
                 sub="NXT Deadline, December 10, 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/roxanne-perez"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Roxanne_Perez"),
        dict(k="F4W", v="Rok-C wins the ROH Women's title, 2021",
             href="https://www.f4wonline.com/ring-honor/rok-c-wins-roh-womens-title-death-dishonor-353221"),
        dict(k="Fightful", v="NXT Women's title win over Mandy Rose",
             href="https://www.fightful.com/?p=115641"),
        dict(k="Fightful", v="Replaces Liv Morgan as tag champion, June 30, 2025",
             href="https://www.fightful.com/wrestling/roxanne-perez-replaces-liv-morgan-one-half-wwe-women-s-tag-team-champions-wwe-evolution-match"),
        dict(k="Wrestling Inc", v="SmackDown, October 23, 2026: Green vs. Perez",
             href="https://www.wrestlinginc.com/2296073/wwe-smackdown-chelsea-green-roxanne-perez-womens-title-judgment-day/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/roxanne-perez.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Roxanne Perez still in WWE in 2026?",
            a="Yes. As of November 9, 2026 she is on Raw as a member of The Judgment Day, with no "
              "championship. She had surgery to remove a benign mass from her back early in the "
              "year and returned on March 30. Her most recent documented match was a loss to "
              "Chelsea Green for the WWE Women's Championship on SmackDown on <b>October 23, "
              "2026</b>.",
            q_ld="Is Roxanne Perez still in WWE in 2026?",
            a_ld="Yes. As of November 9, 2026, Roxanne Perez is on WWE Raw as a member of The "
                 "Judgment Day. She returned on March 30, 2026 after surgery to remove a benign "
                 "mass and lost a WWE Women's Championship match to Chelsea Green on the October "
                 "23, 2026 episode of SmackDown."),
        dict(
            q="How many times was Roxanne Perez NXT Women's Champion?",
            a="Twice. She beat Mandy Rose on December 13, 2022 and lost the title in the Stand "
              "&amp; Deliver ladder match won by Indi Hartwell on April 1, 2023, after 109 days. "
              "She won it again from Lyra Valkyria at Stand &amp; Deliver on April 6, 2024 and "
              "held it <b>276 days</b> until Giulia beat her on January 7, 2025.",
            q_ld="How many times was Roxanne Perez NXT Women's Champion?",
            a_ld="Roxanne Perez was NXT Women's Champion twice: 109 days from December 13, 2022 to "
                 "April 1, 2023, and 276 days from April 6, 2024 to January 7, 2025. She is the "
                 "youngest two-time NXT Women's Champion."),
        dict(
            q="Is Roxanne Perez the same person as Rok-C?",
            a="Yes. She wrestled as <b>Rok-C</b> from her 2018 debut until WWE renamed her in "
              "April 2022. The name comes from The Rock and her real first name, Carla. As Rok-C "
              "she became the first ROH Women's World Champion in 2021.",
            q_ld="Is Roxanne Perez the same person as Rok-C?",
            a_ld="Yes. Roxanne Perez wrestled as Rok-C from 2018 until April 2022, including her "
                 "run as the inaugural ROH Women's World Champion. The name combines The Rock and "
                 "her real name, Carla."),
        dict(
            q="When did Rok-C win the ROH Women's World Championship?",
            a="On September 12, 2021 at Death Before Dishonor XVIII in Philadelphia. She beat "
              "Miranda Alize in the tournament final after wins over Sumie Sakai, Quinn McKay "
              "and Angelina Love. She was 19. Deonna Purrazzo took the title from her on Impact! "
              "in January 2022.",
            q_ld="When did Rok-C win the ROH Women's World Championship?",
            a_ld="Rok-C, now Roxanne Perez, won the ROH Women's World Championship tournament on "
                 "September 12, 2021 at Death Before Dishonor XVIII, beating Miranda Alize in the "
                 "final to become the inaugural champion at age 19."),
        dict(
            q="How long did Roxanne Perez last in the 2025 Royal Rumble?",
            a="<b>1 hour, 7 minutes and 45 seconds</b>, a record for the women's Royal Rumble. She "
              "entered at No. 3 and finished runner-up. Charlotte Flair eliminated her last and "
              "won the match.",
            q_ld="How long did Roxanne Perez last in the 2025 Royal Rumble?",
            a_ld="Roxanne Perez lasted 1 hour, 7 minutes and 45 seconds in the 2025 women's Royal "
                 "Rumble, a record for the women's match. She entered at number 3 and was "
                 "eliminated last by the winner, Charlotte Flair."),
        dict(
            q="When did Roxanne Perez join The Judgment Day?",
            a="On Raw on June 30, 2025. The same night, Adam Pearce and Nick Aldis named her "
              "WWE Women's Tag Team Champion with Raquel Rodriguez in place of the injured Liv "
              "Morgan. She had joined the Raw roster on May 19, 2025.",
            q_ld="When did Roxanne Perez join The Judgment Day?",
            a_ld="Roxanne Perez joined The Judgment Day on WWE Raw on June 30, 2025, the same "
                 "night she replaced the injured Liv Morgan as WWE Women's Tag Team Champion "
                 "alongside Raquel Rodriguez."),
        dict(
            q="Did Roxanne Perez hold the WWE Women's Tag Team Championship?",
            a="Yes, once, with Raquel Rodriguez. WWE recognized her as champion on June 30, 2025. "
              "They retained in a four-way at Evolution on July 13 and lost to Charlotte Flair "
              "and Alexa Bliss at SummerSlam on August 2, 2025, after <b>33 days</b>.",
            q_ld="Did Roxanne Perez hold the WWE Women's Tag Team Championship?",
            a_ld="Yes. Roxanne Perez held the WWE Women's Tag Team Championship once, with Raquel "
                 "Rodriguez, from June 30 to August 2, 2025, losing it to Charlotte Flair and "
                 "Alexa Bliss at SummerSlam."),
        dict(
            q="Who did Roxanne Perez team with in NXT?",
            a="Cora Jade. They won the NXT Women's Tag Team Championship from Toxic Attraction at "
              "The Great American Bash on July 5, 2022. Jade turned on Perez weeks later and the "
              "titles were vacated. They feuded through Heatwave and Halloween Havoc.",
            q_ld="Who did Roxanne Perez team with in NXT?",
            a_ld="Roxanne Perez teamed with Cora Jade in NXT, winning the NXT Women's Tag Team "
                 "Championship from Toxic Attraction on July 5, 2022. Jade later turned on her and "
                 "the titles were vacated."),
        dict(
            q="Why is Roxanne Perez called The Prodigy?",
            a="It is her billing name, used since her NXT days. She signed with WWE at 20 after "
              "winning an ROH world title at 19, and she won the Breakout Tournament, the NXT "
              "tag titles and the NXT Women's Championship in her first year.",
            q_ld="Why is Roxanne Perez called The Prodigy?",
            a_ld="The Prodigy is Roxanne Perez's billed nickname, used since her NXT run. She won "
                 "the ROH Women's World Championship at 19 and the NXT Women's Championship in her "
                 "first year with WWE."),
        dict(
            q="Who trained Roxanne Perez?",
            a="She started at 13 with the Laredo Wrestling Alliance in her hometown and moved to "
              "<b>Booker T's</b> Reality of Wrestling school at 16. She debuted for Reality of "
              "Wrestling in December 2018.",
            q_ld="Who trained Roxanne Perez?",
            a_ld="Roxanne Perez trained with the Laredo Wrestling Alliance from age 13 and at "
                 "Booker T's Reality of Wrestling school from age 16, debuting for Reality of "
                 "Wrestling in December 2018."),
        dict(
            q="What is Roxanne Perez's finisher?",
            a="<b>Pop Rox</b>, a sunset flip powerbomb. Chelsea Green reversed it into the "
              "Unprettier to beat her on October 23, 2026, and La Catalina dodged it to beat her "
              "at Worlds Collide.",
            q_ld="What is Roxanne Perez's finisher?",
            a_ld="Roxanne Perez's finisher is Pop Rox, a sunset flip powerbomb."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Carla Gonzalez"),
        dict(label="Born", value="November 5, 2001", sub="Laredo, Texas &middot; age 25"),
        dict(label="Billed from", value="Laredo, Texas"),
        dict(label="Height", value="5&#8242;1&#8243;", sub="155 cm &middot; billed"),
        dict(label="Trained", value="Booker T's Reality of Wrestling",
             sub="and the Laredo Wrestling Alliance"),
        dict(label="Debut", value="December 2018", sub="Reality of Wrestling, as Rok-C"),
        dict(label="WWE debut", value="April 15, 2022", sub="NXT Level Up, beat Sloane Jacobs"),
        dict(label="Last match", value="October 23, 2026",
             sub="L to Chelsea Green, WWE Women's Championship, SmackDown"),
        dict(label="Finisher", value="Pop Rox", sub="sunset flip powerbomb"),
        dict(label="Stable", value="The Judgment Day", sub="since June 30, 2025"),
        dict(label="Also known as", value="Rok-C &middot; The Prodigy"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="2001-11-05",
    bornplace="Laredo, Texas, USA",
    nationality="United States",
    height_cm=155,
    ld=dict(
        alternateName=["Carla Gonzalez", "Rok-C", "The Prodigy"],
        award=["NXT Women's Championship (2 reigns, 2022-2023 and 2024-2025)",
               "ROH Women's World Championship (1 reign, inaugural, 2021-2022)",
               "WWE Women's Tag Team Championship (1 reign, with Raquel Rodriguez, 2025)",
               "NXT Women's Tag Team Championship (1 reign, with Cora Jade, 2022)",
               "NXT Women's Breakout Tournament (2022)",
               "Women's Iron Survivor Challenge (2022)",
               "ESPN Women's Wrestler of the Year (2024, tied)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Ring of Honor"],
        description="Roxanne Perez is an American professional wrestler from Laredo, Texas. As "
                    "Rok-C she was the inaugural ROH Women's World Champion in 2021. In WWE she "
                    "is a two-time NXT Women's Champion, a former NXT and WWE Women's Tag Team "
                    "Champion and holds the women's Royal Rumble longevity record of 1:07:45. As "
                    "of November 2026 she wrestles on Raw as a member of The Judgment Day.",
        sameAs=["https://en.wikipedia.org/wiki/Roxanne_Perez",
                "https://www.wwe.com/superstars/roxanne-perez"],
    ),
)
