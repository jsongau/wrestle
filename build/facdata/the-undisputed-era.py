# -*- coding: utf-8 -*-
"""The Undisputed Era (WWE NXT, 2017-2021).

Built from data/the-undisputed-era.md. Sourcing notes:

  * Founding date August 19, 2017 (TakeOver: Brooklyn III) and the March 24,
    2021 disbandment announcement both come straight from the Wikipedia
    article. Cole's turn at Vengeance Day (February 14, 2021) is the real end
    of the group on screen; dissolved_iso uses the announcement.
  * Two WarGames dates (2018 and 2020) are not stated in the source text, so
    the timeline gives the year, not a day.
  * The September 2019 to January 2020 "every men's title" run has no end
    date in the source. The page ties it to Strong's January 22, 2020 loss and
    says that is the reading.
  * Bobby Fish's status after 2022 is unverified and is stated as such.
  * reDRagon (Fish and O'Reilly) predates the faction and is not merged in.
"""

DATA = dict(
    slug="the-undisputed-era",
    name="The Undisputed Era",
    alternate_names=["Undisputed Era", "UE"],
    promotion_full="WWE NXT",
    brand="NXT &middot; 2017&ndash;2021",
    h1_a="The Undisputed",
    h1_b="Era",
    founded_iso="2017-08-19",
    dissolved_iso="2021-03-24",
    founding_location="NXT TakeOver: Brooklyn III, Brooklyn, New York",

    title="The Undisputed Era: Adam Cole's NXT faction, 2017-2021 | Wrestle Lore",
    meta_desc=("The Undisputed Era in NXT: Adam Cole, Kyle O'Reilly, Bobby Fish and Roderick "
               "Strong. Every title reign, both WarGames wins, the run holding every men's NXT "
               "title, Cole's betrayal and the 2021 trilogy with O'Reilly."),
    og_title="The Undisputed Era (NXT, 2017-2021)",
    og_desc=("Three men ran in at TakeOver: Brooklyn III. Two years later they held every men's "
             "title in NXT. Then the leader superkicked his best friend."),
    tw_desc=("Cole, O'Reilly, Fish, Strong. Six title reigns, 403 days with the NXT Championship, "
             "and a breakup settled two falls to one."),
    ld_page_name="The Undisputed Era: members, timeline and championships",
    ld_description=("Professional wrestling stable in WWE's NXT brand, formed August 19, 2017 at "
                    "NXT TakeOver: Brooklyn III by Adam Cole, Kyle O'Reilly and Bobby Fish, joined "
                    "by Roderick Strong on April 7, 2018, and announced as disbanded on March 24, "
                    "2021."),
    ld_knows=["Professional wrestling", "WWE NXT", "NXT TakeOver", "WarGames",
              "NXT Tag Team Championship", "NXT Championship"],

    chips=[
        dict(html="<b>WWE</b> &middot; NXT", gold=False),
        dict(html="<b>Aug&nbsp;19, 2017</b> &ndash; <b>Mar&nbsp;24, 2021</b>", gold=True),
        dict(html="<b>4</b> members", gold=False),
        dict(html="<b>6</b> title reigns", gold=False),
    ],
    lede=("Adam Cole, Kyle O'Reilly and Bobby Fish arrived together at TakeOver: Brooklyn III and "
          "took over NXT. Roderick Strong joined the next spring. From September 2019 into January "
          "2020 they held every men's championship on the brand at the same time."),

    tape=[
        dict(label="Promotion", value="WWE (NXT)"),
        dict(label="Active", value="Aug 19, 2017 &ndash; Mar 24, 2021",
             sub="Formed at TakeOver: Brooklyn III. Disbandment announced on NXT."),
        dict(label="Leader", value='<a href="/wrestlers/adam-cole/">Adam Cole</a>'),
        dict(label="Members", value="4",
             sub="Strong joined April 7, 2018 at TakeOver: New Orleans."),
        dict(label="Title reigns", value="6",
             sub="Three NXT Tag Team, two NXT North American, one NXT Championship."),
        dict(label="Longest reign", value="403 days",
             sub="Cole's NXT Championship, June 1, 2019 to July 8, 2020."),
        dict(label="WarGames", value="2 wins, 1 loss",
             sub="Won 2017 and 2020. Lost 2018."),
        dict(label="Ended by", value="Adam Cole",
             sub="Superkicked O'Reilly at TakeOver: Vengeance Day, February 14, 2021."),
    ],

    overview_lead="Four men, every title, one superkick.",
    stats=[("4", "members"), ("6", "title reigns"), ("403", "days NXT Champion"),
           ("2", "WarGames wins"), ("3", "Cole vs O'Reilly matches")],
    overview=[
        "The Undisputed Era was the WWE NXT faction of <b>Adam Cole</b>, <b>Kyle O'Reilly</b>, "
        "<b>Bobby Fish</b> and <b>Roderick Strong</b>. The first three formed it at NXT TakeOver: "
        "Brooklyn III on <b>August 19, 2017</b>, and the name came the next month. Strong joined on "
        "<b>April 7, 2018</b>. The group held six championship reigns, and from September 2019 "
        "into January 2020 it held every men's title in NXT at once. NXT announced it had "
        "disbanded on <b>March 24, 2021</b>.",

        "The pieces knew each other before WWE did. Fish and O'Reilly had teamed as reDRagon "
        "since 2012 in Ring of Honor and New Japan. Cole had worked with O'Reilly and against him "
        "on the independents. In NXT the trio arrived together and won fast: the first WarGames "
        "match in more than 17 years in November 2017, then the NXT Tag Team Championship from "
        "SAnitY on the December 20 episode.",

        "When Fish tore the ACL and MCL in his left knee in March 2018, the Freebird Rule kept the "
        "titles in the group. At TakeOver: New Orleans on April 7, Cole won the first NXT North "
        "American Championship in a ladder match. The same night Strong turned on his partner "
        "Pete Dunne in the Dusty Rhodes Tag Team Classic final, handing the win to Cole and "
        "O'Reilly, and joined. On June 1, 2019 Cole beat "
        '<a href="/wrestlers/johnny-gargano/">Johnny Gargano</a> for the NXT Championship and '
        "held it 403 days, the longest reign the title had seen.",

        "The end came from inside. Pat McAfee's attacks turned all four into fan favorites late in "
        "2020, and they beat Team McAfee in WarGames. Then at TakeOver: Vengeance Day on "
        "<b>February 14, 2021</b> Cole saved Finn Balor from an attack and superkicked Balor and "
        "O'Reilly. O'Reilly beat Cole twice in three matches that year, the last one billed as "
        "&ldquo;The Undisputed Finale.&rdquo;",
    ],

    members_lead="Three founders and the man who turned on his partner to join them.",
    members_note=("Fish and O'Reilly's tag team, reDRagon, existed from 2012 and is a separate "
                  "act. Its Ring of Honor and New Japan titles are not counted here."),
    members=[
        dict(name="Adam Cole", slug="adam-cole", ld_role="Leader",
             dates="Aug 19, 2017 &ndash; Feb 14, 2021",
             start_iso="2017-08-19", end_iso="2021-02-14",
             role="Leader &middot; NXT Champion",
             sameAs=["https://en.wikipedia.org/wiki/Adam_Cole"],
             note=("Debuted at TakeOver: Brooklyn III days after signing. Inaugural NXT North "
                   "American Champion, a Freebird co-holder of the tag titles, and NXT Champion "
                   "for 403 days. Second NXT Triple Crown Champion. Turned on the group at "
                   "Vengeance Day.")),
        dict(name="Kyle O'Reilly", slug="kyle-o-reilly", ld_role="Founding member",
             dates="Aug 19, 2017 &ndash; Mar 24, 2021",
             start_iso="2017-08-19", end_iso="2021-03-24",
             role="Founder &middot; three-time NXT Tag Team Champion",
             sameAs=["https://en.wikipedia.org/wiki/Kyle_O%27Reilly"],
             note=("The only member in all three NXT Tag Team reigns. Won the 2018 Dusty Rhodes "
                   "Tag Team Classic with Cole. Took Cole's superkick in February 2021 and beat "
                   "him in two of their three matches after the split.")),
        dict(name="Bobby Fish", slug="bobby-fish", ld_role="Founding member",
             dates="Aug 19, 2017 &ndash; Mar 24, 2021",
             start_iso="2017-08-19", end_iso="2021-03-24",
             role="Founder &middot; two-time NXT Tag Team Champion",
             sameAs=["https://en.wikipedia.org/wiki/Bobby_Fish"],
             note=("O'Reilly's reDRagon partner. Won the first tag reign in December 2017, then "
                   "tore his left ACL and MCL on March 4, 2018 and missed about six months. Won "
                   "the titles again in August 2019. Released by WWE on August 6, 2021.")),
        dict(name="Roderick Strong", slug="roderick-strong", ld_role="Member",
             dates="Apr 7, 2018 &ndash; Mar 24, 2021",
             start_iso="2018-04-07", end_iso="2021-03-24",
             role="Member &middot; North American and Tag Team Champion",
             sameAs=["https://en.wikipedia.org/wiki/Roderick_Strong"],
             note=("Joined by turning on Pete Dunne in the Dusty Classic final. Freebird "
                   "co-champion in 2018, tag champion with O'Reilly from June 2018, and North "
                   "American Champion from September 18, 2019, the night the group completed "
                   "the set.")),
    ],

    timeline_lead="Three and a half years, every date on NXT.",
    timeline=[
        dict(when="Aug 19, 2017", title="TakeOver: Brooklyn III",
             desc="Adam Cole debuts alongside Bobby Fish and Kyle O'Reilly. The trio is named "
                  "The Undisputed Era the following month."),
        dict(when="Nov 18, 2017", title="WarGames, first try",
             desc="The Undisputed Era beat SAnitY, The Authors of Pain and Roderick Strong in the "
                  "first WarGames match in more than 17 years."),
        dict(when="Dec 20, 2017", title="First tag title",
             desc="Fish and O'Reilly beat SAnitY for the NXT Tag Team Championship on an episode "
                  "taped November 29."),
        dict(when="Mar 4, 2018", title="Fish goes down",
             desc="Fish tears the ACL and MCL in his left knee at a live event. Cole and later "
                  "Strong carry his half of the titles under the Freebird Rule."),
        dict(when="Apr 7, 2018", title="TakeOver: New Orleans",
             desc="Cole wins the first NXT North American Championship in a six-man ladder "
                  "match. In the Dusty Classic final Strong turns on Pete Dunne, Cole and "
                  "O'Reilly win, and Strong joins."),
        dict(when="Jun 19&ndash;21, 2018", title="Lost and won back",
             desc="Moustache Mountain take the tag titles in London after 180 days. Two days "
                  "later O'Reilly and Strong win them back when Tyler Bate's corner throws in "
                  "the towel. It aired July 11."),
        dict(when="Aug 18, 2018", title="TakeOver: Brooklyn 4",
             desc="Ricochet beats Cole for the North American title after 133 days. O'Reilly "
                  "and Strong keep the tag titles."),
        dict(when="Late 2018", title="WarGames, second try",
             desc="Ricochet, Pete Dunne and the War Raiders beat the group in WarGames. The "
                  "match was announced on the October 31, 2018 NXT."),
        dict(when="Jan 26, 2019", title="TakeOver: Phoenix",
             desc="The War Raiders win the tag titles, ending a 219-day reign counted from the "
                  "June taping."),
        dict(when="Jun 1, 2019", title="TakeOver: XXV",
             desc="Cole beats Johnny Gargano for the NXT Championship. Fish and O'Reilly lose a "
                  "four-way ladder match for the vacant tag titles the same night."),
        dict(when="Aug 15, 2019", title="Third tag reign",
             desc="Fish and O'Reilly beat The Street Profits for the tag titles at a taping that "
                  "aired August 28."),
        dict(when="Sep 18, 2019", title="Every men's title",
             desc="On the first NXT episode on USA Network, Strong beats Velveteen Dream for the "
                  "North American title. The group now holds the NXT, North American and Tag "
                  "Team Championships."),
        dict(when="Jan 22, 2020", title="The set breaks",
             desc="Keith Lee beats Strong for the North American title after 126 days."),
        dict(when="Feb 16, 2020", title="TakeOver: Portland",
             desc="The BroserWeights, Matt Riddle and Pete Dunne, win the tag titles. Cole keeps "
                  "the NXT Championship against Tommaso Ciampa."),
        dict(when="Mar 19, 2020", title="Longest reign",
             desc="Cole passes Finn Balor's 292 days and becomes the longest-reigning NXT "
                  "Champion."),
        dict(when="Jul 8, 2020", title="Winner Take All",
             desc="Keith Lee beats Cole at The Great American Bash, Night 2. The reign ends at "
                  "403 days."),
        dict(when="Oct 21, 2020", title="McAfee revealed",
             desc="Pat McAfee is shown to be behind attacks on Fish and Strong. All four members "
                  "are fan favorites for the first time."),
        dict(when="Late 2020", title="WarGames, third try",
             desc="The Undisputed Era beat Team McAfee."),
        dict(when="Feb 14, 2021", title="TakeOver: Vengeance Day",
             desc="Cole runs off Pete Dunne, Danny Burch and Oney Lorcan to save Finn Balor, then "
                  "superkicks Balor and O'Reilly."),
        dict(when="Mar 24, 2021", title="Officially disbanded",
             desc="NXT announces The Undisputed Era has officially disbanded."),
        dict(when="Apr 8, 2021", title="TakeOver: Stand &amp; Deliver",
             desc="O'Reilly beats Cole in an unsanctioned match on Night 2."),
        dict(when="Jul 6, 2021", title="The Great American Bash",
             desc="Cole beats O'Reilly in the rematch."),
        dict(when="Aug 22, 2021", title="The Undisputed Finale",
             desc="O'Reilly beats Cole two falls to one at TakeOver 36. It is Cole's last WWE "
                  "match. Fish had been released on August 6."),
        dict(when="Apr 9, 2025", title="The Paragon",
             desc="In AEW, Cole, O'Reilly and Strong team up again as a trio. The name is "
                  "revealed the next day."),
    ],

    titles_lead="Six reigns across three championships, all on the NXT brand.",
    titles_note=("Day counts for the second and third tag reigns run from the taping date, as "
                 "the NXT title list does. The 2018 Dusty Rhodes Tag Team Classic was a "
                 "tournament win, not a title, so it is not counted."),
    titles=[
        dict(ic="&#9819;", name="NXT Tag Team Championship",
             sub="<b>Bobby Fish &amp; Kyle O'Reilly</b> &middot; won from SAnitY, aired December "
                 "20, 2017 (taped November 29). Cole from April 7, 2018 and Strong recognized "
                 "under the Freebird Rule after Fish's knee injury. Lost June 19, 2018 to "
                 "Moustache Mountain.",
             count="180", unit="days"),
        dict(ic="&#9733;", name="NXT North American Championship",
             sub="<b>Adam Cole</b> &middot; inaugural champion, ladder match at TakeOver: New "
                 "Orleans, April 7, 2018. Lost to Ricochet at TakeOver: Brooklyn 4, August 18, "
                 "2018.",
             count="133", unit="days"),
        dict(ic="&#9819;", name="NXT Tag Team Championship",
             sub="<b>Kyle O'Reilly &amp; Roderick Strong</b> &middot; won back from Moustache "
                 "Mountain on the June 21, 2018 taping (aired July 11). Lost to the War Raiders "
                 "at TakeOver: Phoenix, January 26, 2019.",
             count="219", unit="days"),
        dict(ic="&#9733;", name="NXT Championship",
             sub="<b>Adam Cole</b> &middot; beat Johnny Gargano at TakeOver: XXV, June 1, 2019. "
                 "Longest reign in the title's history from March 19, 2020. Lost to Keith Lee in "
                 "a Winner Take All match, July 8, 2020.",
             count="403", unit="days"),
        dict(ic="&#9819;", name="NXT Tag Team Championship",
             sub="<b>Bobby Fish &amp; Kyle O'Reilly</b> &middot; beat The Street Profits on the "
                 "August 15, 2019 taping (aired August 28). Lost to The BroserWeights at "
                 "TakeOver: Portland, February 16, 2020.",
             count="185", unit="days"),
        dict(ic="&#9733;", name="NXT North American Championship",
             sub="<b>Roderick Strong</b> &middot; beat Velveteen Dream on September 18, 2019, the "
                 "first NXT on USA Network. Lost to Keith Lee, January 22, 2020.",
             count="126", unit="days"),
    ],

    moments_lead="Six nights that define the group.",
    moments=[
        dict(year="2017", kind="TakeOver: WarGames",
             title="The first WarGames in 17 years",
             desc="<b>November 18, 2017</b>. Three months after arriving, the trio beat SAnitY, "
                  "The Authors of Pain and Roderick Strong, the man who would join them five "
                  "months later."),
        dict(year="2018", kind="TakeOver: New Orleans",
             title="Strong turns on Pete Dunne",
             desc="<b>April 7, 2018</b>. Cole wins the first North American title in a ladder "
                  "match. Later Strong turns on Dunne in the Dusty Classic final, Cole and "
                  "O'Reilly win, and the group becomes four."),
        dict(year="2019", kind="TakeOver: XXV", match_slug="adam-cole-vs-gargano-takeover-xxv-2019",
             title="Adam Cole beats Johnny Gargano",
             desc="<b>June 1, 2019</b>. Cole wins the NXT Championship and starts a 403-day "
                  "reign. Cole vs Gargano was named Feud of the Year for 2019 by PWI, CBS Sports "
                  "and the Wrestling Observer."),
        dict(year="2019", kind="NXT on USA", title="Every men's title",
             desc="<b>September 18, 2019</b>. Strong beats Velveteen Dream for the North "
                  "American title on NXT's first USA Network episode. With Cole's NXT title and "
                  "Fish and O'Reilly's tag titles, the group holds all of them."),
        dict(year="2021", kind="TakeOver: Vengeance Day", title="The superkick",
             desc="<b>February 14, 2021</b>. Cole saves Finn Balor from a three-man attack, then "
                  "superkicks Balor and O'Reilly. Six weeks later the group is announced as "
                  "disbanded."),
        dict(year="2021", kind="TakeOver 36", title="The Undisputed Finale",
             desc="<b>August 22, 2021</b>. O'Reilly beats Cole two falls to one in their third "
                  "match of the year. Cole leaves WWE when his contract ends."),
    ],

    legacy_lead="The faction that defined NXT's TakeOver era, and kept finding each other after it.",
    legacy=[
        "The Undisputed Era is the most decorated group NXT produced. Six reigns, ten NXT Year-End "
        "Awards and a stretch holding every men's title on the brand. Cole's 403-day NXT "
        "Championship reign was the longest in the title's history when it ended, and he became "
        "the second NXT Triple Crown Champion.",

        "The split mattered as much as the run. Cole's turn at Vengeance Day set up three singles "
        "matches with O'Reilly in 2021. O'Reilly won two, including the two-out-of-three-falls "
        "match at TakeOver 36 billed as &ldquo;The Undisputed Finale.&rdquo; It was Cole's last "
        "WWE match.",

        "The members kept finding each other in AEW. Cole's group there was renamed Undisputed "
        "Kingdom on January 3, 2024, with Strong in it. On April 9, 2025 Cole, O'Reilly and Strong "
        "came together as a trio called The Paragon. Fish was not part of either.",
    ],
    after=[
        dict(name="Adam Cole", era="AEW, from 2021",
             desc="Debuted at All Out 2021. Won the TNT Championship in April 2025, then gave it "
                  "up before All In: Texas on July 12, 2025 with a concussion-related health "
                  "issue. As of November 2026, reports give no return date."),
        dict(name="Kyle O'Reilly", era="AEW, from December 2021",
             desc="Came back from 2022 neck fusion surgery. Won the AEW World Trios Championship "
                  "with Orange Cassidy and Strong on April 12, 2026. Active with The "
                  "Conglomeration in November 2026."),
        dict(name="Roderick Strong", era="AEW, from April 2023",
             desc="AEW International Champion in 2024. Trios champion with O'Reilly and Cassidy "
                  "in 2026. Wrestled at Full Gear on November 14, 2026."),
        dict(name="Bobby Fish", era="After WWE, 2021&ndash;2024",
             desc="Released by WWE on August 6, 2021. Reunited reDRagon with O'Reilly in AEW "
                  "until August 31, 2022. Then Impact Wrestling and NJPW Strong in 2022, and MLW "
                  "from February 2024. No 2025 or 2026 match was found."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in The Undisputed Era?",
             a="<b>Adam Cole</b>, <b>Kyle O'Reilly</b> and <b>Bobby Fish</b> founded it at "
               "TakeOver: Brooklyn III on August 19, 2017. <b>Roderick Strong</b> joined on April 7, "
               "2018 at TakeOver: New Orleans. Nobody else was ever a member.",
             q_ld="Who was in The Undisputed Era?",
             a_ld="Adam Cole, Kyle O'Reilly and Bobby Fish founded The Undisputed Era at NXT "
                  "TakeOver: Brooklyn III on August 19, 2017. Roderick Strong joined on April 7, "
                  "2018 at TakeOver: New Orleans."),
        dict(q="When did The Undisputed Era form?",
             a="On <b>August 19, 2017</b> at NXT TakeOver: Brooklyn III, when Cole debuted with "
               "Fish and O'Reilly. The name The Undisputed Era came the following month, in "
               "September 2017.",
             q_ld="When did The Undisputed Era form?",
             a_ld="The Undisputed Era formed on August 19, 2017 at NXT TakeOver: Brooklyn III, "
                  "when Adam Cole debuted with Bobby Fish and Kyle O'Reilly. The group was named "
                  "in September 2017."),
        dict(q="What championships did The Undisputed Era win?",
             a="Six reigns. The NXT Tag Team Championship three times (Fish and O'Reilly twice, "
               "O'Reilly and Strong once, with Cole and Strong also recognized in the first reign "
               "under the Freebird Rule). The NXT North American Championship twice, by Cole and "
               "by Strong. The NXT Championship once, by Cole, for 403 days.",
             q_ld="What championships did The Undisputed Era win?",
             a_ld="The Undisputed Era held six championship reigns: three NXT Tag Team "
                  "Championship reigns, two NXT North American Championship reigns (Adam Cole "
                  "and Roderick Strong), and Adam Cole's 403-day NXT Championship reign."),
        dict(q="Did The Undisputed Era hold every NXT title at once?",
             a="Yes, every men's title. From <b>September 18, 2019</b>, when Strong won the North "
               "American title, Cole held the NXT Championship and Fish and O'Reilly held the tag "
               "titles. The run lasted into January 2020. Strong lost the North American title to "
               "Keith Lee on January 22, 2020.",
             q_ld="Did The Undisputed Era hold every NXT title at once?",
             a_ld="Yes. From September 18, 2019, when Roderick Strong won the NXT North American "
                  "Championship, The Undisputed Era held every men's title in NXT. The run lasted "
                  "into January 2020; Strong lost the North American title to Keith Lee on "
                  "January 22, 2020."),
        dict(q="How long was Adam Cole NXT Champion?",
             a="<b>403 days</b>, from June 1, 2019 at TakeOver: XXV to July 8, 2020, when Keith Lee "
               "beat him in a Winner Take All match. Cole passed Finn Balor's 292 days on March 19, "
               "2020 to become the longest-reigning NXT Champion.",
             q_ld="How long was Adam Cole NXT Champion?",
             a_ld="Adam Cole held the NXT Championship for 403 days, from June 1, 2019 at TakeOver: "
                  "XXV to July 8, 2020, when Keith Lee beat him in a Winner Take All match."),
        dict(q="Why did The Undisputed Era break up?",
             a="Adam Cole turned on them. At TakeOver: Vengeance Day on <b>February 14, 2021</b> he "
               "saved Finn Balor from an attack, then superkicked Balor and Kyle O'Reilly. NXT "
               "announced on <b>March 24, 2021</b> that the group had officially disbanded.",
             q_ld="Why did The Undisputed Era break up?",
             a_ld="Adam Cole turned on the group at NXT TakeOver: Vengeance Day on February 14, "
                  "2021, superkicking Finn Balor and Kyle O'Reilly. NXT announced on March 24, 2021 "
                  "that The Undisputed Era had officially disbanded."),
        dict(q="Who won the Adam Cole vs Kyle O'Reilly feud?",
             a="O'Reilly, two matches to one. He won the unsanctioned match at TakeOver: Stand "
               "&amp; Deliver on April 8, 2021. Cole won at The Great American Bash on July 6. "
               "O'Reilly won &ldquo;The Undisputed Finale&rdquo; two falls to one at TakeOver 36 "
               "on August 22, 2021.",
             q_ld="Who won the Adam Cole vs Kyle O'Reilly feud?",
             a_ld="Kyle O'Reilly won two of three matches in 2021: the unsanctioned match at "
                  "TakeOver: Stand and Deliver on April 8, and the two-out-of-three-falls "
                  "Undisputed Finale at TakeOver 36 on August 22. Adam Cole won at The Great "
                  "American Bash on July 6."),
        dict(q="How did Roderick Strong join The Undisputed Era?",
             a="By turning on his own partner. At TakeOver: New Orleans on April 7, 2018, Strong "
               "and Pete Dunne faced Cole and O'Reilly in the Dusty Rhodes Tag Team Classic final. "
               "Strong turned on Dunne, O'Reilly pinned Dunne, and Strong joined the group.",
             q_ld="How did Roderick Strong join The Undisputed Era?",
             a_ld="At NXT TakeOver: New Orleans on April 7, 2018, Roderick Strong turned on his "
                  "partner Pete Dunne in the Dusty Rhodes Tag Team Classic final against Adam Cole "
                  "and Kyle O'Reilly, then joined The Undisputed Era."),
        dict(q="How many WarGames matches did The Undisputed Era win?",
             a="Two of three. They beat SAnitY, The Authors of Pain and Roderick Strong in 2017, "
               "lost to Ricochet, Pete Dunne and the War Raiders in 2018, and beat Team McAfee in "
               "2020.",
             q_ld="How many WarGames matches did The Undisputed Era win?",
             a_ld="The Undisputed Era won two of three WarGames matches: against SAnitY, The "
                  "Authors of Pain and Roderick Strong in 2017, and against Team McAfee in 2020. "
                  "They lost to Ricochet, Pete Dunne and the War Raiders in 2018."),
        dict(q="Did The Undisputed Era reunite in AEW?",
             a="Partly. Cole's AEW group was renamed Undisputed Kingdom on January 3, 2024, with "
               "Strong in it. On April 9, 2025 Cole, O'Reilly and Strong teamed as The Paragon. "
               "Bobby Fish was in neither group, and no group has used The Undisputed Era name in "
               "AEW.",
             q_ld="Did The Undisputed Era reunite in AEW?",
             a_ld="Partly. Adam Cole's AEW group was renamed Undisputed Kingdom on January 3, 2024, "
                  "with Roderick Strong in it, and on April 9, 2025 Cole, Kyle O'Reilly and Strong "
                  "formed a trio called The Paragon. Bobby Fish was not part of either group."),
    ],

    sources_lead="Every date on this page traces to one of these, or to the member dossiers.",
    sources_note=("Two WarGames dates (2018 and 2020) are not stated in the main source and are "
                  "given by year. Bobby Fish has no dated match after February 2024 in the sources."),
    sources=[
        dict(k="Wikipedia", v="The Undisputed Era",
             href="https://en.wikipedia.org/wiki/The_Undisputed_Era"),
        dict(k="Wikipedia", v="Adam Cole",
             href="https://en.wikipedia.org/wiki/Adam_Cole"),
        dict(k="Wikipedia", v="reDRagon",
             href="https://en.wikipedia.org/wiki/ReDRagon"),
        dict(k="Wikipedia", v="List of NXT Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_NXT_Tag_Team_Champions"),
        dict(k="WWE.com", v="Undisputed Era def. SAnitY for NXT Tag Team titles",
             href="https://www.wwe.com/shows/wwenxt/2017-12-20/article/undisputed-era-def-sanity-to-win-nxt-tag-team-titles"),
        dict(k="WWE.com", v="Kyle O'Reilly vs Adam Cole, TakeOver 36",
             href="https://www.wwe.com/shows/nxttakeover/08-22-2021/article/kyle-oreilly-vs-adam-cole-results"),
        dict(k="Bleacher Report", v="O'Reilly beats Cole at Stand & Deliver",
             href="https://bleacherreport.com/articles/2938171-kyle-oreilly-beats-adam-cole-at-wwe-nxt-takeover-stand-deliver"),
        dict(k="Wikipedia", v="Bobby Fish",
             href="https://en.wikipedia.org/wiki/Bobby_Fish"),
        dict(k="Fightful", v="The Paragon revealed",
             href="https://www.fightful.com/wrestling/paragon-revealed-new-trio-name-adam-cole-roderick-strong-and-kyle-o-reilly"),
    ],

    explore=[
        dict(href="/wrestlers/adam-cole/", kicker="Dossier", name="Adam Cole",
             desc="The leader's full record."),
        dict(href="/wrestlers/kyle-o-reilly/", kicker="Dossier", name="Kyle O'Reilly",
             desc="Three tag reigns and the 2021 trilogy."),
        dict(href="/wrestlers/roderick-strong/", kicker="Dossier", name="Roderick Strong",
             desc="The fourth member."),
        dict(href="/wrestlers/bobby-fish/", kicker="Dossier", name="Bobby Fish",
             desc="Founding member."),
        dict(href="/titles/nxt-championship/", kicker="Title", name="NXT Championship",
             desc="Where Cole's 403 days sit in the lineage."),
        dict(href="/matches/adam-cole-vs-gargano-takeover-xxv-2019/", kicker="Match",
             name="Cole vs Gargano, TakeOver: XXV", desc="The night Cole won the title."),
        dict(href="/tag-teams/the-street-profits/", kicker="Tag team", name="The Street Profits",
             desc="Lost the tag titles to Fish and O'Reilly in 2019."),
        dict(href="/factions/bullet-club/", kicker="Faction", name="Bullet Club",
             desc="Cole's stable before NXT."),
        dict(href="/factions/", kicker="Index", name="All factions",
             desc="Every stable filed on Wrestle Lore."),
    ],

    hub_era="NXT &middot; 2017&ndash;2021",
    hub_members="Adam Cole, Kyle O'Reilly, Bobby Fish, Roderick Strong",
    hub_desc=("Cole, O'Reilly and Fish arrived together at TakeOver: Brooklyn III, added Strong, "
              "and held every men's NXT title at once before Cole's superkick ended it."),
)
