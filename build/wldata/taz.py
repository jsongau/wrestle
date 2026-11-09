# -*- coding: utf-8 -*-
"""Taz (Peter Senerchia) - dossier data.

Compiled November 9, 2026, from data/taz.md (every fact there carries a URL). New
page: there was no earlier Wrestle Lore profile to harvest. He is active as an
AEW color commentator; the latest appearance confirmed in a dated source is the
September 9, 2026 Dynamite broadcast (a Fightful headline, flagged in the .md).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No Observer star rating for any Taz match was
    confirmed in an opened source.
  * No walk-out band. His entrance themes were not confirmed in an opened source.
  * No social links. No official account was opened and verified this session.
  * No "pulse" section (needs a verified live X feed).
  * The 1994 ECW TV title change has no named opponent in the title history,
    so it lives in the titles section, not the record table. Undated bouts
    (the October 1993 NWA Bloodfest debut, the November 1999 loss to Rob Van Dam
    at November to Remember) are in prose only.
  * A 1998 arrest whose charges were dropped in October 1999 is left off the
    page: no conviction, not career-relevant.
  * Chris Benoit appears once, as plain text, in the 1995 tag title loss row
    (a title change in the record). He is never linked; the generator skips him.
"""

ROWS = [
    # ---- WWF, the Tazmaniac years
    dict(result="L", date="1991-08-19", promo="WWF",
         event="WWF taping", opponent="Ray Odyssey",
         stip="His first WWF match, as the Tazmaniac", title=""),
    # ---- ECW
    dict(result="W", date="1993-12-04", promo="ECW", type="tag", landmark=True,
         event="ECW Hardcore TV, Philadelphia", opponent="Tommy Dreamer & Shane Douglas",
         stip="With Kevin Sullivan; first title in ECW; aired December 14",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="1994-03-05", promo="ECW", type="tag",
         event="ECW live event, Philadelphia", opponent="The Bruise Brothers",
         stip="With Kevin Sullivan, rematch after the titles were held up",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1994-03-06", promo="ECW", type="tag",
         event="ECW Hardcore TV, Philadelphia", opponent="The Public Enemy",
         stip="With Kevin Sullivan; the second reign lasts one day",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1994-08-27", promo="ECW",
         event="NWA World title tournament, ECW Arena", opponent="Shane Douglas",
         stip="Quarterfinal; Douglas won the tournament that night",
         title="NWA World Heavyweight (vacant)"),
    dict(result="W", date="1995-02-04", promo="ECW", type="tag",
         event="Double Tables, Philadelphia", opponent="The Public Enemy",
         stip="With Sabu, as the Dangerous Alliance; opponent inferred from the title lineage",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1995-02-25", promo="ECW", type="tag",
         event="Return of the Funker, Philadelphia", opponent="Dean Malenko & Chris Benoit",
         stip="With Sabu; titles lost to Triple Threat after 21 days",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="1997-02-24", promo="ECW",
         event="WWF Raw (ECW invasion)", opponent="Mikey Whipwreck",
         stip="ECW showcase match on WWF television", title=""),
    dict(result="W", date="1997-04-13", promo="ECW", landmark=True,
         event="Barely Legal", opponent="Sabu",
         stip="Tazmission, 17:49; ECW's first pay-per-view; Bill Alfonso joined Sabu and RVD after",
         title=""),
    dict(result="L", date="1997-06-07", promo="ECW",
         event="Wrestlepalooza", opponent="Sabu",
         stip="The rematch", title=""),
    dict(result="W", date="1997-06-07", promo="ECW", landmark=True,
         event="Wrestlepalooza", opponent="Shane Douglas",
         stip="Later the same night; starts a 267-day reign with 43 defenses",
         title="ECW World Television Championship"),
    dict(result="L", date="1998-03-01", promo="ECW",
         event="Living Dangerously, Asbury Park", opponent="Bam Bam Bigelow",
         stip="Both men went through the ring, 13:37; the 267-day reign ends",
         title="ECW World Television Championship"),
    dict(result="W", date="1998-08-02", promo="ECW",
         event="Heat Wave, Dayton", opponent="Bam Bam Bigelow",
         stip="Falls count anywhere, Tazmission, 13:21",
         title="FTW Heavyweight Championship"),
    dict(result="L", date="1998-12-19", promo="ECW",
         event="ECW Hardcore TV, Philadelphia", opponent="Sabu",
         stip="Triple threat; ends the first FTW reign at 219 days",
         title="FTW Heavyweight Championship"),
    dict(result="W", date="1999-01-10", promo="ECW", landmark=True,
         event="Guilty as Charged, Kissimmee", opponent="Shane Douglas",
         stip="Ends Douglas's 406-day reign; Taz holds the title 252 days",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1999-03-21", promo="ECW", landmark=True,
         event="Living Dangerously, Asbury Park", opponent="Sabu",
         stip="Extreme Death match; unifies the FTW title into the world title",
         title="ECW World Heavyweight + FTW"),
    dict(result="L", date="1999-09-19", promo="ECW", type="tag", landmark=True,
         event="Anarchy Rulz, Villa Park", opponent="Mike Awesome & Masato Tanaka",
         stip="Three-way dance; Taz eliminated first, Awesome won the title",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1999-11-13", promo="ECW",
         event="ECW Hardcore TV", opponent="Mike Awesome",
         stip="Title rematch", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-04-13", promo="ECW", landmark=True,
         event="ECW on TNN, Indianapolis", opponent="Mike Awesome",
         stip="A WWF contracted Taz takes the title back after Awesome signed with WCW; aired April 14",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="2000-04-22", promo="ECW",
         event="CyberSlam, Philadelphia", opponent="Tommy Dreamer",
         stip="Ends the nine-day second reign; Justin Credible beat Dreamer the same night",
         title="ECW World Heavyweight Championship"),
    # ---- WWF
    dict(result="W", date="2000-01-23", promo="WWF", landmark=True,
         event="Royal Rumble, Madison Square Garden", opponent="Kurt Angle",
         stip="WWF debut, opening match; Tazzmission, Angle passed out, 3:16; ends Angle's unbeaten run",
         title=""),
    dict(result="W", date="2000-04-02", promo="WWF", type="tag",
         event="WrestleMania 2000, Anaheim", opponent="13-man Hardcore battle royal",
         stip="Won the Hardcore title twice inside the match; next champions listed Viscera, then Crash Holly",
         title="WWF Hardcore Championship"),
    dict(result="W", date="2000-04-11", promo="WWF",
         event="SmackDown taping, Tampa", opponent="Hardcore title change",
         stip="Third reign, lost to Crash Holly the same night; aired April 13",
         title="WWF Hardcore Championship"),
    dict(result="L", date="2000-04-20", promo="WWF",
         event="SmackDown", opponent="Triple H",
         stip="Singles", title=""),
    dict(result="W", date="2002-01-07", promo="WWF", type="tag", landmark=True,
         event="Raw, Madison Square Garden", opponent="The Dudley Boyz",
         stip="With Spike Dudley, hardcore match; Spike pinned Bubba Ray through a table",
         title="WWF Tag Team Championship"),
    dict(result="W", date="2002-01-20", promo="WWF", type="tag",
         event="Royal Rumble, Atlanta", opponent="The Dudley Boyz",
         stip="With Spike Dudley; D-Von taps to the Tazzmission, 5:06",
         title="WWF Tag Team Championship"),
    dict(result="L", date="2002-02-19", promo="WWF", type="tag",
         event="SmackDown taping (aired February 21)", opponent="Billy & Chuck",
         stip="With Spike Dudley; titles lost",
         title="WWF Tag Team Championship"),
    # ---- WWE
    dict(result="W", date="2006-06-11", promo="WWE", landmark=True,
         event="ECW One Night Stand", opponent="Jerry Lawler",
         stip="His last match, four years after he moved to the booth", title=""),
]

DATA = dict(
    slug="taz",
    name="Taz",
    realname="Peter Senerchia",
    epithet="The Human Suplex Machine",
    hook="Record, Titles & the Booth",
    art="taz",

    meta_desc=("Taz, the Human Suplex Machine: two-time ECW World champion, inaugural FTW "
               "champion, ECW Triple Crown winner, the WWF debut that beat Kurt Angle at the 2000 "
               "Royal Rumble, World Tag champion with Spike Dudley, and the voice of SmackDown, "
               "Impact and AEW. Full sourced record and career."),
    og_desc=("Red Hook's Human Suplex Machine: the Sabu feud, the FTW belt he invented, the ECW "
             "World title, the Kurt Angle debut, and three decades behind the desk, all sourced."),
    tw_desc="Taz: built a world title out of a painted TV belt, then beat Kurt Angle in his WWF debut.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1987",
    height_imp="5&#8242;9&#8243;",
    weight_lb="240",
    world_titles="2",
    vitals_tagline="Human Suplex Machine",
    support_note="Watch &middot; Listen &middot; Verify",
    sp_items=[
        dict(ic="AEW", title="AEW Dynamite", sub="He calls it weekly",
             tag="Watch", href="https://www.allelitewrestling.com/"),
        dict(ic="ECW", title="ECW on Peacock", sub="The original ECW library",
             tag="Watch", href="https://www.peacocktv.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography",
             tag="Read", href="https://en.wikipedia.org/wiki/Taz_(wrestler)"),
        dict(ic="FTW", title="FTW Championship", sub="The title he owns",
             tag="Read", charity=True, href="https://en.wikipedia.org/wiki/FTW_Championship"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time ECW World champion &middot; inaugural FTW champion &middot; the debut that beat Kurt Angle",
    hero_tag="Brooklyn, New York &middot; billed from the Red Hook section of Brooklyn &middot; <em>ECW "
             "&middot; WWF &middot; TNA &middot; AEW &middot; 1987&ndash;2006 in the ring</em>",
    now_label="NOW",
    now_bold="AEW color commentator",
    now_tail=(" &middot; back on the Dynamite desk since January 21, 2026 after shoulder "
              "replacement surgery; last confirmed on the September 9, 2026 broadcast; Hardcore "
              "Hall of Fame, Class of 2025"),
    hstats=[
        dict(value="2",   x=True,  label="ECW World Titles"),
        dict(value="3",   x=True,  label="ECW Tag Titles"),
        dict(value="267", x=False, label="Day ECW TV Title Reign"),
        dict(value="3:16", x=False, label="To Tap Kurt Angle"),
    ],
    ghost_link="From the Tazmaniac to the man who owns the FTW belt",
    vlabel="Est. 1987 &middot; Brooklyn, New York",
    mono="TZ",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Taz</b> turned a broken neck into the most feared act in ECW. He was a 5-foot-9 judo "
        "black belt from Brooklyn who threw people on their heads, choked them out with the "
        "Tazmission. As the Human Suplex Machine "
        "he won the ECW World Television Championship from Shane Douglas on June 7, 1997 and "
        "held it 267 days with 43 defenses. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">267</span>'
        '<span class="pull-cap">days as ECW World Television Champion, June 7, 1997 to March 1, 1998, with 43 defenses</span></span>'
        "When he lost it to Bam Bam Bigelow, he did not wait for a rematch. On May 14, 1998 he "
        "painted a TV belt orange, called it the FTW Heavyweight Championship and declared "
        "himself its first champion. On January 10, 1999 he beat Douglas for the real ECW World "
        "Heavyweight Championship at Guilty as Charged and ended a 406-day reign.",

        "He started as the Tazmaniac. Johnny Rodz trained him, he debuted in Puerto Rico on June "
        "3, 1987, and he lost a WWF match to Ray Odyssey in 1991. In ECW he won the World Tag "
        "Team Championship twice with Kevin Sullivan and once with Sabu. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4th</span>'
        '<span class="pull-cap">man to complete the ECW Triple Crown: world, television and tag team titles</span></span>'
        "A spike piledriver on July 20, 1995 hurt his neck badly. He came back that December at "
        "Holiday Hell as Taz, with referee Bill Alfonso as his mouthpiece. The feud with Sabu "
        "headlined ECW's first pay-per-view, Barely Legal, on April 13, 1997. Taz won with the "
        "Tazmission in 17:49. Then Alfonso pulled a Sabu shirt from under his Taz shirt and "
        "walked out with Sabu and Rob Van Dam.",

        "The WWF kept him off TV until the 2000 Royal Rumble at Madison Square Garden. Kurt Angle "
        "was unbeaten and his opponent was unannounced. Tazz walked out and choked him "
        "unconscious in 3:16. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">19,231</span>'
        '<span class="pull-cap">fans in Madison Square Garden for his WWF debut, January 23, 2000</span></span>'
        "In April 2000 he won the WWF Hardcore Championship three times in ten days. Between "
        "those reigns he went back to ECW and took its world title from Mike Awesome, who had "
        "signed with WCW while still champion. He lost it to Tommy Dreamer nine days later. On "
        "January 7, 2002 he and his former student Spike Dudley beat the Dudley Boyz for the "
        "World Tag Team Championship. That June he retired from full-time wrestling and moved "
        "to the SmackDown announce desk.",

        "His last match came four years later. He beat Jerry Lawler at ECW One Night Stand on "
        "June 11, 2006. WWE announced his exit on April 3, 2009. He joined TNA that July as "
        "Samoa Joe's adviser, called Impact from August 2009, and in January 2013 revealed "
        "himself as a member of Aces &amp; Eights at Bully Ray's wedding. TNA announced his "
        "departure on April 15, 2015. After CBS Sports Radio, AEW hired him in 2019. He brought "
        "back the FTW title for Brian Cage, led Team Taz, and watched his son Hook hold the "
        "belt three times before Hook retired it and handed it back on September 25, 2024. Taz "
        "had a knee replacement in late 2024 and a shoulder replacement in October 2025, and "
        "returned to Dynamite commentary on January 21, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ECW", "WWF", "WWE"],
        promo_labels={"ECW": "ECW", "WWF": "WWF", "WWE": "WWE"},
        stats=[
            ("2&times;", "ECW World titles"),
            ("2&times;", "FTW titles"),
            ("2&times;", "ECW TV titles"),
            ("3&times;", "ECW Tag titles"),
            ("3&times;", "WWF Hardcore titles"),
            ("2006",     "Last match"),
        ],
        lead=("Twenty-eight documented bouts and title changes from 1991 to 2006, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published "
              "because none was verified. The May 14, 1998 FTW title debut is not in this table "
              "because he declared himself champion without a match. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "ECW World Heavyweight"),
            ("2&times;", "FTW Heavyweight"),
            ("3&times;", "ECW World Tag Team"),
            ("2025",     "Hardcore Hall of Fame"),
        ],
        lead=("Every major ECW title, a belt he invented and still owns, and gold in the WWF "
              "before he moved to the desk."),
        rows=[
            dict(ic="W", name="ECW World Heavyweight Championship", count="2",
                 sub="January 10, 1999, Guilty as Charged, Kissimmee, over Shane Douglas; <b>252 "
                     "days</b> (251 recognized) until Mike Awesome won a three-way at Anarchy Rulz, "
                     "September 19, 1999 &middot; April 13, 2000, ECW on TNN, Indianapolis, over "
                     "Awesome; 9 days; lost to Tommy Dreamer at CyberSlam, April 22, 2000"),
            dict(ic="FTW", name="FTW Heavyweight Championship", count="2",
                 sub="Inaugural champion &middot; introduced May 14, 1998 at It Ain&rsquo;t "
                     "Seinfeld, Queens; 219 days until Sabu won a triple threat December 19, 1998 "
                     "&middot; regained March 21, 1999 at Living Dangerously and unified with the "
                     "world title that night &middot; revived by Taz in AEW in 2020 and retired by "
                     "Hook in 2024; Taz owns the rights"),
            dict(ic="TV", name="ECW World Television Championship", count="2",
                 sub="March 5, 1994, as the Tazmaniac, one day &middot; June 7, 1997, Wrestlepalooza, "
                     "over Shane Douglas; 267 days and 43 defenses; lost to Bam Bam Bigelow March "
                     "1, 1998 at Living Dangerously"),
            dict(ic="T", name="ECW World Tag Team Championship", count="3",
                 sub="With Kevin Sullivan, December 4, 1993, over Tommy Dreamer and Shane Douglas "
                     "(63 days) &middot; with Sullivan, March 5, 1994, over the Bruise Brothers "
                     "(one day) &middot; with Sabu, February 4, 1995 at Double Tables (21 days)"),
            dict(ic="3C", name="ECW Triple Crown", count="1",
                 sub="The fourth wrestler to hold the world, television and tag team titles"),
            dict(ic="H", name="WWF Hardcore Championship", count="3",
                 sub="Twice on April 2, 2000 in the 13-man Hardcore battle royal at WrestleMania "
                     "2000 &middot; once on April 11, 2000 at a SmackDown taping in Tampa; every "
                     "reign ended the same day"),
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Spike Dudley &middot; January 7, 2002, Raw, Madison Square Garden, over "
                     "the Dudley Boyz &middot; retained at the Royal Rumble &middot; lost to Billy "
                     "and Chuck in February 2002"),
            dict(ic="LH", name="IWCCW Light Heavyweight Championship", count="1",
                 sub="1991, about six months"),
            dict(ic="HOF", name="Hardcore Hall of Fame", count="1",
                 sub="Class of 2025 &middot; also VCW Hall of Fame, 2018"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, a mouthpiece, a biker gang and a team named after him.",
        cards=[
            dict(era="ECW &middot; 1993",
                 name="The Tazmaniacs",
                 members="The Tazmaniac, Joe Chetti",
                 desc="His first ECW act, debuting at NWA Bloodfest in October 1993."),
            dict(era="ECW &middot; 1993&ndash;1994",
                 name="Tazmaniac and Kevin Sullivan",
                 members="The Tazmaniac, Kevin Sullivan",
                 desc="Two ECW World Tag Team Championship reigns. The second lasted one day "
                      "before the Public Enemy took the belts on March 6, 1994."),
            dict(era="ECW &middot; 1995",
                 name="The Dangerous Alliance",
                 members="The Tazmaniac, Sabu",
                 desc="One tag title reign from February 4, 1995, three weeks long. Two years "
                      "later the partners headlined ECW's first pay-per-view against each other."),
            dict(era="ECW &middot; 1995&ndash;1997",
                 name="Taz and Bill Alfonso",
                 members="Taz; referee turned manager Bill Alfonso",
                 desc="Alfonso talked for him from the November 1995 heel turn until Barely "
                      "Legal, when he revealed a Sabu shirt and switched sides."),
            dict(era="WWF &middot; 2002",
                 name="Tazz and Spike Dudley",
                 members="Tazz, Spike Dudley",
                 desc="Teacher and student. They took the World Tag titles from the Dudley Boyz "
                      "in a hardcore match at Madison Square Garden."),
            dict(era="TNA &middot; 2013",
                 name="Aces &amp; Eights",
                 members="Bully Ray, Mr. Anderson, Knux, Wes Brisco, Garett Bischoff, D'Lo Brown, Taz",
                 desc="The commentator unmasked himself as a member at the January 17, 2013 "
                      "wedding of Bully Ray and Brooke Hogan."),
            dict(era="AEW &middot; 2020&ndash;",
                 name="Team Taz",
                 members="Brian Cage, Ricky Starks, Will Hobbs; led by Taz",
                 desc="Built around Brian Cage, who received the revived FTW title on July 2, "
                      "2020. Ricky Starks joined, then Will Hobbs on November 18, 2020."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Every name he used, from Puerto Rico to the AEW desk.",
        cards=[
            dict(mono="TM", era="WWC &middot; IWCCW &middot; ECW &middot; 1987&ndash;1995",
                 name="The Tazmaniac",
                 desc="Also billed as Kid Krush, the Tasmanian Devil and Battlemaniac Taz. Five "
                      "ECW tag and TV title reigns came under this name."),
            dict(mono="TZ", era="ECW &middot; 1995&ndash;2000", name="Taz, the Human Suplex Machine",
                 desc="Returned December 19, 1995 at Holiday Hell after the neck injury. Tazplexes, "
                      "the Tazmission, and Bill Alfonso doing the talking."),
            dict(mono="FTW", era="ECW &middot; 1998&ndash;1999", name="FTW Heavyweight Champion",
                 desc="The rogue champion with an orange belt he made himself, until he unified it "
                      "with the real world title."),
            dict(mono="TZ", era="WWF &middot; 2000&ndash;2002", name="Tazz",
                 desc="A second z on signing. The Angle debut, the Hardcore title, a heel run "
                      "against Jerry Lawler, the voice of the Alliance in 2001, and the World Tag "
                      "titles with Spike."),
            dict(mono="MIC", era="WWE &middot; 2002&ndash;2009", name="Tazz on SmackDown",
                 desc="Full-time broadcaster from June 2002, with Michael Cole among his partners, until his "
                      "contract ran out before WrestleMania 25."),
            dict(mono="A8", era="TNA &middot; 2009&ndash;2015", name="Taz on Impact",
                 desc="Samoa Joe's adviser, then Impact color commentator from August 20, 2009, "
                      "and in 2013 a member of Aces &amp; Eights."),
            dict(mono="AEW", era="AEW &middot; 2019&ndash;present", name="Taz, the AEW voice",
                 desc="Dynamite, Rampage, Team Taz, the revived FTW title, and a booth seat beside "
                      "Excalibur and Tony Schiavone."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A judo black belt from Brooklyn who became ECW's champion and then its loudest voice.",
        rows=[
            dict(year="1987", title="Debut in Puerto Rico",
                 desc="Trained by Johnny Rodz, he debuts for the World Wrestling Council in San "
                      "Juan on June 3."),
            dict(year="1991", title="A WWF job match",
                 desc="Loses to Ray Odyssey as the Tazmaniac on August 19. He also holds the "
                      "IWCCW Light Heavyweight title for about six months."),
            dict(year="1993", title="ECW",
                 desc="Debuts at NWA Bloodfest in October with Joe Chetti and wins the ECW tag "
                      "titles with Kevin Sullivan on December 4."),
            dict(year="1994", title="Two titles in one night",
                 desc="Wins the tag titles again with Sullivan and the TV title on March 5, and "
                      "loses both within a day. Loses to Shane Douglas in the NWA tournament in "
                      "August."),
            dict(year="1995", title="The neck injury",
                 desc="Tag champion with Sabu in February. A spike piledriver on July 20 injures "
                      "his neck. He turns heel with Bill Alfonso in November and returns as Taz "
                      "on December 19."),
            dict(year="1997", title="Barely Legal",
                 desc="Beats Mikey Whipwreck on Raw in February, beats Sabu at ECW's first "
                      "pay-per-view on April 13, and wins the TV title from Shane Douglas on June 7."),
            dict(year="1998", title="The FTW belt",
                 desc="Loses the TV title to Bam Bam Bigelow on March 1 and declares himself FTW "
                      "champion on May 14. Beats Bigelow at Heat Wave in August; Sabu takes the "
                      "belt in December."),
            dict(year="1999", title="ECW World Heavyweight Champion",
                 desc="Beats Shane Douglas on January 10, unifies the FTW title by beating Sabu on "
                      "March 21, and loses the title to Mike Awesome at Anarchy Rulz on September "
                      "19. Signs with the WWF in December."),
            dict(year="2000", title="The Angle debut",
                 desc="Beats Kurt Angle at the Royal Rumble on January 23. Wins the Hardcore title "
                      "three times in April and the ECW title back from Awesome on April 13, then "
                      "loses it to Tommy Dreamer on April 22. Feuds with Jerry Lawler that summer."),
            dict(year="2001", title="Voice of the Alliance",
                 desc="Speaks for the WCW and ECW Alliance during the Invasion, then leaves it "
                      "before Survivor Series."),
            dict(year="2002", title="Tag champion, then the booth",
                 desc="Wins the World Tag titles with Spike Dudley on January 7 and retires from "
                      "full-time wrestling in June to call SmackDown."),
            dict(year="2006", title="Last match",
                 desc="Beats Jerry Lawler at ECW One Night Stand on June 11."),
            dict(year="2009", title="WWE to TNA",
                 desc="WWE announces his exit on April 3. He debuts at TNA Victory Road on July 19 "
                      "and joins the Impact booth on August 20."),
            dict(year="2013", title="Aces &amp; Eights",
                 desc="Unmasks as a member at Bully Ray's wedding on January 17."),
            dict(year="2015", title="Out of TNA",
                 desc="TNA announces his departure on April 15."),
            dict(year="2018", title="Taz and The Moose",
                 desc="Co-hosts a morning show on CBS Sports Radio with Marc Malusis until "
                      "December 2019."),
            dict(year="2020", title="AEW, Team Taz and the FTW title",
                 desc="Dynamite debut on January 1, multi-year deal announced January 16. Revives "
                      "the FTW title for Brian Cage on July 2 and builds Team Taz."),
            dict(year="2021", title="Hook debuts",
                 desc="His son Hook wrestles his first AEW match on December 10. Taz becomes a "
                      "permanent Rampage commentator on August 13."),
            dict(year="2024", title="The FTW belt comes home",
                 desc="Hook retires the FTW title and hands it to his father on September 25. "
                      "Taz is written off TV in October for knee replacement surgery."),
            dict(year="2026", title="Back at the desk",
                 desc="Returns to Dynamite commentary on January 21 after shoulder replacement "
                      "surgery. Last confirmed on the September 9 broadcast."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who tried to beat him and survived.",
        cards=[
            dict(name="Sabu",
                 desc="Tag partners in 1995. The feud headlined Barely Legal, where Taz won with "
                      "the Tazmission in 17:49. Sabu won the Wrestlepalooza rematch and the FTW "
                      "title in December 1998. Taz won the Extreme Death match that unified the "
                      "belts on March 21, 1999."),
            dict(name="Shane Douglas",
                 desc="Beat the Tazmaniac in the 1994 NWA tournament. Taz took his TV title in "
                      "June 1997 and his world title at Guilty as Charged in January 1999."),
            dict(name="Bam Bam Bigelow",
                 desc="Turned on Taz at Hostile City Showdown in January 1998. He won the TV title "
                      "at Living Dangerously, where both men went through the ring. Taz evened it "
                      "at Heat Wave on August 2, 1998."),
            dict(name="Mike Awesome",
                 desc="Took the world title at Anarchy Rulz in 1999 and won the rematch. When he "
                      "signed with WCW as champion, Taz came back from the WWF and took it from "
                      "him on April 13, 2000."),
            dict(name="Kurt Angle",
                 desc="Unbeaten until the night of January 23, 2000. Taz made his WWF debut in "
                      "the opening match at the Royal Rumble and choked him out in 3:16."),
            dict(name="Jerry Lawler",
                 desc="The summer 2000 WWF feud, at SummerSlam and Unforgiven. Taz beat him again "
                      "in his final match at ECW One Night Stand in 2006."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Broadcasting",
        lead="He has spent more years at a headset than in a ring.",
        rows=[
            dict(when="2002&ndash;09", title="SmackDown", kind="TV",
                 desc="Color commentator after retiring from full-time wrestling in June 2002, "
                      "until his WWE contract ended before WrestleMania 25."),
            dict(when="2009&ndash;15", title="TNA Impact", kind="TV",
                 desc="Replaced Don West as color commentator on August 20, 2009. Gut Check "
                      "judge from May 2012."),
            dict(when="2018&ndash;19", title="Taz and The Moose", kind="Radio",
                 desc="CBS Sports Radio, weekdays 6 to 9 a.m. Eastern, with Marc Malusis."),
            dict(when="Podcast", title="The Taz Show", kind="Podcast",
                 desc="First called The Human Podcast Machine. Now discontinued."),
            dict(when="2020&ndash;", title="AEW Dynamite", kind="TV",
                 desc="Debut on January 1, 2020; full-time from June 2022. Wrestling Observer "
                      "Best Non-Wrestler, 2020."),
            dict(when="2021&ndash;", title="AEW Rampage", kind="TV",
                 desc="Permanent commentator from August 13, 2021."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("267",  "Day TV title reign"),
            ("43",   "TV title defenses"),
            ("3:16", "To tap Kurt Angle"),
        ],
        rows=[
            dict(name="Ended Kurt Angle's unbeaten run in his WWF debut",
                 sub="Royal Rumble, January 23, 2000, Madison Square Garden: technical submission, "
                     "3:16, in front of 19,231."),
            dict(name="Won the main event of ECW's first pay-per-view",
                 sub="Barely Legal, April 13, 1997: beat Sabu with the Tazmission in 17:49."),
            dict(name="A 267-day ECW TV title reign with 43 defenses",
                 sub="June 7, 1997 to March 1, 1998."),
            dict(name="Inaugural FTW Heavyweight Champion",
                 sub="Created the title on May 14, 1998, unified it in 1999, revived it in AEW in "
                     "2020, and owns its rights today."),
            dict(name="Fourth ECW Triple Crown Champion",
                 sub="World, television and tag team titles."),
            dict(name="Ended a 406-day world title reign",
                 sub="Beat Shane Douglas at Guilty as Charged, January 10, 1999."),
            dict(name="Three Hardcore title reigns in ten days",
                 sub="Two at WrestleMania 2000 on April 2 and one at a SmackDown taping on April 11."),
            dict(name="Wrestling Observer Best Non-Wrestler, 2020",
                 sub="Awarded for 2020, his first full year with AEW."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Title "
                  "reign lengths follow the Wikipedia title histories."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Taz_(wrestler)"),
        dict(k="Wikipedia", v="ECW World Heavyweight title history",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="FTW Championship", href="https://en.wikipedia.org/wiki/FTW_Championship"),
        dict(k="Wikipedia", v="ECW World Television title history",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Television_Champions"),
        dict(k="Wikipedia", v="Royal Rumble 2000", href="https://en.wikipedia.org/wiki/Royal_Rumble_(2000)"),
        dict(k="Wikipedia", v="ECW Barely Legal", href="https://en.wikipedia.org/wiki/ECW_Barely_Legal"),
        dict(k="TPWW", v="Commentary return, January 21, 2026",
             href="https://www.tpww.net/2026/01/aew-dynamite-notes-taz-makes-commentary-return-alec-price-jordan-oliver-make-official-aew-in-ring-debut-thekla-accepts-kris-statlanders-challenge-tnt-title-match-moved-to-1-28-show-aew-women"),
        dict(k="Fightful", v="Latest Taz news", href="https://www.fightful.com/tag/taz/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/taz.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Taz's real name?",
            a="Peter Senerchia. He was born October 11, 1967 in Brooklyn, New York, and is billed "
              "from the Red Hook section of Brooklyn. He also wrestled as the Tazmaniac and, in "
              "the WWF, as Tazz.",
            q_ld="What is Taz's real name?",
            a_ld="Taz's real name is Peter Senerchia. He was born on October 11, 1967 in Brooklyn, "
                 "New York, and has also worked as the Tazmaniac and Tazz."),
        dict(
            q="How many times was Taz ECW World Heavyweight Champion?",
            a="Twice. He beat Shane Douglas at Guilty as Charged on January 10, 1999 and held the "
              "title 252 days until Mike Awesome won a three-way at Anarchy Rulz. He won it back "
              "from Awesome on April 13, 2000 and lost it to Tommy Dreamer nine days later at "
              "CyberSlam.",
            q_ld="How many times was Taz ECW World Heavyweight Champion?",
            a_ld="Taz was ECW World Heavyweight Champion twice: from January 10, 1999, when he beat "
                 "Shane Douglas at Guilty as Charged, to September 19, 1999, and from April 13, "
                 "2000, when he beat Mike Awesome, to April 22, 2000, when he lost to Tommy Dreamer."),
        dict(
            q="Who did Taz beat in his WWF debut?",
            a="Kurt Angle, in the opening match of the Royal Rumble at Madison Square Garden on "
              "January 23, 2000. Angle passed out in the Tazzmission at 3:16, the first loss of "
              "his unbeaten run.",
            q_ld="Who did Taz beat in his WWF debut?",
            a_ld="Taz, then called Tazz, beat Kurt Angle by technical submission with the "
                 "Tazzmission in 3:16 at the Royal Rumble on January 23, 2000 at Madison Square "
                 "Garden. It ended Angle's undefeated streak."),
        dict(
            q="What is the FTW Championship?",
            a="A title Taz created for himself on May 14, 1998 at It Ain't Seinfeld, using an "
              "orange-painted TV belt. He held it twice, then unified it with the ECW World title "
              "by beating Sabu on March 21, 1999. He revived it in AEW for Brian Cage in July "
              "2020. Ricky Starks and Hook held it after Cage, and Hook retired it on September "
              "25, 2024. Taz owns the rights; it was not part of the ECW assets WWE bought.",
            q_ld="What is the FTW Championship?",
            a_ld="The FTW Championship is a title Taz introduced in ECW on May 14, 1998. He held it "
                 "twice and unified it with the ECW World Heavyweight Championship on March 21, "
                 "1999. Taz revived it in AEW in 2020, where Brian Cage, Ricky Starks and Hook "
                 "held it before Hook retired it on September 25, 2024. Taz owns the rights."),
        dict(
            q="Is Hook Taz's son?",
            a="Yes. Hook is Tyler Cole Senerchia, born May 4, 1999. He debuted in AEW on December "
              "10, 2021 and held his father's FTW Championship three times before retiring it "
              "and handing it back to Taz on September 25, 2024.",
            q_ld="Is Hook the son of Taz?",
            a_ld="Yes. AEW wrestler Hook, Tyler Cole Senerchia, is the son of Taz. He debuted in "
                 "AEW on December 10, 2021 and held the FTW Championship three times."),
        dict(
            q="Who won Taz vs Sabu at Barely Legal?",
            a="Taz, by submission with the Tazmission after 17:49, on April 13, 1997 at the ECW "
              "Arena. It was ECW's first pay-per-view. After the match Bill Alfonso revealed a "
              "Sabu shirt and joined Sabu and Rob Van Dam.",
            q_ld="Who won Taz vs Sabu at ECW Barely Legal?",
            a_ld="Taz beat Sabu by submission with the Tazmission in 17:49 at ECW Barely Legal on "
                 "April 13, 1997, ECW's first pay-per-view."),
        dict(
            q="Did Taz hold the WWF Tag Team Championship?",
            a="Yes, once, with Spike Dudley. They beat the Dudley Boyz in a hardcore match on Raw "
              "at Madison Square Garden on January 7, 2002, kept the titles at the Royal Rumble, "
              "and lost them to Billy and Chuck in February 2002. He also held the Hardcore "
              "title three times in April 2000.",
            q_ld="Did Taz win the WWF Tag Team Championship?",
            a_ld="Yes. Tazz and Spike Dudley won the WWF World Tag Team Championship from the "
                 "Dudley Boyz on Raw on January 7, 2002 and lost it to Billy and Chuck in "
                 "February 2002."),
        dict(
            q="When was Taz's last match?",
            a="June 11, 2006, a win over Jerry Lawler at ECW One Night Stand. He had retired from "
              "full-time wrestling in June 2002 to call SmackDown.",
            q_ld="When was Taz's last wrestling match?",
            a_ld="Taz's last match was a win over Jerry Lawler at ECW One Night Stand on June 11, "
                 "2006. He had moved to full-time commentary in June 2002."),
        dict(
            q="Was Taz in Aces & Eights?",
            a="Yes. While calling Impact for TNA, he revealed himself as a member at Bully Ray and "
              "Brooke Hogan's wedding on January 17, 2013.",
            q_ld="Was Taz a member of Aces & Eights in TNA?",
            a_ld="Yes. Taz revealed himself as a member of Aces & Eights at Bully Ray and Brooke "
                 "Hogan's storyline wedding on TNA Impact on January 17, 2013."),
        dict(
            q="Is Taz still with AEW in 2026?",
            a="Yes, as a color commentator. He returned to the Dynamite desk on January 21, 2026 "
              "after shoulder replacement surgery and was on the September 9, 2026 broadcast. No "
              "report of a departure was found as of November 9, 2026.",
            q_ld="Is Taz still with AEW in 2026?",
            a_ld="As of November 9, 2026, Taz is an AEW color commentator. He returned to AEW "
                 "Dynamite commentary on January 21, 2026 after shoulder replacement surgery and "
                 "worked the September 9, 2026 broadcast."),
        dict(
            q="What was Taz's finishing move?",
            a="The Tazmission, a kata ha jime choke from judo, spelled Tazzmission in the WWF. He "
              "also used the Tazmission-plex and a run of Tazplex suplexes.",
            q_ld="What was Taz's finishing move?",
            a_ld="Taz's finishing move was the Tazmission, a kata ha jime choke hold."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Peter Senerchia"),
        dict(label="Born", value="October 11, 1967", sub="Brooklyn, New York &middot; age 59"),
        dict(label="Billed from", value="Red Hook, Brooklyn", sub="per Wikipedia"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm &middot; as billed"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Johnny Rodz"),
        dict(label="Debut", value="June 3, 1987", sub="World Wrestling Council, San Juan"),
        dict(label="WWF debut", value="January 23, 2000",
             sub="Royal Rumble, over Kurt Angle; a 1991 job match came first"),
        dict(label="Last match", value="June 11, 2006",
             sub="W over Jerry Lawler, ECW One Night Stand"),
        dict(label="Finisher", value="Tazmission", sub="kata ha jime choke"),
        dict(label="Family", value="Son Hook (AEW)", sub="cousin Chris Chetti"),
        dict(label="Also known as", value="The Tazmaniac &middot; Tazz &middot; Kid Krush"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1967-10-11",
    bornplace="Brooklyn, New York, United States",
    nationality="United States",
    height_cm=175,
    weight_kg=109,
    ld=dict(
        alternateName=["Tazz", "The Tazmaniac", "Peter Senerchia", "The Human Suplex Machine",
                       "Kid Krush"],
        award=["ECW World Heavyweight Championship (2 reigns, 1999-2000)",
               "FTW Heavyweight Championship (2 reigns, inaugural, 1998-1999)",
               "ECW World Television Championship (2 reigns)",
               "ECW World Tag Team Championship (3 reigns, with Kevin Sullivan and Sabu)",
               "ECW Triple Crown Champion (fourth)",
               "WWF Hardcore Championship (3 reigns, 2000)",
               "WWF Tag Team Championship (1 reign, with Spike Dudley, 2002)",
               "IWCCW Light Heavyweight Championship (1991)",
               "Hardcore Hall of Fame (Class of 2025)",
               "Wrestling Observer Newsletter Best Non-Wrestler (2020)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "WWE",
                    "Wrestling commentary", "All Elite Wrestling", "Judo"],
        description="Taz, born Peter Senerchia, is an American professional wrestling commentator "
                    "and retired wrestler known as the Human Suplex Machine. In ECW he was a "
                    "two-time ECW World Heavyweight Champion, the inaugural FTW Heavyweight "
                    "Champion, a two-time Television Champion and a three-time Tag Team "
                    "Champion. As Tazz he beat Kurt Angle in his WWF debut at the 2000 Royal "
                    "Rumble and won the WWF Tag Team Championship with Spike Dudley. He called "
                    "SmackDown for WWE from 2002 to 2009 and Impact for TNA from 2009 to 2015, "
                    "and has been an AEW commentator since 2019. His son is AEW wrestler Hook.",
        sameAs=["https://en.wikipedia.org/wiki/Taz_(wrestler)"],
    ),
)
