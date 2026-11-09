# -*- coding: utf-8 -*-
"""Bam Bam Bigelow - dossier data.

Compiled November 9, 2026, from data/bam-bam-bigelow.md (every fact there carries
a source URL). Scott Bigelow died January 19, 2007. This is a memorial page: the
"now" fields describe his death and legacy, and invent no activity.

Deliberate omissions:
  * No career win-loss total. None was verified. The old page's "489-287, 62%"
    and its method breakdown were unsourced placeholders and are gone.
  * No walk-out theme band. No entrance-theme title with a streaming link was
    verified.
  * No Wrestling Observer star ratings. None was verified for any Bigelow match,
    so every signature card carries a dash.
  * The August 1987 IWGP title challenge to Antonio Inoki has no record row: the
    day could not be verified (one fan forum says August 2; the event cards
    checked do not list it). It is mentioned in prose only.
  * The June 1999 WCW tag title loss to Benoit and Saturn has no row: the title
    list says June 7 (Nitro), the Bigelow article says June 10 (Thunder).
  * The Great American Bash 1999 tag win has no row: Page and Kanyon wrestled it;
    Bigelow interfered and was a co-holder under the Freebird Rule.
  * The November 7, 2006 final match is a row, but no source names the opponents.
  * No pulse section and no social links: he died before either existed.
"""

ROWS = [
    dict(result="L", date="1987-11-26", promo="WWF", type="tag", landmark=True,
         event="Survivor Series", opponent="Team André the Giant",
         stip="5-on-5 on Hulk Hogan's team. He eliminated King Kong Bundy and One Man Gang, then André eliminated him",
         title=""),
    dict(result="L", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="One Man Gang",
         stip="Tournament first round. Countout in 2:56", title="WWF Championship tournament"),
    dict(result="L", date="1988-12-26", promo="NWA",
         event="Starrcade '88", opponent="Barry Windham",
         stip="Countout after he ran into the ring post", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1992-03-01", promo="NJPW", type="tag", landmark=True,
         event="NJPW 20th Anniversary Show, Yokohama", opponent="Hiroshi Hase & Keiji Mutoh",
         stip="With Big Van Vader as Big, Bad and Dangerous", title="IWGP Tag Team Championship"),
    dict(result="L", date="1992-06-26", promo="NJPW", type="tag", landmark=True,
         event="Masters of Wrestling, Tokyo", opponent="The Steiner Brothers",
         stip="With Vader. The reign ends at 117 days", title="IWGP Tag Team Championship"),
    dict(result="W", date="1993-01-24", promo="WWF",
         event="Royal Rumble", opponent="Big Boss Man",
         stip="Singles. Diving headbutt in 10:10", title=""),
    dict(result="W", date="1993-06-13", promo="WWF",
         event="King of the Ring", opponent="Jim Duggan",
         stip="Tournament quarterfinal. Diving headbutt", title=""),
    dict(result="L", date="1993-06-13", promo="WWF", landmark=True,
         event="King of the Ring", opponent="Bret Hart",
         stip="Tournament final. Briefly declared the winner after a Luna Vachon chair shot, then the match restarted. Victory roll, 18:11",
         title="King of the Ring"),
    dict(result="L", date="1993-08-30", promo="WWF", type="tag",
         event="SummerSlam", opponent="Tatanka & The Smoking Gunns",
         stip="Six-man, with the Headshrinkers", title=""),
    dict(result="L", date="1994-01-22", promo="WWF",
         event="Royal Rumble", opponent="Tatanka",
         stip="Singles, subbing for Ludvig Borga. Later entered the Rumble at No. 24 and eliminated five", title=""),
    dict(result="W", date="1994-03-20", promo="WWF", type="tag", landmark=True,
         event="WrestleMania X", opponent="Doink & Dink",
         stip="Mixed tag with Luna Vachon. Pinned Doink with a diving headbutt", title=""),
    dict(result="L", date="1994-06-19", promo="WWF",
         event="King of the Ring", opponent="Razor Ramon",
         stip="Tournament quarterfinal", title=""),
    dict(result="W", date="1994-08-29", promo="WWF", type="tag",
         event="SummerSlam", opponent="The Headshrinkers",
         stip="With Irwin R. Schyster. Disqualification", title=""),
    dict(result="W", date="1994-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="Guts and Glory",
         stip="Million Dollar Team. Pinned Adam Bomb with a moonsault and survived with King Kong Bundy", title=""),
    dict(result="L", date="1995-01-22", promo="WWF", type="tag",
         event="Royal Rumble", opponent="Bob Holly & The 1-2-3 Kid",
         stip="Tournament final with Tatanka. He shoved Lawrence Taylor afterward", title="WWF Tag Team Championship"),
    dict(result="L", date="1995-04-02", promo="WWF", landmark=True,
         event="WrestleMania XI", opponent="Lawrence Taylor",
         stip="Main event. Taylor's forearm off the second rope, 11:42", title=""),
    dict(result="L", date="1995-11-19", promo="WWF",
         event="Survivor Series", opponent="Goldust",
         stip="Singles. His last WWF match", title=""),
    dict(result="L", date="1997-08-09", promo="ECW", landmark=True,
         event="Born to Be Wired, ECW Arena", opponent="Spike Dudley",
         stip="Victory roll after an accidental low blow, 6:37. The upset of Spike's career", title=""),
    dict(result="W", date="1997-08-17", promo="ECW",
         event="Hardcore Heaven", opponent="Spike Dudley",
         stip="Rematch. Tossed Spike into the crowd, then piledriver and Bam Bamsault, 5:05", title=""),
    dict(result="W", date="1997-09-20", promo="ECW",
         event="As Good as It Gets, ECW Arena", opponent="Spike Dudley",
         stip="Diving splash, 5:22. Threw Spike into the audience during and after the match", title=""),
    dict(result="W", date="1997-10-16", promo="ECW", landmark=True,
         event="Hardcore TV, New York", opponent="Shane Douglas",
         stip="Rick Rude's chosen challenger. Aired October 20", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-11-30", promo="ECW", landmark=True,
         event="November to Remember", opponent="Shane Douglas",
         stip="Belly-to-belly through a table, 25:02. The reign ends at 45 days", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1998-03-01", promo="ECW", landmark=True,
         event="Living Dangerously, Asbury Park", opponent="Taz",
         stip="Both men went through the ring, 13:37", title="ECW World Television Championship"),
    dict(result="L", date="1998-04-04", promo="ECW",
         event="Hardcore TV", opponent="Rob Van Dam",
         stip="The TV reign ends at 34 days", title="ECW World Television Championship"),
    dict(result="L", date="1998-08-02", promo="ECW",
         event="Heat Wave, Dayton", opponent="Taz",
         stip="Falls count anywhere. Tazmission, 13:21", title="FTW Heavyweight Championship"),
    dict(result="NC", date="1998-12-07", promo="WCW",
         event="Nitro", opponent="Goldberg",
         stip="No contest", title=""),
    dict(result="L", date="1999-02-21", promo="WCW",
         event="SuperBrawl IX", opponent="Goldberg",
         stip="Singles, 11:39", title=""),
    dict(result="W", date="1999-05-31", promo="WCW", type="tag", landmark=True,
         event="Nitro, Houston", opponent="Perry Saturn & Kanyon",
         stip="With Diamond Dallas Page. Kanyon was subbing for Raven", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-08-14", promo="WCW", type="tag",
         event="Road Wild", opponent="Harlem Heat",
         stip="With Kanyon, defending for the Jersey Triad", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-02-07", promo="WCW", landmark=True,
         event="Nitro, Tulsa", opponent="Brian Knobbs",
         stip="Singles", title="WCW Hardcore Championship"),
    dict(result="L", date="2000-02-20", promo="WCW",
         event="SuperBrawl 2000", opponent="Brian Knobbs",
         stip="Trash can lid, with Fit Finlay's help. The reign ends at 13 days", title="WCW Hardcore Championship"),
    dict(result="L", date="2000-12-17", promo="WCW",
         event="Starrcade", opponent="Mike Awesome",
         stip="Ambulance match. He fell through the ambulance roof", title=""),
    dict(result="L", date="2001-03-26", promo="WCW", landmark=True,
         event="Nitro, the final episode", opponent="Shawn Stasiak",
         stip="Singles. His last WCW match", title=""),
    dict(result="W", date="2006-11-07", promo="IND", type="tag", landmark=True,
         event="American Combat Wrestling", opponent="Opponents not named in sources",
         stip="With Ralph Mosca as The Syndicate. His final match", title="ACW Tag Team Championship"),
]

DATA = dict(
    slug="bam-bam-bigelow",
    name="Bam Bam Bigelow",
    realname="Scott Charles Bigelow",
    epithet="The Beast from the East",
    hook="Record & Titles",
    art="bam-bam-bigelow",

    meta_desc=("Bam Bam Bigelow, the Beast from the East: ECW World and TV champion, IWGP tag "
               "champion with Vader, WCW tag and Hardcore champion, and the WrestleMania XI main "
               "event against Lawrence Taylor. Record, titles and career, 1985 to 2006."),
    og_desc=("The 390-pound man with flames tattooed on his head who threw moonsaults. ECW World "
             "champion, IWGP tag champion with Vader, WrestleMania XI main event. 1961 to 2007."),
    tw_desc="Bam Bam Bigelow, 1961-2007: ECW World champion, IWGP tag champion, WrestleMania XI main event.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="6&#8242;4&#8243;",
    weight_lb="390",
    world_titles="1",
    vitals_tagline="The Beast from the East",
    support_note="Read &middot; Watch &middot; Remember",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/bam-bam-bigelow"),
        dict(ic="DS", title="Dark Side of the Ring", sub="Season 4, episode 8 · July 2023",
             tag="Watch", href="https://www.thetvdb.com/series/dark-side-of-the-ring/episodes/9781627"),
        dict(ic="2K", title="WWE 2K26", sub="Ringside Pass Season 5 · playable legend",
             tag="Play", href="https://www.thesmackdownhotel.com/roster/wwe2k26/bam-bam-bigelow"),
        dict(ic="WP", title="Full biography", sub="Wikipedia, with the full title list",
             tag="Read", href="https://en.wikipedia.org/wiki/Bam_Bam_Bigelow"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The tattooed head &middot; the flame gear &middot; the moonsault at 390 pounds",
    hero_tag="Mount Laurel, New Jersey &middot; billed from Asbury Park &middot; "
             "<em>WWF &middot; New Japan &middot; ECW &middot; WCW &middot; 1985&ndash;2006</em>",
    now_label="1961&ndash;2007",
    now_bold="Died January 19, 2007, at 45",
    now_tail=(" &middot; at his home in Hudson, Florida &middot; not in the WWE Hall of Fame as of "
              "November 2026"),
    hstats=[
        dict(value="1", x=True, label="ECW World Heavyweight reign"),
        dict(value="2", x=True, label="WCW World Tag reigns"),
        dict(value="1", x=True, label="IWGP Tag reign, with Vader"),
        dict(value="1995", x=False, label="WrestleMania XI main event"),
    ],
    ghost_link="From the Monster Factory to the WrestleMania main event",
    vlabel="Est. 1985 &middot; Asbury Park, New Jersey",
    mono="BB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bam Bam Bigelow</b> was a 390-pound man with a fireball tattooed across the top of his "
        "head who did cartwheels, dropkicks and moonsaults. Born Scott Charles Bigelow on "
        "September 1, 1961, in Mount Laurel, New Jersey, he trained under Larry Sharpe at the "
        "Monster Factory from May 1985 and debuted that August. The Wrestling Observer named him "
        "Rookie of the Year for 1986. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">390</span>'
        '<span class="pull-cap">pounds, billed, for a man whose finish was a dive off the top rope</span></span>'
        "He arrived in the WWF in May 1987 already wearing the flames that became his uniform, "
        "and by November he was in the main event of the first Survivor Series on Hulk Hogan's "
        "team. He eliminated King Kong Bundy and One Man Gang before André the Giant put him out.",

        "The first WWF run was short. He lost to One Man Gang by countout at WrestleMania IV and "
        "left in July 1988 with bad knees. Japan made him. As Crusher Bam Bam Bigelow he "
        "challenged Antonio Inoki for the IWGP title in August 1987, then formed Big, Bad and "
        "Dangerous with Big Van Vader. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">117</span>'
        '<span class="pull-cap">days as IWGP tag champion with Vader, March 1 to June 26, 1992</span></span>'
        "They took the IWGP Tag Team Championship from Hiroshi Hase and Keiji Mutoh on March 1, "
        "1992, in Yokohama and held it until the Steiner Brothers beat them in Tokyo on June 26.",

        "Back in the WWF from October 1992, he was a heel with Luna Vachon at his side. He reached "
        "the 1993 King of the Ring final and was briefly declared the winner over Bret Hart after "
        "Luna's chair shot, until the match was restarted and Hart rolled him up. On January 22, "
        "1995, he lost a tag tournament final at the Royal Rumble and shoved Lawrence Taylor, who "
        "was laughing at ringside. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">XI</span>'
        '<span class="pull-cap">the WrestleMania he main-evented, against a retired NFL linebacker</span></span>'
        "That shove became the main event of WrestleMania XI on April 2, 1995, in Hartford. Taylor "
        "won with a forearm off the second rope. Bigelow had carried a football player through "
        "the biggest match of the year.",

        "Three things the old version of this page got wrong, because they are still repeated. "
        "He did not retire in 2000: he wrestled until November 7, 2006, when he won a tag title "
        "for American Combat Wrestling. (WWE.com's 2007 retrospective says 2004; the independent "
        "dates run later.) He never held the WCW Television Championship: his WCW gold was the "
        "World Tag Team Championship in 1999 and the Hardcore Championship in 2000. And Greetings "
        "from Asbury Park is not a diving headbutt. It is an over-the-shoulder reverse piledriver. "
        "The headbutt was his other finish.",

        "ECW gave him the title the WWF never did. Rick Rude picked him to face his Triple Threat "
        "partner Shane Douglas, and Bigelow won the ECW World Heavyweight Championship on October "
        "16, 1997. Douglas took it back at November to Remember 45 days later. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1997</span>'
        '<span class="pull-cap">the ECW World title, and the summer Spike Dudley became the Giant Killer</span></span>'
        "That August, Spike Dudley beat him with a victory roll at the ECW Arena, and eight days "
        "later Bigelow threw Spike into the crowd at Hardcore Heaven. On March 1, 1998, he beat "
        "Taz for the TV title in Asbury Park, and both men went through the ring. In WCW he was "
        "Goldberg's antagonist, a tag champion with Diamond Dallas Page and the Jersey Triad, and "
        "Hardcore champion for 13 days.",

        "Scott Bigelow died on January 19, 2007, at his home in Hudson, Florida. He was 45. The "
        "autopsy found multiple drugs in his system, including cocaine and benzodiazepines at "
        "toxic levels, with heart disease contributing, and the medical examiner ruled the death "
        "an accident. In July 2000 he had been burned over 40 percent of his body pulling three "
        "children from a house fire in New Jersey. Dark Side of the Ring told his story with his "
        "family in 2023, and he is a playable legend in WWE 2K26. As of November 9, 2026, he is "
        "not in the WWE Hall of Fame.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWF", "NWA", "NJPW", "ECW", "WCW", "IND"],
        promo_labels={"WWF": "WWF", "NWA": "NWA", "NJPW": "New Japan", "ECW": "ECW",
                      "WCW": "WCW", "IND": "Independent"},
        stats=[
            ("1&times;", "ECW World Heavyweight"),
            ("1&times;", "ECW Television"),
            ("1&times;", "IWGP Tag, with Vader"),
            ("2&times;", "WCW World Tag"),
            ("1&times;", "WCW Hardcore"),
            ("1995",     "WrestleMania main event"),
        ],
        lead=("Thirty-four documented bouts from 1987 to 2006. This is a highlight set, not a "
              "career count, and no career win&ndash;loss total is published because none was "
              "verified. Title matches, pay-per-views and the milestones are here. The 1985&ndash;87 "
              "territory years and most of the New Japan tours are not. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No Wrestling Observer grade was verified "
                    "for any of them, so every rating shows a dash and none is claimed."),
    signature=[
        dict(rating="&mdash;", event="WrestleMania XI 1995, Hartford", opponent="Lawrence Taylor",
             stip="Main event. He carried a football player"),
        dict(rating="&mdash;", event="King of the Ring 1993, Fairborn", opponent="Bret Hart",
             stip="Tournament final, the restart after Luna's chair"),
        dict(rating="&mdash;", event="Living Dangerously 1998, Asbury Park", opponent="Taz",
             stip="ECW TV title. Both men through the ring"),
        dict(rating="&mdash;", event="November to Remember 1997, Monaca", opponent="Shane Douglas",
             stip="ECW World title, the table finish"),
        dict(rating="&mdash;", event="Born to Be Wired 1997, Philadelphia", opponent="Spike Dudley",
             stip="The upset that named Spike a giant killer"),
        dict(rating="&mdash;", event="Survivor Series 1987, Richfield", opponent="André the Giant",
             stip="Two eliminations in the first Survivor Series main event"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "ECW World Heavyweight"),
            ("1&times;", "IWGP Tag"),
            ("2&times;", "WCW World Tag"),
            ("1&times;", "WCW Hardcore"),
        ],
        lead=("Major gold in four promotions on two continents. Dates come from the published "
              "title histories. Where two sources disagree on a date, the page says so."),
        rows=[
            dict(ic="E", name="ECW World Heavyweight Championship", count="1",
                 sub="October 16, 1997, Hardcore TV taping in New York (aired October 20), over "
                     "Shane Douglas; 45 days; lost back to Douglas at November to Remember, "
                     "November 30, 1997, in Monaca, Pennsylvania. One article dates the TV "
                     "episode October 24; the title history is used"),
            dict(ic="T", name="ECW World Television Championship", count="1",
                 sub="March 1, 1998, Living Dangerously, Asbury Park, over Taz; 34 days and five "
                     "defenses; lost to Rob Van Dam on Hardcore TV, April 4, 1998"),
            dict(ic="I", name="IWGP Tag Team Championship", count="1",
                 sub="With Big Van Vader as Big, Bad and Dangerous. March 1, 1992, Yokohama, over "
                     "Hiroshi Hase and Keiji Mutoh; 117 days; lost to the Steiner Brothers, June "
                     "26, 1992, Tokyo"),
            dict(ic="W", name="WCW World Tag Team Championship", count="2",
                 sub="May 31, 1999, Nitro, Houston, with Diamond Dallas Page; lost to Chris Benoit "
                     "and Perry Saturn days later (sources split between June 7 and June 10) "
                     "&middot; June 13, 1999, the Great American Bash: Page and Kanyon won, Bigelow "
                     "a co-holder under the Freebird Rule as the Jersey Triad; 62 days; lost to "
                     "Harlem Heat at Road Wild, August 14, 1999"),
            dict(ic="H", name="WCW Hardcore Championship", count="1",
                 sub="February 7, 2000, Nitro, Tulsa, over Brian Knobbs; 13 days; lost to Knobbs "
                     "at SuperBrawl 2000, February 20"),
            dict(ic="+", name="Regional and independent titles", count="9",
                 sub="AWA Southern Heavyweight (1986) &middot; WCCW Television, as Crusher Yurkov "
                     "(1986) &middot; NWA Northeast Heavyweight (1996) &middot; Universal "
                     "Superstars of America Heavyweight (1996) &middot; WAR World Six-Man Tag "
                     "(1996) &middot; USA Pro Heavyweight, twice (2002) &middot; WXW Heavyweight "
                     "&middot; ACW Tag Team, with Ralph Mosca (2006)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was a singles monster who kept getting handed partners. These are the ones that mattered.",
        cards=[
            dict(era="New Japan &middot; 1989&ndash;92",
                 name="Big, Bad and Dangerous",
                 members="Crusher Bam Bam Bigelow, Big Van Vader",
                 desc=("Two American heavyweights in New Japan. They won the IWGP Tag Team "
                       "Championship from Hiroshi Hase and Keiji Mutoh on March 1, 1992, and lost "
                       "it to the Steiner Brothers 117 days later.")),
            dict(era="WWF &middot; 1993&ndash;94",
                 name="Bigelow and Luna Vachon",
                 members="Bam Bam Bigelow, Luna Vachon",
                 desc=("Luna arrived as his valet in June 1993. Her chair shot nearly won him the "
                       "King of the Ring that month, and they beat Doink and Dink in a mixed tag "
                       "at WrestleMania X.")),
            dict(era="WWF &middot; 1994&ndash;95",
                 name="The Million Dollar Corporation",
                 members="Ted DiBiase, Bigelow, Tatanka, King Kong Bundy, Irwin R. Schyster, Kama, Nikolai Volkoff",
                 desc=("DiBiase's stable. Bigelow joined in June 1994, survived Survivor Series "
                       "with Bundy, and had the whole group in his corner at WrestleMania XI. He "
                       "turned face in April 1995 after Diesel saved him.")),
            dict(era="ECW &middot; 1997&ndash;98",
                 name="The Triple Threat",
                 members="Shane Douglas, Bam Bam Bigelow, Chris Candido",
                 desc=("Douglas's group. Rick Rude chose Bigelow as the man to take Douglas's "
                       "title, and he did, turning on his own stablemate in October 1997.")),
            dict(era="WCW &middot; 1999",
                 name="The Jersey Triad",
                 members="Diamond Dallas Page, Bam Bam Bigelow, Kanyon",
                 desc=("Three New Jersey men holding one set of tag belts under the Freebird Rule, "
                       "June 13 to August 14, 1999, when Harlem Heat beat Bigelow and Kanyon at "
                       "Road Wild.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of 21 years. The look never changed: the head tattoo and the flames.",
        cards=[
            dict(mono="CY", era="World Class &middot; 1986", name="Crusher Yurkov",
                 desc=("A Russian heel gimmick in Texas. He won the WCCW Television Championship "
                       "under it, in his rookie year.")),
            dict(mono="BB", era="WWF &middot; 1987&ndash;88", name="Bam Bam Bigelow",
                 desc=("The flame gear arrived with the WWF debut. Managers bid for him on TV, "
                       "Oliver Humperdink got him in September 1987, and he was in the first "
                       "Survivor Series main event two months later.")),
            dict(mono="CB", era="New Japan &middot; 1987&ndash;92", name="Crusher Bam Bam Bigelow",
                 desc=("The New Japan billing. An IWGP title shot at Inoki in 1987, then the tag "
                       "team with Vader and the 1992 tag titles.")),
            dict(mono="BE", era="1992&ndash;2006", name="The Beast from the East",
                 desc=("The nickname that stuck through the WWF return, ECW and WCW. Billed from "
                       "Asbury Park, where he later won the ECW TV title in front of a home "
                       "crowd.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty-one years, from a Studio 54 debut to an independent tag title in 2006.",
        rows=[
            dict(year="1985", title="The Monster Factory",
                 desc="Trains under Larry Sharpe from May and debuts August 23 on a Paul Heyman show at Studio 54."),
            dict(year="1986", title="Rookie of the Year",
                 desc="Wins the AWA Southern title in Memphis and the WCCW TV title as Crusher Yurkov. The Observer names him Rookie of the Year."),
            dict(year="1987", title="The WWF, and the first Survivor Series",
                 desc="Debuts in May. On November 26 he eliminates Bundy and One Man Gang on Hogan's team before André the Giant eliminates him."),
            dict(year="1988", title="WrestleMania IV, then gone",
                 desc="Countout loss to One Man Gang in the title tournament. Leaves in July with knee injuries. Starrcade '88 countout loss to Barry Windham."),
            dict(year="1992", title="IWGP tag champion",
                 desc="Wins the IWGP tag titles with Vader on March 1 and loses them to the Steiner Brothers on June 26. Back in the WWF in October."),
            dict(year="1993", title="King of the Ring finalist",
                 desc="Beats Big Boss Man at the Royal Rumble. Luna Vachon arrives. Loses the June 13 final to Bret Hart."),
            dict(year="1994", title="WrestleMania X and the Corporation",
                 desc="Mixed tag win with Luna at WrestleMania X. Joins the Million Dollar Corporation in June and survives Survivor Series."),
            dict(year="1995", title="The WrestleMania main event",
                 desc="Shoves Lawrence Taylor at the Royal Rumble and loses to him in the WrestleMania XI main event on April 2. Last WWF match November 19."),
            dict(year="1997", title="ECW World Champion",
                 desc="Loses to Spike Dudley August 9, beats him August 17. Wins the ECW World title from Shane Douglas October 16, loses it November 30."),
            dict(year="1998", title="TV champion, then WCW",
                 desc="Beats Taz for the TV title in Asbury Park on March 1. Loses it to Rob Van Dam April 4. Joins WCW in November and goes after Goldberg."),
            dict(year="1999", title="Jersey Triad",
                 desc="WCW World Tag champion with Diamond Dallas Page from May 31, then with Page and Kanyon from June 13 to August 14."),
            dict(year="2000", title="Hardcore champion, and the fire",
                 desc="WCW Hardcore title February 7. On July 4 he is burned over 40 percent of his body pulling three children from a house fire."),
            dict(year="2001", title="The last Nitro",
                 desc="Loses to Shawn Stasiak on the final Monday Nitro, March 26."),
            dict(year="2006", title="The final match",
                 desc="Wins the ACW Tag Team Championship with Ralph Mosca on November 7."),
            dict(year="2007", title="Death at 45",
                 desc="Dies January 19 at his home in Hudson, Florida. The medical examiner rules it an accident."),
            dict(year="2023", title="Dark Side of the Ring",
                 desc="Season 4, episode 8 tells his story with his family, July 25."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people who got the most out of him.",
        cards=[
            dict(name="Lawrence Taylor",
                 desc=("A shove at the 1995 Royal Rumble became the main event of WrestleMania XI. "
                       "Bigelow had the Million Dollar Corporation in his corner and Taylor had six "
                       "NFL players. Taylor won in 11:42 with a forearm off the second rope.")),
            dict(name="Shane Douglas",
                 desc=("His Triple Threat partner until Rick Rude made Bigelow the challenger. "
                       "Bigelow took the ECW World title on October 16, 1997. Douglas won it back "
                       "45 days later with a belly-to-belly through a table.")),
            dict(name="Spike Dudley",
                 desc=("The smallest man in ECW beat him with a victory roll on August 9, 1997, and "
                       "earned the name Giant Killer. Bigelow won the rematches at Hardcore Heaven "
                       "and at the ECW Arena in September, where he threw Spike into the audience "
                       "twice.")),
            dict(name="Taz",
                 desc=("Run-ins in 1996, a betrayal in January 1998, then the March 1998 TV title "
                       "match in Asbury Park where both men went through the ring. Taz evened it "
                       "with a Tazmission at Heat Wave in August.")),
            dict(name="Goldberg",
                 desc=("Bigelow's WCW arrival was built on attacking him, including the Starrcade "
                       "1998 run-in before Nash won the title. Their Nitro match was a no contest "
                       "and Goldberg won at SuperBrawl IX.")),
            dict(name="Bret Hart",
                 desc=("The 1993 King of the Ring final. Luna's chair shot gave Bigelow the win "
                       "for a moment, the referee restarted it, and Hart won with a victory roll "
                       "after 18 minutes.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Movie bit parts, a documentary episode and a long run in the WWE games.",
        rows=[
            dict(when="1992&ndash;2000", title="Film roles", kind="Film",
                 desc="Snake Eater III: His Law (1992), Major Payne (1995), Joe's Apartment (1996), and Ready to Rumble and Icebreaker (2000)."),
            dict(when="2023", title="Dark Side of the Ring", kind="TV",
                 desc="Season 4, episode 8, \"Bam Bam Bigelow: The Beast from the East,\" aired July 25, 2023. His family tells the story."),
            dict(when="2006&ndash;2018", title="SmackDown vs. Raw 2007 and WWE 2K15 to 2K19", kind="Game",
                 desc="A playable legend across the series."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="Added through Ringside Pass Season 5, announced March 5, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The firsts and the honors, each with its source.",
        stats=[
            ("1986", "Rookie of the Year"),
            ("1995", "WrestleMania main event"),
            ("4",    "Promotions with major gold"),
        ],
        rows=[
            dict(name="WrestleMania XI main event, April 2, 1995",
                 sub="Against Lawrence Taylor at the Hartford Civic Center. He lost, and the match is the reason the show is remembered."),
            dict(name="Wrestling Observer Rookie of the Year, 1986",
                 sub="In his first full year, after training at the Monster Factory."),
            dict(name="Major titles in WWF's rivals on two continents",
                 sub="ECW World and TV, IWGP Tag with Vader, WCW World Tag and Hardcore. He never held a WWF title."),
            dict(name="Main event of the first Survivor Series, 1987",
                 sub="On Hulk Hogan's team. He eliminated King Kong Bundy and One Man Gang."),
            dict(name="1993 King of the Ring finalist",
                 sub="Lost the final to Bret Hart after a restart."),
            dict(name="The 2000 fire rescue",
                 sub="Burned over 40 percent of his body pulling three children from a house fire in Wayside, New Jersey, on July 4, 2000."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. He is not in "
                  "the WWE Hall of Fame as of November 9, 2026: the 2026 class did not include him, "
                  "and rumored 2018 and 2019 inductions did not happen."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/bam-bam-bigelow"),
        dict(k="WWE.com", v="A look at Bam Bam Bigelow, 2007", href="https://www.wwe.com/inside/news/archive/bambamcareer"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bam_Bam_Bigelow"),
        dict(k="Wrestling Inc", v="Death reported, January 2007",
             href="https://www.wrestlinginc.com/news/2007/01/bam-bam-bigelow-passes-away-at-45-497350"),
        dict(k="Wrestling Inc", v="Autopsy results, March 2007",
             href="https://www.wrestlinginc.com/news/2007/03/bam-bam-bigelow-autopsy-results-496890/"),
        dict(k="TheTVDB", v="Dark Side of the Ring, S4E8",
             href="https://www.thetvdb.com/series/dark-side-of-the-ring/episodes/9781627"),
        dict(k="Fightful", v="Bigelow news tag", href="https://www.fightful.com/tag/bam-bam-bigelow/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bam-bam-bigelow.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Bam Bam Bigelow die?",
            a="He died on <b>January 19, 2007</b>, at his home in Hudson, Florida, at 45. The autopsy "
              "found multiple drugs in his system, including cocaine and benzodiazepines at toxic "
              "levels, with heart disease contributing. The Pasco-Pinellas Medical Examiner ruled "
              "the death an accident.",
            q_ld="How did Bam Bam Bigelow die?",
            a_ld="Bam Bam Bigelow died on January 19, 2007, at his home in Hudson, Florida, at age "
                 "45. The autopsy found multiple drugs in his system, including cocaine and "
                 "benzodiazepines at toxic levels, with atherosclerosis contributing, and the "
                 "medical examiner ruled the death an accident."),
        dict(
            q="Is Bam Bam Bigelow in the WWE Hall of Fame?",
            a="No, not as of November 9, 2026. He was rumored for the 2018 and 2019 classes, and "
              "neither happened. The 2026 class was Stephanie McMahon, AJ Styles, Demolition, "
              "Dennis Rodman, Sid and Bad News Brown.",
            q_ld="Is Bam Bam Bigelow in the WWE Hall of Fame?",
            a_ld="Bam Bam Bigelow is not in the WWE Hall of Fame as of November 9, 2026. He was "
                 "rumored for the 2018 and 2019 classes, but he was not inducted, and he was not "
                 "part of the 2026 class."),
        dict(
            q="Who won Bam Bam Bigelow vs. Lawrence Taylor at WrestleMania XI?",
            a="Taylor won the main event on <b>April 2, 1995</b>, in Hartford, with a forearm off "
              "the second rope after 11:42. The match grew out of the 1995 Royal Rumble, where "
              "Bigelow shoved Taylor at ringside after losing a tag tournament final.",
            q_ld="Who won Bam Bam Bigelow vs. Lawrence Taylor at WrestleMania XI?",
            a_ld="Lawrence Taylor beat Bam Bam Bigelow in the main event of WrestleMania XI on April "
                 "2, 1995, at the Hartford Civic Center, with a forearm off the second rope after "
                 "11:42. The feud began when Bigelow shoved Taylor at the 1995 Royal Rumble."),
        dict(
            q="Was Bam Bam Bigelow ever a world champion?",
            a="Yes. He won the <b>ECW World Heavyweight Championship</b> from Shane Douglas on "
              "October 16, 1997, and held it 45 days. He never held a WWF or WCW world title.",
            q_ld="Was Bam Bam Bigelow ever a world champion?",
            a_ld="Bam Bam Bigelow won the ECW World Heavyweight Championship from Shane Douglas on "
                 "October 16, 1997, and held it for 45 days before losing it back to Douglas at "
                 "November to Remember. He never held a WWF or WCW world title."),
        dict(
            q="Who did Bam Bam Bigelow team with in New Japan?",
            a="Big Van Vader. As Big, Bad and Dangerous they won the <b>IWGP Tag Team "
              "Championship</b> from Hiroshi Hase and Keiji Mutoh on March 1, 1992, and lost it to "
              "the Steiner Brothers in Tokyo on June 26, 1992, after 117 days.",
            q_ld="Who did Bam Bam Bigelow team with in New Japan?",
            a_ld="Bam Bam Bigelow teamed with Big Van Vader as Big, Bad and Dangerous. They won the "
                 "IWGP Tag Team Championship on March 1, 1992, and lost it to the Steiner Brothers "
                 "on June 26, 1992, after 117 days."),
        dict(
            q="What happened between Bam Bam Bigelow and Spike Dudley?",
            a="Spike beat him with a victory roll at Born to Be Wired on <b>August 9, 1997</b>, at "
              "the ECW Arena, after an accidental low blow. The upset made Spike the Giant Killer. "
              "At Hardcore Heaven on August 17, Bigelow threw him into the crowd and pinned him in "
              "5:05, and at As Good as It Gets on September 20 he threw Spike into the ECW "
              "Arena audience during and after the match.",
            q_ld="What happened between Bam Bam Bigelow and Spike Dudley?",
            a_ld="Spike Dudley upset Bam Bam Bigelow with a victory roll at ECW Born to Be Wired on "
                 "August 9, 1997. Bigelow won the rematch at Hardcore Heaven on August 17, 1997, "
                 "after throwing Dudley into the crowd, and beat him again at the ECW Arena on "
                 "September 20, 1997."),
        dict(
            q="What was Bam Bam Bigelow's finishing move?",
            a="Two. <b>Greetings from Asbury Park</b>, an over-the-shoulder reverse piledriver, and "
              "a diving headbutt from the top rope. Early on he also used a diving splash called "
              "the Nuclear Splash.",
            q_ld="What was Bam Bam Bigelow's finishing move?",
            a_ld="Bam Bam Bigelow's finishers were Greetings from Asbury Park, an over-the-shoulder "
                 "reverse piledriver, and a diving headbutt from the top rope. He also used a "
                 "diving splash called the Nuclear Splash early in his career."),
        dict(
            q="What titles did Bam Bam Bigelow win in WCW?",
            a="The <b>WCW World Tag Team Championship</b> twice in 1999, first with Diamond Dallas "
              "Page and then as part of the Jersey Triad with Page and Kanyon, and the <b>WCW "
              "Hardcore Championship</b> from Brian Knobbs on February 7, 2000. He never held the "
              "WCW Television title.",
            q_ld="What titles did Bam Bam Bigelow win in WCW?",
            a_ld="Bam Bam Bigelow won the WCW World Tag Team Championship twice in 1999, with "
                 "Diamond Dallas Page and then as part of the Jersey Triad with Page and Kanyon, "
                 "and the WCW Hardcore Championship on February 7, 2000."),
        dict(
            q="When was Bam Bam Bigelow's last match?",
            a="<b>November 7, 2006</b>, for American Combat Wrestling, where he and Ralph Mosca won "
              "the ACW Tag Team Championship. His last WWF match was against Goldust on November "
              "19, 1995, and his last WCW match was on the final Nitro, March 26, 2001.",
            q_ld="When was Bam Bam Bigelow's last match?",
            a_ld="Bam Bam Bigelow's final match was on November 7, 2006, for American Combat "
                 "Wrestling, where he and Ralph Mosca won the ACW Tag Team Championship."),
        dict(
            q="Why does Bam Bam Bigelow have flames tattooed on his head?",
            a="The fireball tattoo covered the top of his head, and from his 1987 WWF arrival he "
              "matched it with flame-patterned gear for the rest of his career. No source "
              "consulted explains when or why he got the tattoo.",
            q_ld="Why does Bam Bam Bigelow have flames tattooed on his head?",
            a_ld="Bam Bam Bigelow had a fireball tattoo across the top of his head and wore "
                 "flame-patterned gear to match from his 1987 WWF debut onward. The sources "
                 "consulted do not explain the origin of the tattoo."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Scott Charles Bigelow"),
        dict(label="Born", value="September 1, 1961", sub="Mount Laurel, New Jersey"),
        dict(label="Died", value="January 19, 2007",
             sub="age 45 &middot; Hudson, Florida &middot; ruled an accident"),
        dict(label="Billed from", value="Asbury Park, New Jersey", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="193 cm, billed"),
        dict(label="Weight", value="390 lb", sub="177 kg, billed &middot; one WCW record lists 360"),
        dict(label="Debut", value="August 23, 1985", sub="trained by Larry Sharpe, Monster Factory"),
        dict(label="Last match", value="November 7, 2006",
             sub="ACW tag title win with Ralph Mosca &middot; WWE.com says he retired in 2004"),
        dict(label="Finishers", value="Greetings from Asbury Park &middot; Diving headbutt"),
        dict(label="Rookie of the Year", value="1986", sub="Wrestling Observer"),
        dict(label="Hall of Fame", value="Not inducted", sub="as of November 9, 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1961-09-01",
    bornplace="Mount Laurel, New Jersey, United States",
    nationality="United States",
    height_cm=193,
    weight_kg=177,
    ld=dict(
        alternateName=["Scott Charles Bigelow", "Scott Bigelow", "Crusher Bam Bam Bigelow",
                       "Crusher Yurkov", "The Beast from the East"],
        award=["ECW World Heavyweight Championship (1 reign, 1997)",
               "ECW World Television Championship (1 reign, 1998)",
               "IWGP Tag Team Championship (1 reign, with Big Van Vader, 1992)",
               "WCW World Tag Team Championship (2 reigns, 1999)",
               "WCW Hardcore Championship (1 reign, 2000)",
               "Wrestling Observer Rookie of the Year (1986)"],
        knowsAbout=["Professional wrestling", "WWF", "ECW", "WCW", "New Japan Pro-Wrestling"],
        description="Bam Bam Bigelow, born Scott Charles Bigelow (1961-2007), was an American "
                    "professional wrestler known as the Beast from the East. He was ECW World "
                    "Heavyweight and Television Champion, IWGP Tag Team Champion with Big Van "
                    "Vader, and WCW World Tag Team and Hardcore Champion, and he main-evented "
                    "WrestleMania XI against Lawrence Taylor in 1995. He died on January 19, 2007, "
                    "in Hudson, Florida, at age 45.",
        sameAs=["https://en.wikipedia.org/wiki/Bam_Bam_Bigelow",
                "https://www.wwe.com/superstars/bam-bam-bigelow"],
    ),
)
