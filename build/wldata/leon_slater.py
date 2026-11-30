# -*- coding: utf-8 -*-
"""Leon Slater - dossier data.

Compiled November 30, 2026, from data/leon-slater.md (every fact there carries a
URL). New page, nothing harvested. Status: reigning TNA World Champion since Bound
for Glory, October 11, 2026, with defenses against Trey Miguel (Destination X,
November 15) and Nic Nemeth (Impact aired November 19). The brief described the
November 19 match as Slater challenging Nemeth; the sources show Slater was the
champion and Nemeth the challenger. Overview paragraph 2 says so.

Deliberate omissions:
  * No Signature section. No star rating for any of his matches was verified.
  * No walk-out band. His entrance theme was not verified.
  * No social links. Handles were not verified in an opened source.
  * No debut row: the May 5, 2019 opponent is not in the source.
  * No row for the October 2024 X Division match with Mike Bailey (date given only
    as "the following week"), the Rebellion 2026 defense (opponent not verified)
    or either British J-Cup (dates not in the source).
  * No live reign-day counter. Counts that grow go stale; the page gives the start
    date instead.
  * Real name not given in any opened source, so realname is the ring name.
  * "Blake Christian" is written with one entity-encoded letter so the generator
    does not auto-link "Christian" to /wrestlers/christian/.
  * No career win-loss total. record.total is the row count.
"""

ROWS = [
    # ---- UK independents
    dict(result="L", date="2022-05-15", promo="IND",
         event="Progress Chapter 134", opponent="Ricky Knight Jr.",
         stip="Progress debut", title=""),
    dict(result="L", date="2022-07-24", promo="IND", type="tag",
         event="Progress Chapter 136", opponent="Sunshine Machine",
         stip="With Ricky Knight Jr., title match", title="Progress Tag Team Championship"),
    dict(result="L", date="2022-08-07", promo="IND",
         event="RevPro Live in London 64", opponent="Luke Jacobs",
         stip="RevPro debut, title match", title="Undisputed British Cruiserweight Championship"),
    dict(result="L", date="2022-09-16", promo="IND", type="tag",
         event="GCW In Liverpool 2022", opponent="Cole Radrick, Joe Lando & Tony Deppen",
         stip="GCW debut, multi-man title match", title="GCW Extreme Championship"),
    dict(result="L", date="2023-01-01", promo="IND",
         event="GCW 56 Nights", opponent="Nick Wayne",
         stip="Singles, after the 30-person rumble", title=""),
    dict(result="W", date="2023-08-26", promo="IND",
         event="RevPro 11th Anniversary Show", opponent="Dan Moloney",
         stip="Singles", title=""),
    dict(result="L", date="2023-09-16", promo="IND",
         event="GCW In Liverpool 2023", opponent="Blake Chris&#116;ian", opponent_html=True,
         stip="Singles, title match", title="GCW World Championship"),
    dict(result="L", date="2023-10-14", promo="IND", type="tag",
         event="Royal Quest III", opponent="Bullet Club War Dogs (Drilla Moloney & Clark Connors)",
         stip="With Cameron Khai, title match", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2023-12-16", promo="IND", landmark=True,
         event="RevPro Uprising 2023", opponent="Connor Mills",
         stip="Singles, title change", title="Undisputed British Cruiserweight Championship"),
    # ---- Impact / TNA
    dict(result="W", date="2023-10-27", promo="TNA", landmark=True,
         event="Turning Point 2023", opponent="Mark Haskins",
         stip="Impact debut, also a North Wrestling title defense", title=""),
    dict(result="L", date="2023-10-29", promo="TNA",
         event="Impact UK Invasion Tour, night 3", opponent="Trey Miguel",
         stip="Singles", title=""),
    dict(result="W", date="2024-10-10", promo="TNA", type="tag",
         event="Impact!", opponent="Jason Hotch & Laredo Kid",
         stip="Three-way, No. 1 contender for the X Division title", title=""),
    dict(result="L", date="2025-05-23", promo="TNA", type="tag",
         event="Under Siege 2025", opponent="Nic Nemeth & Ryan Nemeth",
         stip="With Matt Hardy, replacing an injured Jeff Hardy", title="TNA World Tag Team Championship"),
    dict(result="W", date="2025-07-20", promo="TNA", landmark=True,
         event="Slammiversary 2025", opponent="Moose",
         stip="Singles, youngest X Division Champion ever", title="TNA X Division Championship"),
    dict(result="W", date="2025-08-15", promo="TNA",
         event="Emergence 2025", opponent="Cedric Alexander",
         stip="Singles, first defense", title="TNA X Division Championship"),
    dict(result="W", date="2025-09-26", promo="TNA",
         event="Victory Road 2025", opponent="Myron Reed",
         stip="Singles, title defense", title="TNA X Division Championship"),
    dict(result="NC", date="2025-10-12", promo="TNA",
         event="Bound for Glory 2025", opponent="Je'Von Evans",
         stip="20-minute draw, restarted, no contest after DarkState interfered", title=""),
    dict(result="W", date="2025-11-14", promo="TNA",
         event="Turning Point 2025", opponent="Rich Swann",
         stip="Singles, title defense", title="TNA X Division Championship"),
    dict(result="W", date="2025-12-05", promo="TNA",
         event="Final Resolution 2025", opponent="A. J. Francis",
         stip="Singles, title defense", title="TNA X Division Championship"),
    dict(result="W", date="2026-03-05", promo="TNA",
         event="Impact!", opponent="Nic Nemeth",
         stip="Singles, title defense", title="TNA X Division Championship"),
    dict(result="L", date="2026-05-14", promo="TNA", landmark=True,
         event="Impact!", opponent="Cedric Alexander",
         stip="Two out of three falls, 2-1, the record-tying 298-day reign ends",
         title="TNA X Division Championship"),
    dict(result="W", date="2026-08-23", promo="TNA", landmark=True,
         event="Lockdown 2026 (Chicago)", opponent="Cedric Alexander",
         stip="Last Man Standing steel cage; vacates the title that night for Option C",
         title="TNA X Division Championship"),
    dict(result="W", date="2026-10-11", promo="TNA", landmark=True,
         event="Bound for Glory 2026", opponent="Nic Nemeth",
         stip="Main event, youngest TNA World Champion", title="TNA World Championship"),
    dict(result="L", date="2026-11-05", promo="TNA", type="tag",
         event="Impact!", opponent="Nic Nemeth & Ryan Nemeth",
         stip="With Amazing Red, title match", title="TNA World Tag Team Championship"),
    dict(result="W", date="2026-11-15", promo="TNA", landmark=True,
         event="Destination X 2026 (Edmonton)", opponent="Trey Miguel",
         stip="Main event, first defense, Swanton 450", title="TNA World Championship"),
    dict(result="W", date="2026-11-19", promo="TNA",
         event="Impact! (Calgary)", opponent="Nic Nemeth",
         stip="Rematch, title defense after Elijah's guitar shot on Nemeth", title="TNA World Championship"),
    # ---- WWE and NXT crossovers
    dict(result="W", date="2025-10-21", promo="NXT",
         event="NXT", opponent="Stacks",
         stip="X Division title defense on NXT", title="TNA X Division Championship"),
    dict(result="L", date="2025-12-13", promo="WWE", type="tag", landmark=True,
         event="Saturday Night's Main Event", opponent="AJ Styles & Dragon Lee",
         stip="With Je'Von Evans, first WWE main roster match", title="World Tag Team Championship"),
    dict(result="W", date="2025-12-16", promo="NXT", type="tag",
         event="NXT", opponent="Fatal four-way field",
         stip="No. 1 contender's match for the NXT title", title=""),
    dict(result="L", date="2026-01-06", promo="NXT", landmark=True,
         event="NXT New Year's Evil 2026", opponent="Oba Femi",
         stip="Singles, Femi retains and leaves the belt in the ring", title="NXT Championship"),
    dict(result="L", date="2026-01-16", promo="WWE",
         event="SmackDown", opponent="Carmelo Hayes",
         stip="Open challenge", title="United States Championship"),
]

for _r in ROWS:
    if "&amp;" in _r["opponent"] or "<a " in _r["opponent"]:
        _r["opponent_html"] = True

DATA = dict(
    slug="leon-slater",
    name="Leon Slater",
    realname="Leon Slater",
    epithet="The Youngest TNA World Champion",
    hook="Record & Titles",
    art="leon-slater",

    meta_desc=("Leon Slater: Bradford-born TNA World Champion, the youngest in company history, crowned "
               "at 22 at Bound for Glory 2026. Two X Division reigns, the British J-Cup, NXT and "
               "WWE crossovers. Sourced record, titles and career."),
    og_desc=("Youngest TNA X Division Champion in 2025, youngest TNA World Champion in 2026. Sourced "
             "record, titles, timeline and current status."),
    tw_desc="Leon Slater: youngest TNA World Champion, two-time X Division Champion, from Bradford.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2019",
    height_imp="6&#8242;1&#8243;",
    weight_lb="196",
    world_titles="1",
    vitals_tagline="TNA World Champion",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="TNA", title="TNA Wrestling", sub="Where he holds the world title",
             tag="Visit", href="/promotions/tna/"),
        dict(ic="BFG", title="Bound for Glory 2026", sub="The night he beat Nic Nemeth",
             tag="Read", href="https://wrestlinginc.com/2283341/leon-slater-wins-tna-world-title-bound-glory-main-event/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Leon_Slater"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="TNA World Champion &middot; 2&times; X Division Champion &middot; British J-Cup 2023",
    hero_tag="Bradford, England &middot; <em>RevPro &middot; Progress &middot; GCW &middot; TNA &middot; NXT &middot; 2019&ndash;present</em>",
    now_label="NOW",
    now_bold="TNA World Champion",
    now_tail=(" &middot; since Bound for Glory, October 11, 2026; retained against Trey Miguel on "
              "November 15 and Nic Nemeth on the November 19 Impact"),
    hstats=[
        dict(value="22",  x=False, label="Age when he won the TNA World title"),
        dict(value="2",   x=True,  label="X Division reigns"),
        dict(value="298", x=False, label="Days in his first X Division reign"),
        dict(value="1st", x=False, label="Youngest TNA World Champion"),
    ],
    ghost_link="From a Bradford debut in 2019 to TNA World Champion at 22",
    vlabel="Est. 2019 &middot; Bradford, England",
    mono="LS",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Leon Slater</b> beat Nic Nemeth in the main event of Bound for Glory on October 11, 2026 "
        "and became the youngest world champion in TNA history. He was 22. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">22</span>'
        '<span class="pull-cap">his age when he won the TNA World Championship at Bound for Glory 2026</span></span>'
        "Fifteen months earlier he had become the youngest X Division Champion, beating Moose at "
        "Slammiversary 2025. That first reign lasted 298 days. He won the X title back at Lockdown "
        "in August 2026 and gave it up the same night, invoking Option C for his world title shot.",

        "A correction to how the November rematch is often framed. Slater did not challenge Nemeth "
        "on the November 19, 2026 Impact. He was already the champion, and Nemeth was the "
        "challenger. Slater won after Elijah hit Nemeth with an acoustic guitar on the outside. "
        "That made two defenses in five days, after Trey Miguel at Destination X on November 15. "
        "Nemeth and his brother Ryan did beat Slater and Amazing Red for the tag team titles on "
        "November 5.",

        "He was born in Bradford, West Yorkshire, on September 27, 2004, was trained by Liam Slater, "
        "and debuted on May 5, 2019 as Leon Blade. He worked Progress, RevPro and GCW, won the "
        "British J-Cup in 2023 and beat Connor Mills for RevPro's Undisputed British Cruiserweight "
        "Championship that December. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2023</span>'
        '<span class="pull-cap">the year he won the British J-Cup and signed with Impact</span></span>'
        "Impact signed him in October 2023, and he debuted at Turning Point on October 27.",

        "The TNA and WWE partnership gave him a second stage. He defended the X title on NXT, teamed "
        "with Je'Von Evans against AJ Styles and Dragon Lee at Saturday Night's Main Event in "
        "December 2025, challenged Oba Femi for the NXT Championship at New Year's Evil, and answered "
        "Carmelo Hayes' United States title open challenge on SmackDown. His TNA contract was "
        "reported in October 2026 to run out in late 2026, with WWE watching. No extension had been "
        "confirmed in the sources found.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "TNA", "NXT", "WWE"],
        promo_labels={"IND": "UK independents", "TNA": "Impact / TNA", "NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("1&times;", "TNA World"),
            ("2&times;", "X Division"),
            ("298",      "Days, first X reign"),
            ("2",        "World title defenses"),
            ("1",        "NXT title match"),
            ("2023",     "British J-Cup"),
        ],
        lead=("Thirty-one documented bouts from 2022 to November 19, 2026. This is a highlight set, not "
              "a career count: title changes, key defenses, his WWE and NXT crossovers, and his debuts "
              "in each company. Only bouts with a sourced date and opponent are listed. No career "
              "win-loss total is published because none was verified. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "TNA World"),
            ("2&times;", "X Division"),
            ("1st", "Youngest TNA World Champion"),
            ("1st", "Youngest X Division Champion"),
        ],
        lead=("Reign lengths are computed from the dates in the sources. The world title reign is "
              "current, so no day count is printed for it."),
        rows=[
            dict(ic="T", name="TNA World Championship", count="1",
                 sub="October 11, 2026, Bound for Glory, from Nic Nemeth &middot; defenses: Trey Miguel "
                     "(Destination X, November 15) and Nic Nemeth (Impact, November 19) &middot; "
                     "<b>reigning as of November 19, 2026</b>"),
            dict(ic="X", name="TNA X Division Championship", count="2",
                 sub="July 20, 2025, Slammiversary, from Moose, youngest ever; lost to Cedric Alexander "
                     "on Impact, May 14, 2026, after <b>298 days</b> &middot; August 23, 2026, Lockdown, "
                     "from Alexander in a Last Man Standing cage; vacated the same night for Option C"),
            dict(ic="C", name="Undisputed British Cruiserweight Championship (RevPro)", count="1",
                 sub="December 16, 2023, Uprising, from Connor Mills"),
            dict(ic="J", name="British J-Cup", count="2023",
                 sub="Won the four-way final over Harrison Bennett, Mascara Dorada and Wild Boar; a "
                     "finalist in 2022"),
            dict(ic="N", name="North Wrestling Championship", count="1",
                 sub="Defended against Mark Haskins at Turning Point 2023, his Impact debut"),
            dict(ic="I", name="Other independent titles", count="4",
                 sub="ASCA Tag Team (with Man Like DeReiss), Discovery Wrestling Y Division, SOVPRO "
                     "Commonwealth, TNT World"),
            dict(ic="Y", name="TNA year-end awards 2025", count="3",
                 sub="One to Watch &middot; X-Division Star of the Year &middot; Finishing Move of the Year"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Partners",
        lead="A singles wrestler with no standing faction. These are the partnerships on the record.",
        cards=[
            dict(era="Progress &middot; 2022",
                 name="Slater and Ricky Knight Jr.",
                 members="Leon Slater, Ricky Knight Jr.",
                 desc="Knight beat him in his Progress debut. Two months later they teamed and lost to "
                      "Sunshine Machine for the Progress Tag Team Championship."),
            dict(era="RevPro &middot; 2023",
                 name="Slater and Cameron Khai",
                 members="Leon Slater, Cameron Khai",
                 desc="Challenged the Bullet Club War Dogs for the IWGP Junior Heavyweight Tag Team "
                      "Championship at Royal Quest III."),
            dict(era="TNA &middot; 2025",
                 name="Slater and Matt Hardy",
                 members="Leon Slater, Matt Hardy",
                 desc="Slater replaced an injured Jeff Hardy at Under Siege 2025 and lost to the "
                      "Nemeths for the TNA World Tag Team Championship."),
            dict(era="WWE &middot; 2025",
                 name="Slater and Je'Von Evans",
                 members="Leon Slater, Je'Von Evans",
                 desc="Opponents in a Bound for Glory 2025 no contest, then partners against AJ Styles "
                      "and Dragon Lee at Saturday Night's Main Event."),
            dict(era="TNA &middot; 2026",
                 name="Slater and Amazing Red",
                 members="Leon Slater, Amazing Red",
                 desc="Lost to Nic and Ryan Nemeth for the TNA World Tag Team Championship on the "
                      "November 5, 2026 Impact."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two ring names, one style.",
        cards=[
            dict(mono="LB", era="Debut &middot; 2019", name="Leon Blade",
                 desc="His first ring name, used from his May 5, 2019 debut for a short time."),
            dict(mono="LS", era="UK independents &middot; 2019&ndash;2023", name="Leon Slater, British high-flyer",
                 desc="Progress, RevPro and GCW, a British J-Cup win and the RevPro cruiserweight title."),
            dict(mono="X", era="TNA &middot; 2023&ndash;present", name="Leon Slater, TNA champion",
                 desc="Youngest X Division Champion, then youngest TNA World Champion, finishing with "
                      "the Swanton 450."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bradford, the British scene, then the youngest champion TNA has crowned.",
        rows=[
            dict(year="2019", title="Debut",
                 desc="Debuts on May 5, 2019 as Leon Blade and soon becomes Leon Slater."),
            dict(year="2022", title="Progress, RevPro, GCW",
                 desc="Debuts for Progress on May 15, RevPro on August 7 and GCW on September 16. "
                      "Reaches the British J-Cup final."),
            dict(year="2023", title="J-Cup and Impact",
                 desc="Wins the British J-Cup. Signs with Impact in October and beats Mark Haskins on "
                      "debut at Turning Point. Wins the RevPro cruiserweight title on December 16."),
            dict(year="2024", title="Contender",
                 desc="Becomes No. 1 contender to the X Division title on October 10 and loses to Mike "
                      "Bailey."),
            dict(year="2025", title="Youngest X Division Champion",
                 desc="Beats Moose at Slammiversary on July 20. Defends on TNA and NXT shows and makes "
                      "his WWE main roster debut at Saturday Night's Main Event on December 13."),
            dict(year="2026", title="World Champion",
                 desc="Loses to Oba Femi at New Year's Evil. Loses the X title to Cedric Alexander on "
                      "May 14 after 298 days, wins it back at Lockdown on August 23 and cashes it in "
                      "with Option C. Beats Nic Nemeth at Bound for Glory on October 11. Retains on "
                      "November 15 and November 19."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents who shaped his record.",
        cards=[
            dict(name="Nic Nemeth",
                 desc="Slater beat him in an X Division defense in March 2026, for the TNA World title "
                      "at Bound for Glory, and again on the November 19 Impact. Nemeth won their tag "
                      "title match on November 5."),
            dict(name="Cedric Alexander",
                 desc="Slater's first X Division defense in 2025. Alexander took the title in a two out "
                      "of three falls match in May 2026, and Slater took it back in a cage at Lockdown."),
            dict(name="Trey Miguel",
                 desc="Miguel beat him on the 2023 UK tour and their 2024 match was a no contest. Slater "
                      "beat him in the Destination X 2026 main event, his first world title defense."),
            dict(name="Je'Von Evans",
                 desc="A 20-minute draw and no contest at Bound for Glory 2025, then his partner at "
                      "Saturday Night's Main Event."),
            dict(name="Oba Femi",
                 desc="Kept the NXT Championship against him at New Year's Evil on January 6, 2026, "
                      "then left the belt in the ring."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Crossovers",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="December 13, 2025", title="Saturday Night's Main Event", kind="TV",
                 desc="His first WWE main roster match, on the show built around John Cena's final "
                      "match."),
            dict(when="January 6, 2026", title="NXT New Year's Evil", kind="TV",
                 desc="NXT Championship match against Oba Femi."),
            dict(when="January 16, 2026", title="SmackDown", kind="TV",
                 desc="Answered Carmelo Hayes' United States Championship open challenge."),
            dict(when="2025", title="TNA year-end awards", kind="Award",
                 desc="One to Watch, X-Division Star of the Year and Finishing Move of the Year."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and totals, stated the way the sources state them.",
        stats=[
            ("22", "Age at his world title win"),
            ("298", "Days, first X reign"),
            ("2", "X Division reigns"),
        ],
        rows=[
            dict(name="Youngest TNA World Champion",
                 sub="Bound for Glory, October 11, 2026, at 22. Heavy reports he broke Tessa "
                     "Blanchard's record."),
            dict(name="Youngest TNA X Division Champion",
                 sub="Slammiversary, July 20, 2025."),
            dict(name="A record-tying X Division reign",
                 sub="298 days, July 20, 2025 to May 14, 2026. He lost while trying to pass Austin "
                     "Aries' record."),
            dict(name="Option C",
                 sub="Won the X title back at Lockdown on August 23, 2026 and gave it up that night "
                     "for a world title match."),
            dict(name="British J-Cup winner",
                 sub="2023, after reaching the final in 2022."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures. Reign lengths are computed from sourced start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Leon_Slater"),
        dict(k="Wrestling Inc", v="Wins the TNA World title at Bound for Glory 2026",
             href="https://wrestlinginc.com/2283341/leon-slater-wins-tna-world-title-bound-glory-main-event/"),
        dict(k="Wrestling Inc", v="Retains against Trey Miguel at Destination X",
             href="https://wrestlinginc.com/2317250/tna-world-champion-leon-slater-overcomes-trey-miguel-destination-x-main-event/"),
        dict(k="Wrestling Inc", v="Impact results, November 19, 2026",
             href="https://www.wrestlinginc.com/2321436/tna-thursday-night-impact-november-19-2026-results/"),
        dict(k="Heavy", v="The youngest TNA World Champion",
             href="https://heavy.com/sports/pro-wrestling/leon-slater-youngest-tna-world-champion/"),
        dict(k="Wrestling Inc", v="Contract status, October 2026",
             href="https://www.wrestlinginc.com/2285846/wwe-leon-slater-tna-deal-expire-2026-cruz-montana/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is the TNA World Champion?",
            a="Leon Slater, as of the November 19, 2026 Impact. He won the title from Nic Nemeth at Bound "
              "for Glory on October 11, 2026.",
            q_ld="Who is the current TNA World Champion?",
            a_ld="Leon Slater is the TNA World Champion as of the November 19, 2026 episode of TNA "
                 "Impact. He won the title from Nic Nemeth at Bound for Glory on October 11, 2026."),
        dict(
            q="How old was Leon Slater when he won the TNA World title?",
            a="22. Born September 27, 2004, he is the youngest world champion in TNA history.",
            q_ld="Is Leon Slater the youngest TNA World Champion?",
            a_ld="Yes. Leon Slater, born September 27, 2004, won the TNA World Championship at 22 on "
                 "October 11, 2026, the youngest world champion in TNA history."),
        dict(
            q="Did Leon Slater beat Nic Nemeth in their rematch?",
            a="Yes. On the Impact that aired November 19, 2026, Slater defended the title against Nemeth "
              "and won after Elijah hit Nemeth with an acoustic guitar.",
            q_ld="Did Leon Slater retain the TNA World Championship against Nic Nemeth?",
            a_ld="Yes. Leon Slater retained the TNA World Championship against Nic Nemeth on the TNA "
                 "Impact that aired November 19, 2026, taped in Calgary."),
        dict(
            q="How many times has Leon Slater been X Division Champion?",
            a="Twice. He beat Moose at Slammiversary on July 20, 2025 and held it 298 days. He won it back "
              "from Cedric Alexander at Lockdown on August 23, 2026 and gave it up that night for Option C.",
            q_ld="How many times has Leon Slater held the TNA X Division Championship?",
            a_ld="Leon Slater has held the TNA X Division Championship twice: from July 20, 2025 to May "
                 "14, 2026 (298 days), and on August 23, 2026, when he won it at Lockdown and vacated it "
                 "the same night by invoking Option C."),
        dict(
            q="What is Option C in TNA?",
            a="The X Division Champion can give up that title for a TNA World Championship match. Slater "
              "used it at Lockdown 2026 and won the world title at Bound for Glory.",
            q_ld="How did Leon Slater earn his TNA World title match?",
            a_ld="Leon Slater won the TNA X Division Championship at Lockdown on August 23, 2026 and "
                 "vacated it that night by invoking Option C, which earned him a TNA World Championship "
                 "match against Nic Nemeth at Bound for Glory."),
        dict(
            q="Has Leon Slater wrestled for WWE?",
            a="Yes, through the TNA partnership. He lost a tag match at Saturday Night's Main Event on "
              "December 13, 2025, lost to Oba Femi for the NXT title on January 6, 2026, and challenged "
              "Carmelo Hayes for the United States title on January 16, 2026.",
            q_ld="Has Leon Slater appeared in WWE?",
            a_ld="Yes. Leon Slater teamed with Je'Von Evans against AJ Styles and Dragon Lee at WWE "
                 "Saturday Night's Main Event on December 13, 2025, challenged Oba Femi for the NXT "
                 "Championship on January 6, 2026, and challenged Carmelo Hayes for the United States "
                 "Championship on SmackDown on January 16, 2026."),
        dict(
            q="Where is Leon Slater from?",
            a="Bradford, West Yorkshire, England. He was trained by Liam Slater and debuted in 2019 as "
              "Leon Blade.",
            q_ld="Where is Leon Slater from?",
            a_ld="Leon Slater is from Bradford, West Yorkshire, England. He was born on September 27, "
                 "2004 and debuted on May 5, 2019 under the name Leon Blade."),
        dict(
            q="When did Leon Slater join TNA?",
            a="Impact, now TNA, signed him in October 2023. He debuted at Turning Point on October 27, "
              "2023 with a win over Mark Haskins.",
            q_ld="When did Leon Slater debut in TNA?",
            a_ld="Leon Slater signed with Impact Wrestling, now TNA, in October 2023 and debuted at "
                 "Turning Point on October 27, 2023, beating Mark Haskins."),
        dict(
            q="Is Leon Slater going to WWE?",
            a="Unconfirmed. In October 2026 his TNA deal was reported to run through late 2026, and WWE "
              "was reported to expect him in NXT. No signing or extension had been confirmed in the "
              "sources found.",
            q_ld="When does Leon Slater's TNA contract end?",
            a_ld="As reported on October 13, 2026, Leon Slater's TNA contract was listed as running "
                 "through fall 2026, and WWE believed it would end at the end of 2026. No extension or "
                 "WWE signing had been confirmed."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Ring name", value="Leon Slater", sub="debuted as Leon Blade"),
        dict(label="Born", value="September 27, 2004", sub="Bradford, England &middot; age 22"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm (billed)"),
        dict(label="Weight", value="196 lb", sub="89 kg (billed)"),
        dict(label="Debut", value="May 5, 2019"),
        dict(label="Trained by", value="Liam Slater"),
        dict(label="TNA debut", value="October 27, 2023", sub="Turning Point"),
        dict(label="Finisher", value="Swanton 450"),
        dict(label="Status", value="TNA World Champion", sub="since October 11, 2026"),
        dict(label="Also known as", value="Leon Blade"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="2004-09-27",
    bornplace="Bradford, West Yorkshire, England",
    nationality="United Kingdom",
    height_cm=185,
    weight_kg=89,
    ld=dict(
        alternateName=["Leon Blade"],
        award=["TNA World Championship (1 reign, current as of November 19, 2026)",
               "TNA X Division Championship (2 reigns)",
               "Undisputed British Cruiserweight Championship (RevPro, 1 reign)",
               "British J-Cup (2023)",
               "TNA X-Division Star of the Year (2025)"],
        knowsAbout=["Professional wrestling", "TNA Wrestling", "X Division", "NXT"],
        description="Leon Slater is an English professional wrestler from Bradford. He became the "
                    "youngest TNA X Division Champion in 2025 and the youngest TNA World Champion at "
                    "Bound for Glory on October 11, 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Leon_Slater"],
    ),
)
