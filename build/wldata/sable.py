# -*- coding: utf-8 -*-
"""Sable - dossier data.

Compiled November 30, 2026 from data/sable.md. Every fact below is cited
there. She is a retired legend: last match July 1, 2004. The "now" fields
describe her real standing and invent no activity.

TV-PG rule for this page: her Attitude Era fame is told through matches,
titles and storylines. Magazine work is left out, and the 1999 exit gets one
plain sentence. Swimsuit contests are not record rows (they were not matches).

Deliberate omissions:
  * No Signature section. No star rating for any of her matches was verified,
    so the section is omitted and the page renumbers.
  * No walk-out theme band. Her entrance theme was not verified.
  * No career win-loss total. None was verified; record.total is the row count.
  * Vengeance 2003 and No Mercy 2003 are not rows: the sources conflict
    (see data/sable.md, the two flagged lines in the 2003 to 2004 section).
  * No socials: no verified official accounts.
"""

ROWS = [
    dict(result="W", date="1998-03-29", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XIV", opponent="Goldust & Luna Vachon",
         stip="Mixed tag with Marc Mero. Sable pinned Luna", title=""),
    dict(result="L", date="1998-04-26", promo="WWE",
         event="Unforgiven: In Your House", opponent="Luna Vachon",
         stip="Evening gown match. Marc Mero interfered", title=""),
    dict(result="W", date="1998-08-30", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="Marc Mero & Jacqueline",
         stip="Mixed tag with Edge, against her former partner", title=""),
    dict(result="L", date="1998-09-21", promo="WWE",
         event="Raw is War", opponent="Jacqueline",
         stip="For the reinstated title (taped September 15). Mero interfered",
         title="WWF Women's Championship"),
    dict(result="W", date="1998-11-15", promo="WWE", landmark=True,
         event="Survivor Series", opponent="Jacqueline",
         stip="Singles, Shane McMahon as guest referee. Wins the title",
         title="WWF Women's Championship"),
    dict(result="W", date="1999-01-24", promo="WWE",
         event="Royal Rumble", opponent="Luna Vachon",
         stip="Strap match. Retains with help from Tori",
         title="WWF Women's Championship"),
    dict(result="W", date="1999-03-28", promo="WWE", landmark=True,
         event="WrestleMania XV", opponent="Tori",
         stip="Singles, 5:06. Nicole Bass helps; Sable Bomb for the pin",
         title="WWF Women's Championship"),
    dict(result="L", date="1999-05-10", promo="WWE", landmark=True,
         event="Raw is War", opponent="Debra",
         stip="Evening gown match. Sable won it, but Commissioner Shawn Michaels gave Debra the title",
         title="WWF Women's Championship"),
    dict(result="W", date="2004-03-14", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XX", opponent="Stacy Keibler & Miss Jackie",
         stip="Evening gown tag with Torrie Wilson, Madison Square Garden", title=""),
    dict(result="W", date="2004-06-27", promo="WWE",
         event="The Great American Bash", opponent="Torrie Wilson",
         stip="Singles, won with a roll-up", title=""),
    dict(result="L", date="2004-07-01", promo="WWE", landmark=True,
         event="SmackDown", opponent="Torrie Wilson",
         stip="Singles rematch. Her last match", title=""),
]

DATA = dict(
    slug="sable",
    name="Sable",
    realname="Rena Marlette Greek",
    epithet="The Attitude Era Champion",
    hook="Record & Titles",
    art="sable",

    meta_desc=("Sable debuted at WrestleMania XII, broke out beside Marc Mero, and won the WWF "
               "Women's Championship at Survivor Series 1998, holding it 176 days. Full record, "
               "titles, rivalries and career."),
    og_desc=("Sable: WWF Women's Champion for 176 days in 1998 and 1999, three WrestleMania wins, "
             "and the 1998 split from Marc Mero that made her a headliner."),
    tw_desc="Sable: Women's Champion, three WrestleMania wins, and the face of the 1998 WWF women's division.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1996",
    height_imp="5&#8242;8&#8243;",
    weight_lb="120",
    world_titles="1",
    vitals_tagline="Sable Bomb",
    support_note="Profile &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/sable"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Sable_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWF Women's Champion 1998&ndash;99 &middot; three WrestleMania wins &middot; debuted at WrestleMania XII",
    hero_tag="Jacksonville, Florida &middot; <em>WWF/WWE &middot; 1996&ndash;1999 &middot; 2003&ndash;2004</em>",
    now_label="NOW",
    now_bold="Retired since 2004",
    now_tail=(" &middot; last match July 1, 2004 against Torrie Wilson; married to Brock Lesnar since "
              "2006 and rarely seen in public"),
    hstats=[
        dict(value="1",   x=True,  label="Women's Title"),
        dict(value="176", x=False, label="Day Title Reign"),
        dict(value="3",   x=False, label="WrestleMania Wins"),
        dict(value="1996", x=False, label="WrestleMania Debut"),
    ],
    ghost_link="From WrestleMania valet to Women's Champion in under three years",
    vlabel="Est. 1996 &middot; Jacksonville, Florida",
    mono="SB",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Sable</b> walked out at WrestleMania XII in March 1996 as a valet for Triple H, then "
        "known as Hunter Hearst Helmsley. Within three years she was the "
        "<b>WWF Women's Champion</b>. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">176</span>'
        '<span class="pull-cap">days as WWF Women&rsquo;s Champion, November 15, 1998 to May 10, 1999</span></span>'
        "She won the title from Jacqueline at Survivor Series on November 15, 1998, in St. Louis, "
        "with Shane McMahon as the guest referee. She held it for 176 days. WWE's own profile calls "
        "her a pioneer who broke new ground for women in the ring.",

        "She was born Rena Marlette Greek in Jacksonville, Florida, on August 8, 1967, and modeled "
        "for national brands from 1990. Her first run in the WWF was tied to Marc Mero, who became "
        "her on-screen partner in 1996. When Mero was hurt in February 1997, the crowd kept cheering "
        "her anyway. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1998</span>'
        '<span class="pull-cap">the year she split from Mero, beat him at SummerSlam with Edge, and won the title</span></span>'
        "By 1998 the split was the story. Sable won the WrestleMania XIV mixed tag with Mero on March "
        "29, lost to Luna Vachon at Unforgiven when Mero cost her, and teamed with Edge to beat Mero "
        "and Jacqueline at SummerSlam on August 30. Jacqueline took the reinstated title from her in "
        "September with Mero's help. Sable took it back in November.",

        "One title change is often told wrong. Sable did not lose the Women's Championship by losing "
        "a match. On the May 10, 1999 Raw is War in Orlando, she won an evening gown match against "
        "Debra. Commissioner Shawn Michaels then reversed the decision and awarded the title to "
        "Debra. That ruling, not a pinfall, ended her reign.",

        "She left the WWF in June 1999 after a contract dispute that was settled out of court that "
        "August. She came back on SmackDown on April 3, 2003, feuded with Stephanie McMahon and "
        "Torrie Wilson, and teamed with Wilson to win at WrestleMania XX in Madison Square Garden. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2004</span>'
        '<span class="pull-cap">her last match: a SmackDown loss to Torrie Wilson on July 1</span></span>'
        "Her last match was a SmackDown loss to Wilson on July 1, 2004, and WWE announced on August "
        "10, 2004 that she had left. She married Brock Lesnar on May 6, 2006. She has not wrestled "
        "since, and she is rarely seen in public.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWF/WWE"},
        stats=[
            ("1&times;", "Women's title"),
            ("176",      "Day reign"),
            ("3",        "WrestleMania wins"),
            ("5",        "Title matches listed"),
            ("2",        "Slammy Awards"),
            ("2004",     "Last match"),
        ],
        lead=("Eleven documented bouts from 1998 to 2004. This is a highlight set, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. "
              "Swimsuit contests are left out because they were not matches. Two 2003 bouts are "
              "left out because the sources disagree about them. Filter by match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Women's Championship"),
            ("176",      "Days held"),
            ("175",      "Days WWE recognizes"),
            ("2",        "Slammy Awards"),
        ],
        lead=("One reign, won at Survivor Series and ended by a commissioner's ruling. WWE counts "
              "175 days because one Raw aired on tape delay."),
        rows=[
            dict(ic="W", name="WWF Women's Championship", count="1",
                 sub="Won November 15, 1998 at Survivor Series in St. Louis from Jacqueline, with "
                     "Shane McMahon as guest referee &middot; retained against Luna Vachon in a "
                     "strap match at the Royal Rumble &middot; retained against Tori at WrestleMania "
                     "XV on March 28, 1999 &middot; lost May 10, 1999 on Raw is War when Shawn "
                     "Michaels awarded the title to Debra &middot; <b>176 days</b>"),
            dict(ic="S", name="Slammy Award", count="2",
                 sub="Two WWF Slammy Awards, per Wikipedia. The years were not confirmed for this "
                     "page."),
            dict(ic="K", name="Karate Fighters Holiday Tournament", count="1",
                 sub="December 16, 1996, per Wikipedia&rsquo;s list of her accomplishments"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Three alliances shaped her two runs.",
        cards=[
            dict(era="WWF &middot; 1996&ndash;1998",
                 name="Marc Mero &amp; Sable",
                 members="Marc Mero, Sable",
                 desc="Her first long pairing. She started at his side in 1996, became the bigger "
                      "draw while he was injured in 1997, and turned on him in 1998. The breakup "
                      "carried her to SummerSlam and the title."),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="Sable, Tori &amp; Nicole Bass",
                 members="Sable, Tori, Nicole Bass",
                 desc="Tori began as an admirer late in 1998 and helped her keep the title at the "
                      "Royal Rumble. By WrestleMania XV, Nicole Bass was her bodyguard and helped "
                      "her beat Tori."),
            dict(era="WWE &middot; 2003",
                 name="Mr. McMahon's confidante",
                 members="Sable, Mr. McMahon",
                 desc="The return-era alliance. She stood with Mr. McMahon through his feud with "
                      "his daughter Stephanie, including the night he beat Zach Gowen at Vengeance."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name, four different roles.",
        cards=[
            dict(mono="VA", era="WWF &middot; 1996", name="The WrestleMania valet",
                 desc="A former model escorting Hunter Hearst Helmsley to the ring at WrestleMania "
                      "XII against the Ultimate Warrior."),
            dict(mono="MM", era="WWF &middot; 1996&ndash;1998", name="Marc Mero's partner",
                 desc="The pairing that made her famous. Crowds cheered her louder than him, and "
                      "the 1998 split turned her into a wrestler in her own right."),
            dict(mono="CH", era="WWF &middot; 1998&ndash;1999", name="The champion",
                 desc="Survivor Series winner, Sable Bomb finisher, and a more arrogant champion by "
                      "1999, with a bodyguard and a stalker storyline around her."),
            dict(mono="RT", era="WWE &middot; 2003&ndash;2004", name="The SmackDown return",
                 desc="Mr. McMahon's ally, Stephanie McMahon's rival, and Torrie Wilson's partner "
                      "and opponent. It ended with a loss to Wilson on July 1, 2004."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Two WWF runs, eight years apart at the ends.",
        rows=[
            dict(year="1990", title="Modeling",
                 desc="Starts modeling for brands including L'Oréal, Pepsi and Guess?."),
            dict(year="1996", title="WrestleMania XII",
                 desc="Debuts in March as Hunter Hearst Helmsley's valet. Marc Mero becomes her "
                      "on-screen partner later that year."),
            dict(year="1997", title="The crowd picks her",
                 desc="Mero is injured in February. Sable's popularity keeps growing without him. "
                      "He returns in October as Marvelous Marc Mero."),
            dict(year="1998", title="The split and the title",
                 desc="Wins at WrestleMania XIV on March 29, loses to Luna Vachon at Unforgiven on "
                      "April 26, beats Mero and Jacqueline with Edge at SummerSlam on August 30, "
                      "loses the reinstated title to Jacqueline in September, and wins it back at "
                      "Survivor Series on November 15."),
            dict(year="1999", title="Champion, then gone",
                 desc="Retains at the Royal Rumble and at WrestleMania XV on March 28. Loses the "
                      "title to Debra by Shawn Michaels' ruling on May 10. Leaves the WWF in June."),
            dict(year="2003", title="SmackDown return",
                 desc="Returns April 3. Feuds with Torrie Wilson and Stephanie McMahon and stands "
                      "beside Mr. McMahon."),
            dict(year="2004", title="Last matches",
                 desc="Wins the WrestleMania XX tag with Wilson on March 14 and beats her at The "
                      "Great American Bash on June 27. Loses the July 1 rematch, her last match. "
                      "WWE announces her departure August 10."),
            dict(year="2006", title="Marriage and New Japan",
                 desc="Appears in New Japan Pro-Wrestling with Brock Lesnar from January 4, 2006 "
                      "through June 2007. They marry May 6, 2006."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women and the one man who defined her title run.",
        cards=[
            dict(name="Jacqueline",
                 desc="Her title rival. Jacqueline beat her for the reinstated Women's Championship "
                      "in September 1998 with Mero's help, and Sable won it from her at Survivor "
                      "Series that November. They were also on opposite sides of the SummerSlam "
                      "mixed tag."),
            dict(name="Marc Mero",
                 desc="Partner, then foil. He cost her at Unforgiven and on Raw in 1998. She and "
                      "Edge beat him at SummerSlam."),
            dict(name="Luna Vachon",
                 desc="Three meetings in a year: a WrestleMania XIV pin, an Unforgiven loss, and a "
                      "Royal Rumble strap match title defense in 1999."),
            dict(name="Torrie Wilson",
                 desc="Her main rival of 2003 and 2004 and her WrestleMania XX partner. They split "
                      "two singles matches in 2004, with Wilson winning the last one."),
            dict(name="Debra",
                 desc="The woman who ended the reign, by ruling rather than by pin, on May 10, 1999."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Screen roles during and after her first run, and three WWF video games.",
        rows=[
            dict(when="1998&ndash;2002", title="Television", kind="Screen",
                 desc="Guest roles on Pacific Blue (1998), First Wave (1999), Relic Hunter (2000) "
                      "and BUZZ (2002)."),
            dict(when="2001&ndash;03", title="Film", kind="Screen",
                 desc="Corky Romano (2001), Ariana's Quest (2002), The Final Victim (2003) and "
                      "Slaves of the Realm (2003)."),
            dict(when="1999&ndash;2004", title="Video games", kind="Game",
                 desc="Debuted in WWF Attitude, then appeared in SmackDown! Here Comes the Pain and "
                      "SmackDown! vs. Raw."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports, with the counting rules.",
        stats=[
            ("176", "Days as champion"),
            ("3",   "WrestleMania wins"),
            ("5",   "Title matches listed"),
        ],
        rows=[
            dict(name="WWF Women's Champion for 176 days",
                 sub="November 15, 1998 to May 10, 1999. WWE recognizes 175 days because the "
                     "closing Raw aired on tape delay."),
            dict(name="Three WrestleMania wins",
                 sub="WrestleMania XIV (1998, mixed tag with Marc Mero), WrestleMania XV (1999, "
                     "title defense against Tori) and WrestleMania XX (2004, tag with Torrie "
                     "Wilson)."),
            dict(name="Lost the title without losing the match",
                 sub="May 10, 1999: she won the evening gown match against Debra, and Shawn "
                     "Michaels awarded Debra the title anyway."),
            dict(name="Valet to champion in under three years",
                 sub="WrestleMania XII in March 1996 to the Survivor Series title win in November "
                     "1998."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia "
                  "bills her at 5'8\"; WWE.com lists 5'7\"."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/sable"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Sable_(wrestler)"),
        dict(k="Wikipedia", v="Women's Champions, 1956&ndash;2010",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Women%27s_Champions_(1956%E2%80%932010)"),
        dict(k="Wikipedia", v="WrestleMania XV",
             href="https://en.wikipedia.org/wiki/WrestleMania_XV"),
        dict(k="People", v="On her marriage to Brock Lesnar (2023)",
             href="https://uk.news.yahoo.com/brock-lesnars-wife-rena-sable-203339428.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/sable.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Sable win the WWF Women's Championship?",
            a="At <b>Survivor Series on November 15, 1998</b>, in St. Louis. She beat Jacqueline, "
              "with Shane McMahon as the special guest referee. It was her only reign.",
            q_ld="When did Sable win the WWF Women's Championship?",
            a_ld="Sable won the WWF Women's Championship at Survivor Series on November 15, 1998, "
                 "in St. Louis, defeating Jacqueline with Shane McMahon as special guest referee. "
                 "It was her only title reign."),
        dict(
            q="How long was Sable's title reign?",
            a="<b>176 days</b>, from November 15, 1998 to May 10, 1999. WWE recognizes 175 days "
              "because the Raw where she lost it aired on tape delay.",
            q_ld="How long was Sable's Women's Championship reign?",
            a_ld="Sable held the WWF Women's Championship for 176 days, from November 15, 1998 to "
                 "May 10, 1999. WWE recognizes the reign as 175 days because of a tape-delayed "
                 "broadcast."),
        dict(
            q="How did Sable lose the title?",
            a="On the May 10, 1999 Raw is War in Orlando, she won an evening gown match against "
              "Debra. Commissioner Shawn Michaels reversed the decision and awarded Debra the "
              "championship.",
            q_ld="How did Sable lose the WWF Women's Championship?",
            a_ld="Sable lost the WWF Women's Championship on May 10, 1999, on Raw is War in "
                 "Orlando. She won the match against Debra, but Commissioner Shawn Michaels "
                 "reversed the decision and awarded the title to Debra."),
        dict(
            q="Who was Sable's first WWF storyline partner?",
            a="Marc Mero. She first appeared at WrestleMania XII in March 1996 as Hunter Hearst "
              "Helmsley's valet, and Mero became her on-screen partner that year. They split in "
              "1998, and she beat him with Edge at SummerSlam.",
            q_ld="Who was Sable paired with in the WWF?",
            a_ld="Sable debuted at WrestleMania XII in March 1996 escorting Hunter Hearst "
                 "Helmsley, later Triple H. Marc Mero became her on-screen partner in 1996. They "
                 "split in 1998, and Sable and Edge beat Mero and Jacqueline at SummerSlam."),
        dict(
            q="Is Sable married to Brock Lesnar?",
            a="Yes. Sable, born Rena Greek, married Brock Lesnar on May 6, 2006.",
            q_ld="Is Sable married to Brock Lesnar?",
            a_ld="Yes. Sable, whose real name is Rena Lesnar (born Rena Marlette Greek), married "
                 "Brock Lesnar on May 6, 2006."),
        dict(
            q="When was Sable's last match?",
            a="<b>July 1, 2004</b>, a SmackDown loss to Torrie Wilson. Her last WWE appearance was "
              "on August 5, 2004, and WWE announced her departure on August 10, 2004.",
            q_ld="When was Sable's last wrestling match?",
            a_ld="Sable's last match was on SmackDown on July 1, 2004, a loss to Torrie Wilson. "
                 "WWE announced on August 10, 2004 that it had parted ways with her."),
        dict(
            q="Why did Sable leave the WWF in 1999?",
            a="She left in June 1999 after a contract dispute with the company, which was settled "
              "out of court that August. She returned in April 2003.",
            q_ld="Why did Sable leave the WWF in 1999?",
            a_ld="Sable left the WWF in June 1999 after a contract dispute with the company that "
                 "was settled out of court in August 1999. She returned to WWE in April 2003."),
        dict(
            q="Did Sable wrestle at WrestleMania?",
            a="Three times, and she won all three: the WrestleMania XIV mixed tag with Marc Mero, "
              "a title defense against Tori at WrestleMania XV, and a tag with Torrie Wilson at "
              "WrestleMania XX. She also appeared at WrestleMania XII as a valet.",
            q_ld="How many WrestleMania matches did Sable win?",
            a_ld="Sable won three WrestleMania matches: a mixed tag with Marc Mero at WrestleMania "
                 "XIV in 1998, a Women's Championship defense against Tori at WrestleMania XV in "
                 "1999, and a tag match with Torrie Wilson at WrestleMania XX in 2004."),
        dict(
            q="Is Sable in the WWE Hall of Fame?",
            a="No induction was found in any source checked for this page as of November 30, 2026.",
            q_ld="Is Sable in the WWE Hall of Fame?",
            a_ld="No WWE Hall of Fame induction for Sable was found in the sources checked as of "
                 "November 30, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Rena Marlette Greek", sub="Rena Lesnar since 2006"),
        dict(label="Born", value="August 8, 1967", sub="Jacksonville, Florida &middot; age 59"),
        dict(label="Billed from", value="Jacksonville, Florida"),
        dict(label="Height", value="5&#8242;8&#8243;",
             sub="173 cm per Wikipedia &middot; WWE.com lists 5&#8242;7&#8243;"),
        dict(label="Weight", value="120 lb", sub="54 kg &middot; billed"),
        dict(label="Debut", value="March 1996", sub="WrestleMania XII, as a valet"),
        dict(label="Title", value="WWF Women's Champion", sub="November 15, 1998 to May 10, 1999"),
        dict(label="Last match", value="July 1, 2004", sub="L to Torrie Wilson, SmackDown"),
        dict(label="Finishers", value="Sable Bomb &middot; TKO", sub="plus a superkick"),
        dict(label="Married", value="Brock Lesnar", sub="May 6, 2006"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1967-08-08",
    bornplace="Jacksonville, Florida, United States",
    nationality="United States",
    height_cm=173,
    weight_kg=54,
    ld=dict(
        alternateName=["Rena Mero", "Rena Lesnar", "Rena Marlette Greek"],
        award=["WWF Women's Championship (1 reign, 176 days, 1998-1999)",
               "Slammy Award (2 times)"],
        knowsAbout=["Professional wrestling", "WWE", "Women's professional wrestling",
                    "Attitude Era"],
        description="Sable (Rena Lesnar, born Rena Marlette Greek) is an American retired "
                    "professional wrestler. She debuted at WrestleMania XII in 1996, rose to fame "
                    "alongside Marc Mero, and won the WWF Women's Championship at Survivor Series "
                    "on November 15, 1998, holding it for 176 days. She returned to WWE from 2003 "
                    "to 2004 and married Brock Lesnar in 2006.",
        sameAs=["https://en.wikipedia.org/wiki/Sable_(wrestler)",
                "https://www.wwe.com/superstars/sable"],
    ),
)
