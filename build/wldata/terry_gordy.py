# -*- coding: utf-8 -*-
"""Terry Gordy - dossier data.

Compiled November 16, 2026, FROM data/terry-gordy.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Terry Ray Gordy died of a heart attack on July 16, 2001, at 40 (Wikipedia; the
Wrestling Observer of July 23, 2001). The "now" fields describe legacy only.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Gordy match was confirmed in an
    opened source.
  * Walk-out band: the Freebirds' "Badstreet USA," written and recorded by
    Michael Hayes in 1983. Links only; no Spotify id verified.
  * No social links. The subject is deceased.
  * No finisher line: no opened source listed his moves.
  * The task brief asked for the "1990 overdose." The sources describe the July
    1990 incident as a collapse and hospitalization (the Triple Crown was
    vacated); the overdose was August 1993. Both are stated once, plainly, with
    no added detail.
  * Death place is disputed (Soddy-Daisy, Tennessee in Wikipedia; his home in
    Rossville, Georgia in the Observer), so the page says "near Chattanooga."
    The blood-clot cause is Wikipedia only; the page says heart attack.
  * AJPW tag reigns with Stan Hansen (1988) and the third and fifth reigns'
    missing details: rows only where an opened source gives a date and both
    teams. The 1990 and 1991 Tag League wins have no exact date, so no rows.
  * No career win-loss total. record.total is the honest row count.
  * Michael Hayes's page is built in the same wave; the factions lead links it.
"""

ROWS = [
    # ---- Mid-South
    dict(result="W", date="1980-06-09", promo="MS", type="tag",
         event="Mid-South, Municipal Auditorium, New Orleans", opponent="Buck Robley",
         stip="Hair match, with Buddy Roberts; Hayes blinds Junkyard Dog afterward", title=""),
    dict(result="L", date="1980-11-04", promo="MS", type="tag",
         event="Mid-South, Riverside Centroplex, Baton Rouge", opponent="Junkyard Dog & Bill Watts",
         stip="Lights-out match, with Michael Hayes", title=""),
    # ---- All Japan, early
    dict(result="L", date="1983-08-31", promo="AJPW", type="tag",
         event="All Japan, Kuramae Kokugikan", opponent="Terry Funk & Dory Funk Jr.",
         stip="With Stan Hansen; Terry Funk's first retirement match", title=""),
    # ---- WCCW
    dict(result="L", date="1984-05-06", promo="WCCW", type="tag",
         event="1st Von Erich Memorial Parade of Champions", opponent="Fritz, Kevin & Mike Von Erich",
         stip="Six-man, as the Freebirds; 7:37 at Texas Stadium", title="WCCW Six-Man Tag Team Championship"),
    # ---- NWA / WCW 1989
    dict(result="L", date="1989-07-23", promo="WCW", type="tag",
         event="The Great American Bash 1989", opponent="Road Warriors, Midnight Express & Steve Williams",
         stip="WarGames, the Freebirds with the Samoan SWAT Team; 22:18", title=""),
    # ---- All Japan, the Miracle Violence Connection
    dict(result="W", date="1990-03-06", promo="AJPW", type="tag", landmark=True,
         event="All Japan", opponent="Genichiro Tenryu & Stan Hansen",
         stip="With Steve Williams; first MVC reign", title="AJPW World Tag Team Championship"),
    dict(result="W", date="1990-06-05", promo="AJPW", landmark=True,
         event="Super Power Series, Chiba", opponent="Jumbo Tsuruta",
         stip="Becomes the fourth Triple Crown champion", title="Triple Crown Heavyweight Championship"),
    dict(result="L", date="1990-06-08", promo="AJPW",
         event="Super Power Series, Tokyo", opponent="Stan Hansen",
         stip="Reign ends after 3 days", title="Triple Crown Heavyweight Championship"),
    dict(result="W", date="1990-07-17", promo="AJPW", landmark=True,
         event="Summer Action Series, Kanazawa", opponent="Stan Hansen",
         stip="Second reign; vacated July 27 after he was hospitalized", title="Triple Crown Heavyweight Championship"),
    dict(result="L", date="1990-07-19", promo="AJPW", type="tag",
         event="All Japan", opponent="Jumbo Tsuruta & The Great Kabuki",
         stip="With Williams; first reign ends", title="AJPW World Tag Team Championship"),
    dict(result="L", date="1991-04-18", promo="AJPW", type="tag",
         event="All Japan, Nippon Budokan", opponent="Stan Hansen & Dan Spivey",
         stip="With Williams; second reign, won in the 1990 Tag League, ends", title="AJPW World Tag Team Championship"),
    dict(result="L", date="1991-07-24", promo="AJPW", type="tag",
         event="All Japan", opponent="Mitsuharu Misawa & Toshiaki Kawada",
         stip="With Williams; third reign ends", title="AJPW World Tag Team Championship"),
    dict(result="L", date="1992-03-04", promo="AJPW", type="tag",
         event="All Japan", opponent="Jumbo Tsuruta & Akira Taue",
         stip="With Williams; fourth reign, won in the 1991 Tag League, ends", title="AJPW World Tag Team Championship"),
    # ---- WCW 1992
    dict(result="W", date="1992-06-16", promo="WCW", type="tag",
         event="Clash of the Champions XIX", opponent="Larry & Jeff O'Day",
         stip="With Williams; NWA tag tournament opening round", title=""),
    dict(result="W", date="1992-07-05", promo="WCW", type="tag", landmark=True,
         event="House show, the Omni, Atlanta", opponent="The Steiner Brothers",
         stip="With Williams", title="WCW World Tag Team Championship"),
    dict(result="W", date="1992-07-12", promo="WCW", type="tag", landmark=True,
         event="The Great American Bash 1992, Albany, GA", opponent="Barry Windham & Dustin Rhodes",
         stip="With Williams; tournament final, now holding both belts", title="NWA World Tag Team Championship"),
    dict(result="L", date="1992-09-21", promo="WCW", type="tag",
         event="WCW Saturday Night taping, Atlanta (aired October 3)", opponent="Barry Windham & Dustin Rhodes",
         stip="With Williams; both belts lost", title="WCW World Tag Team Championship"),
    # ---- All Japan, 1993
    dict(result="W", date="1993-01-30", promo="AJPW", type="tag", landmark=True,
         event="All Japan", opponent="Mitsuharu Misawa & Toshiaki Kawada",
         stip="With Williams; fifth and last MVC reign", title="AJPW World Tag Team Championship"),
    dict(result="W", date="1993-07-29", promo="AJPW", type="tag",
         event="All Japan", opponent="Johnny Ace & Kendall Windham",
         stip="With Williams; their last AJPW match as a team", title=""),
    # ---- 1994 to 2001
    dict(result="W", date="1994-06-03", promo="IND", type="tag",
         event="Global Wrestling Federation", opponent="Black Bart & John Hawk",
         stip="With Jimmy Garvin, managed by Michael Hayes", title="GWF Tag Team Championship"),
    dict(result="W", date="1995-10-27", promo="IND",
         event="Smoky Mountain Wrestling", opponent="Brad Armstrong",
         stip="Title win", title="SMW Heavyweight Championship"),
    dict(result="L", date="1995-11-23", promo="IND",
         event="Smoky Mountain Wrestling", opponent="Brad Armstrong",
         stip="Country Whipping match; SMW folded three days later", title="SMW Heavyweight Championship"),
    dict(result="L", date="1996-12-15", promo="WWF",
         event="In Your House 12: It's Time", opponent="The Undertaker",
         stip="Armageddon Rules, as The Executioner", title=""),
    dict(result="W", date="2001-02-04", promo="IND", type="tag", landmark=True,
         event="IWA Japan", opponent="Doug Gilbert's team",
         stip="Multi-man match; his last match", title=""),
]

DATA = dict(
    slug="terry-gordy",
    name="Terry Gordy",
    realname="Terry Ray Gordy",
    epithet="Bam Bam",
    hook="Freebirds, All Japan &amp; the Tag Titles",
    art="terry-gordy",

    meta_desc=("Terry \"Bam Bam\" Gordy (1961-2001): co-founder of the Fabulous Freebirds, the "
               "1982 cage door that started the Von Erich war, two Triple Crown reigns, seven AJPW "
               "World Tag titles, and the WCW and NWA tag belts with Steve Williams. Full sourced record."),
    og_desc=("The Freebird who slammed the cage door, then a Triple Crown champion and half of the "
             "Miracle Violence Connection with Steve Williams. Terry Gordy's career, sourced."),
    tw_desc="Terry Gordy: a Freebird at 17, Triple Crown champion at 29, and seven times an All Japan tag champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;4&#8243;",
    weight_lb="289",
    vitals_tagline="Rossville, Georgia",
    support_note="Read",
    sp_items=[
        dict(ic="WWE", title="WWE Hall of Fame", sub="The Fabulous Freebirds, 2016", tag="Read",
             href="https://www.wwe.com/superstars/fabulous-freebirds"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Terry_Gordy"),
        dict(ic="MV", title="Miracle Violence Connection", sub="Team history", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Miracle_Violence_Connection"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; Triple Crown Champion &middot; 7&times; AJPW World Tag Team Champion &middot; WWE Hall of Fame 2016",
    hero_tag="Rossville, Georgia &middot; <em>Mid-South &middot; WCCW &middot; All Japan &middot; WCW "
             "&middot; WWF &middot; 1977&ndash;2001</em>",
    now_label="LEGACY",
    now_bold="Died July 16, 2001, at 40",
    now_tail=(" &middot; heart attack; WWE Hall of Fame 2016 with the Freebirds, Professional Wrestling "
              "Hall of Fame 2015, Wrestling Observer Hall of Fame 2005"),
    hstats=[
        dict(value="2",    x=True,  label="Triple Crown Reigns"),
        dict(value="7",    x=True,  label="AJPW World Tag Reigns"),
        dict(value="1992", x=False, label="Observer Tag Team of the Year"),
        dict(value="2016", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Freebirds' enforcer to the best big man in All Japan",
    vlabel="Est. 1977 &middot; Rossville, Georgia",
    mono="TG",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Terry Gordy</b> was the muscle of the Fabulous Freebirds and one of the best tag "
        "wrestlers of his time on two continents. He started teaming with Michael Hayes in NWA "
        "Mid-America in 1978, and Buddy Roberts joined them in Mid-South. On Christmas night "
        "1982 at Star Wars in Dallas, Gordy held the key to the cage for Kerry Von Erich's NWA "
        "title match with Ric Flair and slammed the door on Kerry's head. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1982</span>'
        '<span class="pull-cap">The Star Wars cage door, December 25, the start of the Freebirds&rsquo; war with the Von Erichs</span></span>'
        "That night started the Freebirds' war with the Von Erichs. In 1986 he became the first "
        "UWF Heavyweight Champion for Bill Watts.",

        "In All Japan he teamed with Stan Hansen from 1983, then with Steve Williams as the "
        "Miracle Violence Connection from February 1990. They beat Genichiro Tenryu and Hansen "
        "for the World Tag Team Championship on March 6, 1990, the first of five reigns "
        "together. They won the World's Strongest Tag Determination League in 1990 and 1991. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">AJPW World Tag Team Championship reigns: two with Hansen, five with Williams</span></span>'
        "Their last title win came on January 30, 1993, over Mitsuharu Misawa and Toshiaki "
        "Kawada. On June 5, 1990 in Chiba, Gordy beat Jumbo Tsuruta for the Triple Crown "
        "Heavyweight Championship. Hansen took it three days later. Gordy won it back on July "
        "17 in Kanazawa.",

        "Ten days later the Triple Crown was vacated. Gordy had collapsed in Tokyo and was "
        "hospitalized, and he never got another shot at the title. In 1992 he and Williams went "
        "to WCW. They beat the Steiner Brothers for the WCW World Tag Team Championship on July "
        "5, then beat Barry Windham and Dustin Rhodes on July 12 at the Great American Bash for "
        "the revived NWA World Tag Team title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1992</span>'
        '<span class="pull-cap">Wrestling Observer and PWI Tag Team of the Year, with Steve Williams</span></span>'
        "Windham and Rhodes took both belts in September. The Observer and PWI each named Gordy "
        "and Williams the 1992 Tag Team of the Year.",

        "In August 1993 Gordy overdosed on pain medication on a trip to Japan and spent five "
        "days in a coma. He returned, but never at the same level. In 1996 he wrestled as the "
        "masked Executioner in the WWF and lost to The Undertaker at In Your House in December. "
        "His last match was in IWA Japan on February 4, 2001. Terry Gordy died of a heart attack "
        "on July 16, 2001, near Chattanooga. He was 40. The WWE Hall of Fame inducted the "
        "Freebirds on April 2, 2016, and his son Ray paid tribute to him on stage.",

        "Some details conflict. Wikipedia places his death in Soddy-Daisy, Tennessee, while the "
        "Wrestling Observer said he was found at his home in Rossville, Georgia. The Observer "
        "reported the heart attack's cause as pending an autopsy. His debut is listed as "
        "September 19, 1977, at 16, but Wikipedia also says he first wrestled at 13. One AJPW "
        "reign with Williams began on July 6, 1991 against a team no opened source names, so it "
        "has no row.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MS", "WCCW", "AJPW", "WCW", "WWF", "IND"],
        promo_labels={"MS": "Mid-South", "WCCW": "World Class", "AJPW": "All Japan",
                      "WCW": "NWA / WCW", "WWF": "WWF", "IND": "GWF, SMW &amp; indies"},
        stats=[
            ("2&times;", "Triple Crown"),
            ("7&times;", "AJPW World Tag"),
            ("1&times;", "WCW World Tag"),
            ("1&times;", "NWA World Tag"),
            ("2&times;", "Tag League wins with Williams"),
            ("2001",     "Last match"),
        ],
        lead=("Twenty-four documented bouts and title changes from 1980 to 2001, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",    "Triple Crown reigns"),
            ("7",    "AJPW World Tag reigns"),
            ("3",    "Tag League wins"),
            ("2016", "WWE Hall of Fame"),
        ],
        lead="A tag specialist who also held All Japan's top singles title twice.",
        rows=[
            dict(ic="3C", name="Triple Crown Heavyweight Championship", count="2",
                 sub="June 5, 1990, Chiba, from Jumbo Tsuruta, 3 days &middot; July 17, 1990, Kanazawa, "
                     "from Stan Hansen, 10 days &middot; vacated July 27, 1990"),
            dict(ic="AJ", name="AJPW World Tag Team Championship", count="7",
                 sub="Two with Hansen in 1988 &middot; five with Steve Williams: March 6, 1990; the 1990 "
                     "Tag League; July 6, 1991; the 1991 Tag League; January 30, 1993"),
            dict(ic="W", name="WCW World Tag Team Championship", count="1",
                 sub="With Williams &middot; July 5, 1992, Atlanta, from the Steiner Brothers &middot; lost "
                     "to Barry Windham and Dustin Rhodes, aired October 3, 1992"),
            dict(ic="N", name="NWA World Tag Team Championship", count="1",
                 sub="With Williams &middot; July 12, 1992, Great American Bash tournament final over "
                     "Windham and Rhodes"),
            dict(ic="TL", name="World's Strongest Tag Determination League", count="3",
                 sub="1988 with Hansen &middot; 1990 and 1991 with Williams"),
            dict(ic="U", name="UWF Heavyweight Championship", count="1",
                 sub="The first champion, 1986 &middot; about six months &middot; lost by forfeit to One Man Gang"),
            dict(ic="SM", name="SMW Heavyweight Championship", count="1",
                 sub="October 27 to November 23, 1995, from and to Brad Armstrong"),
            dict(ic="WC", name="WCCW Six-Man Tag Team Championship", count="6",
                 sub="Five with Hayes and Roberts, one with Roberts and Iceman Parsons, per the Freebirds "
                     "article &middot; plus one WCWA Six-Man reign"),
            dict(ic="NT", name="NWA National Tag Team Championship", count="4",
                 sub="Three with Hayes &middot; one with Jimmy Snuka"),
            dict(ic="+", name="Other regional titles", count="10",
                 sub="Georgia Tag, Mid-South Tag &times;2, Mid-America Tag &times;2, American Tag, American "
                     "Heavyweight, Texas Brass Knuckles, Mid-South Louisiana, GWF Tag with Garvin"),
            dict(ic="HOF", name="Halls of Fame", count="4",
                 sub="WWE 2016, Professional Wrestling 2015 and Wrestling Observer 2005, all with the "
                     "Freebirds &middot; Southern/Texas Wrestling 2014"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Gordy\'s career was teams. His first partner has his own dossier: '
              '<a class="opp-link" href="/wrestlers/michael-hayes/">Michael Hayes</a>.'),
        cards=[
            dict(era="1978&ndash;1992",
                 name="The Fabulous Freebirds",
                 members="Terry Gordy, Michael Hayes, Buddy Roberts",
                 desc="Formed in NWA Mid-America; Roberts joined in Mid-South. Gordy was the enforcer "
                      "who slammed the 1982 cage door on Kerry Von Erich."),
            dict(era="All Japan &middot; 1983&ndash;1989",
                 name="With Stan Hansen",
                 members="Terry Gordy, Stan Hansen",
                 desc="Two World Tag Team reigns in 1988 and the 1988 World's Strongest Tag "
                      "Determination League."),
            dict(era="1990&ndash;1993",
                 name="Miracle Violence Connection",
                 members="Terry Gordy, Steve Williams",
                 desc="First teamed in 1987 in Jim Crockett Promotions. Five AJPW World Tag reigns, the "
                      "1990 and 1991 Tag Leagues, and the WCW and NWA World Tag titles in 1992."),
            dict(era="GWF &middot; 1994",
                 name="Freebirds, last run",
                 members="Terry Gordy, Jimmy Garvin, Michael Hayes",
                 desc="Gordy and Garvin won the GWF Tag Team title on June 3, 1994, with Hayes managing."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One Georgia brawler, under a few names.",
        cards=[
            dict(mono="BB", era="1978&ndash;2001", name="Terry &ldquo;Bam Bam&rdquo; Gordy",
                 desc="The Freebird name and the name All Japan crowds knew."),
            dict(mono="TM", era="Early years", name="Terry Mecca",
                 desc="Wikipedia says he wrestled as Terry Mecca for the IWA as a teenager."),
            dict(mono="EX", era="WWF &middot; 1996&ndash;1997", name="The Executioner",
                 desc="A masked hired gun managed by Paul Bearer and allied with Mankind. TV debut "
                      "October 20, 1996."),
            dict(mono="FD", era="Listed name", name="Forest Druid",
                 desc="Another ring name Wikipedia lists for him."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A Georgia kid who was a top foreign star in Japan for a decade.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="Debuts September 19 at 16, per Wikipedia's infobox."),
            dict(year="1978", title="The Freebirds",
                 desc="Starts teaming with Michael Hayes in NWA Mid-America."),
            dict(year="1980", title="Mid-South",
                 desc="Hair match with Buck Robley June 9; loses the Baton Rouge lights-out match to "
                      "Junkyard Dog and Bill Watts November 4."),
            dict(year="1982", title="The cage door",
                 desc="Star Wars, December 25: slams the cage door on Kerry Von Erich."),
            dict(year="1983", title="All Japan",
                 desc="Debuts in August with Stan Hansen; they lose Terry Funk's retirement match August 31."),
            dict(year="1984", title="Von Erichs",
                 desc="Six-man titles lost at Texas Stadium May 6; the July 4 match is the Observer's "
                      "Match of the Year."),
            dict(year="1986", title="UWF champion",
                 desc="First UWF Heavyweight Champion."),
            dict(year="1988", title="Tag gold with Hansen",
                 desc="Two World Tag reigns and the Tag League."),
            dict(year="1990", title="Triple Crown",
                 desc="MVC wins the tag titles March 6; Triple Crown June 5 and July 17; hospitalized, "
                      "title vacated July 27; Tag League with Williams."),
            dict(year="1991", title="Tag League again",
                 desc="Loses the tag titles twice and wins them twice, the second time in the 1991 league."),
            dict(year="1992", title="WCW",
                 desc="WCW World Tag titles July 5 and NWA World Tag titles July 12; lost in September; "
                      "Tag Team of the Year."),
            dict(year="1993", title="Last All Japan title",
                 desc="Beats Misawa and Kawada January 30; last AJPW team match July 29; overdose and "
                      "coma in August."),
            dict(year="1995", title="Smoky Mountain",
                 desc="SMW Heavyweight Champion October 27 to November 23."),
            dict(year="1996", title="The Executioner",
                 desc="WWF from September; loses to The Undertaker December 15. ECW challenge to Raven."),
            dict(year="2001", title="Last match and death",
                 desc="Wrestles last in IWA Japan February 4; dies July 16 at 40."),
            dict(year="2016", title="Hall of Fame",
                 desc="Inducted with the Freebirds on April 2; his son Ray pays tribute."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men across the ring, in Texas and in Tokyo.",
        cards=[
            dict(name="Kerry Von Erich",
                 desc="The 1982 cage door started it. The Freebirds and the Von Erichs fought for "
                      "World Class's six-man titles and the 1984 Match of the Year."),
            dict(name="Stan Hansen",
                 desc="His partner from 1983 and tag champion with him in 1988. In 1990 they traded "
                      "the Triple Crown, and Hansen and Dan Spivey took the MVC's belts in 1991."),
            dict(name="Jumbo Tsuruta",
                 desc="Gordy took the Triple Crown from him on June 5, 1990. Tsuruta and his partners "
                      "ended two MVC reigns."),
            dict(name="Mitsuharu Misawa",
                 desc="He and Toshiaki Kawada took the tag belts in July 1991. The MVC won them back "
                      "from Misawa and Kawada on January 30, 1993."),
            dict(name="The Steiner Brothers",
                 desc="Gordy and Williams beat them for the WCW World Tag titles on July 5, 1992."),
            dict(name="Junkyard Dog",
                 desc="The Freebirds' first big Mid-South feud, in 1980."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Tributes &amp; Recognition",
        lead="Most of the honors came after he was gone.",
        rows=[
            dict(when="1981", title="Observer Tag Team of the Year", kind="Award",
                 desc="With Jimmy Snuka. PWI's Tag Team of the Year that year went to Gordy and Hayes."),
            dict(when="1992", title="Tag Team of the Year", kind="Award",
                 desc="Wrestling Observer and PWI, with Steve Williams."),
            dict(when="2001", title="Wrestling Observer obituary", kind="Obituary",
                 desc="Dave Meltzer wrote that he was considered &ldquo;right at the top of any list of "
                      "the best working big men in the history of the business.&rdquo;"),
            dict(when="2005", title="Wrestling Observer Hall of Fame", kind="Honor",
                 desc="With the Freebirds."),
            dict(when="2011", title="Freebird Road", kind="Song",
                 desc="Michael Hayes and Darwin Conort recorded it as a tribute to Gordy."),
            dict(when="2015", title="Professional Wrestling Hall of Fame", kind="Honor",
                 desc="With Hayes and Roberts."),
            dict(when="2016", title="WWE Hall of Fame", kind="Honor",
                 desc="Inducted by The New Day on April 2 in Dallas. Ray Gordy spoke for his father."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="The Freebirds &middot; 1983",
        track="Badstreet USA",
        artist="Michael Hayes",
        meta="Single, 1983",
        note=("The Freebirds walked out to Lynyrd Skynyrd&rsquo;s &ldquo;Free Bird&rdquo; in their "
              "early years. In 1983 Michael Hayes wrote and released &ldquo;Badstreet USA,&rdquo; and "
              "it became the team&rsquo;s theme. Gordy appears in the video."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="411Mania", sub="Credits Hayes as writer",
                 href="https://411mania.com/wrestling/michael-hayes-wwe-badstreet"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Badstreet+USA+Freebirds"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Badstreet%20USA"),
        ],
        lineage=[
            dict(date="Early years", title="Free Bird", who="Lynyrd Skynyrd"),
            dict(date="1983", title="Badstreet USA", who="Michael Hayes", now=True),
        ],
        foot=("Sources: 411Mania and Wikipedia&rsquo;s Michael Hayes and Fabulous Freebirds "
              "articles. No Spotify track id was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("7",    "AJPW World Tag reigns"),
            ("3",    "Tag League wins"),
            ("1986", "First UWF champion"),
        ],
        rows=[
            dict(name="Triple Crown champion twice in six weeks",
                 sub="June 5 and July 17, 1990, beating Jumbo Tsuruta and Stan Hansen."),
            dict(name="Seven AJPW World Tag Team reigns",
                 sub="Two with Hansen, five with Steve Williams."),
            dict(name="Three World's Strongest Tag Determination League wins",
                 sub="1988 with Hansen; 1990 and 1991 with Williams."),
            dict(name="Held the WCW and NWA World Tag titles at once",
                 sub="With Williams, from July 12, 1992."),
            dict(name="The first UWF Heavyweight Champion",
                 sub="For Bill Watts in 1986."),
            dict(name="Observer Match of the Year 1984",
                 sub="The Freebirds vs Kerry, Kevin and Mike Von Erich, July 4, Fort Worth."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Reign counts "
                  "follow Wikipedia's Gordy and Miracle Violence Connection articles."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Terry Gordy", href="https://en.wikipedia.org/wiki/Terry_Gordy"),
        dict(k="Wikipedia", v="Miracle Violence Connection", href="https://en.wikipedia.org/wiki/Miracle_Violence_Connection"),
        dict(k="Wikipedia", v="Triple Crown title history", href="https://en.wikipedia.org/wiki/Triple_Crown_Heavyweight_Championship"),
        dict(k="Wrestling Observer", v="Death of Terry Gordy, July 23, 2001",
             href="https://www.f4wonline.com/newsletters/wrestling-observer-newsletter/july-23-2001-wrestling-observer-newsletter-death-terry-gordy-more-263231"),
        dict(k="WWE.com", v="Freebirds Hall of Fame induction, April 2, 2016",
             href="https://www.wwe.com/shows/wwe-hall-fame/wwe-hall-fame-2016/article/fabulous-free-birds-inducted-2016"),
        dict(k="Wikipedia", v="The Fabulous Freebirds", href="https://en.wikipedia.org/wiki/Fabulous_Freebirds"),
        dict(k="Wrestling Titles", v="NWA World Tag Team title history",
             href="https://mail.wrestling-titles.com/us/midatlantic/nwa/ma-nwa-t.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/terry-gordy.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Terry Gordy die?",
            a="July 16, 2001, of a heart attack. He was 40.",
            q_ld="When and how did Terry Gordy die?",
            a_ld="Terry Gordy died of a heart attack on July 16, 2001, at age 40."),
        dict(
            q="What was the Miracle Violence Connection?",
            a="Terry Gordy and Steve Williams. They teamed in All Japan from February 1990, won the "
              "World Tag Team Championship five times and won the 1990 and 1991 World's Strongest "
              "Tag Determination League.",
            q_ld="Who were the Miracle Violence Connection?",
            a_ld="The Miracle Violence Connection was the All Japan Pro Wrestling tag team of Terry "
                 "Gordy and Steve Williams, five-time AJPW World Tag Team Champions and winners of "
                 "the 1990 and 1991 World's Strongest Tag Determination League."),
        dict(
            q="Did Terry Gordy win the Triple Crown?",
            a="Twice in 1990. He beat Jumbo Tsuruta in Chiba on June 5 and lost to Stan Hansen on June "
              "8. He beat Hansen in Kanazawa on July 17. The title was vacated on July 27 after he was "
              "hospitalized.",
            q_ld="How many times was Terry Gordy Triple Crown Heavyweight Champion?",
            a_ld="Terry Gordy held the Triple Crown Heavyweight Championship twice in 1990, winning "
                 "it from Jumbo Tsuruta on June 5 and from Stan Hansen on July 17. It was vacated on "
                 "July 27, 1990 after he was hospitalized."),
        dict(
            q="What did Terry Gordy do at Star Wars 1982?",
            a="He held the cage key during Kerry Von Erich's NWA title match with Ric Flair on "
              "December 25, 1982 and slammed the cage door on Kerry's head. It started the Freebirds' "
              "feud with the Von Erichs.",
            q_ld="What happened between Terry Gordy and Kerry Von Erich at Star Wars 1982?",
            a_ld="At WCCW Christmas Star Wars on December 25, 1982, Terry Gordy slammed the steel cage "
                 "door on Kerry Von Erich's head during Kerry's NWA World title match with Ric Flair, "
                 "starting the Fabulous Freebirds' feud with the Von Erichs."),
        dict(
            q="Did Terry Gordy and Steve Williams hold the WCW tag titles?",
            a="Yes. They beat the Steiner Brothers for the WCW World Tag Team Championship on July 5, "
              "1992, then won the NWA World Tag Team title tournament on July 12. Barry Windham and "
              "Dustin Rhodes took both belts in a match aired October 3, 1992.",
            q_ld="When did Terry Gordy and Steve Williams win the WCW World Tag Team Championship?",
            a_ld="Terry Gordy and Steve Williams won the WCW World Tag Team Championship from the "
                 "Steiner Brothers on July 5, 1992 in Atlanta and the NWA World Tag Team "
                 "Championship on July 12, 1992 at the Great American Bash."),
        dict(
            q="What happened to Terry Gordy in 1990?",
            a="He collapsed in Tokyo in late July 1990 and was hospitalized. The Triple Crown he held "
              "was vacated on July 27, and he never received another shot at it.",
            q_ld="Why did Terry Gordy vacate the Triple Crown in 1990?",
            a_ld="Terry Gordy vacated the Triple Crown Heavyweight Championship on July 27, 1990 after "
                 "he collapsed in Tokyo and was hospitalized before a scheduled defense."),
        dict(
            q="Was Terry Gordy The Executioner in the WWF?",
            a="Yes. In late 1996 he wrestled under a mask as The Executioner, managed by Paul Bearer, "
              "and lost to The Undertaker in an Armageddon Rules match on December 15, 1996.",
            q_ld="Did Terry Gordy wrestle as The Executioner?",
            a_ld="Yes. Terry Gordy wrestled as the masked Executioner in the WWF in 1996, debuting on "
                 "October 20, 1996 and losing to The Undertaker on December 15, 1996."),
        dict(
            q="Is Terry Gordy in the WWE Hall of Fame?",
            a="Yes, with the Fabulous Freebirds, inducted on April 2, 2016 by The New Day. His son Ray "
              "Gordy paid tribute to him on stage.",
            q_ld="Is Terry Gordy a WWE Hall of Famer?",
            a_ld="Yes. Terry Gordy was inducted into the WWE Hall of Fame on April 2, 2016 as a member "
                 "of the Fabulous Freebirds."),
        dict(
            q="Who is Terry Gordy's son?",
            a="Ray Gordy, who wrestled in WWE as Jesse and as Slam Master J.",
            q_ld="Is Terry Gordy related to Ray Gordy?",
            a_ld="Yes. Ray Gordy, who wrestled in WWE as Jesse and Slam Master J, is Terry Gordy's son."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Terry Ray Gordy"),
        dict(label="Born", value="April 23, 1961", sub="Rossville, Georgia"),
        dict(label="Died", value="July 16, 2001", sub="age 40 &middot; heart attack"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="as billed"),
        dict(label="Weight", value="289 lb", sub="as billed"),
        dict(label="Debut", value="September 19, 1977", sub="at 16"),
        dict(label="Team", value="The Fabulous Freebirds", sub="with Michael Hayes and Buddy Roberts"),
        dict(label="Tag partner", value="Steve Williams", sub="Miracle Violence Connection, 1990&ndash;1993"),
        dict(label="Also known as", value="The Executioner &middot; Terry Mecca"),
        dict(label="Last match", value="February 4, 2001", sub="IWA Japan"),
        dict(label="Hall of Fame", value="WWE, 2016", sub="with the Freebirds"),
        dict(label="Family", value="Son Ray Gordy", sub="WWE&rsquo;s Jesse and Slam Master J"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1961-04-23",
    bornplace="Rossville, Georgia, United States",
    nationality="United States",
    height_cm=193,
    weight_kg=131,
    ld=dict(
        alternateName=["Terry Ray Gordy", "Bam Bam Gordy", "The Executioner"],
        deathDate="2001-07-16",
        award=["Triple Crown Heavyweight Championship (2 reigns, 1990)",
               "AJPW World Tag Team Championship (7 reigns; 2 with Stan Hansen, 5 with Steve Williams)",
               "WCW World Tag Team Championship (1 reign, with Steve Williams, 1992)",
               "NWA World Tag Team Championship (1 reign, with Steve Williams, 1992)",
               "World's Strongest Tag Determination League (1988, 1990, 1991)",
               "UWF Heavyweight Championship (first champion, 1986)",
               "Wrestling Observer Newsletter Tag Team of the Year (1981, 1992)",
               "WWE Hall of Fame (2016, Fabulous Freebirds)",
               "Professional Wrestling Hall of Fame (2015)",
               "Wrestling Observer Newsletter Hall of Fame (2005)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "All Japan Pro Wrestling",
                    "World Class Championship Wrestling", "World Championship Wrestling"],
        description="Terry Gordy (1961-2001) was an American professional wrestler, a founding "
                    "member of the Fabulous Freebirds with Michael Hayes and Buddy Roberts. In All "
                    "Japan Pro Wrestling he held the Triple Crown Heavyweight Championship twice "
                    "and the World Tag Team Championship seven times, five with Steve Williams as "
                    "the Miracle Violence Connection. He died of a heart attack on July 16, 2001.",
        sameAs=["https://en.wikipedia.org/wiki/Terry_Gordy"],
    ),
)
