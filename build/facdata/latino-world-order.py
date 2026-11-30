# -*- coding: utf-8 -*-
"""Latino World Order (WCW 1998-1999; WWE from 2023).

Sourcing notes (full sourced file: data/latino-world-order.md):

  * TWO INCARNATIONS, ONE PAGE. Wikipedia treats Eddie Guerrero's WCW group
    and Rey Mysterio's WWE revival as one article with two leaders. The page
    does the same. Rey Mysterio is one member card covering both runs.
  * DATES. founded_iso is the WCW debut, October 5, 1998. The template needs
    a dissolution date, and the only one any source gives is the WCW
    disbandment, January 11, 1999. That is what dissolved_iso carries. The WWE
    group is listed as active by Wikipedia, so the JSON-LD dissolutionDate
    describes the WCW original only. The page says this in the tape and FAQ.
    Flag for assembly: the template has no way to mark a faction as current.
  * STATUS. Wikipedia's latest dated LWO storyline is June 8, 2026. In
    November 2026 Mysterio and Dragon Lee were on Team Mexico for Survivor
    Series (November 28, 2026); the Wrestling Inc report does not use the LWO
    name, and the result was not found. The page says "active on paper, last
    presented as a unit in June 2026".
  * Rey Mysterio's own page dates the revival to 2022. Wikipedia and Fightful
    date it to March 31, 2023; this page uses 2023 and the crosslink list
    flags the wrestler page.
"""

DATA = dict(
    slug="latino-world-order",
    name="Latino World Order",
    alternate_names=["LWO", "The LWO", "Latino World Order (LWO)"],
    promotion_full="World Championship Wrestling; WWE",
    brand="WCW &middot; 1998&ndash;1999 &middot; WWE &middot; 2023&ndash;",
    h1_a="Latino World",
    h1_b="Order",
    founded_iso="1998-10-05",
    dissolved_iso="1999-01-11",
    active=True,
    founding_location="WCW Monday Nitro",

    title="Latino World Order (LWO): members, timeline, WCW and WWE | Wrestle Lore",
    meta_desc=("The Latino World Order, Eddie Guerrero's 1998 WCW group and Rey Mysterio's 2023 "
               "WWE revival. Every member, the nWo breakup, Bad Bunny and Backlash, Santos "
               "Escobar's turn, the titles, and where the LWO stands in 2026."),
    og_title="Latino World Order (WCW 1998-1999, WWE 2023-)",
    og_desc=("Eddie Guerrero started it as a protest. Rey Mysterio, the last man to give up the "
             "shirt in 1999, brought it back in 2023."),
    tw_desc=("Twelve luchadores in WCW, three months, one shirt Rey Mysterio would not take off. "
             "Then the 2023 revival with Legado del Fantasma."),
    ld_page_name="Latino World Order: members, timeline and championships",
    ld_description=("Professional wrestling stable formed by Eddie Guerrero on WCW Monday Nitro "
                    "on October 5, 1998 and disbanded on January 11, 1999, then revived in WWE "
                    "by Rey Mysterio on SmackDown on March 31, 2023 with Santos Escobar, Zelina "
                    "Vega, Joaquin Wilde and Cruz Del Toro, later joined by Carlito and Dragon "
                    "Lee."),
    ld_knows=["Professional wrestling", "Lucha libre", "WCW Monday Nitro", "WWE SmackDown",
              "Eddie Guerrero", "Rey Mysterio"],

    chips=[
        dict(html="<b>WCW</b> &middot; Nitro &middot; <b>WWE</b> &middot; SmackDown, Raw", gold=False),
        dict(html="<b>Oct&nbsp;5, 1998</b> &middot; revived <b>Mar&nbsp;31, 2023</b>", gold=True),
        dict(html="<b>18</b> members", gold=False),
        dict(html="<b>3</b> title reigns", gold=False),
    ],
    lede=("Eddie Guerrero stood in the ring on Nitro and asked what WCW had ever done for its "
          "Latino wrestlers. The group he formed that night lasted three months. Twenty-four "
          "years later Rey Mysterio, the last man to give up the shirt, brought it back."),

    tape=[
        dict(label="Founder", value='<a href="/wrestlers/eddie-guerrero/">Eddie Guerrero</a>',
             sub="Formed it on Nitro, October 5, 1998."),
        dict(label="WWE leader", value='<a href="/wrestlers/rey-mysterio/">Rey Mysterio</a>',
             sub="Revived it on SmackDown, March 31, 2023, the night of his Hall of Fame induction."),
        dict(label="WCW run", value="Oct 5, 1998 &ndash; Jan 11, 1999",
             sub="98 days. Disbanded under pressure from the nWo and Ric Flair."),
        dict(label="WWE run", value="Mar 31, 2023 &ndash; present",
             sub="Active on paper per Wikipedia. Last presented as a unit in June 2026."),
        dict(label="Members", value="18",
             sub="Twelve in WCW, seven in WWE. Rey Mysterio was in both."),
        dict(label="Title reigns", value="3",
             sub="All in WWE: Mysterio's US title, Dragon Lee's Speed title, Lee's World Tag reign with AJ Styles."),
        dict(label="Created by", value="Jason Hervey",
             sub="The WCW producer who named it as a parody of the nWo."),
        dict(label="Associates", value="Bad Bunny, Becky G, Andrade",
             sub="Helped or wore the shirt in 2023 and 2024. Not counted as members."),
    ],

    overview_lead="A protest that became a storyline, a breakup forced by the nWo, and a revival as a tribute.",
    stats=[("2", "promotions"), ("18", "members"), ("98", "days in WCW"),
           ("3", "title reigns"), ("2023", "revived")],
    overview=[
        "The Latino World Order (LWO) is a wrestling stable that has existed twice. "
        "<b>Eddie Guerrero</b> formed it on WCW Monday Nitro on <b>October 5, 1998</b>, and it "
        "disbanded on <b>January 11, 1999</b>. <b>Rey Mysterio</b> revived it on WWE SmackDown on "
        "<b>March 31, 2023</b>. Wikipedia lists the WWE version as active, with Mysterio, Dragon "
        "Lee, Joaquin Wilde and Cruz Del Toro as members.",

        "The WCW group came out of a real dispute. In August 1998 Guerrero said in a shoot "
        "interview that he wanted out of his WCW contract, and he was off TV for weeks. When he "
        "came back he interrupted Damián 666 and Héctor Garza and asked what Eric "
        "Bischoff had ever done for them. WCW producer Jason Hervey turned that into a group and "
        "named it as a parody of the nWo. By December it had twelve members in the colors of the "
        "Mexican flag, Rey Mysterio Jr. among them after he lost a match to Guerrero.",

        "It ended fast. Guerrero was hurt in a car accident on January 1, 1999. Three days later "
        "the two nWo factions reunited, and LWO members were found laid out backstage. On "
        "January 11 Ric Flair asked the group to disband and fight for WCW. Everyone agreed "
        "except Mysterio. The nWo beat him and tore off his shirt.",

        "Mysterio brought the name back in 2023 and handed shirts to Legado del Fantasma: "
        "<b>Santos Escobar</b>, <b>Zelina Vega</b>, Joaquin Wilde and Cruz Del Toro. Bad Bunny "
        "and Becky G joined in as associates. Mysterio won the United States title that August. "
        "Escobar turned on him in November, <b>Carlito</b> joined and turned, and <b>Dragon "
        "Lee</b> arrived in 2024. In 2026 Mysterio and Lee were still teaming, most recently as "
        "part of Team Mexico for Survivor Series.",
    ],

    members_lead=("Twelve luchadores in WCW and seven names in WWE. Rey Mysterio is the only "
                  "one who was in both."),
    members_note=("Members and dates follow Wikipedia's Latino World Order article. Bad Bunny, "
                  "Becky G (called an honorary member) and Andrade (Mysterio's WrestleMania XL "
                  "partner) are associates, not members. Chavo Guerrero Jr. was turned away in "
                  "1998, called &ldquo;mentally unstable&rdquo; by the group."),
    members=[
        dict(name="Eddie Guerrero", slug="eddie-guerrero", ld_role="Founder and leader (WCW)",
             dates="Oct 5, 1998 &ndash; Jan 1, 1999", start_iso="1998-10-05", end_iso="1999-01-01",
             role="WCW &middot; founder and leader",
             note=("Formed the group to protest how WCW used its Latino wrestlers. His run ended "
                   "with a car accident on New Year's Day 1999. He died on November 13, 2005, at "
                   "38.")),
        dict(name="Rey Mysterio", slug="rey-mysterio", ld_role="Member (WCW), leader (WWE)",
             dates="Nov 16, 1998 &ndash; Jan 11, 1999 &middot; Mar 31, 2023 &ndash; present",
             start_iso="1998-11-16",
             role="WCW member &middot; WWE leader",
             note=("Fought the group, lost to Guerrero, and joined on November 16, 1998. The only "
                   "member who refused to disband. Revived it in WWE in 2023 and won the US title "
                   "with it.")),
        dict(name="Héctor Garza", ld_role="Member (WCW)",
             dates="Oct 5, 1998 &ndash; Jan 11, 1999", start_iso="1998-10-05", end_iso="1999-01-11",
             role="WCW &middot; founding member",
             note="Was in the ring with Damián 666 when Guerrero interrupted on October 5."),
        dict(name="Damián 666", ld_role="Member (WCW)",
             dates="Oct 5, 1998 &ndash; Jan 11, 1999", start_iso="1998-10-05", end_iso="1999-01-11",
             role="WCW &middot; founding member",
             note="Garza's opponent the night the group formed. Joined on the spot."),
        dict(name="El Dandy", ld_role="Member (WCW)",
             dates="Oct 8, 1998 &ndash; Jan 11, 1999", start_iso="1998-10-08", end_iso="1999-01-11",
             role="WCW &middot; member",
             note="Joined three days after the group formed."),
        dict(name="Psychosis", ld_role="Member (WCW)",
             dates="Oct 12, 1998 &ndash; Jan 11, 1999", start_iso="1998-10-12", end_iso="1999-01-11",
             role="WCW &middot; member",
             note="Psicosis, billed in WCW as Psychosis. Joined on October 12, 1998."),
        dict(name="La Parka", ld_role="Member (WCW)",
             dates="Oct 19, 1998 &ndash; Jan 11, 1999", start_iso="1998-10-19", end_iso="1999-01-11",
             role="WCW &middot; member",
             note="The skeleton-suited luchador joined on October 19, 1998."),
        dict(name="Spyder", ld_role="Bodyguard (WCW)",
             dates="Oct 26, 1998 &ndash; Jan 11, 1999", start_iso="1998-10-26", end_iso="1999-01-11",
             role="WCW &middot; bodyguard",
             note="Art Flores, a friend of Guerrero's, brought in as the group's bodyguard."),
        dict(name="Juventud Guerrera", ld_role="Member (WCW)",
             dates="Nov 22, 1998 &ndash; Jan 11, 1999", start_iso="1998-11-22", end_iso="1999-01-11",
             role="WCW &middot; member",
             note="Joined six days after Mysterio."),
        dict(name="Ciclope", ld_role="Member (WCW)",
             dates="Dec 3, 1998 &ndash; Jan 11, 1999", start_iso="1998-12-03", end_iso="1999-01-11",
             role="WCW &middot; member",
             note="One of the December additions."),
        dict(name="Silver King", ld_role="Member (WCW)",
             dates="Dec 5, 1998 &ndash; Jan 11, 1999", start_iso="1998-12-05", end_iso="1999-01-11",
             role="WCW &middot; member",
             note="Joined on December 5, 1998."),
        dict(name="Villano V", ld_role="Member (WCW)",
             dates="Dec 14, 1998 &ndash; Jan 11, 1999", start_iso="1998-12-14", end_iso="1999-01-11",
             role="WCW &middot; the last WCW recruit",
             note="The twelfth and final WCW member, four weeks before the end."),
        dict(name="Santos Escobar", slug="santos-escobar", ld_role="Member (WWE)",
             dates="Mar 31, 2023 &ndash; Nov 10, 2023", start_iso="2023-03-31", end_iso="2023-11-10",
             role="WWE &middot; Legado leader, then the turn",
             note=("Brought Legado del Fantasma into the group. Won the US title Invitational and "
                   "watched Mysterio take the shot. Attacked him on November 10, 2023. Released "
                   "by WWE on April 24, 2026.")),
        dict(name="Zelina Vega", slug="zelina-vega", ld_role="Member (WWE)",
             dates="Mar 31, 2023 &ndash; Jan 2025", start_iso="2023-03-31", end_iso="2025-01-27",
             role="WWE &middot; Legado, then LWO",
             note=("Challenged Rhea Ripley in San Juan at Backlash 2023 with the LWO behind her. "
                   "Moved to SmackDown in January 2025. Released by WWE on April 24, 2026.")),
        dict(name="Joaquin Wilde", ld_role="Member (WWE)",
             dates="Mar 31, 2023 &ndash; present", start_iso="2023-03-31",
             role="WWE &middot; member",
             note=("Came in with Legado and stayed when Escobar threw him out of it. Off Raw and "
                   "SmackDown since July 2025, working Main Event and AAA as of April 2026.")),
        dict(name="Cruz Del Toro", ld_role="Member (WWE)",
             dates="Mar 31, 2023 &ndash; present", start_iso="2023-03-31",
             role="WWE &middot; member",
             note=("Wilde's regular tag partner. Removed from Legado by Escobar in November 2023 "
                   "and stayed with Mysterio.")),
        dict(name="Carlito", slug="carlito", ld_role="Member (WWE)",
             dates="Oct 7, 2023 &ndash; Apr 2024", start_iso="2023-10-07", end_iso="2024-04-26",
             role="WWE &middot; mystery partner, then the turn",
             note=("The mystery partner at Fastlane 2023. Turned on the group in spring 2024 and "
                   "was revealed as Dragon Lee's attacker. Joined The Judgment Day on August 5, "
                   "2024.")),
        dict(name="Dragon Lee", slug="dragon-lee", ld_role="Member (WWE)",
             dates="Mar 2024 &ndash; present", start_iso="2024-03-29",
             role="WWE &middot; Speed Champion",
             note=("Joined in March 2024 and missed WrestleMania XL after a backstage attack. Won "
                   "the Speed title from Andrade. Mysterio's partner through 2026.")),
    ],

    timeline_lead="Three months in WCW, a 24-year gap, and a WWE run that started as a tribute.",
    timeline=[
        dict(when="Aug 17, 1998", title="The shoot",
             desc="Guerrero says in a shoot interview that he wants out of his WCW contract, "
                  "then disappears from TV for weeks."),
        dict(when="Oct 5, 1998", title="The speech",
             desc="On Nitro Guerrero interrupts Damián 666 and Héctor Garza, asks what "
                  "Eric Bischoff has done for them, and forms the LWO."),
        dict(when="Oct 1998", title="The group grows",
             desc="El Dandy, Psychosis, La Parka and the bodyguard Spyder join within three weeks."),
        dict(when="Nov 16, 1998", title="Mysterio gives in",
             desc="Rey Mysterio Jr., who had refused to join, loses to Guerrero and joins."),
        dict(when="Nov &ndash; Dec 1998", title="Twelve members",
             desc="Juventud Guerrera, Ciclope, Silver King and Villano V join. Chavo Guerrero Jr. "
                  "is turned away."),
        dict(when="Jan 1, 1999", title="The accident",
             desc="Guerrero is hurt in a car accident and is gone from the group."),
        dict(when="Jan 4, 1999", title="The nWo reunites",
             desc="The two nWo factions come back together. LWO members are found laid out "
                  "backstage, and the nWo demands the group disband."),
        dict(when="Jan 11, 1999", title="The end in WCW",
             desc="Ric Flair asks the LWO to disband and fight for WCW. All but Mysterio agree. "
                  "The nWo beats him and tears off his shirt."),
        dict(when="1999", title="Filthy Animals",
             desc="Guerrero, Mysterio and Konnan regroup as the Filthy Animals."),
        dict(when="Nov 13, 2005", title="Eddie dies",
             desc="Guerrero dies in a Minneapolis hotel room at 38."),
        dict(when="Mar 31, 2023", title="The revival",
             desc="On SmackDown Mysterio brings back the LWO and invites Legado del Fantasma. The "
                  "same night he goes into the WWE Hall of Fame."),
        dict(when="Apr &ndash; May 2023", title="Bad Bunny and Becky G",
             desc="Bad Bunny helps at WrestleMania 39. WWE calls Becky G an official member on "
                  "April 1. Mysterio gives Bad Bunny a shirt on May 5."),
        dict(when="May 6, 2023", title="Backlash in San Juan",
             desc="Vega challenges Rhea Ripley in front of 17,944 people. The LWO celebrates with "
                  "Bad Bunny after his street fight."),
        dict(when="Aug 11, 2023", title="United States Champion",
             desc="Mysterio uses the title shot Escobar won and beats Austin Theory. It is the "
                  "group's first title."),
        dict(when="Sep 29, 2023", title="Mysterio vs. Escobar",
             desc="Mysterio keeps the US title against his own stablemate."),
        dict(when="Oct 7, 2023", title="Fastlane",
             desc="Carlito is the mystery partner as the LWO beats Bobby Lashley and the Street "
                  "Profits."),
        dict(when="Nov 4, 2023", title="Crown Jewel",
             desc="Mysterio loses the US title to Logan Paul. Escobar costs him, by accident."),
        dict(when="Nov 10, 2023", title="Escobar turns",
             desc="Escobar attacks Mysterio on SmackDown and throws Vega, Wilde and Del Toro out "
                  "of Legado."),
        dict(when="Mar 2024", title="Dragon Lee joins",
             desc="Lee comes up from NXT and joins Mysterio's side."),
        dict(when="Apr 2024", title="WrestleMania XL",
             desc="Lee is attacked backstage. Andrade takes his place, and he and Mysterio beat "
                  "Escobar and Dominik Mysterio."),
        dict(when="Apr 26, 2024", title="Carlito turns",
             desc="Lee returns beside Mysterio on SmackDown, and Carlito is revealed as his "
                  "attacker. The LWO is drafted to Raw."),
        dict(when="Nov 2024", title="Speed Champion",
             desc="Lee beats Andrade for the WWE Speed title, taped November 15 and streamed "
                  "November 20."),
        dict(when="Jan 2025", title="Vega moves on",
             desc="Zelina Vega is moved to SmackDown and leaves the group."),
        dict(when="2025", title="El Grande Americano",
             desc="The LWO feuds with American Made. Lee loses the Speed title to El Grande "
                  "Americano on May 5."),
        dict(when="Apr 24, 2026", title="Releases",
             desc="WWE releases Santos Escobar and Zelina Vega in its post-WrestleMania cuts."),
        dict(when="Jun 8, 2026", title="The mask",
             desc="Mysterio loses to Penta for the Intercontinental title. Ethan Page and Rusev "
                  "take his mask. Lee and Chad Gable drive them off, and Gable gives it back."),
        dict(when="Nov 16, 2026", title="Team Mexico",
             desc="Mysterio names Lee to Team Mexico for Survivor Series on November 28, with "
                  "Penta and Rey Fenix."),
    ],

    titles_lead="Three reigns, all in WWE. The WCW group never held a title.",
    titles_note=("Wikipedia lists no championship for the 1998 WCW group. It gives Mysterio's US "
                 "title reign as 89 days; the dates give 85, which is printed here. Lee's Speed "
                 "reign is counted from the taping dates. Lee's NXT North American title came "
                 "before he joined, and Vega's Women's US title came after she left, so neither "
                 "is listed. AJ Styles, Lee's World Tag partner, was not a member."),
    titles=[
        dict(ic="&#9733;", name="WWE United States Championship",
             sub="<b>Rey Mysterio</b> &middot; beat Austin Theory on SmackDown, August 11, 2023. Lost "
                 "to Logan Paul at Crown Jewel, November 4, 2023.",
             count="85", unit="days"),
        dict(ic="&#9733;", name="WWE Speed Championship",
             sub="<b>Dragon Lee</b> &middot; beat Andrade, taped November 15, 2024. Lost to El Grande "
                 "Americano, May 5, 2025.",
             count="171", unit="days"),
        dict(ic="&#9819;", name="World Tag Team Championship",
             sub="<b>Dragon Lee</b> with AJ Styles &middot; beat The Judgment Day on Raw, October 20, "
                 "2025. Lost to the Usos, December 29, 2025.",
             count="70", unit="days"),
    ],

    moments_lead="Seven nights, from a Nitro promo to a stolen mask.",
    moments=[
        dict(year="1998", kind="Nitro", title="What has Bischoff done for us",
             desc="<b>October 5, 1998</b> &middot; Guerrero breaks up a match between two Latino "
                  "wrestlers and says out loud what Mysterio later called &ldquo;a hundred percent "
                  "true.&rdquo;"),
        dict(year="1998", kind="WCW", title="Mysterio joins",
             desc="<b>November 16, 1998</b> &middot; After weeks of refusing, Rey Mysterio Jr. loses "
                  "to Guerrero and puts on the shirt."),
        dict(year="1999", kind="Nitro", title="The shirt stays on",
             desc="<b>January 11, 1999</b> &middot; Everyone takes Flair's offer except Mysterio. The "
                  "nWo tears the shirt off his back."),
        dict(year="2023", kind="SmackDown", title="The LWO is back",
             desc="<b>March 31, 2023</b> &middot; Hours before his own Hall of Fame induction, "
                  "Mysterio hands the shirts to Legado del Fantasma."),
        dict(year="2023", kind="Backlash", title="San Juan",
             desc="<b>May 6, 2023</b> &middot; Vega gets a standing ovation after losing to Ripley, "
                  "and the night ends with the LWO in the ring with Bad Bunny."),
        dict(year="2023", kind="SmackDown", title="Escobar's turn",
             desc="<b>November 10, 2023</b> &middot; Six days after costing Mysterio the US title, "
                  "Escobar attacks him and walks out of the group he brought in."),
        dict(year="2026", kind="Raw", title="The mask comes back",
             desc="<b>June 8, 2026</b> &middot; Page and Rusev take Mysterio's mask. Lee and Chad "
                  "Gable, an old rival, get it back for him."),
    ],

    legacy_lead="It lasted 98 days in WCW. The revival has outlived it many times over.",
    legacy=[
        "The WCW LWO lasted 98 days, and the nWo storyline ended it. What it left was a point. Guerrero's complaint that WCW kept its Latino "
        "wrestlers fighting each other instead of moving them up was, by Mysterio's later "
        "account, true. Guerrero and Mysterio went on to the Filthy Animals and then to WWE, "
        "where both became world champions.",

        "The WWE revival worked as a tribute and a vehicle. Mysterio revived it the night of his "
        "Hall of Fame induction, ran it through the father-and-son feud with Dominik Mysterio and "
        "The Judgment Day, and won the US title with it. It also produced two turns, Escobar in "
        "2023 and Carlito in 2024, and gave Dragon Lee a home on the main roster.",

        "As of November 30, 2026 Wikipedia still lists the LWO as active, with Mysterio, Lee, "
        "Joaquin Wilde and Cruz Del Toro. Its last dated storyline as a group was June 8, 2026. "
        "In November Mysterio and Lee were teammates again on Team Mexico for Survivor Series, "
        "a team that did not carry the LWO name. Escobar and Vega were released in April 2026, "
        "and Carlito has been a free agent since June 2025.",
    ],
    after=[
        dict(name="Eddie Guerrero", era="2000 &ndash; 2005",
             desc="Left WCW for the WWF in 2000 and won the WWE Championship in 2004. Died "
                  "November 13, 2005."),
        dict(name="Santos Escobar", era="2026",
             desc="Released April 24, 2026. Wrestling as Romeo Malverde, he won the Jericho Cruise "
                  "Oceanic title in November 2026."),
        dict(name="Carlito", era="2024 &ndash; 2025",
             desc="Joined The Judgment Day on August 5, 2024 and left WWE when his contract ran "
                  "out in June 2025."),
        dict(name="Dragon Lee", era="2026",
             desc="Challenged for the Intercontinental title through 2026 and joined Team Mexico "
                  "for Survivor Series in November."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who founded the Latino World Order?",
             a="<b>Eddie Guerrero</b>, on WCW Monday Nitro on <b>October 5, 1998</b>. WCW producer "
               "Jason Hervey created the idea and the name as a parody of the nWo. It was first "
               "meant for Konnan, who joined the nWo Wolfpac instead.",
             q_ld="Who founded the Latino World Order?",
             a_ld="Eddie Guerrero founded the Latino World Order on WCW Monday Nitro on October 5, "
                  "1998. WCW producer Jason Hervey created it as a parody of the nWo."),
        dict(q="Who was in the LWO in WCW?",
             a="Twelve members: Eddie Guerrero, Héctor Garza, Damián 666, El Dandy, "
               "Psychosis, La Parka, the bodyguard Spyder, Rey Mysterio Jr., Juventud Guerrera, "
               "Ciclope, Silver King and Villano V.",
             q_ld="Who was in the LWO in WCW?",
             a_ld="Eddie Guerrero, Hector Garza, Damian 666, El Dandy, Psychosis, La Parka, Spyder, "
                  "Rey Mysterio Jr., Juventud Guerrera, Ciclope, Silver King and Villano V."),
        dict(q="Was Rey Mysterio in the original LWO?",
             a="Yes. He refused at first, then joined on <b>November 16, 1998</b> after losing to "
               "Guerrero. When the group disbanded on January 11, 1999 he was the only member who "
               "would not, and the nWo tore his shirt off.",
             q_ld="Was Rey Mysterio in the original LWO?",
             a_ld="Yes. Rey Mysterio Jr. joined on November 16, 1998 after losing to Eddie "
                  "Guerrero, and was the only member who refused to disband in January 1999."),
        dict(q="Why did the LWO break up in WCW?",
             a="Guerrero was hurt in a car accident on January 1, 1999. Days later the reunited "
               "nWo demanded the group disband, and on <b>January 11, 1999</b> Ric Flair asked it to "
               "fight for WCW instead. Everyone but Mysterio agreed.",
             q_ld="Why did the LWO break up in WCW?",
             a_ld="After Eddie Guerrero's car accident on January 1, 1999, the nWo demanded the LWO "
                  "disband and Ric Flair asked it to fight for WCW. It disbanded on January 11, "
                  "1999."),
        dict(q="When did Rey Mysterio bring back the LWO?",
             a="On SmackDown on <b>March 31, 2023</b>, the same night he went into the WWE Hall of "
               "Fame. He invited Legado del Fantasma: Santos Escobar, Zelina Vega, Joaquin Wilde "
               "and Cruz Del Toro.",
             q_ld="When did Rey Mysterio bring back the LWO?",
             a_ld="Rey Mysterio revived the LWO on WWE SmackDown on March 31, 2023, inviting "
                  "Santos Escobar, Zelina Vega, Joaquin Wilde and Cruz Del Toro."),
        dict(q="Is Bad Bunny in the LWO?",
             a="Not as a member. He helped the group at WrestleMania 39 and Backlash 2023, and "
               "Mysterio gave him an LWO shirt on the May 5, 2023 SmackDown. Becky G was called "
               "an honorary member.",
             q_ld="Is Bad Bunny in the LWO?",
             a_ld="Bad Bunny is an associate, not a listed member. He helped the LWO at "
                  "WrestleMania 39 and Backlash 2023 and received an LWO shirt from Rey Mysterio."),
        dict(q="Why did Santos Escobar turn on Rey Mysterio?",
             a="In the storyline Escobar cost Mysterio the US title by accident at Crown Jewel on "
               "November 4, 2023. On <b>November 10</b> he attacked Mysterio, left the LWO and threw "
               "Vega, Wilde and Del Toro out of Legado del Fantasma.",
             q_ld="Why did Santos Escobar turn on Rey Mysterio?",
             a_ld="After accidentally costing Rey Mysterio the US title at Crown Jewel on November "
                  "4, 2023, Santos Escobar attacked him on November 10, 2023 and left the LWO."),
        dict(q="What titles has the LWO won?",
             a="Three, all in WWE. Mysterio held the <b>United States Championship</b> from August "
               "11 to November 4, 2023. Dragon Lee won the <b>Speed Championship</b> in November "
               "2024 and the <b>World Tag Team Championship</b> with AJ Styles in October 2025. The "
               "WCW group held none.",
             q_ld="What titles has the LWO won?",
             a_ld="Rey Mysterio won the WWE United States Championship in 2023. Dragon Lee won the "
                  "WWE Speed Championship in 2024 and the World Tag Team Championship with AJ "
                  "Styles in 2025."),
        dict(q="Is the LWO still together in 2026?",
             a="On paper. As of November 30, 2026 Wikipedia lists Mysterio, Dragon Lee, Joaquin "
               "Wilde and Cruz Del Toro as members, and its last dated storyline is June 8, 2026. "
               "In November Mysterio and Lee teamed on Team Mexico for Survivor Series, which was "
               "not billed as the LWO. The WCW original disbanded on January 11, 1999.",
             q_ld="Is the LWO still together in 2026?",
             a_ld="As of November 2026 Wikipedia lists the LWO as active with Rey Mysterio, Dragon "
                  "Lee, Joaquin Wilde and Cruz Del Toro. Its last dated storyline as a group was "
                  "June 8, 2026."),
        dict(q="Was Carlito in the LWO?",
             a="Yes, from Fastlane on <b>October 7, 2023</b>, when he was the mystery partner, until "
               "he turned on the group in April 2024. He joined The Judgment Day that August.",
             q_ld="Was Carlito in the LWO?",
             a_ld="Yes. Carlito joined the LWO at Fastlane on October 7, 2023 and turned on the "
                  "group in April 2024."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Wikipedia's article is the backbone for membership and dates. The 2026 status "
                  "comes from dated news reports, and the Survivor Series result was not found, so "
                  "it is not stated."),
    sources=[
        dict(k="Wikipedia", v="Latino World Order",
             href="https://en.wikipedia.org/wiki/Latino_World_Order"),
        dict(k="Remezcla", v="Rey Mysterio on the 1998 Eddie Guerrero speech",
             href="https://remezcla.com/features/sports/latino-world-order-1998-wcw-eddie-guerrero/"),
        dict(k="Fightful", v="Mysterio and Legado form a new LWO, 3/31 SmackDown",
             href="https://www.fightful.com/wrestling/rey-mysterio-legado-del-fantasma-form-new-iteration-latino-world-order-331-wwe-smackdown"),
        dict(k="Wikipedia", v="Santos Escobar",
             href="https://en.wikipedia.org/wiki/Santos_Escobar"),
        dict(k="Wikipedia", v="Backlash (2023)",
             href="https://en.wikipedia.org/wiki/Backlash_(2023)"),
        dict(k="Wikipedia", v="Carlito",
             href="https://en.wikipedia.org/wiki/Carlito_(wrestler)"),
        dict(k="Wikipedia", v="Dragon Lee",
             href="https://en.wikipedia.org/wiki/Dragon_Lee_(wrestler)"),
        dict(k="Wikipedia", v="Eddie Guerrero",
             href="https://en.wikipedia.org/wiki/Eddie_Guerrero"),
        dict(k="Wrestlezone", v="Fastlane 2023 results",
             href="https://wrestlezone.com/news/1411107-wwe-fastlane-results-10-7-23"),
        dict(k="Wrestling Inc", v="Dragon Lee joins Team Mexico (Nov 16, 2026)",
             href="https://www.wrestlinginc.com/2318745/rey-mysterio-dragon-lee-fourth-member-team-mexico-wwe-survivor-series/"),
        dict(k="Fightful", v="Joaquin Wilde brings back the DJ Z look (Apr 2026)",
             href="https://www.fightful.com/?p=298460"),
        dict(k="POST Wrestling", v="April 2026 WWE departures",
             href="https://www.postwrestling.com/?p=133918"),
        dict(k="F4W", v="Carlito a free agent (June 2025)",
             href="https://www.f4wonline.com/news/wwe/carlito-free-agent-wwe-contract-expires"),
    ],

    explore=[
        dict(href="/wrestlers/eddie-guerrero/", name="Eddie Guerrero"),
        dict(href="/wrestlers/rey-mysterio/", name="Rey Mysterio"),
        dict(href="/wrestlers/dragon-lee/", name="Dragon Lee"),
        dict(href="/wrestlers/santos-escobar/", name="Santos Escobar"),
        dict(href="/rivalries/eddie-vs-rey/", name="Eddie vs. Rey"),
        dict(href="/matches/rey-mysterio-vs-eddie-guerrero-halloween-havoc-1997/",
             name="Mysterio vs. Guerrero, Halloween Havoc 1997"),
        dict(href="/factions/nwo/", name="The nWo"),
        dict(href="/factions/judgment-day/", name="The Judgment Day"),
        dict(href="/titles/united-states-championship/", name="United States Championship"),
        dict(href="/factions/", name="All factions"),
    ],

    hub_era="WCW &middot; 1998&ndash;1999 &middot; WWE &middot; 2023&ndash;",
    hub_members="Eddie Guerrero, Rey Mysterio, Santos Escobar, Zelina Vega, Carlito, Dragon Lee",
    hub_desc=("Eddie Guerrero's 1998 protest group lasted three months in WCW. Rey Mysterio, the "
              "last man to give up the shirt, revived it in WWE in 2023."),
)
