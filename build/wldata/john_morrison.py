# -*- coding: utf-8 -*-
"""John Morrison - dossier data.

Compiled November 9, 2026, FROM data/john-morrison.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 he is signed to AEW as
Johnny TV in MxM TV, works ROH and the independents, and is the inaugural PWR
World Heavyweight Champion (New Delhi, September 23, 2026). His most recent
documented match is a win over Saieve Al Sabah at an ROH on HonorClub taping in
Jacksonville on November 3, 2026 (Cagematch match list).

Dating rule: rows carry the date a match AIRED where Wikipedia gives it.
Cagematch dates the same SmackDown, ECW and Lucha Underground title changes by
taping day; both dates are in the .md.

Sections and deliberate omissions:
  * Signature: four cards, no star rating shown. No Meltzer or Cagematch rating
    was verified, so the rating slot is a dash.
  * Slot 5 is "factions" (MNM, the Miz team, Worldwide Underground, MxM TV).
  * Slot 10 is "feats".
  * Walk-out band: "Ain't No Make Believe" (Stonefree Experience, Jim Johnston,
    WWE The Music Vol. 8, 2008), per Genius and WWE.com. Links only, no Spotify
    id, because no track id was verified.
  * No win-loss total: none verified. record.total is the honest row count.
  * No rows for King of the Ring 2010 final or Supercard of Honor 2024: no exact
    date in an opened source. No row for Ultima Lucha Cuatro (Wikipedia marks it
    citation needed).
  * World-title count "4" is a stated rule (ECW on WWE's brand, AAA Mega, Impact
    World, Lucha Underground). WWE-only it is 1. Printed on the page.
  * Chris Benoit is mentioned once, in plain text, because his absence is how the
    2007 ECW title match came about. The generator never links him.
"""

ROWS = [
    # ---- WWE, first run (2002-2011). ECW-brand matches are WWE matches.
    dict(result="L", date="2004-06-07", promo="WWE",
         event="Raw", opponent="Eugene",
         stip="As Johnny Nitro, Eric Bischoff's assistant. The loss sent him back to OVW", title=""),
    dict(result="W", date="2005-04-21", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Eddie Guerrero & Rey Mysterio",
         stip="MNM, with Joey Mercury. Main-roster debut match; aired April 21, taped April 18",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2005-05-22", promo="WWE", type="tag",
         event="Judgment Day", opponent="Charlie Haas & Hardcore Holly",
         stip="MNM. Title retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2005-07-24", promo="WWE", type="tag",
         event="The Great American Bash", opponent="Legion of Doom",
         stip="MNM. First reign ends", title="WWE Tag Team Championship"),
    dict(result="W", date="2005-10-28", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Legion of Doom, The Mexicools, William Regal & Paul Burchill",
         stip="Four-way. Second reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2005-12-16", promo="WWE", type="tag",
         event="SmackDown", opponent="Rey Mysterio & Batista",
         stip="MNM. Two days before Armageddon", title="WWE Tag Team Championship"),
    dict(result="W", date="2005-12-30", promo="WWE", type="tag",
         event="SmackDown", opponent="Rey Mysterio & Batista",
         stip="MNM. Mark Henry helped; third reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2006-05-21", promo="WWE", type="tag", landmark=True,
         event="Judgment Day", opponent="Paul London & Brian Kendrick",
         stip="MNM. Nitro and Melina turned on Mercury after the match", title="WWE Tag Team Championship"),
    dict(result="W", date="2006-06-25", promo="WWE", type="tag", landmark=True,
         event="Vengeance", opponent="Shelton Benjamin & Carlito",
         stip="Triple threat. First singles title", title="WWE Intercontinental Championship"),
    dict(result="W", date="2006-09-17", promo="WWE",
         event="Unforgiven", opponent="Jeff Hardy",
         stip="Singles. Title retained", title="WWE Intercontinental Championship"),
    dict(result="L", date="2006-10-02", promo="WWE",
         event="Raw", opponent="Jeff Hardy",
         stip="Singles", title="WWE Intercontinental Championship"),
    dict(result="W", date="2006-11-06", promo="WWE",
         event="Raw", opponent="Jeff Hardy",
         stip="Singles. Second reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2006-11-13", promo="WWE",
         event="Raw", opponent="Jeff Hardy",
         stip="Singles. Lost it back a week later", title="WWE Intercontinental Championship"),
    dict(result="L", date="2006-12-03", promo="WWE", type="tag",
         event="December to Dismember", opponent="The Hardy Boyz",
         stip="MNM reunited to answer the Hardys' open challenge", title=""),
    dict(result="L", date="2006-12-17", promo="WWE", type="tag",
         event="Armageddon", opponent="The Hardy Boyz, Paul London & Brian Kendrick, William Regal & Dave Taylor",
         stip="Four-way ladder match, MNM", title="WWE Tag Team Championship"),
    dict(result="L", date="2007-01-07", promo="WWE",
         event="New Year's Revolution", opponent="Jeff Hardy",
         stip="Steel cage", title="WWE Intercontinental Championship"),
    dict(result="L", date="2007-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Hardy Boyz",
         stip="MNM", title=""),
    dict(result="L", date="2007-02-18", promo="WWE", type="tag",
         event="No Way Out", opponent="The Hardy Boyz",
         stip="MNM. Ended the feud; Mercury was released in March", title=""),
    dict(result="W", date="2007-06-19", promo="WWE",
         event="ECW", opponent="Nunzio",
         stip="Singles. Debut on WWE's ECW brand after the draft", title=""),
    dict(result="W", date="2007-06-24", promo="WWE", landmark=True,
         event="Vengeance: Night of Champions", opponent="CM Punk",
         stip="For the vacant title. Renamed John Morrison weeks later", title="ECW World Championship"),
    dict(result="W", date="2007-07-22", promo="WWE",
         event="The Great American Bash", opponent="CM Punk",
         stip="Singles. Title retained", title="ECW World Championship"),
    dict(result="W", date="2007-08-26", promo="WWE",
         event="SummerSlam", opponent="CM Punk",
         stip="Singles. Title retained", title="ECW World Championship"),
    dict(result="L", date="2007-09-04", promo="WWE",
         event="ECW", opponent="CM Punk",
         stip="Singles. Ended a 69-day reign; aired September 4, taped September 1",
         title="ECW World Championship"),
    dict(result="W", date="2007-11-16", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Matt Hardy & MVP",
         stip="With The Miz. Fourth WWE Tag Team title; held 250 days", title="WWE Tag Team Championship"),
    dict(result="L", date="2007-11-18", promo="WWE", type="tag",
         event="Survivor Series", opponent="CM Punk & The Miz",
         stip="Triple threat. Punk retained", title="ECW World Championship"),
    dict(result="L", date="2008-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Rumble field",
         stip="Eliminated by Kane", title=""),
    dict(result="L", date="2008-03-30", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XXIV", opponent="The Money in the Bank field",
         stip="Ladder match won by CM Punk. Moonsault to the floor while holding a ladder",
         title="Money in the Bank contract"),
    dict(result="W", date="2008-05-18", promo="WWE", type="tag",
         event="Judgment Day", opponent="Kane & CM Punk",
         stip="With The Miz. Title retained", title="WWE Tag Team Championship"),
    dict(result="W", date="2008-06-29", promo="WWE", type="tag",
         event="Night of Champions", opponent="Finlay & Hornswoggle",
         stip="With The Miz. Title retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2008-07-20", promo="WWE", type="tag",
         event="The Great American Bash", opponent="Curt Hawkins & Zack Ryder, Jesse & Festus, Finlay & Hornswoggle",
         stip="Fatal four-way. Hawkins pinned Jesse; neither Morrison nor Miz was pinned",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2008-12-13", promo="WWE", type="tag", landmark=True,
         event="Live event, Hamilton, Ontario", opponent="CM Punk & Kofi Kingston",
         stip="With The Miz. Won off television, five days after two Slammys",
         title="World Tag Team Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="The Colons",
         stip="Lumberjack unification match, with The Miz", title="World Tag Team Championship"),
    dict(result="W", date="2009-05-17", promo="WWE",
         event="Judgment Day", opponent="Shelton Benjamin",
         stip="Singles. Weeks after his first face turn", title=""),
    dict(result="W", date="2009-09-04", promo="WWE", landmark=True,
         event="SmackDown", opponent="Rey Mysterio",
         stip="Singles. Third reign; aired September 4, taped September 1",
         title="WWE Intercontinental Championship"),
    dict(result="W", date="2009-10-04", promo="WWE",
         event="Hell in a Cell", opponent="Dolph Ziggler",
         stip="Singles. Title retained", title="WWE Intercontinental Championship"),
    dict(result="L", date="2009-10-25", promo="WWE",
         event="Bragging Rights", opponent="The Miz",
         stip="Champion vs. champion, interbrand", title=""),
    dict(result="L", date="2009-11-22", promo="WWE", type="tag",
         event="Survivor Series", opponent="Team Miz",
         stip="Elimination tag. Morrison and Miz captained the teams", title=""),
    dict(result="L", date="2009-12-13", promo="WWE",
         event="TLC: Tables, Ladders & Chairs", opponent="Drew McIntyre",
         stip="Singles. Ended a 103-day reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2010-02-21", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The Chamber field",
         stip="Eliminated by The Undertaker", title="World Heavyweight Championship"),
    dict(result="L", date="2010-03-28", promo="WWE", type="tag",
         event="WrestleMania XXVI", opponent="Big Show & The Miz",
         stip="With R-Truth, against ShoMiz", title="Unified WWE Tag Team Championship"),
    dict(result="W", date="2010-08-15", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="The Nexus",
         stip="Seven-on-seven elimination main event, Team WWE with John Cena, Edge, Chris Jericho, Bret Hart, R-Truth and Daniel Bryan",
         title=""),
    dict(result="W", date="2010-11-21", promo="WWE",
         event="Survivor Series", opponent="Sheamus",
         stip="Singles", title=""),
    dict(result="W", date="2010-12-19", promo="WWE", landmark=True,
         event="TLC: Tables, Ladders & Chairs", opponent="Sheamus",
         stip="Ladder match for a WWE Championship shot", title=""),
    dict(result="L", date="2011-01-03", promo="WWE",
         event="Raw", opponent="The Miz",
         stip="Falls count anywhere", title="WWE Championship"),
    dict(result="L", date="2011-01-30", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The Rumble field",
         stip="The barricade leap that critics called the spot of the decade", title=""),
    dict(result="L", date="2011-02-20", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The Chamber field",
         stip="Crossbody off the top of the cage on Sheamus; eliminated by CM Punk", title=""),
    dict(result="W", date="2011-04-03", promo="WWE", type="tag",
         event="WrestleMania XXVII", opponent="Dolph Ziggler & LayCool",
         stip="Six-person mixed tag, with Trish Stratus and Snooki", title=""),
    dict(result="L", date="2011-05-01", promo="WWE", type="tag",
         event="Extreme Rules", opponent="The Miz & John Cena",
         stip="Triple threat steel cage; R-Truth interfered; Cena won", title="WWE Championship"),
    dict(result="W", date="2011-08-14", promo="WWE", type="tag",
         event="SummerSlam", opponent="R-Truth, Alberto Del Rio & The Miz",
         stip="Six-man, with Kofi Kingston and Rey Mysterio", title=""),
    dict(result="W", date="2011-08-15", promo="WWE",
         event="Raw", opponent="R-Truth",
         stip="Falls count anywhere. Ended the feud", title=""),
    dict(result="L", date="2011-09-18", promo="WWE", type="tag",
         event="Night of Champions", opponent="Dolph Ziggler, Alex Riley & Jack Swagger",
         stip="Fatal four-way. Ziggler retained", title="WWE United States Championship"),
    dict(result="L", date="2011-10-02", promo="WWE",
         event="Hell in a Cell", opponent="Cody Rhodes",
         stip="Singles", title="WWE Intercontinental Championship"),
    dict(result="L", date="2011-11-20", promo="WWE",
         event="Survivor Series", opponent="Dolph Ziggler",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2011-11-28", promo="WWE", landmark=True,
         event="Raw SuperShow", opponent="The Miz",
         stip="Falls count anywhere. Skull Crushing Finale on the stage; last match of the first run",
         title=""),
    # ---- Independents, Lucha Underground, AAA, Impact (2012-2019)
    dict(result="W", date="2012-02-04", promo="IND", landmark=True,
         event="WWFX Champions Showcase, Manila", opponent="Shelton Benjamin",
         stip="First match after WWE", title="WWFX Heavyweight Championship"),
    dict(result="W", date="2013-04-05", promo="IND",
         event="Pro Wrestling Syndicate", opponent="Jushin Thunder Liger",
         stip="International Dream Match, WrestleMania weekend", title=""),
    dict(result="W", date="2013-06-21", promo="IND",
         event="FWE Welcome to the Rumble II", opponent="Carlito",
         stip="Singles", title="FWE Heavyweight Championship"),
    dict(result="W", date="2014-10-29", promo="LU", landmark=True,
         event="Lucha Underground, episode 1", opponent="Prince Puma",
         stip="As Johnny Mundo. Main event of the debut episode", title=""),
    dict(result="L", date="2015-01-07", promo="LU", type="tag",
         event="Lucha Underground", opponent="The Aztec Warfare field",
         stip="20-man Aztec Warfare. Entered second, last eliminated by Prince Puma",
         title="Lucha Underground Championship"),
    dict(result="W", date="2015-03-11", promo="LU",
         event="Lucha Underground", opponent="King Cuerno",
         stip="Steel cage", title=""),
    dict(result="W", date="2015-08-05", promo="LU",
         event="Ultima Lucha", opponent="Alberto El Patron",
         stip="Singles. Melina interfered", title=""),
    dict(result="L", date="2015-10-04", promo="AAA",
         event="Heroes Inmortales IX", opponent="Alberto El Patron",
         stip="Lost by disqualification", title="AAA Mega Championship"),
    dict(result="W", date="2016-05-25", promo="LU", type="tag", landmark=True,
         event="Lucha Underground", opponent="Rey Mysterio Jr., Prince Puma & Dragon Azteca Jr.",
         stip="Trios, with P. J. Black and Jack Evans. First LU title; aired May 25",
         title="Lucha Underground Trios Championship"),
    dict(result="W", date="2016-08-28", promo="AAA", landmark=True,
         event="Triplemania XXIV", opponent="Pentagon Jr.",
         stip="Singles. First non-Mexican holder", title="AAA Latin American Championship"),
    dict(result="W", date="2016-11-23", promo="LU", landmark=True,
         event="Lucha Underground", opponent="Sexy Star",
         stip="Gift of the Gods cash-in. Second LU Triple Crown; aired November 23",
         title="Lucha Underground Championship"),
    dict(result="W", date="2017-01-28", promo="IND", type="tag",
         event="5 Star Wrestling", opponent="Moose, Drew Galloway & Rey Mysterio",
         stip="One-night tournament. Inaugural champion", title="5 Star Wrestling Championship"),
    dict(result="W", date="2017-03-19", promo="AAA", type="tag", landmark=True,
         event="Rey de Reyes", opponent="El Texano Jr. & El Hijo del Fantasma",
         stip="Three-way. Kept the Latin American title and took the other two: AAA's first triple champion",
         title="AAA Mega Championship"),
    dict(result="W", date="2017-08-26", promo="AAA", type="tag",
         event="Triplemania XXV", opponent="El Hijo del Fantasma & El Texano Jr.",
         stip="Tables, Ladders and Chairs. All three titles retained", title="AAA Mega Championship"),
    dict(result="L", date="2017-11-05", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Eli Drake",
         stip="As Johnny Impact. Main event; Alberto El Patron interfered", title="Impact Global Championship"),
    dict(result="L", date="2018-01-26", promo="AAA",
         event="Guerra de Titanes", opponent="Rey Wagner",
         stip="Singles. Ended a reign of about 314 days", title="AAA Mega Championship"),
    dict(result="W", date="2018-07-22", promo="TNA", type="tag",
         event="Slammiversary XVI", opponent="Fenix, Taiji Ishimori & Petey Williams",
         stip="Four-way. Return after filming Survivor", title=""),
    dict(result="W", date="2018-10-14", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Austin Aries",
         stip="Main event, after a worked-shoot buildup", title="Impact World Championship"),
    dict(result="W", date="2019-01-06", promo="TNA",
         event="Homecoming", opponent="Brian Cage",
         stip="Singles. Title retained", title="Impact World Championship"),
    dict(result="L", date="2019-04-28", promo="TNA", landmark=True,
         event="Rebellion", opponent="Brian Cage",
         stip="Lance Storm refereed. Ended a 196-day reign", title="Impact World Championship"),
    dict(result="L", date="2019-07-07", promo="TNA",
         event="Slammiversary XVII", opponent="Rich Swann",
         stip="Singles. Last Impact match", title="Impact X Division Championship"),
    # ---- WWE return (2020-2021)
    dict(result="L", date="2020-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Rumble field",
         stip="Entrant 5, eliminated by Brock Lesnar", title=""),
    dict(result="W", date="2020-02-27", promo="WWE", type="tag", landmark=True,
         event="Super ShowDown, Riyadh", opponent="The New Day",
         stip="With The Miz. Sixth WWE tag reign", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2020-03-08", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The New Day, The Usos, Heavy Machinery, Lucha House Party, Dolph Ziggler & Robert Roode",
         stip="Tag team Elimination Chamber, with The Miz. Title retained",
         title="SmackDown Tag Team Championship"),
    dict(result="W", date="2020-04-04", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 36 Night 1", opponent="Kofi Kingston & Jimmy Uso",
         stip="Triple threat ladder match. Defended alone with The Miz out ill",
         title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-05-10", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The New Day, Lucha House Party & The Forgotten Sons",
         stip="Fatal four-way tag, with The Miz", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-06-14", promo="WWE", type="tag",
         event="Backlash", opponent="Braun Strowman",
         stip="Two-on-one handicap, with The Miz", title="WWE Universal Championship"),
    dict(result="W", date="2021-02-21", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Ricochet, Elias & Mustafa Ali",
         stip="Fatal four-way for a spot in the US title match", title=""),
    dict(result="L", date="2021-02-21", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Riddle & Bobby Lashley",
         stip="Triple threat later the same night. Riddle won", title="WWE United States Championship"),
    dict(result="L", date="2021-04-10", promo="WWE", type="tag",
         event="WrestleMania 37 Night 1", opponent="Bad Bunny & Damian Priest",
         stip="With The Miz", title=""),
    dict(result="W", date="2021-06-21", promo="WWE",
         event="Raw", opponent="Randy Orton",
         stip="Money in the Bank qualifier", title=""),
    dict(result="L", date="2021-07-18", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The ladder match field",
         stip="Eight-man ladder match won by Big E", title="Money in the Bank contract"),
    # ---- AAA return, MLW, AEW/ROH, CMLL (2022-present)
    dict(result="L", date="2022-02-19", promo="AAA",
         event="Rey de Reyes", opponent="El Hijo del Vikingo",
         stip="As Johnny Superstar", title="AAA Mega Championship"),
    dict(result="L", date="2022-05-18", promo="AEW", landmark=True,
         event="Dynamite", opponent="Samoa Joe",
         stip="As Johnny Elite, the Owen Hart Cup Joker. AEW debut", title="Owen Hart Cup"),
    dict(result="L", date="2022-06-01", promo="AEW",
         event="Dynamite", opponent="Miro",
         stip="Open contract challenge", title=""),
    dict(result="W", date="2023-01-07", promo="IND",
         event="MLW Blood and Thunder", opponent="Davey Richards",
         stip="Singles", title="MLW National Openweight Championship"),
    dict(result="L", date="2023-04-06", promo="IND",
         event="MLW War Chamber", opponent="Jacob Fatu",
         stip="Singles. Ended an 89-day reign", title="MLW National Openweight Championship"),
    dict(result="W", date="2023-06-30", promo="AEW", type="tag",
         event="Rampage", opponent="Matt Hardy & Isiah Kassidy",
         stip="As Johnny TV, with QT Marshall. First QTV match", title=""),
    dict(result="L", date="2023-08-11", promo="AEW",
         event="Rampage", opponent="Orange Cassidy",
         stip="Singles", title="AEW International Championship"),
    dict(result="W", date="2024-02-29", promo="ROH",
         event="Ring of Honor Wrestling", opponent="Dalton Castle",
         stip="For custody of The Boys", title=""),
    dict(result="L", date="2024-07-26", promo="ROH", type="tag",
         event="Death Before Dishonor", opponent="Survival of the Fittest field",
         stip="Final three; eliminated by Brian Cage", title="ROH World Television Championship"),
    dict(result="L", date="2025-03-09", promo="AEW", type="tag",
         event="Revolution pre-show", opponent="Big Boom! A.J., Orange Cassidy & Mark Briscoe",
         stip="Trios, with MxM Collection", title=""),
    dict(result="W", date="2026-01-30", promo="CMLL", type="tag",
         event="CMLL, Arena Mexico", opponent="Soberano Jr. & Los Hermanos Chavez",
         stip="As Johnny Consejo, MxM TV trios. CMLL debut", title=""),
    dict(result="L", date="2026-02-27", promo="CMLL", landmark=True,
         event="Viernes Espectacular", opponent="Angel de Oro",
         stip="Hair vs. hair, 25:03. His head was shaved", title=""),
    dict(result="L", date="2026-03-28", promo="AEW",
         event="Collision", opponent="Myron Reed",
         stip="Singles, 4:00", title=""),
    dict(result="L", date="2026-05-02", promo="AEW", type="tag",
         event="Collision, Peoria", opponent="The Conglomeration",
         stip="MxM TV trios against Kyle O'Reilly, Orange Cassidy and Roderick Strong", title=""),
    dict(result="W", date="2026-07-25", promo="IND",
         event="Mystery Wrestling #27, Montreal", opponent="London Lightning",
         stip="As Johnny Mystery", title="Mystery Wrestling World Championship"),
    dict(result="W", date="2026-09-23", promo="IND", type="tag", landmark=True,
         event="PWR Kranti, New Delhi", opponent="Jora Johl, Big Damo & Dijak",
         stip="As Johnny Bollywood. Four-way, no disqualification, after beating Mansoor earlier that night. Inaugural champion",
         title="PWR World Heavyweight Championship"),
    dict(result="W", date="2026-09-28", promo="ROH", type="tag",
         event="ROH on HonorClub #187", opponent="Griff Garrison & Soloroto",
         stip="MxM TV, with Mansoor and Mason Madden", title=""),
    dict(result="L", date="2026-10-11", promo="IND",
         event="Mystery Wrestling", opponent="Cool Ref",
         stip="Sasquatch refereed. Ended a 78-day reign", title="Mystery Wrestling World Championship"),
    dict(result="W", date="2026-11-03", promo="ROH",
         event="ROH on HonorClub taping, Jacksonville", opponent="Saieve Al Sabah",
         stip="Singles. Most recent documented match", title=""),
]

DATA = dict(
    slug="john-morrison",
    name="John Morrison",
    realname="John Randall Hennigan",
    epithet="The Prince of Parkour",
    hook="Record, Titles & Ring Names",
    art="john-morrison",

    meta_desc=("John Morrison (Johnny Nitro, Johnny Mundo, Johnny Impact, Johnny TV): Tough Enough "
               "III winner, MNM, ECW Champion, three-time Intercontinental Champion, six WWE tag "
               "reigns, AAA's first triple champion and Impact World Champion. Sourced record."),
    og_desc=("Tough Enough III to MNM, the ECW title, the Miz team, Lucha Underground, the AAA "
             "triple crown, Impact gold and AEW as Johnny TV."),
    tw_desc="John Morrison: ECW, IC x3, six WWE tag reigns, AAA, LU and Impact gold. The sourced record.",
    x_url="https://x.com/therealmorrison",
    ig_url="https://www.instagram.com/johnhennigan",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2002",
    height_imp="6&#8242;0&#8243;",
    weight_lb="215",
    world_titles="4",
    vitals_tagline="The Prince of Parkour",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/john-morrison"),
        dict(ic="CM", title="Cagematch Profile", sub="Matches and title reigns", tag="Read",
             href="https://www.cagematch.net/?id=2&nr=1099"),
        dict(ic="2K", title="WWE 2K22", sub="Playable as John Morrison", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Tough Enough III &middot; MNM &middot; ECW Champion &middot; Johnny Mundo &middot; AAA triple champion &middot; Impact World Champion",
    hero_tag="Los Angeles, California &middot; <em>WWE 2002&ndash;2011 and 2019&ndash;2021, Lucha "
             "Underground, AAA, Impact, AEW and ROH 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW and ROH, as Johnny TV",
    now_tail=(" &middot; in MxM TV with Taya Valkyrie; inaugural PWR World Heavyweight Champion "
              "since September 23, 2026; most recently beat Saieve Al Sabah at an ROH taping on "
              "November 3, 2026"),
    hstats=[
        dict(value="4", x=True,  label="World Titles"),
        dict(value="3", x=True,  label="Intercontinental Titles"),
        dict(value="6", x=True,  label="WWE Tag Title Reigns"),
        dict(value="34", x=False, label="Ring Names, as Announced"),
    ],
    ghost_link="From a Tough Enough contract to champion in five promotions",
    vlabel="Est. 2002 &middot; Los Angeles, California",
    mono="JM",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>John Morrison</b> is John Hennigan, a UC Davis film and geology graduate from the "
        "Palos Verdes Peninsula who won Tough Enough III with Matt Cappotelli. WWE sent him to "
        "Ohio Valley Wrestling. There he became Johnny Nitro, and Melina and Joey Mercury joined "
        "him as MNM. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">match on SmackDown, April 21, 2005: MNM beat Eddie Guerrero and Rey Mysterio for the tag titles</span></span>'
        "In their first SmackDown match, aired April 21, 2005, MNM beat Eddie Guerrero and Rey "
        "Mysterio for the WWE Tag Team Championship. They held it three times before Nitro and "
        "Melina turned on Mercury at Judgment Day 2006.",

        "The singles run moved quickly. He won the Intercontinental title from Shelton Benjamin at "
        "Vengeance 2006 and traded it twice with Jeff Hardy that fall. On June 24, 2007 he beat CM "
        "Punk for the vacant ECW World Championship at Vengeance: Night of Champions. Chris Benoit "
        "had been scheduled for that match and did not appear. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">69</span>'
        '<span class="pull-cap">days as ECW Champion, June 24 to September 2007, three wins over CM Punk on the way</span></span>'
        "Weeks later WWE renamed him John Morrison, after the Doors singer he resembles. Punk took "
        "the title back after 69 days.",

        "One point needs care. That ECW title belonged to WWE's ECW brand, which ran from 2006 to "
        "2010. It was not the championship of the original Extreme Championship Wrestling, which "
        "closed in 2001, and Morrison never worked there. This page counts four world titles: that "
        "ECW title, the Lucha Underground Championship, the AAA Mega Championship and the Impact "
        "World Championship. Count only WWE's own world titles and the number is one.",

        "With The Miz he won the WWE Tag Team Championship on November 16, 2007 and held it 250 "
        "days. They added the World Tag Team Championship at a house show in Hamilton, Ontario, "
        "co-wrote The Dirt Sheet for WWE.com, and won two Slammys in December 2008. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2011</span>'
        '<span class="pull-cap">Royal Rumble: the barricade leap critics called the spot of the decade</span></span>'
        "A third Intercontinental title followed in 2009, then a SummerSlam 2010 main-event win "
        "over The Nexus and the 2011 Royal Rumble leap from the apron to the barricade. WWE "
        "acknowledged the end of his contract on November 29, 2011, the day after he lost a falls "
        "count anywhere match to Miz on Raw.",

        "Outside WWE he changed his name to fit each company. As Johnny Mundo he main-evented the "
        "first Lucha Underground episode in 2014 and became its second Triple Crown Champion. In "
        "AAA he beat Pentagon Jr. for the Latin American title at Triplemania XXIV, then added the "
        "Mega and Cruiserweight titles at Rey de Reyes 2017, the promotion's first triple champion. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">196</span>'
        '<span class="pull-cap">days as Impact World Champion, October 14, 2018 to April 28, 2019</span></span>'
        "As Johnny Impact he beat Austin Aries for the Impact World Championship at Bound for Glory "
        "2018 and held it 196 days. He also finished 12th on Survivor: David vs. Goliath.",

        "He returned to WWE on January 3, 2020, reunited with The Miz, and won the SmackDown Tag "
        "Team Championship from The New Day. At WrestleMania 36 he defended it alone in a ladder "
        "match and kept it. WWE released him in budget cuts on November 18, 2021. He debuted in "
        "AEW as Johnny Elite in May 2022 and came back as Johnny TV in 2023. As of November 9, "
        "2026 he works AEW and ROH in MxM TV with his wife, Taya Valkyrie, and holds the inaugural "
        "PWR World Heavyweight Championship, won in New Delhi in September 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "LU", "AAA", "TNA", "AEW", "ROH", "CMLL", "IND"],
        promo_labels={"WWE": "WWE", "LU": "Lucha Underground", "AAA": "AAA",
                      "TNA": "Impact", "AEW": "AEW", "ROH": "ROH", "CMLL": "CMLL",
                      "IND": "Independents"},
        stats=[
            ("3&times;", "Intercontinental titles"),
            ("6&times;", "WWE tag reigns"),
            ("1&times;", "ECW title (WWE brand)"),
            ("1&times;", "Impact World title"),
            ("3",        "AAA titles at once"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from a 2004 Raw loss as Johnny Nitro "
              "to an ROH taping win on November 3, 2026. It is a documented subset, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. "
              "Dates are air dates where shows were taped, which is why a few differ by days from "
              "Cagematch. ECW-brand matches from 2007 are filed under WWE, and Impact is filed "
              "under TNA. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches his reputation rests on. No Dave Meltzer or Cagematch rating was "
                    "verified for these, so none is shown. The dash means no verified rating."),
    signature=[
        dict(rating="&mdash;", event="WrestleMania XXIV", opponent="The Money in the Bank field",
             stip="The moonsault to the floor while holding a ladder"),
        dict(rating="&mdash;", event="Royal Rumble 2011", opponent="The Rumble field",
             stip="Knocked off the apron, he leapt to the barricade and back without touching the floor"),
        dict(rating="&mdash;", event="Rey de Reyes 2017", opponent="El Texano Jr. & El Hijo del Fantasma",
             stip="Three titles in one three-way: AAA's first triple champion"),
        dict(rating="&mdash;", event="Bound for Glory 2018", opponent="Austin Aries",
             stip="The Impact World title win after a worked-shoot buildup"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4",   "World titles (rule below)"),
            ("6",   "WWE tag reigns"),
            ("399", "Longest reign (days, AAA Latin American)"),
            ("5",   "Major promotions with gold"),
        ],
        lead=("Gold in WWE, Lucha Underground, AAA, Impact and MLW, plus a long list of independent "
              "belts. The world-title count depends on one rule, stated in the ECW row."),
        rows=[
            dict(ic="E", name="ECW World Championship (WWE's ECW brand)", count="1",
                 sub="June 24, 2007, beat CM Punk for the vacant title at Vengeance: Night of "
                     "Champions &middot; retained against Punk at The Great American Bash and "
                     "SummerSlam &middot; lost to Punk on ECW, aired September 4 &middot; <b>69 "
                     "days</b>. WWE's 2006&ndash;2010 belt, not the original promotion's title. "
                     'See the <a href="/titles/ecw-world-championship/">ECW World Heavyweight '
                     "Championship</a> page. This page counts it, LU, AAA Mega and Impact World as "
                     "his four world titles; WWE-only, he has one"),
            dict(ic="TW", name="Impact World Championship", count="1",
                 sub="October 14, 2018, beat Austin Aries at Bound for Glory &middot; lost to Brian "
                     "Cage at Rebellion, April 28, 2019 &middot; <b>196 days</b>. The lineage "
                     'continues as the <a href="/titles/tna-world-championship/">TNA World '
                     "Championship</a>"),
            dict(ic="A", name="AAA Mega Championship", count="1",
                 sub="March 19, 2017, Rey de Reyes, three-way over El Texano Jr. and El Hijo del "
                     "Fantasma &middot; lost to Rey Wagner at Guerra de Titanes, January 26, 2018 "
                     "&middot; 314 days by Wikipedia's count, 313 by Cagematch's"),
            dict(ic="LU", name="Lucha Underground Championship", count="1",
                 sub="Aired November 23, 2016, cashed in the Gift of the Gods title on Sexy Star "
                     "&middot; lost to Prince Puma at Ultima Lucha Tres in a title vs. career match "
                     "&middot; the second Lucha Underground Triple Crown Champion"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="3",
                 sub="June 25, 2006, Vengeance, over Shelton Benjamin and Carlito &middot; November "
                     "6, 2006, from Jeff Hardy, lost back a week later &middot; September 4, 2009, "
                     "from Rey Mysterio, lost to Drew McIntyre at TLC after 103 days"),
            dict(ic="TT", name="WWE Tag Team Championship", count="4",
                 sub="Three as MNM with Joey Mercury, April 2005 to May 2006 &middot; one with The "
                     "Miz, November 16, 2007 to July 20, 2008, <b>250 days</b>"),
            dict(ic="WT", name="World Tag Team Championship", count="1",
                 sub="With The Miz &middot; December 13, 2008, house show in Hamilton, Ontario, "
                     "from CM Punk and Kofi Kingston &middot; lost to The Colons at WrestleMania 25"),
            dict(ic="SD", name="WWE SmackDown Tag Team Championship", count="1",
                 sub="With The Miz &middot; February 27, 2020, Super ShowDown, from The New Day "
                     "&middot; held alone at WrestleMania 36 &middot; lost April 17, 2020 when Miz "
                     "defended alone &middot; 50 days"),
            dict(ic="LA", name="AAA Latin American Championship", count="1",
                 sub="August 28, 2016, Triplemania XXIV, beat Pentagon Jr.; first non-Mexican "
                     "holder &middot; lost October 1, 2017 &middot; <b>399 days</b>"),
            dict(ic="CW", name="AAA World Cruiserweight Championship", count="1",
                 sub="March 19, 2017 to October 1, 2017 &middot; 196 days"),
            dict(ic="LT", name="Lucha Underground Trios and Gift of the Gods Championships", count="2",
                 sub="Trios with P. J. Black and Jack Evans as Worldwide Underground, aired May 25, "
                     "2016 &middot; Gift of the Gods from Sexy Star, aired October 26, 2016"),
            dict(ic="M", name="MLW National Openweight Championship", count="1",
                 sub="January 7, 2023, beat Davey Richards &middot; lost to Jacob Fatu at War "
                     "Chamber, April 6, 2023 &middot; 89 days"),
            dict(ic="P", name="PWR World Heavyweight Championship", count="1",
                 sub="As Johnny Bollywood &middot; September 23, 2026, inaugural champion at PWR "
                     "Kranti in New Delhi &middot; current as of November 9, 2026"),
            dict(ic="&#9733;", name="Tournaments and awards", count="",
                 sub="Tough Enough III co-winner &middot; 2016 Lucha Libre World Cup with Chavo "
                     "Guerrero Jr. and Brian Cage &middot; two 2008 Slammys with The Miz &middot; PWI "
                     "Tag Team of the Year 2005 with Joey Mercury &middot; Wrestling Observer Tag "
                     "Team of the Year 2008 with The Miz &middot; PWI Most Improved 2009"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups, two of them built around a tag team.",
        cards=[
            dict(era="OVW and WWE &middot; 2004&ndash;2007",
                 name="MNM",
                 members="Johnny Nitro, Joey Mercury, Melina",
                 desc="Formed in OVW, where they held the Southern tag titles. On SmackDown they won "
                      "the WWE Tag Team Championship in their first match and held it three times. "
                      "PWI named them Tag Team of the Year for 2005. The group ended when Mercury "
                      "was released in March 2007."),
            dict(era="WWE &middot; 2007&ndash;2009, 2020&ndash;2021",
                 name="John Morrison and The Miz",
                 members="John Morrison, The Miz",
                 desc="Rivals who became partners in November 2007. They won the WWE and World tag "
                      "titles, made The Dirt Sheet and were the Observer's 2008 Tag Team of the "
                      "Year. Reunited in 2020 for the SmackDown tag titles. Miz turned on him on "
                      "August 23, 2021."),
            dict(era="Lucha Underground &middot; 2016",
                 name="Worldwide Underground",
                 members="Johnny Mundo, P. J. Black, Jack Evans, Taya",
                 desc="Mundo took the injured Fenix's place and won the Lucha Underground Trios "
                      "Championship with Black and Evans. Taya, now his wife, was his valet."),
            dict(era="AEW, ROH and CMLL &middot; 2024&ndash;present",
                 name="MxM TV",
                 members="Johnny TV, Mansoor, Mason Madden, Taya Valkyrie",
                 desc="Johnny TV allied with MxM Collection on Collision in November 2024, and Taya "
                      "joined to make MxM TV. The group debuted in CMLL in January 2026. Before it, "
                      "he was part of QT Marshall's QTV in 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Wikipedia lists more than twenty ring names, almost all of them Johnny plus the promotion.",
        cards=[
            dict(mono="JN", era="WWE &middot; 2004&ndash;2007", name="Johnny Nitro",
                 desc="Briefly Johnny Blaze and Johnny Spade first. The name nodded to WCW Monday "
                      "Nitro, Eric Bischoff's old show. MNM, two Intercontinental titles and the ECW "
                      "title came under it."),
            dict(mono="JM", era="WWE &middot; 2007&ndash;2011, 2020&ndash;2021", name="John Morrison",
                 desc="The Jim Morrison rock-star act: Moonlight Drive, Starship Pain and parkour. In "
                      "2020 he added comedy and called himself Johnny Drip Drip."),
            dict(mono="MU", era="Lucha Underground and AAA &middot; 2014&ndash;2018", name="Johnny Mundo",
                 desc="The arrogant star of Lucha Underground and an anti-Mexico heel in AAA. He coined "
                      "Slamtown here and later called himself its mayor."),
            dict(mono="JI", era="Impact &middot; 2017&ndash;2019", name="Johnny Impact",
                 desc="Revealed at Destination X in August 2017. Impact World Champion in 2018."),
            dict(mono="TV", era="AEW and ROH &middot; 2022&ndash;present", name="Johnny Elite, then Johnny TV",
                 desc="Johnny Elite for the 2022 Owen Hart Cup, Johnny TV from 2023. Elsewhere he "
                      "has been Johnny Superstar and Johnny Caballero (AAA), Johnny Fusion (MLW), "
                      "Johnny Consejo (CMLL), Johnny Mystery and Johnny Bollywood."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Tough Enough, MNM, ECW, the Miz team, five years in Mexico and Lucha Underground, and AEW.",
        rows=[
            dict(year="2002", title="Tough Enough III",
                 desc="Graduates from UC Davis, trains at Supreme Pro Wrestling, debuts June 19 and "
                      "co-wins Tough Enough III with Matt Cappotelli."),
            dict(year="2004", title="Johnny Nitro",
                 desc="Debuts on Raw March 1 as Eric Bischoff's assistant. Back in OVW, Melina and "
                      "Joey Mercury join him as MNM."),
            dict(year="2005", title="Three tag titles in a year",
                 desc="MNM wins the WWE Tag Team Championship in its first SmackDown match, aired "
                      "April 21, and regains it twice by December 30."),
            dict(year="2006", title="Intercontinental Champion",
                 desc="MNM splits at Judgment Day on May 21. He wins the IC title at Vengeance on "
                      "June 25 and trades it with Jeff Hardy."),
            dict(year="2007", title="ECW Champion, renamed",
                 desc="Wins the vacant ECW title from CM Punk on June 24, becomes John Morrison, and "
                      "teams with The Miz from November 16."),
            dict(year="2008", title="WrestleMania ladder and two belts",
                 desc="The Money in the Bank moonsault at WrestleMania XXIV, two Slammys, and the "
                      "World tag titles on December 13."),
            dict(year="2009", title="Face turn, third IC title",
                 desc="Drafted to SmackDown, turns face on May 1 and beats Rey Mysterio for the IC "
                      "title on September 4."),
            dict(year="2010", title="SummerSlam main event",
                 desc="Wins the seven-on-seven against The Nexus on August 15, beats Sheamus twice, "
                      "and earns a WWE title shot."),
            dict(year="2011", title="The leap, then the exit",
                 desc="The Royal Rumble barricade spot, a WrestleMania XXVII win with Trish Stratus "
                      "and Snooki, neck surgery, and his contract ends November 29."),
            dict(year="2012&ndash;13", title="Independents",
                 desc="Wins the WWFX title in Manila over Shelton Benjamin, beats Jushin Thunder "
                      "Liger, and wins the FWE title."),
            dict(year="2014", title="Johnny Mundo",
                 desc="Main-events Lucha Underground's first episode on October 29."),
            dict(year="2016", title="LU Triple Crown, AAA gold",
                 desc="Wins the LU trios title, the World Cup and the AAA Latin American title, then "
                      "the Lucha Underground Championship."),
            dict(year="2017", title="AAA triple champion, Johnny Impact",
                 desc="Holds three AAA titles at once from March 19 and main-events Bound for Glory "
                      "in November."),
            dict(year="2018", title="Survivor and the Impact title",
                 desc="Marries Taya Valkyrie on June 1, finishes 12th on Survivor, and beats Austin "
                      "Aries for the Impact World title on October 14."),
            dict(year="2019", title="Back to WWE",
                 desc="Loses the Impact title April 28. PWInsider reports his WWE deal on September "
                      "26; WWE confirms it December 3."),
            dict(year="2020", title="SmackDown tag champion",
                 desc="Returns January 3 with The Miz, wins the tag titles February 27 and defends "
                      "them alone at WrestleMania 36."),
            dict(year="2021", title="Released",
                 desc="Loses at WrestleMania 37, reaches the Money in the Bank ladder, and is released "
                      "November 18."),
            dict(year="2022&ndash;23", title="Johnny Elite, Johnny TV",
                 desc="AEW debut May 18, 2022 in the Owen Hart Cup. MLW title in 2023, a boxing win, "
                      "and an AEW return in QTV on June 23, 2023."),
            dict(year="2024&ndash;25", title="ROH and MxM TV",
                 desc="Feuds with Dalton Castle in ROH, then forms MxM TV on Collision."),
            dict(year="2026", title="CMLL, India, still active",
                 desc="Loses his hair to Angel de Oro on February 27, wins the PWR title in New Delhi "
                      "on September 23, and beats Saieve Al Sabah at an ROH taping on November 3."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="The Miz",
                 desc="Partner twice and opponent in between. Miz beat him at Bragging Rights 2009, "
                      "in a WWE title match in January 2011 and in his last match of that run. Their "
                      "2021 split ended when Miz left for Dancing with the Stars."),
            dict(name="CM Punk",
                 desc="Morrison won the vacant ECW title from him and beat him twice more before Punk "
                      "took it back. Punk also won the WrestleMania XXIV ladder match and eliminated "
                      "Morrison from the 2011 Chamber."),
            dict(name="Jeff Hardy",
                 desc="They swapped the Intercontinental title twice in autumn 2006. Hardy won the "
                      "steel cage rematch at New Year's Revolution 2007, and MNM lost three times to "
                      "the Hardys that winter."),
            dict(name="Sheamus",
                 desc="Morrison beat him at Survivor Series 2010, lost the King of the Ring final to "
                      "him and then won their ladder match at TLC for a WWE title shot."),
            dict(name="R-Truth",
                 desc="Partner at WrestleMania XXVI, then the 2011 heel who cost Morrison the Extreme "
                      "Rules cage match. Morrison ended it with a falls count anywhere win."),
            dict(name="Shelton Benjamin",
                 desc="Morrison took the IC title from him in 2006, beat him at Judgment Day 2009, and "
                      "faced him in his first match after WWE, in Manila in 2012."),
            dict(name="Brian Cage",
                 desc="Lucha Underground foe and 2016 World Cup partner. Cage took the Impact World "
                      "title from him at Rebellion 2019."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Survivor, his own films, and two decades of video games.",
        rows=[
            dict(when="2008", title="The Dirt Sheet", kind="Web",
                 desc="WWE.com show he co-wrote with The Miz. It won the 2008 Slammy for Best "
                      "WWE.com Exclusive."),
            dict(when="2010", title="John Morrison: Rock Star", kind="DVD",
                 desc="WWE DVD released February 16, 2010."),
            dict(when="2013", title="20 Feet Below: The Darkness Descending", kind="Film",
                 desc="Acted with Danny Trejo and co-produced."),
            dict(when="2017", title="Boone: The Bounty Hunter", kind="Film",
                 desc="Starred, co-wrote and executive produced. He sold his house to pay for it."),
            dict(when="2018", title="Survivor: David vs. Goliath", kind="TV",
                 desc="Season 37. Finished 12th of 20 and was the second juror."),
            dict(when="2022", title="The Iron Sheik Massacre", kind="Film",
                 desc="Directorial debut, co-written with his wife. First screened November 5, 2022."),
            dict(when="2006&ndash;", title="WWE games", kind="Game",
                 desc="SmackDown vs. Raw 2007 and 2008 as Johnny Nitro, then SvR 2009 to WWE '12 and "
                      "WWE 2K22 as John Morrison."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3", "AAA titles held at once"),
            ("2nd", "LU Triple Crown Champion"),
            ("1&ndash;0", "Boxing record"),
        ],
        rows=[
            dict(name="Tag champions in his first SmackDown match",
                 sub="MNM beat Eddie Guerrero and Rey Mysterio, aired April 21, 2005."),
            dict(name="AAA's first triple champion",
                 sub="Mega, Latin American and Cruiserweight at once from March 19, 2017 to October 1, 2017."),
            dict(name="First non-Mexican AAA Latin American Champion",
                 sub="Beat Pentagon Jr. at Triplemania XXIV, August 28, 2016, and held it 399 days."),
            dict(name="Second Lucha Underground Triple Crown Champion",
                 sub="Trios, Gift of the Gods and the Lucha Underground Championship, all in 2016."),
            dict(name="Six WWE tag title reigns across three belts",
                 sub="Four WWE Tag Team, one World Tag Team, one SmackDown Tag Team."),
            dict(name="A 196-day Impact World title reign",
                 sub="Wikipedia reports it as the longest since Bobby Roode's 2011–12 reign."),
            dict(name="Won a boxing exhibition",
                 sub="TKO in round 3 of Harley Morenstein, Creator Clash 2, Tampa, April 15, 2023."),
        ],
        footnote="Sources for every row are in data/john-morrison.md.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/John_Morrison_(wrestler)"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/john-morrison"),
        dict(k="Cagematch", v="Profile and match list", href="https://www.cagematch.net/?id=2&nr=1099"),
        dict(k="Cagematch", v="Title reigns", href="https://www.cagematch.net/?id=2&nr=1099&page=11"),
        dict(k="Wikipedia", v="John Morrison and the Miz",
             href="https://en.wikipedia.org/wiki/John_Morrison_and_the_Miz"),
        dict(k="Fightful", v="Super ShowDown 2020: SmackDown tag title win",
             href="https://www.fightful.com/wrestling/john-morrison-miz-defeat-new-day-win-smackdown-tag-team-titles-wwe-super-showdown"),
        dict(k="Genius", v="Ain't No Make Believe, credits",
             href="https://genius.com/Stonefree-experience-aint-no-make-believe-john-morrison-lyrics"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/john-morrison.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is John Morrison still wrestling in 2026?",
            a="Yes. As of November 9, 2026 he is signed to AEW as <b>Johnny TV</b>, in MxM TV with "
              "Mansoor, Mason Madden and his wife Taya Valkyrie, and he also works ROH and the "
              "independents. He won the inaugural PWR World Heavyweight Championship in New Delhi on "
              "September 23, 2026. His most recent documented match was a win over Saieve Al Sabah at "
              "an ROH on HonorClub taping on <b>November 3, 2026</b>.",
            q_ld="Is John Morrison still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, John Morrison wrestles for AEW and Ring of Honor as "
                 "Johnny TV in the group MxM TV, works independent shows, and holds the inaugural PWR "
                 "World Heavyweight Championship, won in New Delhi on September 23, 2026. His most "
                 "recent documented match was a win over Saieve Al Sabah at an ROH taping on November "
                 "3, 2026."),
        dict(
            q="What is John Morrison's real name?",
            a="John Randall Hennigan, born October 3, 1979. He has wrestled under his real name too, "
              "and Wikipedia lists more than twenty ring names. Most are Johnny plus the promotion: "
              "Nitro, Mundo, Impact, Elite, TV, Consejo.",
            q_ld="What is John Morrison's real name?",
            a_ld="John Morrison's real name is John Randall Hennigan. He was born on October 3, 1979 "
                 "and has also wrestled as Johnny Nitro, Johnny Mundo, Johnny Impact, Johnny Elite and "
                 "Johnny TV, among many other names."),
        dict(
            q="Who won Tough Enough III?",
            a="John Hennigan and Matt Cappotelli were co-winners. Both got WWE developmental "
              "contracts and went to Ohio Valley Wrestling, where Hennigan later turned on Cappotelli "
              "and became Johnny Nitro. Melina Perez auditioned for the same season and was cut.",
            q_ld="Who won Tough Enough III?",
            a_ld="Tough Enough III was won jointly by John Hennigan, later known as John Morrison, and "
                 "Matt Cappotelli. Both received WWE developmental contracts and were assigned to "
                 "Ohio Valley Wrestling."),
        dict(
            q="Who was in MNM?",
            a="Johnny Nitro, Joey Mercury and Melina. The group formed in OVW and won the WWE Tag "
              "Team Championship in its first SmackDown match, aired April 21, 2005, beating Eddie "
              "Guerrero and Rey Mysterio. Nitro and Mercury held the titles three times. The group "
              "split at Judgment Day 2006 and ended for good when Mercury was released in March 2007.",
            q_ld="Who was in MNM?",
            a_ld="MNM was John Morrison (then Johnny Nitro), Joey Mercury and Melina. Nitro and Mercury "
                 "won the WWE Tag Team Championship three times between April 2005 and May 2006, "
                 "starting in their first SmackDown match against Eddie Guerrero and Rey Mysterio."),
        dict(
            q="Was John Morrison's ECW title the original ECW championship?",
            a="No. He won the ECW World Championship on June 24, 2007 on <b>WWE's ECW brand</b>, "
              "which WWE ran from 2006 to 2010. The original Extreme Championship Wrestling promotion "
              "closed in 2001, and he never worked there. He beat CM Punk for the vacant title and "
              "held it 69 days.",
            q_ld="Was John Morrison's ECW title the original ECW championship?",
            a_ld="No. John Morrison won the ECW World Championship on WWE's ECW brand on June 24, 2007, "
                 "beating CM Punk for the vacant title, and held it 69 days. The original ECW promotion "
                 "closed in 2001 and Morrison never worked for it."),
        dict(
            q="How many times was John Morrison Intercontinental Champion?",
            a="Three. He beat Shelton Benjamin and Carlito at Vengeance on June 25, 2006, won it back "
              "from Jeff Hardy on November 6, 2006, and beat Rey Mysterio on the September 4, 2009 "
              "SmackDown. Drew McIntyre ended the third reign at TLC after 103 days.",
            q_ld="How many times was John Morrison Intercontinental Champion?",
            a_ld="John Morrison held the WWE Intercontinental Championship three times: from June 25, "
                 "2006, from November 6, 2006, and from September 2009 until he lost it to Drew "
                 "McIntyre at TLC on December 13, 2009."),
        dict(
            q="What titles did John Morrison win with The Miz?",
            a="Three different belts. The WWE Tag Team Championship from November 16, 2007 to July "
              "20, 2008 (250 days), the World Tag Team Championship from December 13, 2008 to "
              "WrestleMania 25, and the SmackDown Tag Team Championship from February 27 to April 17, "
              "2020. They were also the Observer's 2008 Tag Team of the Year.",
            q_ld="What titles did John Morrison win with The Miz?",
            a_ld="With The Miz, John Morrison won the WWE Tag Team Championship in 2007, the World Tag "
                 "Team Championship in 2008 and the SmackDown Tag Team Championship in 2020."),
        dict(
            q="Who is Johnny Mundo?",
            a="John Morrison's name in Lucha Underground and AAA from 2014 to 2018. He main-evented "
              "Lucha Underground's first episode, became its second Triple Crown Champion, and in AAA "
              "held the Mega, Latin American and Cruiserweight titles at once, the first wrestler to "
              "do it.",
            q_ld="Who is Johnny Mundo?",
            a_ld="Johnny Mundo is the ring name John Morrison used in Lucha Underground and AAA from "
                 "2014 to 2018. He was Lucha Underground's second Triple Crown Champion and AAA's "
                 "first triple champion."),
        dict(
            q="Was John Morrison a world champion?",
            a="Depends on the rule. He held four titles billed as world championships: the ECW World "
              "Championship on WWE's ECW brand (2007), the Lucha Underground Championship (2016), the "
              "AAA Mega Championship (2017) and the Impact World Championship (2018&ndash;19). He "
              "never held the WWE Championship or the World Heavyweight Championship.",
            q_ld="Was John Morrison a world champion?",
            a_ld="John Morrison held the ECW World Championship on WWE's ECW brand, the Lucha "
                 "Underground Championship, the AAA Mega Championship and the Impact World "
                 "Championship. He never held the WWE Championship or WWE's World Heavyweight "
                 "Championship."),
        dict(
            q="Why did John Morrison leave WWE?",
            a="Twice, for different reasons. In 2011 he chose not to renew. He told Steve Austin's "
              "podcast in 2015 that WWE offered a new multi-year deal, but a neck injury, lingering "
              "pain and creative frustration made him walk away. In 2021 WWE released him on November "
              "18 as part of budget cuts.",
            q_ld="Why did John Morrison leave WWE?",
            a_ld="John Morrison left WWE in 2011 after declining a new contract because of a neck "
                 "injury, residual pain and creative frustration, as he said on Steve Austin's podcast "
                 "in 2015. After returning in 2020, he was released on November 18, 2021 in budget cuts."),
        dict(
            q="Is John Morrison married to Taya Valkyrie?",
            a="Yes. Kira Forster, who wrestles as Taya Valkyrie, became his valet in Lucha Underground "
              "in 2016. They got engaged on June 14, 2017 and married on June 1, 2018. In 2025 she "
              "joined him in MxM TV.",
            q_ld="Is John Morrison married to Taya Valkyrie?",
            a_ld="Yes. John Morrison married Kira Forster, known as Taya Valkyrie, on June 1, 2018. "
                 "They met through Lucha Underground and AAA and now appear together in AEW's MxM TV."),
        dict(
            q="What is John Morrison's entrance theme?",
            a="In WWE it was &ldquo;Ain't No Make Believe&rdquo; by Stonefree Experience, written and "
              "produced by Jim Johnston and released on WWE The Music, Vol. 8 in 2008. As Johnny Nitro "
              "he used the old WCW Monday Nitro theme.",
            q_ld="What is John Morrison's entrance theme?",
            a_ld="John Morrison's WWE theme is Ain't No Make Believe by Stonefree Experience, written "
                 "and produced by Jim Johnston, released on WWE The Music, Vol. 8 in 2008."),
    ],

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="WWE The Music, Vol. 8 &middot; 2008",
        track="Ain't No Make Believe",
        artist="Stonefree Experience",
        meta="Written and produced by Jim Johnston &middot; track 11 &middot; March 24, 2008",
        note=("<b>WWE's own profile still opens with the hook.</b> &ldquo;As his theme music reminds "
              "us, John Morrison &lsquo;ain't no make-believe.&rsquo;&rdquo; Before it, as Johnny "
              "Nitro, he walked out to the WCW Monday Nitro theme."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Genius", sub="Credits and lyrics",
                 href="https://genius.com/Stonefree-experience-aint-no-make-believe-john-morrison-lyrics"),
            dict(svc="Last.fm", sub="The track",
                 href="https://www.last.fm/music/Stonefree+Experience/_/Ain%27t+No+Make+Believe"),
            dict(svc="YouTube", sub="Search the entrance",
                 href="https://www.youtube.com/results?search_query=John+Morrison+Ain%27t+No+Make+Believe"),
        ],
        lineage=[
            dict(date="2004", title="Monday Nitro theme", who="As Johnny Nitro, Bischoff's assistant"),
            dict(date="2008", title="Ain't No Make Believe",
                 who="Stonefree Experience &middot; Jim Johnston", now=True),
        ],
        foot=('Sources: <a href="https://genius.com/Stonefree-experience-aint-no-make-believe-john-morrison-lyrics" '
              'target="_blank" rel="noopener">Genius</a>, '
              '<a href="https://www.wwe.com/superstars/john-morrison" target="_blank" '
              'rel="noopener">WWE.com profile</a>.'),
    ),

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="John Randall Hennigan"),
        dict(label="Born", value="October 3, 1979", sub="Los Angeles, California &middot; age 47"),
        dict(label="Raised", value="Palos Verdes Peninsula, California"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; WWE.com billing"),
        dict(label="Weight", value="215 lb", sub="98 kg &middot; WWE.com billing"),
        dict(label="College", value="UC Davis", sub="Film and geology, 2002"),
        dict(label="Trained by", value="Supreme Pro Wrestling, OVW",
             sub="Al Snow &middot; Bill DeMott &middot; Ivory"),
        dict(label="Debut", value="June 19, 2002"),
        dict(label="Last match", value="November 3, 2026",
             sub="W over Saieve Al Sabah, ROH taping, Jacksonville"),
        dict(label="Finishers", value="Starship Pain &middot; Moonlight Drive",
             sub="earlier: standing shooting star press"),
        dict(label="World titles", value="4",
             sub="ECW (WWE brand), LU, AAA Mega, Impact &middot; 1 WWE-only"),
        dict(label="Spouse", value="Taya Valkyrie", sub="married June 1, 2018"),
        dict(label="Also known as", value="Johnny Nitro &middot; Johnny Mundo &middot; Johnny Impact &middot; Johnny TV"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1979-10-03",
    bornplace="Los Angeles, California, USA",
    nationality="United States",
    alumni="University of California, Davis",
    height_cm=183,
    weight_kg=98,
    ld=dict(
        alternateName=["John Randall Hennigan", "John Hennigan", "Johnny Nitro", "Johnny Mundo",
                       "Johnny Impact", "Johnny Elite", "Johnny TV", "Johnny Superstar",
                       "Johnny Caballero", "Johnny Consejo", "The Prince of Parkour"],
        award=["ECW World Championship on WWE's ECW brand (1 reign, 2007)",
               "WWE Intercontinental Championship (3 reigns)",
               "WWE Tag Team Championship (4 reigns: 3 with Joey Mercury, 1 with The Miz)",
               "World Tag Team Championship (1 reign, with The Miz)",
               "WWE SmackDown Tag Team Championship (1 reign, with The Miz)",
               "Impact World Championship (1 reign, 2018-2019)",
               "AAA Mega Championship (1 reign, 2017-2018)",
               "AAA Latin American Championship (1 reign)",
               "AAA World Cruiserweight Championship (1 reign)",
               "Lucha Underground Championship (1 reign)",
               "MLW National Openweight Championship (1 reign, 2023)",
               "Tough Enough III co-winner"],
        knowsAbout=["Professional wrestling", "Parkour", "Lucha libre", "WWE", "Impact Wrestling",
                    "All Elite Wrestling", "Filmmaking"],
        description="John Morrison (John Hennigan) is an American professional wrestler and actor. "
                    "A Tough Enough III co-winner, he held the WWE Tag Team Championship three times "
                    "with Joey Mercury in MNM, the Intercontinental Championship three times and the "
                    "ECW World Championship on WWE's ECW brand. As Johnny Mundo he was AAA's first "
                    "triple champion and a Lucha Underground champion, and as Johnny Impact he was "
                    "Impact World Champion. As of November 2026 he wrestles for AEW and ROH as Johnny TV.",
        sameAs=["https://en.wikipedia.org/wiki/John_Morrison_(wrestler)",
                "https://www.wwe.com/superstars/john-morrison",
                "https://www.cagematch.net/?id=2&nr=1099"],
    ),
)
