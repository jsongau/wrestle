# -*- coding: utf-8 -*-
"""Abyss (Christopher Joseph Park; Joseph Park, Esq.) - dossier data.

Built FROM data/abyss.md (compiled November 9, 2026). Every fact traces to a source listed
there: Wikipedia's Abyss article and TNA event pages, Simple Wikipedia, SI, ProWrestling.net,
WrestlingInc, Slam Wrestling and Fightful, plus event rows already verified in the site's
Spike Dudley, Christian, Bully Ray and D-Von Dudley dossiers.

New page, nothing harvested. Brief premise checks (see the .md):
  * The NWA World Heavyweight Championship win was November 19, 2006, not 2005. In 2005 he
    won the Full Metal Mayhem contract for a title shot.
  * He never held the TNA World Heavyweight Championship. His world title is the NWA
    World Heavyweight Championship, held in TNA.
  * The real surname is Park. "Chris Parks" is a common alternate spelling.

Status, verified for November 9, 2026: WWE producer since 2019. Retired from the ring (told
Fightful in June 2025 he has no plans to wrestle again; last listed match April 20, 2019).
Appeared on Raw on February 23, 2026 for the AJ Styles tribute and in TNA Undead Realm
segments on April 9 and April 11, 2026. TNA Hall of Fame 2018.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and no verified total exists.
  * No star ratings on signature cards. No Observer rating was verified.
  * No walk-out theme band. Theme titles appear only on Simple Wikipedia, with no release data.
  * No Right Now (pulse) section. No verified social posts were collected.
  * No rows for the 2004 NWA tag title with AJ Styles, Lockdown 2005 and 2006, Sacrifice 2006,
    or the 2016 Decay title loss: exact dates were not confirmed in an opened source.
  * Joseph Park's Genesis 2013 loss to Devon has no row: the event date was not confirmed.
"""

ROWS = [
    dict(result="L", date="2002-06-19", promo="TNA", type="tag",
         event="TNA's first PPV, Huntsville", opponent="Gauntlet for the Gold field",
         stip="As Justice. Gauntlet for the vacant NWA World title, eliminated", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2004-11-07", promo="TNA", landmark=True, type="tag",
         event="Victory Road", opponent="Monty Brown; Raven",
         stip="The first Monster's Ball. Brown won", title=""),
    dict(result="W", date="2005-02-13", promo="TNA", landmark=True,
         event="Against All Odds, Orlando", opponent="Jeff Hardy",
         stip="Full Metal Mayhem. Pulled down the envelope with an NWA World title contract", title=""),
    dict(result="L", date="2005-10-23", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Rhino; Sabu; Jeff Hardy",
         stip="Monster's Ball II. Rhino won", title=""),
    dict(result="L", date="2006-06-18", promo="TNA", type="tag",
         event="Slammiversary", opponent="Jeff Jarrett; Christian",
         stip="King of the Mountain. Abyss pinned Christian, Jarrett won", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2006-08-13", promo="TNA",
         event="Hard Justice, Orlando", opponent="Brother Runt",
         stip="Black Hole Slam onto thumbtacks, 6:17", title=""),
    dict(result="L", date="2006-10-22", promo="TNA", type="tag",
         event="Bound for Glory, Plymouth Township", opponent="Samoa Joe; Raven; Brother Runt",
         stip="Monster's Ball, Jake Roberts refereeing. Joe pinned Raven", title=""),
    dict(result="W", date="2006-11-19", promo="TNA", landmark=True,
         event="Genesis", opponent="Sting",
         stip="Singles, won by disqualification", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2006-12-10", promo="TNA", type="tag",
         event="Turning Point", opponent="Sting; Christian",
         stip="Three-way, title retained", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2007-01-14", promo="TNA", landmark=True, type="tag",
         event="Final Resolution", opponent="Christian; Sting",
         stip="Three-way elimination. Abyss eliminated first, Christian won", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2007-02-11", promo="TNA",
         event="Against All Odds", opponent="Sting",
         stip="Prison Yard match", title=""),
    dict(result="L", date="2007-03-11", promo="TNA",
         event="Destination X", opponent="Sting",
         stip="Last Rites match", title=""),
    dict(result="L", date="2007-07-26", promo="TNA",
         event="Impact", opponent="AJ Styles",
         stip="No disqualification", title=""),
    dict(result="L", date="2007-09-09", promo="TNA",
         event="No Surrender", opponent="Kurt Angle",
         stip="Singles, submitted to the ankle lock", title=""),
    dict(result="W", date="2007-10-14", promo="TNA", landmark=True, type="tag",
         event="Bound for Glory", opponent="Raven; Black Reign; Rhino",
         stip="Monster's Ball. His first Monster's Ball win", title=""),
    dict(result="L", date="2008-10-12", promo="TNA", type="tag",
         event="Bound for Glory IV, Hoffman Estates", opponent="Beer Money, Inc.; Team 3D; LAX",
         stip="Four-way tag Monster's Ball, with Matt Morgan", title="TNA World Tag Team Championship"),
    dict(result="W", date="2009-07-19", promo="TNA",
         event="Victory Road", opponent="Dr. Stevie",
         stip="Singles", title=""),
    dict(result="W", date="2009-10-18", promo="TNA", landmark=True,
         event="Bound for Glory, Irvine", opponent="Mick Foley",
         stip="Monster's Ball", title=""),
    dict(result="W", date="2010-02-14", promo="TNA",
         event="Against All Odds", opponent="Mick Foley",
         stip="Singles", title=""),
    dict(result="L", date="2010-08-12", promo="TNA",
         event="Impact", opponent="Rob Van Dam",
         stip="Stairway to Janice match", title=""),
    dict(result="W", date="2010-09-05", promo="TNA",
         event="No Surrender", opponent="Rhino",
         stip="Singles", title=""),
    dict(result="L", date="2010-10-10", promo="TNA",
         event="Bound for Glory", opponent="Rob Van Dam",
         stip="Monster's Ball. Immortal formed the same night", title=""),
    dict(result="W", date="2011-01-09", promo="TNA", landmark=True,
         event="Genesis", opponent="Douglas Williams",
         stip="Singles. First TV title", title="TNA Television Championship"),
    dict(result="W", date="2011-05-16", promo="TNA", landmark=True,
         event="Impact (taped)", opponent="Frankie Kazarian",
         stip="Singles. Completed the Triple Crown and Grand Slam", title="TNA X Division Championship"),
    dict(result="L", date="2011-07-10", promo="TNA",
         event="Destination X", opponent="Brian Kendrick",
         stip="Singles", title="TNA X Division Championship"),
    dict(result="W", date="2011-10-09", promo="IND", landmark=True, type="tag",
         event="AAA Héroes Inmortales", opponent="Extreme Tiger & Jack Evans",
         stip="Tag, with Chessman. Held 364 days", title="AAA World Tag Team Championship"),
    dict(result="W", date="2012-01-08", promo="TNA", landmark=True,
         event="Genesis", opponent="Bully Ray",
         stip="Monster's Ball. Ray attacked him backstage after, and Abyss vanished", title=""),
    dict(result="W", date="2012-06-10", promo="TNA", landmark=True,
         event="Slammiversary, Arlington", opponent="Bully Ray",
         stip="As Joseph Park. Anything Goes; Abyss chokeslammed Ray through a table", title=""),
    dict(result="L", date="2012-10-07", promo="IND", type="tag",
         event="AAA", opponent="Joe Líder & Vampiro",
         stip="Tag, with Chessman", title="AAA World Tag Team Championship"),
    dict(result="L", date="2012-11-11", promo="TNA",
         event="Turning Point", opponent="D.O.C.",
         stip="As Joseph Park, ten days after unmasking the Aces & Eights member", title=""),
    dict(result="W", date="2013-06-02", promo="TNA", landmark=True,
         event="Slammiversary XI, Boston", opponent="Devon",
         stip="Singles. Ended Devon's 178-day reign", title="TNA Television Championship"),
    dict(result="L", date="2014-10-12", promo="TNA", type="tag",
         event="Bound for Glory, Korakuen Hall, Tokyo", opponent="Team 3D",
         stip="Hardcore tag, with Tommy Dreamer, 12:53", title=""),
    dict(result="W", date="2014-11-12", promo="TNA", landmark=True, type="tag",
         event="Impact", opponent="The Wolves",
         stip="Tag, with James Storm as The Revolution", title="TNA World Tag Team Championship"),
    dict(result="W", date="2016-03-19", promo="TNA", landmark=True, type="tag",
         event="Impact", opponent="Beer Money, Inc.",
         stip="Tag, with Crazzy Steve as Decay", title="TNA World Tag Team Championship"),
    dict(result="L", date="2018-03-22", promo="TNA",
         event="Impact", opponent="Kongo Kong",
         stip="Monster's Ball", title=""),
    dict(result="W", date="2018-07-25", promo="IND",
         event="OVW", opponent="Amon",
         stip="Singles", title="OVW Heavyweight Championship"),
    dict(result="W", date="2018-10-10", promo="IND",
         event="OVW", opponent="Justin Smooth",
         stip="Singles. Regained after being stripped August 1", title="OVW Heavyweight Championship"),
    dict(result="L", date="2019-01-30", promo="IND",
         event="OVW", opponent="Tony Gunn",
         stip="Singles, days after he left Impact for WWE", title="OVW Heavyweight Championship"),
]

DATA = dict(
    slug="abyss",
    art="abyss",
    name="Abyss",
    realname="Christopher Joseph Park",
    epithet="The Monster",
    hook="Record & Titles",

    meta_desc=("Abyss, TNA's Monster: NWA World Heavyweight Champion 2006–07, the second Grand Slam "
               "champion, Monster's Ball, Joseph Park, TNA Hall of Fame 2018, WWE producer."),
    og_desc=("Chris Park spent 17 years in TNA as Abyss: thumbtacks, Janice, Monster's Ball, the NWA "
             "World title, the Grand Slam and the Joseph Park con with Bully Ray. Now a WWE producer."),
    tw_desc="Abyss: TNA's Monster, NWA World Heavyweight Champion, Grand Slam champion and WWE producer.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1995",
    height_imp="6&#8242;8&#8243;",
    weight_lb="350",
    world_titles="1",
    vitals_tagline="The Monster",
    support_note="Play &middot; Read &middot; Hall of Fame",
    sp_items=[
        dict(ic="2K", title="WWE 2K25", sub="Dunk &amp; Destruction pack, with Janice",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="SI", title="I'm done", sub="SI on his in-ring status, June 2025",
             tag="Read", href="https://www.si.com/fannation/wrestling/wwe/wwe-producer-and-tna-legend-abyss-reveals-in-ring-status"),
        dict(ic="TNA", title="TNA Wrestling", sub="Hall of Fame, class of 2018",
             tag="Visit", charity=True, href="https://tnawrestling.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Monster &middot; Joseph Park, Esq. &middot; NWA World Champion &middot; Grand Slam &middot; TNA Hall of Fame 2018",
    hero_tag=("Washington, D.C. &middot; <em>TNA &middot; IWA Puerto Rico &middot; ROH &middot; AAA &middot; "
              "OVW &middot; 1995&ndash;2019</em>"),
    now_label="NOW",
    now_bold="WWE producer since 2019",
    now_tail=(" &middot; retired from the ring; back in the mask for TNA's Undead Realm segments in "
              "April 2026"),
    hstats=[
        dict(value="1",    x=False, label="NWA World Title"),
        dict(value="2nd",  x=False, label="TNA Grand Slam Champion"),
        dict(value="17",   x=False, label="Years in TNA"),
        dict(value="2018", x=True,  label="TNA Hall of Fame"),
    ],
    ghost_link="From thumbtacks and Janice to the Joseph Park con",
    vlabel="Est. 1995 &middot; Washington, D.C.",
    mono="AB",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Abyss</b> is Christopher Joseph Park, the 6-foot-8 masked monster who was in TNA for 17 "
        "years, from its first pay-per-view in June 2002 to his move to WWE in January 2019. Born "
        "October 4, 1973 in Washington, D.C., he played offensive tackle at Ohio University, trained "
        "under Roger Ruffin and debuted on January 19, 1995. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2nd</span>'
        '<span class="pull-cap">man to complete TNA&rsquo;s Grand Slam, with the X Division title in May 2011</span></span>'
        "He was the company&rsquo;s homegrown monster: thumbtacks, broken glass, a chain, and a "
        "nail-covered board he named Janice. He won the NWA World Heavyweight Championship from Sting "
        "at Genesis on November 19, 2006, and became the second Grand Slam champion in TNA history.",

        "Monster&rsquo;s Ball is his match. He was in the first one, at Victory Road on November 7, "
        "2004, when Monty Brown won. He was in Monster&rsquo;s Ball II at Bound for Glory 2005, the "
        "2006 edition that Jake Roberts refereed, and he won it at Bound for Glory 2007 over Raven, "
        "Black Reign and Rhino. He beat Mick Foley in one at Bound for Glory 2009 and Bully Ray in "
        "another at Genesis on January 8, 2012. The source list counts at least ten of them, through "
        "a loss to Kongo Kong in 2018.",

        "Two corrections to the usual summary. The world title came in 2006, not 2005. In 2005 he beat "
        "Jeff Hardy in a Full Metal Mayhem match at Against All Odds for a contract for a title shot. "
        "And he never held the TNA World Heavyweight Championship. His world title was the NWA World "
        "Heavyweight Championship, defended in TNA, which he held from November 19, 2006 until "
        "Christian won a three-way at Final Resolution on January 14, 2007. His real surname is Park. "
        "&ldquo;Chris Parks&rdquo; is a common misspelling.",

        "The Bully Ray story is the strangest thing he did. After the Genesis 2012 Monster&rsquo;s Ball, "
        "Ray attacked him backstage and Abyss disappeared. On March 8, 2012 a lawyer in glasses "
        "showed up looking for him: Joseph Park, his brother. Park signed Ray&rsquo;s hold harmless "
        "contract and beat him in an Anything Goes match at Slammiversary on June 10, 2012, after "
        "Abyss came out from under the ring and chokeslammed Ray through a table. Park then went to "
        "war with Aces &amp; Eights, unmasked D.O.C. and won the TV title from Devon at Slammiversary "
        "XI in 2013. On February 6, 2014 Eric Young ripped off Abyss&rsquo;s mask. Park and Abyss were "
        "the same man. The Wrestling Observer named Joseph Park, Esq. its Best Gimmick of 2012.",

        "Late TNA runs brought two more tag titles, with James Storm in 2014 and with Crazzy Steve in "
        "Decay in 2016. James Mitchell inducted him into the TNA Hall of Fame in 2018. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Since 2019</span>'
        '<span class="pull-cap">a WWE producer; on screen in 2020 as AJ Styles&rsquo;s statistician</span></span>'
        "He left Impact for WWE in January 2019 and works there as a producer. In June 2025 he told "
        "Fightful he was done wrestling. He still puts the mask on for a moment: on Raw on February 23, "
        "2026 for AJ Styles&rsquo;s tribute, and in TNA&rsquo;s Undead Realm segments with Rosemary and "
        "James Mitchell in April 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["TNA", "IND"],
        promo_labels={"TNA": "TNA/Impact", "IND": "AAA &amp; OVW"},
        stats=[
            ("1",    "NWA World Heavyweight"),
            ("2",    "TNA World Tag"),
            ("2",    "TNA Television"),
            ("1",    "X Division"),
            ("10+",  "Monster&rsquo;s Balls"),
            ("2018", "TNA Hall of Fame"),
        ],
        lead=("Thirty-eight documented bouts from TNA&rsquo;s first pay-per-view in 2002 to his last OVW "
              "title match in January 2019, with the Monster&rsquo;s Balls, the NWA World title run, "
              "the Grand Slam and the Joseph Park arc in the most detail. It is a selected ledger, not "
              "a career count. No verified win&ndash;loss total exists, so none is shown. The 2004 NWA "
              "tag title with AJ Styles and the 2016 Decay title loss are in the titles section without "
              "rows, because their dates were not verified. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No Dave Meltzer star rating was verified for "
                    "these, so none is shown. The dash means no verified rating."),
    signature=[
        dict(rating="&mdash;", event="Genesis 2006", opponent="Sting",
             stip="The NWA World Heavyweight title win"),
        dict(rating="&mdash;", event="Bound for Glory 2007", opponent="Raven, Black Reign, Rhino",
             stip="Monster&rsquo;s Ball, his first win in the match"),
        dict(rating="&mdash;", event="Bound for Glory 2009", opponent="Mick Foley",
             stip="Monster&rsquo;s Ball against the hardcore legend"),
        dict(rating="&mdash;", event="Slammiversary 2012", opponent="Bully Ray",
             stip="Joseph Park wins Anything Goes, Abyss from under the ring"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "NWA World Heavyweight"),
            ("2nd",      "Grand Slam"),
            ("4th",      "Triple Crown"),
            ("2018",     "TNA Hall of Fame"),
        ],
        lead=("Every belt below was held in TNA unless noted. TNA&rsquo;s Triple Crown and Grand Slam "
              "were both completed by the May 2011 X Division win. Reign dates come from Wikipedia&rsquo;s "
              "Abyss article and the event pages."),
        rows=[
            dict(ic="N", name="NWA World Heavyweight Championship", count="1",
                 sub=('The <a href="/promotions/nwa/">NWA</a> world title, defended in TNA. Won November 19, '
                      "2006 at Genesis from Sting by disqualification; retained December 10, 2006 at "
                      "Turning Point against Sting and Christian; lost January 14, 2007 at Final Resolution "
                      "in a three-way elimination won by Christian")),
            dict(ic="N", name="NWA World Tag Team Championship", count="1",
                 sub="With AJ Styles, 2004. Exact dates not verified"),
            dict(ic="T", name="TNA World Tag Team Championship", count="2",
                 sub=("With James Storm as The Revolution: won November 12, 2014 over The Wolves, lost "
                      "January 30, 2015. With Crazzy Steve as Decay: won March 19, 2016 over Beer Money, "
                      "lost to the Hardys at Bound for Glory 2016")),
            dict(ic="T", name="TNA Television Championship", count="2",
                 sub=("Won January 9, 2011 at Genesis over Douglas Williams, stripped March 14, 2011. Won "
                      "June 2, 2013 at Slammiversary XI over Devon. The title was retired July 3, 2014")),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub=("Won May 16, 2011 on a taped Impact over Frankie Kazarian; lost July 10, 2011 at "
                      "Destination X to Brian Kendrick. The heaviest man to hold it")),
            dict(ic="G", name="TNA Grand Slam and Triple Crown", count="2",
                 sub="Second Grand Slam champion and fourth Triple Crown champion in TNA history, both in May 2011"),
            dict(ic="A", name="AAA World Tag Team Championship", count="1",
                 sub=("With Chessman. Won October 9, 2011 at Héroes Inmortales over Extreme Tiger and Jack "
                      "Evans; lost October 7, 2012 to Joe Líder and Vampiro (364 days)")),
            dict(ic="O", name="OVW Heavyweight Championship", count="2",
                 sub=("Won July 25, 2018 from Amon, stripped August 1. Won October 10, 2018 over Justin "
                      "Smooth, lost January 30, 2019 to Tony Gunn")),
            dict(ic="I", name="IWA Puerto Rico titles", count="7",
                 sub=("Hardcore three times, Intercontinental once, World Tag three times (twice with "
                      "Miguel Pérez Jr., once with Shane the Glamour Boy), after his July 2002 debut")),
            dict(ic="&#9733;", name="Honors", count="3",
                 sub=("TNA Hall of Fame 2018, inducted by James Mitchell. Wrestling Observer Best Gimmick "
                      "2012 for Joseph Park, Esq. ROH Trios Tournament 2006 with Alex Shelley and Jimmy Rave")),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Managers &amp; Factions",
        lead="James Mitchell is the constant, from 2005 to the Undead Realm in 2026.",
        cards=[
            dict(era="TNA &middot; 2005&ndash;2009, 2026",
                 name="Father James Mitchell",
                 members="Abyss, managed by James Mitchell",
                 desc=("Mitchell took over as his manager in June 2005 and was with him for the NWA World "
                       "title run. He inducted Abyss into the TNA Hall of Fame in 2018. They reconciled on "
                       "screen at TNA Rebellion on April 11, 2026.")),
            dict(era="TNA &middot; 2010&ndash;2011",
                 name="Immortal",
                 members="Hulk Hogan, Eric Bischoff, Jeff Jarrett, Jeff Hardy, Abyss and others",
                 desc=("Formed at Bound for Glory on October 10, 2010, months after Hogan had saved "
                       "Abyss in February 2010.")),
            dict(era="TNA &middot; 2014&ndash;2015",
                 name="The Revolution",
                 members="James Storm, Abyss and others",
                 desc="Abyss and Storm won the TNA World Tag Team title from The Wolves on November 12, 2014."),
            dict(era="TNA &middot; 2016",
                 name="Decay",
                 members="Abyss, Crazzy Steve, Rosemary",
                 desc=("Zombie face paint and tag gold. He and Crazzy Steve beat Beer Money for the TNA "
                       "tag titles on March 19, 2016 and lost them to the Hardys at Bound for Glory.")),
            dict(era="ROH &middot; 2005&ndash;2006",
                 name="The Embassy",
                 members="Prince Nana, Abyss, Alex Shelley, Jimmy Rave and others",
                 desc=("Prince Nana's stable. Abyss feuded with Generation Next and won the 2006 Trios "
                       "Tournament with Shelley and Rave.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("One man, two TNA characters who were supposed to be brothers: <b>Abyss</b> and "
              "<b>Joseph Park, Esq.</b> Before both he was Justice."),
        cards=[
            dict(mono="PJ", era="Independents &middot; 1995&ndash;2002", name="Justice / Prince Justice",
                 desc=("Also The Original Terminator and Chris Justice. Won the NWA Wildside tag titles "
                       "with AJ Styles in 2001 and worked TNA&rsquo;s first pay-per-view as Justice.")),
            dict(mono="AB", era="TNA, IWA, ROH, AAA &middot; 2002&ndash;2019", name="Abyss, The Monster",
                 desc=("The masked monster with thumbtacks, a chain and Janice. NWA World Heavyweight "
                       "Champion, Grand Slam champion, Monster&rsquo;s Ball fixture.")),
            dict(mono="JP", era="TNA &middot; 2012&ndash;2014, 2017", name="Joseph Park, Esq.",
                 desc=("The attorney searching for his missing brother. Beat Bully Ray at Slammiversary "
                       "2012, fought Aces &amp; Eights, and was exposed as Abyss by Eric Young on February "
                       "6, 2014. Observer Best Gimmick 2012.")),
            dict(mono="CP", era="WWE &middot; 2019&ndash;", name="Chris Park, producer",
                 desc=("Backstage producer from 2019. On SmackDown on August 14, 2020 as AJ Styles&rsquo;s "
                       "personal statistician. Often spelled Chris Parks.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a 1995 debut to the WWE production table.",
        rows=[
            dict(year="1995", title="Debut",
                 desc="Trained by Roger Ruffin of the Northern Wrestling Federation, he debuts on January 19 with a DQ win."),
            dict(year="2001", title="Wildside with AJ Styles",
                 desc="Wins the NWA Wildside Tag Team Championship with AJ Styles and works Jerry Lawler in Memphis."),
            dict(year="2002", title="TNA and Puerto Rico",
                 desc=("Works TNA&rsquo;s first pay-per-view on June 19 in Huntsville as Justice. In July "
                       "he debuts in IWA Puerto Rico as Abyss.")),
            dict(year="2003", title="The Monster arrives",
                 desc="Returns to TNA in June as &ldquo;The Monster&rdquo; Abyss, first as Kid Kash&rsquo;s bodyguard."),
            dict(year="2004", title="Tag gold and the first Monster's Ball",
                 desc=("Wins the NWA World Tag Team title with AJ Styles. Loses the first Monster&rsquo;s "
                       "Ball at Victory Road on November 7.")),
            dict(year="2005", title="The contract and Mitchell",
                 desc=("Beats Jeff Hardy in Full Metal Mayhem at Against All Odds on February 13 for a "
                       "title contract. James Mitchell becomes his manager in June.")),
            dict(year="2006", title="NWA World Heavyweight Champion",
                 desc=("Wins the Fight for the Right tournament, beats Brother Runt on thumbtacks at Hard "
                       "Justice, and takes the NWA World title from Sting at Genesis on November 19.")),
            dict(year="2007", title="Sting and Monster's Ball",
                 desc=("Loses the title on January 14, then loses Prison Yard and Last Rites matches to "
                       "Sting. Wins Monster&rsquo;s Ball at Bound for Glory on October 14.")),
            dict(year="2009", title="Foley and Dr. Stevie",
                 desc=("Beats Dr. Stevie at Victory Road on July 19 and Mick Foley in Monster&rsquo;s Ball "
                       "at Bound for Glory on October 18.")),
            dict(year="2010", title="Janice and Immortal",
                 desc=("Names his nail board Janice in July, loses to Rob Van Dam twice, and joins Immortal "
                       "when it forms at Bound for Glory on October 10.")),
            dict(year="2011", title="Grand Slam",
                 desc=("Wins the TV title at Genesis on January 9 and the X Division title on May 16, "
                       "completing the Triple Crown and Grand Slam. Wins AAA tag gold with Chessman.")),
            dict(year="2012", title="Joseph Park",
                 desc=("Beats Bully Ray in Monster&rsquo;s Ball on January 8, then vanishes. Joseph Park "
                       "appears on March 8 and beats Ray at Slammiversary on June 10.")),
            dict(year="2013", title="TV champion again",
                 desc="Beats Devon for the TNA Television Championship at Slammiversary XI on June 2."),
            dict(year="2014", title="Unmasked",
                 desc=("Eric Young unmasks Abyss on February 6, revealing he and Park are one man. Wins "
                       "the TNA tag titles with James Storm on November 12.")),
            dict(year="2016", title="Decay",
                 desc="Wins the TNA tag titles with Crazzy Steve on March 19, with Rosemary in their corner."),
            dict(year="2018", title="Hall of Fame",
                 desc=("Inducted into the TNA Hall of Fame by James Mitchell. Wins the OVW Heavyweight title "
                       "twice.")),
            dict(year="2019", title="To WWE",
                 desc="Leaves Impact in January after 17 years and joins WWE as a producer."),
            dict(year="2020", title="The statistician",
                 desc="Appears on SmackDown on August 14 as AJ Styles&rsquo;s personal statistician."),
            dict(year="2025", title="Done wrestling",
                 desc="Tells Fightful in June that he has no plans to wrestle again."),
            dict(year="2026", title="The mask comes back out",
                 desc=("Appears on Raw on February 23 for AJ Styles&rsquo;s tribute, then in TNA&rsquo;s Undead "
                       "Realm segments on April 9 and at Rebellion on April 11.")),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he hurt, and who hurt him back.",
        cards=[
            dict(name="Bully Ray",
                 desc=("The longest thread. Team 3D in 2008, the Monster&rsquo;s Ball win at Genesis 2012, "
                       "the backstage attack that made Abyss disappear, Joseph Park&rsquo;s Slammiversary "
                       "2012 win, the Aces &amp; Eights war, and a loss to Team 3D in Tokyo in 2014.")),
            dict(name="Sting",
                 desc=("Abyss took the NWA World title from him by DQ at Genesis 2006. Sting won the Prison "
                       "Yard and Last Rites matches in early 2007.")),
            dict(name="Raven",
                 desc=("Feuds in 2003 and 2004, then Monster&rsquo;s Balls at Bound for Glory 2006 and "
                       "2007. Raven turned up again in the 2026 Undead Realm story.")),
            dict(name="Jeff Hardy",
                 desc=("Full Metal Mayhem win in February 2005, a Falls Count Anywhere loss in March, "
                       "Monster&rsquo;s Ball II, then Immortal teammates in 2010.")),
            dict(name="Mick Foley",
                 desc=("Beat Foley in Monster&rsquo;s Ball at Bound for Glory 2009 and again at Against All "
                       "Odds in February 2010.")),
            dict(name="AJ Styles",
                 desc=("Wildside and NWA tag partner, opponent in 2005 and 2007, then the man he played "
                       "statistician for on SmackDown in 2020. He showed up for AJ&rsquo;s tribute in 2026.")),
            dict(name="Christian",
                 desc=("Beat Abyss at Lockdown and Sacrifice in 2006, and won the NWA World title in the "
                       "Final Resolution three-way that ended Abyss&rsquo;s reign in January 2007.")),
            dict(name="Rhino",
                 desc=("Won Monster&rsquo;s Ball II in 2005 and a Falls Count Anywhere match in February "
                       "2006. Abyss beat him at No Surrender 2010.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Producer, video-game monster and Hall of Famer.",
        rows=[
            dict(when="2019&ndash;", title="WWE producer", kind="Job",
                 desc="Backstage producer since leaving Impact in January 2019."),
            dict(when="2020", title="SmackDown", kind="TV",
                 desc="On screen from August 14, 2020 as AJ Styles&rsquo;s personal statistician."),
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="Playable in the Dunk &amp; Destruction pack, with Janice and his old TNA theme."),
            dict(when="2026", title="Raw: AJ Styles tribute", kind="TV",
                 desc="Appeared in Abyss attire with Frankie Kazarian on February 23, 2026."),
            dict(when="2026", title="TNA Undead Realm", kind="TV",
                 desc=("Cameo on Impact on April 9 and a Rebellion segment on April 11, 2026, with "
                       "Rosemary and James Mitchell. No match.")),
            dict(when="2018", title="TNA Hall of Fame", kind="Honor",
                 desc="Inducted by his longtime manager James Mitchell."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records the sources support.",
        stats=[
            ("2nd",  "Grand Slam"),
            ("10+",  "Monster&rsquo;s Balls"),
            ("17",   "Years in TNA"),
        ],
        rows=[
            dict(name="Second TNA Grand Slam champion",
                 sub="World, tag, X Division and TV titles, completed with the X Division win in May 2011."),
            dict(name="Fourth TNA Triple Crown champion",
                 sub="Completed by the same X Division win."),
            dict(name="Heaviest X Division Champion",
                 sub="Billed at 350 lb when he beat Frankie Kazarian in 2011."),
            dict(name="In the first Monster's Ball",
                 sub="Victory Road, November 7, 2004. He would work at least nine more."),
            dict(name="Wrestling Observer Best Gimmick 2012",
                 sub="For Joseph Park, Esq., the brother who was secretly himself."),
            dict(name="Seventeen years with TNA",
                 sub="From June 2002 to January 2019, one of the company&rsquo;s longest tenures."),
        ],
        footnote=("No career win-loss total is shown. None can be verified. The Monster&rsquo;s Ball count "
                  "is the number Wikipedia lists, not an official tally."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Abyss_(wrestler)"),
        dict(k="Wikipedia", v="Slammiversary 2012: Park vs Bully Ray", href="https://en.wikipedia.org/wiki/Slammiversary_(2012)"),
        dict(k="Wikipedia", v="Against All Odds 2005", href="https://en.wikipedia.org/wiki/Against_All_Odds_(2005)"),
        dict(k="SI", v="Abyss on his in-ring status, 2025",
             href="https://www.si.com/fannation/wrestling/wwe/wwe-producer-and-tna-legend-abyss-reveals-in-ring-status"),
        dict(k="ProWrestling.net", v="Abyss leaves Impact for WWE, 2019", href="https://prowrestling.net/site/?p=50991"),
        dict(k="Slam Wrestling", v="TNA return, April 2026",
             href="https://slamwrestling.net/news/abyss-makes-shock-tna-return-on-impact/"),
        dict(k="Fightful", v="TNA Rebellion 2026 segment", href="https://www.fightful.com/?p=298906"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Abyss&rsquo;s real name?",
            a=("Christopher Joseph Park, born <b>October 4, 1973</b> in Washington, D.C. Many sites spell "
               "it Chris Parks; Wikipedia and most reports use Park."),
            q_ld="What is the wrestler Abyss's real name?",
            a_ld=("Abyss's real name is Christopher Joseph Park. He was born on October 4, 1973 in "
                  "Washington, D.C. His surname is often misspelled Parks.")),
        dict(
            q="Was Abyss ever a world champion?",
            a=("Yes, once. He won the <b>NWA World Heavyweight Championship</b> from Sting at TNA Genesis on "
               "<b>November 19, 2006</b> and lost it in a three-way with Sting and Christian at Final "
               "Resolution on January 14, 2007. He never held the TNA World Heavyweight Championship."),
            q_ld="Was Abyss a world champion in TNA?",
            a_ld=("Yes. Abyss won the NWA World Heavyweight Championship, then defended in TNA, from Sting at "
                  "Genesis on November 19, 2006, and lost it at Final Resolution on January 14, 2007 in a "
                  "three-way won by Christian. He never held the TNA World Heavyweight Championship.")),
        dict(
            q="Are Abyss and Joseph Park the same person?",
            a=("Yes. Joseph Park debuted on March 8, 2012 as Abyss&rsquo;s lawyer brother, but both "
               "characters were Chris Park. Eric Young pulled off Abyss&rsquo;s mask on <b>February 6, "
               "2014</b> to reveal it on TV."),
            q_ld="Are Abyss and Joseph Park the same wrestler?",
            a_ld=("Yes. Joseph Park, introduced in TNA on March 8, 2012 as Abyss's attorney brother, was "
                  "played by Chris Park, the man behind Abyss. Eric Young unmasked Abyss on February 6, "
                  "2014, revealing the two were the same person.")),
        dict(
            q="What is a Monster&rsquo;s Ball match?",
            a=("TNA&rsquo;s hardcore stipulation built around Abyss. The first was at Victory Road on "
               "November 7, 2004. He won the 2007 Bound for Glory edition and beat Mick Foley and Bully "
               "Ray in later ones."),
            q_ld="What is a Monster's Ball match in TNA?",
            a_ld=("Monster's Ball is a TNA hardcore match closely tied to Abyss. The first one was held at "
                  "Victory Road on November 7, 2004. Abyss won the match at Bound for Glory 2007 and beat "
                  "Mick Foley in 2009 and Bully Ray in January 2012 in later editions.")),
        dict(
            q="Is Abyss a TNA Grand Slam champion?",
            a=("Yes. He was the <b>second</b> Grand Slam champion and the fourth Triple Crown champion, "
               "both completed when he won the X Division title from Frankie Kazarian in May 2011."),
            q_ld="Is Abyss a TNA Grand Slam champion?",
            a_ld=("Yes. Abyss was the second TNA Grand Slam champion and the fourth Triple Crown champion. "
                  "He completed both by winning the TNA X Division Championship from Frankie Kazarian in "
                  "May 2011.")),
        dict(
            q="How did the Abyss and Bully Ray feud go?",
            a=("Abyss beat Bully Ray in a Monster&rsquo;s Ball at Genesis on January 8, 2012. Ray attacked "
               "him backstage, and Abyss disappeared. Joseph Park then beat Ray at Slammiversary on <b>June "
               "10, 2012</b> after Abyss chokeslammed Ray through a table."),
            q_ld="What happened between Abyss and Bully Ray in TNA?",
            a_ld=("Abyss beat Bully Ray in a Monster's Ball at TNA Genesis on January 8, 2012. Ray attacked "
                  "him backstage and Abyss vanished from TV. Abyss's storyline brother Joseph Park then beat "
                  "Ray in an Anything Goes match at Slammiversary on June 10, 2012, after Abyss chokeslammed "
                  "Ray through a table.")),
        dict(
            q="Is Abyss in the TNA Hall of Fame?",
            a="Yes. He was inducted in <b>2018</b> by James Mitchell, his longtime manager.",
            q_ld="Is Abyss in the TNA Hall of Fame?",
            a_ld="Yes. Abyss was inducted into the TNA (then Impact Wrestling) Hall of Fame in 2018 by his longtime manager James Mitchell."),
        dict(
            q="Does Abyss work for WWE?",
            a=("Yes. He has been a WWE producer since leaving Impact in January 2019. He appeared on "
               "SmackDown in 2020 as AJ Styles&rsquo;s statistician and on Raw for AJ&rsquo;s tribute on "
               "February 23, 2026."),
            q_ld="Does Abyss work for WWE?",
            a_ld=("Yes. Abyss, Chris Park, has worked as a WWE producer since he left Impact Wrestling in "
                  "January 2019. He appeared on SmackDown in August 2020 as AJ Styles's statistician and on "
                  "Raw on February 23, 2026 for AJ Styles's tribute.")),
        dict(
            q="Will Abyss wrestle again?",
            a=("He says no. In June 2025 he told Fightful: &ldquo;I&rsquo;m done.&rdquo; His last listed "
               "match was April 20, 2019. His April 2026 TNA appearances were segments, not matches."),
            q_ld="Will Abyss wrestle again?",
            a_ld=("Abyss has said he will not. In June 2025 he told Fightful he was done and had no plans to "
                  "wrestle again. His last officially listed match was April 20, 2019, and his April 2026 "
                  "TNA appearances were non-wrestling segments.")),
        dict(
            q="What was Janice?",
            a=("A wooden board studded with nails that Abyss named Janice in July 2010. He lost a Stairway "
               "to Janice match to Rob Van Dam that August. Janice is in WWE 2K25 with him."),
            q_ld="What was Abyss's weapon Janice?",
            a_ld=("Janice was Abyss's nail-studded wooden board, named in July 2010. He lost a Stairway to "
                  "Janice match to Rob Van Dam on August 12, 2010. The weapon is included with Abyss in WWE "
                  "2K25's Dunk & Destruction pack.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Christopher Joseph Park", sub="often spelled Parks"),
        dict(label="Born", value="October 4, 1973", sub="Washington, D.C. &middot; age 53"),
        dict(label="Billed from", value="Parts Unknown", sub="also Chicago, Illinois"),
        dict(label="Height", value="6&#8242;8&#8243;", sub="203 cm (billed)"),
        dict(label="Weight", value="350 lb", sub="159 kg (billed)"),
        dict(label="Debut", value="January 19, 1995"),
        dict(label="Trained by", value="Roger Ruffin"),
        dict(label="Manager", value="Father James Mitchell", sub="from 2005"),
        dict(label="Last listed match", value="April 20, 2019", sub="Rival Showdown Pro Wrestling"),
        dict(label="Ring names", value="Abyss &middot; Joseph Park &middot; Justice",
             sub="also Prince Justice, The Original Terminator"),
        dict(label="Finishers", value="Black Hole Slam &middot; Shock Treatment &middot; Chokeslam"),
        dict(label="Hall of Fame", value="TNA 2018", sub="inducted by James Mitchell"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-10-04",
    bornplace="Washington, D.C.",
    nationality="United States",
    height_cm=203,
    weight_kg=159,
    ld=dict(
        alternateName=["Chris Park", "Chris Parks", "Joseph Park", "Joseph Park, Esq.", "Justice",
                       "Prince Justice", "The Monster Abyss"],
        award=["NWA World Heavyweight Championship (1 reign, 2006–2007, in TNA)",
               "NWA World Tag Team Championship (1 reign, with AJ Styles)",
               "TNA World Tag Team Championship (2 reigns)",
               "TNA Television Championship (2 reigns)",
               "TNA X Division Championship (1 reign)",
               "TNA Grand Slam Champion (second)",
               "TNA Triple Crown Champion (fourth)",
               "AAA World Tag Team Championship (1 reign, with Chessman)",
               "OVW Heavyweight Championship (2 reigns)",
               "TNA Hall of Fame (2018)",
               "Wrestling Observer Newsletter Best Gimmick (2012)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "TNA", "Monster's Ball match",
                    "Wrestling production"],
        description=("Abyss, born Christopher Joseph Park on October 4, 1973 in Washington, D.C., is a "
                     "retired American professional wrestler who spent 17 years in TNA. He won the NWA "
                     "World Heavyweight Championship in 2006, became TNA's second Grand Slam champion in "
                     "2011, played the Joseph Park character from 2012, and was inducted into the TNA Hall "
                     "of Fame in 2018. He has worked as a WWE producer since 2019."),
        sameAs=["https://en.wikipedia.org/wiki/Abyss_(wrestler)"],
    ),
)
