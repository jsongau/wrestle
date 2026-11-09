# -*- coding: utf-8 -*-
"""Tommaso Ciampa - dossier data.

Compiled November 9, 2026, FROM data/tommaso-ciampa.md (every claim is sourced
there). New page: no old dossier existed to harvest. Status was searched, not
recalled: as of 2026-11-09 he is an AEW wrestler and the reigning AEW National
Champion, having beaten Andrade El Idolo on the November 7, 2026 Collision
(POST Wrestling).

The web budget ran out mid-pass. Wikipedia (biography, NXT TakeOver list,
WrestleDream 2026), POST Wrestling and Wrestling Inc were opened; a few 2026
AEW items are known only from headlines and are flagged in the .md.

Sections and deliberate omissions:
  * Signature section prints no star ratings ("&mdash;"). The site's own New
    Orleans match page lists Meltzer 4.75, but no rating was independently
    verified this pass.
  * Slot 10 is "feats" (year-end awards, Feud of the Year, PWI, tournaments).
  * No walk-out theme band: Wikipedia names "No One Will Survive" as his NXT
    theme, but the artist and credits were not confirmed in an opened source.
  * No x_url / ig_url: handles not verified, omitted rather than guessed.
  * No finisher in the tape: no opened source names his finishers.
  * No world-title count: the NXT Championship is a developmental-brand title
    and the page does not call it a world title.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Not in the record: the 2020 fatal four-way Iron Man match (date and event
    only inferred by the extraction) and the Darby Allin match (headline only).
    The All In 2026 Casino Gauntlet row rests on the NoDQ results report cited
    in build/wldata/chris_jericho.py (flagged in the .md).
  * The site's match page and rivalry page say Ciampa won the TakeOver: New
    Orleans unsanctioned match. Gargano won. The correction paragraph says so.
"""

NOLA = "/matches/gargano-vs-ciampa-takeover-new-orleans-2018/"

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Ring of Honor (2011-2015)
    dict(result="W", date="2011-09-17", promo="ROH", type="tag",
         event="Death Before Dishonor IX", opponent="Homicide & Jay Lethal",
         stip="Tag, with Rhino", title=""),
    dict(result="D", date="2012-03-04", promo="ROH",
         event="10th Anniversary Show", opponent="Jay Lethal",
         stip="15-minute time-limit draw", title="ROH World Television Championship"),
    dict(result="W", date="2012-04-07", promo="ROH", type="tag", landmark=True,
         event="ROH on Sinclair", opponent="Jay Lethal, Adam Cole & Mike Bennett",
         stip="Four-way, March Mayhem tournament final", title="March Mayhem"),
    dict(result="L", date="2012-06-24", promo="ROH", type="tag",
         event="Best in the World", opponent="Roderick Strong & Jay Lethal",
         stip="Three-way elimination. Strong retained", title="ROH World Television Championship"),
    dict(result="L", date="2012-08-11", promo="ROH",
         event="Boiling Point", opponent="Jay Lethal",
         stip="Two out of three falls. Ciampa tore his ACL", title=""),
    dict(result="W", date="2013-12-14", promo="ROH", landmark=True,
         event="Final Battle 2013", opponent="Matt Taven",
         stip="Singles. First major singles title", title="ROH World Television Championship"),
    dict(result="W", date="2014-01-25", promo="ROH", type="tag",
         event="Wrestling's Finest", opponent="Matt Taven & Jay Lethal",
         stip="Three-way", title="ROH World Television Championship"),
    dict(result="L", date="2014-04-04", promo="ROH",
         event="Supercard of Honor VIII", opponent="Jay Lethal",
         stip="Singles. Truth Martini interfered", title="ROH World Television Championship"),
    # ---- NXT (2016-2022). Raw, SmackDown and WWE PLE matches are filed under WWE.
    dict(result="L", date="2016-06-23", promo="NXT",
         event="Cruiserweight Classic", opponent="Johnny Gargano",
         stip="First round", title=""),
    dict(result="L", date="2016-08-20", promo="NXT", type="tag",
         event="TakeOver: Brooklyn II", opponent="The Revival",
         stip="Tag, with Johnny Gargano", title="NXT Tag Team Championship"),
    dict(result="W", date="2016-11-19", promo="NXT", type="tag", landmark=True,
         event="TakeOver: Toronto", opponent="The Revival",
         stip="Two out of three falls, with Johnny Gargano", title="NXT Tag Team Championship"),
    dict(result="W", date="2017-01-11", promo="NXT", type="tag",
         event="NXT", opponent="The Revival",
         stip="Tag, with Johnny Gargano", title="NXT Tag Team Championship"),
    dict(result="L", date="2017-01-28", promo="NXT", type="tag", landmark=True,
         event="TakeOver: San Antonio", opponent="The Authors of Pain",
         stip="Tag, with Johnny Gargano. Ended the reign", title="NXT Tag Team Championship"),
    dict(result="L", date="2017-04-01", promo="NXT", type="tag",
         event="TakeOver: Orlando", opponent="The Authors of Pain & The Revival",
         stip="Triple threat elimination. DIY eliminated first", title="NXT Tag Team Championship"),
    dict(result="L", date="2017-05-20", promo="NXT", type="tag", landmark=True,
         event="TakeOver: Chicago", opponent="The Authors of Pain",
         stip="Ladder match, with Johnny Gargano. Ciampa turned on Gargano after; torn ACL",
         title="NXT Tag Team Championship"),
    dict(result="L", date="2018-04-07", promo="NXT", landmark=True,
         event="TakeOver: New Orleans", opponent="Johnny Gargano",
         stip="Unsanctioned match", title=""),
    dict(result="W", date="2018-06-16", promo="NXT", landmark=True,
         event="TakeOver: Chicago II", opponent="Johnny Gargano",
         stip="Chicago Street Fight", title=""),
    dict(result="W", date="2018-07-25", promo="NXT", landmark=True,
         event="NXT", opponent="Aleister Black",
         stip="Singles. Taped July 18; Gargano accidentally hit Black with the belt",
         title="NXT Championship"),
    dict(result="W", date="2018-08-18", promo="NXT", landmark=True,
         event="TakeOver: Brooklyn 4", opponent="Johnny Gargano",
         stip="Last Man Standing, the first in NXT", title="NXT Championship"),
    dict(result="W", date="2018-11-17", promo="NXT",
         event="TakeOver: WarGames", opponent="Velveteen Dream",
         stip="Singles", title="NXT Championship"),
    dict(result="W", date="2019-01-26", promo="NXT", landmark=True,
         event="TakeOver: Phoenix", opponent="Aleister Black",
         stip="Singles. Main event", title="NXT Championship"),
    dict(result="W", date="2019-02-18", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The Revival",
         stip="Tag, with Johnny Gargano. Raw debut", title=""),
    dict(result="W", date="2019-02-19", promo="WWE", type="tag",
         event="SmackDown Live", opponent="Cesaro & Sheamus",
         stip="Tag, with Johnny Gargano. Last match before neck surgery", title=""),
    dict(result="W", date="2019-11-23", promo="NXT", type="tag",
         event="TakeOver: WarGames", opponent="The Undisputed Era",
         stip="WarGames, with Keith Lee, Dominik Dijakovic & Kevin Owens. Main event", title=""),
    dict(result="L", date="2020-02-16", promo="NXT",
         event="TakeOver: Portland", opponent="Adam Cole",
         stip="Singles. Main event; Gargano interfered", title="NXT Championship"),
    dict(result="L", date="2020-04-08", promo="NXT",
         event="NXT", opponent="Johnny Gargano",
         stip="No Holds Barred. Candice LeRae interfered", title=""),
    dict(result="L", date="2020-06-07", promo="NXT",
         event="TakeOver: In Your House", opponent="Karrion Kross",
         stip="Singles", title=""),
    dict(result="W", date="2020-12-06", promo="NXT",
         event="TakeOver: WarGames", opponent="Timothy Thatcher",
         stip="Singles", title=""),
    dict(result="L", date="2021-07-06", promo="NXT", type="tag",
         event="The Great American Bash", opponent="MSK",
         stip="Tag, with Timothy Thatcher", title="NXT Tag Team Championship"),
    dict(result="W", date="2021-09-14", promo="NXT", type="tag", landmark=True,
         event="NXT", opponent="L.A. Knight, Pete Dunne & Von Wagner",
         stip="Fatal four-way for the vacant title", title="NXT Championship"),
    dict(result="W", date="2021-10-26", promo="NXT",
         event="Halloween Havoc", opponent="Bron Breakker",
         stip="Singles", title="NXT Championship"),
    dict(result="L", date="2022-01-04", promo="NXT", landmark=True,
         event="New Year's Evil", opponent="Bron Breakker",
         stip="Singles. Ended a 112-day reign", title="NXT Championship"),
    dict(result="L", date="2022-04-02", promo="NXT",
         event="Stand & Deliver", opponent="Tony D'Angelo",
         stip="Singles. Last NXT match", title=""),
    # ---- WWE main roster (2022-2025)
    dict(result="W", date="2022-08-01", promo="WWE", type="tag",
         event="Raw", opponent="Chad Gable & Dolph Ziggler",
         stip="Triple threat for a US title shot", title=""),
    dict(result="L", date="2022-08-08", promo="WWE", landmark=True,
         event="Raw", opponent="Bobby Lashley",
         stip="Singles. Dedicated to Harley Race", title="WWE United States Championship"),
    dict(result="W", date="2023-06-19", promo="WWE", landmark=True,
         event="Raw", opponent="The Miz",
         stip="Open challenge. Return from hip surgery", title=""),
    dict(result="L", date="2023-10-02", promo="WWE",
         event="Raw", opponent="Gunther",
         stip="Singles. DIY reformed the same night", title="WWE Intercontinental Championship"),
    dict(result="W", date="2024-01-08", promo="WWE",
         event="Raw", opponent="Finn Balor",
         stip="Singles", title=""),
    dict(result="W", date="2024-03-18", promo="WWE", type="tag",
         event="Raw", opponent="The Creed Brothers",
         stip="Tag, with Johnny Gargano. WrestleMania ladder qualifier", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", type="tag",
         event="WrestleMania XL", opponent="The six-pack ladder field",
         stip="Six-pack ladder match, with Johnny Gargano", title="World Tag Team Championship"),
    dict(result="L", date="2024-04-22", promo="WWE", type="tag",
         event="Raw", opponent="The Miz & R-Truth",
         stip="Tag, with Johnny Gargano", title="World Tag Team Championship"),
    dict(result="W", date="2024-05-31", promo="WWE",
         event="SmackDown", opponent="Austin Theory",
         stip="Singles", title=""),
    dict(result="W", date="2024-07-05", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="A-Town Down Under",
         stip="Tag, with Johnny Gargano. First WWE Tag Team title", title="WWE Tag Team Championship"),
    dict(result="L", date="2024-08-02", promo="WWE", type="tag",
         event="SmackDown", opponent="Jacob Fatu & Tama Tonga",
         stip="Tag, with Johnny Gargano. Solo Sikoa and Tonga Loa interfered; 28-day reign",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2024-12-06", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Motor City Machine Guns",
         stip="Tag, with Johnny Gargano. Second reign", title="WWE Tag Team Championship"),
    dict(result="W", date="2025-02-01", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="Motor City Machine Guns",
         stip="Two out of three falls, with Johnny Gargano", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-03-14", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits",
         stip="Tag, with Johnny Gargano. Ended a 98-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-04-25", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits & Motor City Machine Guns",
         stip="Tables, ladders and chairs, with Johnny Gargano", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-12-19", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Carmelo Hayes & Ilja Dragunov",
         stip="Tag, with Johnny Gargano. Last WWE match", title=""),
    # ---- AEW (2026-present)
    dict(result="W", date="2026-01-31", promo="AEW", landmark=True,
         event="Collision", opponent="Mark Briscoe",
         stip="Singles. First AEW match, three days after his debut", title="AEW TNT Championship"),
    dict(result="W", date="2026-02-07", promo="AEW", type="tag",
         event="Collision", opponent="Claudio Castagnoli & Roderick Strong",
         stip="Three-way. First defense", title="AEW TNT Championship"),
    dict(result="L", date="2026-02-11", promo="AEW",
         event="Dynamite", opponent="Kyle Fletcher",
         stip="Singles. Ended an 11-day reign", title="AEW TNT Championship"),
    dict(result="W", date="2026-07-08", promo="AEW",
         event="Dynamite: Beach Break", opponent="Chris Jericho",
         stip="Singles. After his heel turn", title=""),
    dict(result="L", date="2026-07-26", promo="AEW",
         event="Redemption", opponent="Chris Jericho",
         stip="No Holds Barred", title=""),
    dict(result="L", date="2026-08-30", promo="AEW", type="tag",
         event="All In: London, Wembley Stadium", opponent="The Casino Gauntlet field",
         stip="Casino Gauntlet for a world title shot. Eliminated by Chris Jericho; Andrade won",
         title=""),
    dict(result="L", date="2026-09", promo="AEW",
         event="All Out", opponent="Kazuchika Okada",
         stip="Singles. Ciampa missed his own Rainmaker; Okada hit the real one",
         title="AEW International Championship"),
    dict(result="L", date="2026-10-17", promo="AEW",
         event="WrestleDream", opponent="Andrade El Idolo",
         stip="Singles, 21:00", title="AEW National Championship"),
    dict(result="W", date="2026-11-07", promo="AEW", landmark=True,
         event="Collision, Norwegian Jewel cruise", opponent="Andrade El Idolo",
         stip="Singles rematch. Low blow, running knee, then a pinning combination",
         title="AEW National Championship"),
]

DATA = dict(
    slug="tommaso-ciampa",
    name="Tommaso Ciampa",
    realname="Tommaso Whitney",
    epithet="The Psycho Killer",
    hook="Record, Titles & the Gargano Feud",
    art="tommaso-ciampa",

    meta_desc=("Tommaso Ciampa: ROH TV champion, two-time NXT Champion, three tag titles with "
               "Johnny Gargano as DIY, the 2017 TakeOver: Chicago turn, and AEW National Champion "
               "in 2026. Full sourced record."),
    og_desc=("DIY, the TakeOver: Chicago turn, two NXT title reigns, two WWE Tag Team title reigns "
             "and, since November 7, 2026, the AEW National Championship."),
    tw_desc="Tommaso Ciampa: 2 NXT titles, 3 tag titles with Gargano, AEW National Champion. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="5&#8242;11&#8243;",
    weight_lb="208",
    vitals_tagline="The Psycho Killer",
    support_note="Watch &middot; Games",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable from 2K18 to 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ROH TV champion &middot; two-time NXT Champion &middot; DIY with Johnny Gargano &middot; AEW National Champion",
    hero_tag="Boston, Massachusetts &middot; <em>ROH 2011&ndash;2015, WWE and NXT "
             "2015&ndash;2026, AEW 2026&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW National Champion",
    now_tail=(" &middot; beat Andrade El Idolo on the November 7, 2026 Collision, taped live on "
              "Chris Jericho's cruise, three weeks after losing to him at WrestleDream"),
    hstats=[
        dict(value="2",   x=True,  label="NXT Championships"),
        dict(value="3",   x=True,  label="Tag Titles With Gargano"),
        dict(value="237", x=False, label="Day NXT Title Reign"),
        dict(value="2",   x=True,  label="AEW Singles Titles"),
    ],
    ghost_link="From DIY to the TakeOver: Chicago turn to AEW gold",
    vlabel="Est. 2005 &middot; Boston, Massachusetts",
    mono="TC",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Tommaso Ciampa</b> was born Tommaso Whitney in Boston on May 8, 1985, and debuted "
        "in January 2005. Killer Kowalski and Harley Race are among his trainers. He had two "
        "early WWE stops: a July 14, 2005 SmackDown spot as Thomas Whitney, Esq., the lawyer for "
        "Muhammad Hassan, and a 2007 developmental deal that ended after a few months in Ohio "
        "Valley Wrestling as the masked Prodigy. Ring of Honor made him. He won the March Mayhem "
        "tournament in 2012, tore his ACL that August against Jay Lethal, and won the ROH World "
        "Television Championship from Matt Taven at Final Battle on December 14, 2013. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">ROH TV</span>'
        '<span class="pull-cap">Champion from Final Battle 2013 to Supercard of Honor VIII, April 4, 2014</span></span>'
        "Lethal took the belt back on April 4, 2014.",

        "He left ROH in 2015 and teamed with Johnny Gargano in that year's Dusty Rhodes Tag Team "
        "Classic. The team became DIY. They lost a celebrated match to The Revival at TakeOver: "
        "Brooklyn II, then beat them two falls to one at TakeOver: Toronto on November 19, 2016 "
        "for the NXT Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">May 20</span>'
        '<span class="pull-cap">2017: the TakeOver: Chicago ladder match, then the attack on Gargano</span></span>'
        "The Authors of Pain took the titles at San Antonio. On May 20, 2017, after DIY lost the "
        "TakeOver: Chicago ladder match to the same team, Ciampa turned on Gargano. He had torn "
        "his ACL in that match and was gone until January 27, 2018, when he came back at TakeOver: "
        "Philadelphia.",

        "One result is often reported backward, including on this site's own match page. Gargano "
        "won the unsanctioned match at TakeOver: New Orleans on April 7, 2018. Ciampa won the "
        "rematch, the Chicago Street Fight at TakeOver: Chicago II on June 16, 2018, and then "
        "retained the NXT Championship against Gargano in the first Last Man Standing match in "
        "NXT, at TakeOver: Brooklyn 4 on August 18, 2018.",

        "He had won that title on July 25, 2018, beating Aleister Black on NXT television after "
        "Gargano hit Black with the belt by mistake. He held it 237 days, through Velveteen Dream "
        "at WarGames and Black at TakeOver: Phoenix, and gave it up on March 20, 2019 for neck "
        "surgery. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">237</span>'
        '<span class="pull-cap">days as NXT Champion, July 25, 2018 to March 20, 2019</span></span>'
        "The feud swept the 2018 awards: Feud of the Year from the Wrestling Observer, Pro "
        "Wrestling Illustrated and CBS Sports, and NXT's own Rivalry of the Year. He won the "
        "vacant title again on September 14, 2021, beat Bron Breakker at Halloween Havoc, and lost "
        "it to Breakker on January 4, 2022 after 112 days.",

        "Raw called him up on April 11, 2022. He lost a US title shot to Bobby Lashley that August, "
        "had hip surgery in October, and returned on June 19, 2023 by beating The Miz. On October 2, "
        "2023 he and Gargano reformed DIY. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWE Tag Team Champion with Gargano, 2024 and 2024&ndash;2025</span></span>'
        "They won the WWE Tag Team Championship twice: from A-Town Down Under on July 5, 2024, for "
        "28 days, and from Motor City Machine Guns on December 6, 2024, for 98 days, a reign that "
        "included a two-out-of-three falls win at the 2025 Royal Rumble.",

        "His last WWE match was a tag loss on December 19, 2025. On January 21, 2026 he said he "
        "would not renew, ending a 10-year run. He debuted on AEW Dynamite on January 28 and won "
        "the TNT Championship from Mark Briscoe three days later, then lost it to Kyle Fletcher "
        "after 11 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Nov 7</span>'
        '<span class="pull-cap">2026: AEW National Champion, beating Andrade El Idolo on Collision</span></span>'
        "A heel turn led to a split series with Chris Jericho in July. He lost to Kazuchika Okada "
        "for the International title at All Out and to Andrade El Idolo at WrestleDream on "
        "October 17. On November 7, 2026, in the rematch on Collision, he pinned Andrade to win "
        "the AEW National Championship, which he holds as of November 9.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["ROH", "NXT", "WWE", "AEW"],
        promo_labels={"ROH": "ROH", "NXT": "NXT", "WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("2&times;", "NXT Championships"),
            ("3&times;", "Tag titles with Gargano"),
            ("237",      "Day NXT title reign"),
            ("1&times;", "ROH TV title"),
            ("2",        "AEW singles titles"),
            ("2026",     "Most recent title win"),
        ],
        lead=("Every row here is sourced in the research file, from Ring of Honor in 2011 to the "
              "AEW National Championship win on November 7, 2026. It is a documented subset, not "
              "a career count, and no career win&ndash;loss total is printed because none was "
              "verified. NXT-brand matches are filed under NXT; Raw, SmackDown and WWE premium "
              "events under WWE. The All Out row carries a month only, because the opened report "
              "did not state the day. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No star ratings are printed because "
                    "none were verified against Observer archives in this pass. These are "
                    "chosen for what they meant."),
    signature=[
        dict(rating="&mdash;", event="NXT TakeOver: Toronto 2016", opponent="The Revival",
             stip="Two out of three falls, with Gargano. DIY win the NXT Tag Team Championship"),
        dict(rating="&mdash;", event="NXT TakeOver: Chicago 2017", opponent="The Authors of Pain",
             stip="Ladder match. The loss that ended DIY, and the attack after it"),
        dict(rating="&mdash;", event="NXT TakeOver: New Orleans 2018", opponent="Johnny Gargano",
             stip="Unsanctioned match. Gargano won", url=NOLA),
        dict(rating="&mdash;", event="NXT TakeOver: Chicago II 2018", opponent="Johnny Gargano",
             stip="Chicago Street Fight. Ciampa evens the series"),
        dict(rating="&mdash;", event="NXT TakeOver: Brooklyn 4 2018", opponent="Johnny Gargano",
             stip="Last Man Standing, NXT Championship. The first in NXT"),
        dict(rating="&mdash;", event="NXT TakeOver: Phoenix 2019", opponent="Aleister Black",
             stip="NXT Championship, in the main event"),
        dict(rating="&mdash;", event="Royal Rumble 2025", opponent="Motor City Machine Guns",
             stip="Two out of three falls, WWE Tag Team Championship, with Gargano"),
        dict(rating="&mdash;", event="AEW Collision, November 7, 2026", opponent="Andrade El Idolo",
             stip="AEW National Championship rematch, aboard the Norwegian Jewel"),
    ],
    signature_count_word="eight",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "NXT Championships"),
            ("237", "Longest NXT reign (days)"),
            ("3",   "Tag titles with Gargano"),
            ("2",   "AEW singles titles"),
        ],
        lead=("Singles gold in ROH, NXT and AEW, and every major tag title of his career with "
              "Johnny Gargano. Smaller regional titles (MWF, UPW, XWA) are listed in the research file."),
        rows=[
            dict(ic="N", name="NXT Championship", count="2",
                 sub="July 25, 2018, beat Aleister Black on NXT &middot; <b>237 days</b>, "
                     "relinquished March 20, 2019 for neck surgery &middot; September 14, 2021, won "
                     "a fatal four-way for the vacant title &middot; lost to Bron Breakker at New "
                     "Year's Evil, January 4, 2022, after <b>112 days</b>"),
            dict(ic="TT", name="WWE Tag Team Championship", count="2",
                 sub="With Johnny Gargano &middot; July 5, 2024, beat A-Town Down Under, lost to "
                     "The Bloodline August 2 after 28 days &middot; December 6, 2024, beat Motor "
                     "City Machine Guns, lost to The Street Profits March 14, 2025 after 98 days"),
            dict(ic="NT", name="NXT Tag Team Championship", count="1",
                 sub="With Johnny Gargano &middot; November 19, 2016, beat The Revival at TakeOver: "
                     "Toronto &middot; lost to The Authors of Pain at TakeOver: San Antonio, "
                     "January 28, 2017"),
            dict(ic="NA", name="AEW National Championship", count="1",
                 sub="November 7, 2026, beat Andrade El Idolo on Collision &middot; reigning as of "
                     "November 9, 2026"),
            dict(ic="TNT", name="AEW TNT Championship", count="1",
                 sub="January 31, 2026, beat Mark Briscoe in his first AEW match &middot; lost to "
                     "Kyle Fletcher on Dynamite, February 11, after 11 days"),
            dict(ic="TV", name="ROH World Television Championship", count="1",
                 sub="December 14, 2013, beat Matt Taven at Final Battle &middot; lost to Jay "
                     "Lethal at Supercard of Honor VIII, April 4, 2014"),
            dict(ic="CW", name="Chaotic Wrestling titles", count="2",
                 sub="New England Championship, August 8, 2005 &middot; Heavyweight Championship, "
                     "May 19, 2006, lost to Brian Milonas in February 2007 in a Loser Leaves CW match"),
            dict(ic="&#9733;", name="Tournaments", count="2",
                 sub="ECWA Super 8, 2011, beat Adam Cole &middot; ROH March Mayhem, April 7, 2012"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="One partner defines his career. The team broke up once and came back.",
        cards=[
            dict(era="NXT &middot; 2015&ndash;2017",
                 name="DIY",
                 members="Tommaso Ciampa, Johnny Gargano",
                 desc="Formed for the 2015 Dusty Rhodes Tag Team Classic. Won the NXT Tag Team "
                      "Championship at TakeOver: Toronto in 2016 and NXT's 2016 Match of the Year "
                      "against The Revival. Ended when Ciampa attacked Gargano at TakeOver: "
                      "Chicago on May 20, 2017."),
            dict(era="NXT &middot; 2020&ndash;2021",
                 name="Ciampa and Timothy Thatcher",
                 members="Tommaso Ciampa, Timothy Thatcher",
                 desc="Rivals turned partners. They reached the semifinals of the 2021 Dusty Rhodes "
                      "Tag Team Classic and lost an NXT Tag Team title match to MSK at The Great "
                      "American Bash on July 6, 2021."),
            dict(era="WWE &middot; 2023&ndash;2025",
                 name="DIY, reunited",
                 members="Tommaso Ciampa, Johnny Gargano",
                 desc="Reformed on Raw on October 2, 2023. Held the WWE Tag Team Championship "
                      "twice, in July 2024 and from December 2024 to March 2025. Their last WWE "
                      "match together was December 19, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Eight recorded ring names. Four presentations matter.",
        cards=[
            dict(mono="TW", era="WWE &middot; 2005 and 2007", name="Thomas Whitney, Esq. and Prodigy",
                 desc="Muhammad Hassan's on-screen lawyer on SmackDown in July 2005, then a masked "
                      "developmental wrestler in OVW in 2007 before his release."),
            dict(mono="TC", era="Indies and ROH &middot; 2005&ndash;2015", name="Tommaso Ciampa",
                 desc="Chaotic Wrestling champion, March Mayhem winner and ROH World Television "
                      "Champion under the name he still uses."),
            dict(mono="DY", era="NXT &middot; 2015&ndash;2017", name="DIY",
                 desc="The fan-favorite half of a tag team with Johnny Gargano, built on near-misses "
                      "and one title win."),
            dict(mono="PK", era="NXT, WWE and AEW &middot; 2017&ndash;present", name="The Psycho Killer",
                 desc="The villain who turned on Gargano and won the NXT title. His first AEW promo "
                      "in January 2026 was titled The Psycho Killer is alive. Wikipedia also lists "
                      "Ciampa alone as a ring name."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Boston, Chaotic Wrestling, ROH, a decade in WWE, and AEW.",
        rows=[
            dict(year="2005", title="Debut and a SmackDown cameo",
                 desc="Debuts in January, wins the Chaotic Wrestling New England title on August 8, "
                      "and plays Muhammad Hassan's lawyer on SmackDown on July 14."),
            dict(year="2006&ndash;07", title="Chaotic champion, then OVW",
                 desc="Wins the CW Heavyweight title in May 2006. WWE signs him in February 2007, "
                      "he wrestles as the masked Prodigy, and he is released on August 9, 2007."),
            dict(year="2011&ndash;12", title="Ring of Honor",
                 desc="Becomes an ROH regular, wins the 2011 ECWA Super 8 and the 2012 March Mayhem, "
                      "and tears his ACL against Jay Lethal on August 11, 2012."),
            dict(year="2013&ndash;14", title="ROH TV Champion",
                 desc="Beats Matt Taven at Final Battle on December 14, 2013 and loses to Lethal on "
                      "April 4, 2014."),
            dict(year="2015", title="DIY forms",
                 desc="Announces his ROH exit on March 29 and enters the Dusty Rhodes Tag Team "
                      "Classic with Johnny Gargano."),
            dict(year="2016", title="NXT Tag Team Champions",
                 desc="Loses to Gargano in the Cruiserweight Classic, loses to The Revival at "
                      "Brooklyn II, then beats them for the titles in Toronto on November 19."),
            dict(year="2017", title="The turn",
                 desc="Loses the titles in January and the Chicago ladder match on May 20, then "
                      "attacks Gargano. A torn ACL keeps him out for eight months."),
            dict(year="2018", title="Gargano trilogy and the NXT title",
                 desc="Returns January 27, loses in New Orleans, wins in Chicago, takes the NXT "
                      "title on July 25 and retains in the Brooklyn 4 Last Man Standing match."),
            dict(year="2019", title="Neck surgery",
                 desc="Debuts on Raw with Gargano on February 18, relinquishes the title on March "
                      "20, and returns to win the WarGames match on November 23."),
            dict(year="2020", title="Back in the title picture",
                 desc="Loses to Adam Cole at TakeOver: Portland and to Gargano in a No Holds Barred "
                      "match, then beats Timothy Thatcher at WarGames in December."),
            dict(year="2021", title="Second NXT title",
                 desc="Wins a fatal four-way for the vacant title on September 14 and beats Bron "
                      "Breakker at Halloween Havoc."),
            dict(year="2022", title="Main roster, then hip surgery",
                 desc="Loses the title to Breakker on January 4, joins Raw on April 11, loses a US "
                      "title match to Bobby Lashley in August, and has hip surgery in October."),
            dict(year="2023", title="DIY returns",
                 desc="Comes back on June 19 by beating The Miz and reforms DIY with Gargano on "
                      "October 2."),
            dict(year="2024", title="WWE Tag Team Champions",
                 desc="Wins the titles on July 5, loses them to The Bloodline on August 2, and wins "
                      "them back from Motor City Machine Guns on December 6."),
            dict(year="2025", title="Last WWE year",
                 desc="Retains at the Royal Rumble, loses the titles on March 14, and wrestles his "
                      "last WWE match on December 19."),
            dict(year="2026", title="AEW",
                 desc="Leaves WWE in January, wins the TNT title in his first AEW match, splits two "
                      "matches with Chris Jericho, and wins the AEW National Championship on "
                      "November 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Johnny Gargano",
                 desc="Partner first, then the defining feud. Gargano won the 2016 Cruiserweight "
                      "Classic meeting and the 2018 New Orleans unsanctioned match. Ciampa won the "
                      "Chicago II street fight and the Brooklyn 4 Last Man Standing match. They "
                      "reunited as DIY in 2023."),
            dict(name="Jay Lethal",
                 desc="The ROH rival. A draw in March 2012, a four-way win for Ciampa in April, the "
                      "Boiling Point loss where Ciampa tore his ACL, and Lethal's TV title win in "
                      "April 2014."),
            dict(name="Aleister Black",
                 desc="Ciampa took the NXT title from him on July 25, 2018 and beat him again in the "
                      "TakeOver: Phoenix main event on January 26, 2019."),
            dict(name="Bron Breakker",
                 desc="Ciampa beat him at Halloween Havoc 2021. Breakker pinned him in WarGames that "
                      "December and took the NXT title on January 4, 2022."),
            dict(name="The Revival",
                 desc="DIY lost to them at Brooklyn II, beat them for the NXT tag titles in Toronto, "
                      "and beat them again on Ciampa's Raw debut in 2019."),
            dict(name="Chris Jericho",
                 desc="His first AEW feud as a villain. Ciampa won at Beach Break on July 8, 2026 "
                      "and Jericho won the No Holds Barred rematch at Redemption on July 26."),
            dict(name="Andrade El Idolo",
                 desc="Andrade retained the AEW National title at WrestleDream on October 17, 2026. "
                      "Ciampa won it from him three weeks later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Video games only. No film or TV credit was verified this pass.",
        rows=[
            dict(when="2017", title="WWE 2K18", kind="Game",
                 desc="His first appearance in the WWE 2K series."),
            dict(when="2019&ndash;", title="WWE 2K20 to WWE 2K26", kind="Game",
                 desc="Playable in 2K20, 2K22, 2K23, 2K24, 2K25 and 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Awards and firsts, as listed in the sources.",
        stats=[
            ("3",   "NXT year-end awards"),
            ("3",   "Feud of the Year awards, 2018"),
            ("13",  "PWI 500 rank, 2019"),
            ("1st", "NXT Last Man Standing match"),
        ],
        rows=[
            dict(name="Feud of the Year, 2018",
                 sub="Against Johnny Gargano, from the Wrestling Observer Newsletter, Pro Wrestling "
                     "Illustrated and CBS Sports."),
            dict(name="NXT Year-End Awards",
                 sub="Match of the Year 2016 (DIY vs. The Revival), Male Competitor of the Year 2018 "
                     "and Rivalry of the Year 2018."),
            dict(name="First Last Man Standing match in NXT",
                 sub="Retained the NXT Championship against Gargano at TakeOver: Brooklyn 4, "
                     "August 18, 2018."),
            dict(name="PWI 500 No. 13",
                 sub="Pro Wrestling Illustrated's 2019 ranking."),
            dict(name="Sports Illustrated top 10, 2018",
                 sub="No. 9 among men's wrestlers, tied with Gargano."),
            dict(name="Title in his first AEW match",
                 sub="Beat Mark Briscoe for the TNT Championship on January 31, 2026."),
        ],
        footnote="Source: Wikipedia's championships and accomplishments list, and Collision results for 2026.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tommaso_Ciampa"),
        dict(k="Wikipedia", v="NXT TakeOver event list", href="https://en.wikipedia.org/wiki/NXT_TakeOver"),
        dict(k="POST Wrestling", v="AEW National title win, November 7, 2026",
             href="https://www.postwrestling.com/2026/11/07/tommaso-ciampa-wins-national-championship-from-andrade-el-idolo-on-aew-collision/"),
        dict(k="Wikipedia", v="WrestleDream 2026",
             href="https://en.wikipedia.org/wiki/WrestleDream_(2026)"),
        dict(k="Wrestling Inc", v="All Out 2026: Okada vs. Ciampa",
             href="https://www.wrestlinginc.com/2269955/aew-all-out-2026-kazuchika-okada-retains-international-title-tommaso-ciampa/"),
        dict(k="Sports Illustrated", v="Collision, January 31, 2026: TNT title",
             href="https://www.si.com/fannation/wrestling/aew/aew-collision-results-1-31-26-tommaso-ciampa-wins-tnt-title-babes-of-wrath-retain"),
        dict(k="Fightful", v="Signs with AEW, January 2026",
             href="https://www.fightful.com/wrestling/tommaso-ciampa-officially-signs-with-aew/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/tommaso-ciampa.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Where is Tommaso Ciampa wrestling in 2026?",
            a="AEW. He left WWE in January 2026 and, as of November 9, 2026, he is the <b>AEW "
              "National Champion</b>. He beat Andrade El Idolo for the title on the November 7, "
              "2026 Collision, broadcast live from the Norwegian Jewel cruise ship, three weeks "
              "after Andrade beat him at WrestleDream.",
            q_ld="Where is Tommaso Ciampa wrestling in 2026?",
            a_ld="Tommaso Ciampa wrestles for AEW. He left WWE in January 2026 and, as of November "
                 "9, 2026, is the AEW National Champion after beating Andrade El Idolo on the "
                 "November 7, 2026 episode of AEW Collision."),
        dict(
            q="Who won Gargano vs. Ciampa at TakeOver: New Orleans?",
            a="<b>Johnny Gargano</b>, in the unsanctioned match on April 7, 2018. Ciampa won the "
              "next one, the Chicago Street Fight at TakeOver: Chicago II on June 16, 2018, and "
              "retained the NXT Championship against Gargano in a Last Man Standing match at "
              "TakeOver: Brooklyn 4 on August 18, 2018.",
            q_ld="Who won Johnny Gargano vs. Tommaso Ciampa at NXT TakeOver: New Orleans?",
            a_ld="Johnny Gargano beat Tommaso Ciampa in the unsanctioned match at NXT TakeOver: New "
                 "Orleans on April 7, 2018. Ciampa won their Chicago Street Fight at TakeOver: "
                 "Chicago II on June 16, 2018 and retained the NXT Championship against Gargano in "
                 "a Last Man Standing match at TakeOver: Brooklyn 4 on August 18, 2018."),
        dict(
            q="When did Ciampa turn on Gargano?",
            a="On <b>May 20, 2017</b>, at NXT TakeOver: Chicago, after DIY lost a ladder match for "
              "the NXT Tag Team Championship to The Authors of Pain. Ciampa had torn his ACL in the "
              "match and did not return until TakeOver: Philadelphia on January 27, 2018.",
            q_ld="When did Tommaso Ciampa turn on Johnny Gargano?",
            a_ld="Tommaso Ciampa turned on Johnny Gargano on May 20, 2017 at NXT TakeOver: Chicago, "
                 "after DIY lost a ladder match for the NXT Tag Team Championship to The Authors of "
                 "Pain. Ciampa tore his ACL in the match and returned on January 27, 2018."),
        dict(
            q="How many times was Tommaso Ciampa NXT Champion?",
            a="Twice. He beat Aleister Black on July 25, 2018 and held the title <b>237 days</b> "
              "until he relinquished it for neck surgery on March 20, 2019. He won the vacant title "
              "in a fatal four-way on September 14, 2021 and lost it to Bron Breakker on January 4, "
              "2022, after 112 days.",
            q_ld="How many times was Tommaso Ciampa NXT Champion?",
            a_ld="Tommaso Ciampa was NXT Champion twice: from July 25, 2018 to March 20, 2019 (237 "
                 "days, relinquished for neck surgery), and from September 14, 2021 to January 4, "
                 "2022 (112 days, lost to Bron Breakker)."),
        dict(
            q="Why did Ciampa give up the NXT title in 2019?",
            a="Neck surgery. His last match before it was a tag win with Gargano over Cesaro and "
              "Sheamus on SmackDown on February 19, 2019. He relinquished the title on March 20, "
              "2019 and returned in November to win the WarGames match.",
            q_ld="Why did Tommaso Ciampa relinquish the NXT Championship in 2019?",
            a_ld="Tommaso Ciampa relinquished the NXT Championship on March 20, 2019 because he "
                 "needed neck surgery. He returned in November 2019."),
        dict(
            q="Did DIY win the WWE Tag Team Championship?",
            a="Yes, twice. Ciampa and Gargano beat A-Town Down Under on July 5, 2024 and lost to "
              "The Bloodline after 28 days. They beat Motor City Machine Guns on December 6, 2024, "
              "retained at the 2025 Royal Rumble, and lost to The Street Profits on March 14, 2025 "
              "after 98 days. They also held the NXT Tag Team Championship in 2016 and 2017.",
            q_ld="Did DIY win the WWE Tag Team Championship?",
            a_ld="Yes. Tommaso Ciampa and Johnny Gargano won the WWE Tag Team Championship twice: "
                 "July 5 to August 2, 2024, and December 6, 2024 to March 14, 2025. They also held "
                 "the NXT Tag Team Championship from November 19, 2016 to January 28, 2017."),
        dict(
            q="Why did Tommaso Ciampa leave WWE?",
            a="He chose not to renew his contract. He said so on January 21, 2026, ending a 10-year "
              "WWE run. His last WWE match was a tag loss with Gargano to Carmelo Hayes and Ilja "
              "Dragunov on December 19, 2025. He debuted in AEW one week after the announcement.",
            q_ld="Why did Tommaso Ciampa leave WWE?",
            a_ld="Tommaso Ciampa did not renew his WWE contract, which he announced on January 21, "
                 "2026 after a 10-year run. He debuted for AEW on January 28, 2026."),
        dict(
            q="What titles has Ciampa won in AEW?",
            a="Two. He won the <b>TNT Championship</b> from Mark Briscoe on Collision on January 31, "
              "2026, his first AEW match, and lost it to Kyle Fletcher 11 days later. He won the "
              "<b>AEW National Championship</b> from Andrade El Idolo on November 7, 2026.",
            q_ld="What titles has Tommaso Ciampa won in AEW?",
            a_ld="Tommaso Ciampa won the AEW TNT Championship from Mark Briscoe on January 31, 2026 "
                 "and held it 11 days, and won the AEW National Championship from Andrade El Idolo "
                 "on November 7, 2026."),
        dict(
            q="What is Tommaso Ciampa's real name?",
            a="Tommaso Whitney. He was born on May 8, 1985 in Boston, Massachusetts, and is of "
              "Sicilian descent. He worked briefly in WWE as Thomas Whitney, Esq. in 2005.",
            q_ld="What is Tommaso Ciampa's real name?",
            a_ld="Tommaso Ciampa's real name is Tommaso Whitney. He was born on May 8, 1985 in "
                 "Boston, Massachusetts."),
        dict(
            q="Was Tommaso Ciampa in Ring of Honor?",
            a="Yes, from 2011 to 2015. He won the 2012 March Mayhem tournament and the <b>ROH World "
              "Television Championship</b> from Matt Taven at Final Battle on December 14, 2013, "
              "then lost it to Jay Lethal at Supercard of Honor VIII on April 4, 2014.",
            q_ld="Was Tommaso Ciampa in Ring of Honor?",
            a_ld="Yes. Tommaso Ciampa wrestled for Ring of Honor from 2011 to 2015 and held the ROH "
                 "World Television Championship from December 14, 2013 to April 4, 2014."),
        dict(
            q="Who trained Tommaso Ciampa?",
            a="Wikipedia lists Killer Kowalski, Harley Race, Mike Hollow and Al Snow. His August 8, "
              "2022 US title match against Bobby Lashley was dedicated to Race.",
            q_ld="Who trained Tommaso Ciampa?",
            a_ld="Tommaso Ciampa's trainers include Killer Kowalski, Harley Race, Mike Hollow and Al "
                 "Snow."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Tommaso Whitney"),
        dict(label="Born", value="May 8, 1985", sub="Boston, Massachusetts &middot; age 41"),
        dict(label="Billed from", value="Boston, Massachusetts"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm &middot; billed"),
        dict(label="Weight", value="208 lb", sub="94 kg &middot; billed"),
        dict(label="Trained by", value="Killer Kowalski &middot; Harley Race",
             sub="also Mike Hollow and Al Snow, per Wikipedia"),
        dict(label="Debut", value="January 2005"),
        dict(label="Partner", value="Johnny Gargano", sub="DIY, 2015&ndash;2017 and 2023&ndash;2025"),
        dict(label="Last WWE match", value="December 19, 2025", sub="L with Gargano, SmackDown"),
        dict(label="AEW debut", value="January 28, 2026", sub="Dynamite, answered Mark Briscoe's open challenge"),
        dict(label="Current title", value="AEW National",
             sub="won November 7, 2026 from Andrade El Idolo"),
        dict(label="Also known as", value="Thomas Whitney, Esq. &middot; Prodigy &middot; Ciampa"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1985-05-08",
    bornplace="Boston, Massachusetts, USA",
    nationality="United States",
    height_cm=180,
    weight_kg=94,
    ld=dict(
        alternateName=["Tommaso Whitney", "Ciampa", "Thomas Whitney, Esq.", "Prodigy",
                       "The Psycho Killer"],
        award=["NXT Championship (2 reigns, 2018-2019 and 2021-2022)",
               "WWE Tag Team Championship (2 reigns, with Johnny Gargano, 2024-2025)",
               "NXT Tag Team Championship (1 reign, with Johnny Gargano, 2016-2017)",
               "ROH World Television Championship (1 reign, 2013-2014)",
               "AEW TNT Championship (1 reign, 2026)",
               "AEW National Championship (2026)",
               "Wrestling Observer Newsletter Feud of the Year 2018 (vs. Johnny Gargano)"],
        knowsAbout=["Professional wrestling", "Ring of Honor", "WWE NXT", "WWE",
                    "All Elite Wrestling"],
        description="Tommaso Ciampa is an American professional wrestler from Boston. A former "
                    "ROH World Television Champion, he is a two-time NXT Champion, a former NXT "
                    "Tag Team Champion and two-time WWE Tag Team Champion with Johnny Gargano as "
                    "DIY, and a former AEW TNT Champion. As of November 2026 he wrestles for AEW "
                    "and holds the AEW National Championship.",
        sameAs=["https://en.wikipedia.org/wiki/Tommaso_Ciampa"],
    ),
)
