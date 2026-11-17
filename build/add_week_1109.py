#!/usr/bin/env python3
"""add_week_1109.py - close the week of Nov 9 - Nov 15, 2026 (Full Gear) and open
the current week of Nov 16, 2026 (in progress, Raw only so far).

    WL_ROOT="$PWD" python3 build/add_week_1109.py

Idempotent. Inserts one block after `DISPATCHES = [` in build_lorefeed.py.
Two markers are checked; the block is skipped if either week is already present.

ASSEMBLY DECISIONS (researched Nov 17, 2026, the day after Raw):
 - LEAD (Nov 9 week): AEW Full Gear (Sat Nov 14, Phoenix). Ospreay ret. the AEW
   World Title over Fletcher, MJF returned to attack him; Mone ret. over Shafir.
   (WrestlingInc + Fightful)
 - Full Gear title changes: Statlander & Cameron won the Women's Tag Titles from
   the Brawling Birds (Hayter & Windsor); Dragunov beat Ciampa for the National
   Title; Swerve & The New Level won the Trios Titles in a Texas Death Match.
   Young Bucks ret. over Mark Davis & Jake Doyle. The Cut won Anarchy in the Arena.
 - The Kasper Brothers (ex-Creed Brothers) debuted at Full Gear and signed.
 - Dynamite Nov 11: MCMG beat FTR in the best-of-five finale (3-2). (Fightful)
 - Raw Nov 9 (Greenville): Fenix won the IC No. 1 contenders triple threat;
   Reigns declared WarGames on The 946; Pearce booked Lynch vs Morgan for
   Survivor Series. (WWE.com + Fightful)
 - SmackDown Nov 13: Gunther beat Balor; Stratton turned on Chelsea Green; Cena
   invited Charlotte to the John Cena Classic. (WWE.com)
 - NXT Nov 10: Vanity Project ret. the Tag Titles; Mason Rook returned. (WWE.com)
 - TNA iMPACT Nov 12 (Dothan) + Destination X Nov 15 (Edmonton): Slater ret. the
   TNA World Title over Trey Miguel. (WrestlingInc)
 - Business: Raw Nov 2 Netflix numbers (Wrestlenomics via WrestlingInc, Nov 10).
 - CURRENT WEEK (Nov 16, in progress): Raw Raleigh only. IYO SKY beat Raquel
   Rodriguez for the Women's IC Title (POST + WrestlingInc + Fightful). NXT Nov 17
   and later shows had not aired at assembly, so no results filed.
 - OMITTED: Crown Jewel (Nov 7) results are not in the feed (gap belongs to the
   Nov 2 block). Raquel reign length (sources split 112 vs 113 days). The TNA tag
   three-way at Destination X (no result in source). Kasper debut: Fightful says
   FTR faced them, WrestlingInc says FTR joined the beatdown, so the FTR detail was dropped.
   No TKO filing or passing found in the window. No SNME this week.
 - home=True budget: Nov 9 week FIVE (Full Gear lead, Wrathlander, MCMG, WarGames,
   Kasper). Nov 16 week THREE (SKY lead, 946 vs Usos, LA Knight). No gallery block.
"""
import os

ROOT = os.environ.get("WL_ROOT", os.getcwd())

DISPATCH_BLOCK = '''
  # ================= WEEK OF NOVEMBER 16 - NOVEMBER 22, 2026 (in progress) =================
  # Assembled Nov 17, the morning after Raw. IYO SKY takes the Women's IC title in
  # Raleigh; The 946 earns the WarGames edge. Only Raw has aired so far.
  # See build/add_week_1109.py.

  # ---- WWE Raw Nov 16 (Raleigh) ----
  dict(date="2026-11-16", promo="wwe", cat="title", official=True, who="IYO SKY", lead=True, mono="Raw in Raleigh", home=True, htags="titles",
       hl="IYO SKY beats Raquel Rodriguez for the Women's Intercontinental Championship",
       dek="IYO SKY won the Women's Intercontinental Championship on Raw, pinning Raquel Rodriguez with the Over the Moonsault. Becky Lynch chased Liv Morgan away from ringside in the closing moments. It is SKY's first reign with the title.",
       src="POST Wrestling", url="https://www.postwrestling.com/2026/11/16/iyo-sky-wins-wwe-womens-intercontinental-championship-on-raw/"),
  dict(date="2026-11-16", promo="wwe", cat="event", official=True, who="The 946", home=True, htags="matches rivalries",
       hl="Carmelo Hayes and Cruz Montana beat The Usos in a WarGames Advantage Match",
       dek="Carmelo Hayes and Cruz Montana of The 946 beat The Usos on Raw. WWE billed the bout as a WarGames Advantage Match ahead of The Bloodline vs. The 946 at Survivor Series.",
       src="Yahoo Sports", url="https://sports.yahoo.com/articles/wwe-raw-results-highlights-women-220900115.html"),
  dict(date="2026-11-16", promo="wwe", cat="roster", official=True, who="LA Knight", home=True, htags="roster",
       hl="LA Knight beats The Miz to claim a spot on Team USA",
       dek="LA Knight beat The Miz on Raw to join co-captains Cody Rhodes and CM Punk on Team USA for Survivor Series. Dragon Lee was also named the newest member of Team Mexico.",
       src="Yahoo Sports", url="https://sports.yahoo.com/articles/wwe-raw-results-highlights-women-220900115.html"),
  dict(date="2026-11-16", promo="wwe", cat="media", official=True, who="John Cena",
       hl="John Cena names Liv Morgan to the John Cena Classic",
       dek="John Cena said he sees himself in Liv Morgan and named her the newest invitee to the John Cena Classic. Becky Lynch then confronted Morgan, and their Women's World Title match at Survivor Series was announced.",
       src="Yahoo Sports", url="https://sports.yahoo.com/articles/wwe-raw-results-highlights-women-220900115.html"),

  # ---- WWE Survivor Series PREVIEW (Nov 28, Houston) ----
  dict(date="2026-11-16", promo="wwe", cat="event", official=True, who="Survivor Series",
       hl="Survivor Series: WarGames heads to Houston with two WarGames matches set",
       dek="Survivor Series: WarGames streams from Daikin Park in Houston on Saturday, November 28. The Bloodline faces The 946 in WarGames. Charlotte Flair's team meets Fatal Influence's side in the women's WarGames match. Liv Morgan defends the Women's World Title against Becky Lynch. (Preview. The event has not taken place.)",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026"),
  # =============== end week of November 16 - November 22, 2026 (in progress) ===============

  # ================= WEEK OF NOVEMBER 9 - NOVEMBER 15, 2026 (Full Gear) =================
  # Assembled Nov 17. Ospreay survives Fletcher and MJF comes back; three titles
  # change hands in Phoenix; MCMG finish off FTR; Reigns declares WarGames.
  # See build/add_week_1109.py.

  # ---- AEW Full Gear (Nov 14, Phoenix) ----
  dict(date="2026-11-14", promo="aew", cat="title", official=True, who="Will Ospreay", lead=True, mono="Full Gear", home=True, htags="matches titles",
       hl="Will Ospreay holds off Kyle Fletcher at Full Gear before MJF returns",
       dek="Will Ospreay retained the AEW World Championship over Kyle Fletcher with a Tiger Driver in the Full Gear main event in Phoenix. MJF returned after the bell and attacked Ospreay to close the show. Earlier, Mercedes Mone kept the Women's World Title against Marina Shafir with a pinfall reversal.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
  dict(date="2026-11-14", promo="aew", cat="title", official=True, who="Kris Statlander and Harley Cameron", home=True, htags="titles",
       hl="Statlander and Harley Cameron take the women's tag titles from Hayter and Windsor",
       dek="Kris Statlander and Harley Cameron beat the Brawling Birds, Jamie Hayter and Alex Windsor, to win the AEW Women's World Tag Team Championship at Full Gear. Statlander pinned Windsor with Saturday Night Fever.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
  dict(date="2026-11-14", promo="aew", cat="title", official=True, who="The Young Bucks",
       hl="The Young Bucks retain the AEW tag titles against Mark Davis and Jake Doyle",
       dek="The Young Bucks kept the AEW World Tag Team Championship at Full Gear. Nick Jackson pinned Jake Doyle after Matt Jackson cut off Mark Davis.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
  dict(date="2026-11-14", promo="aew", cat="title", official=True, who="Ilja Dragunov",
       hl="Ilja Dragunov dethrones Tommaso Ciampa for the National Championship",
       dek="Ilja Dragunov beat Tommaso Ciampa at Full Gear to win the AEW National Championship. He put Ciampa away with an H-Bomb after a powerbomb.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
  dict(date="2026-11-14", promo="aew", cat="title", official=True, who="Swerve Strickland",
       hl="Swerve Strickland and The New Level win the Trios titles in a Texas Death Match",
       dek="Swerve Strickland and The New Level, Kofi and Austin Creed, beat Adam Page, Brody King and Bandido in a Texas Death Match to win the AEW World Trios Championship. Strickland finished Page with a House Call. Kazuchika Okada also kept the International Championship over Adam Copeland.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
  dict(date="2026-11-14", promo="aew", cat="event", official=True, who="The Cut",
       hl="The Cut wins Anarchy in the Arena as Jay White pins Jon Moxley",
       dek="The Cut beat the Death Riders and The Conglomeration in Anarchy in the Arena at Full Gear. Jay White pinned Jon Moxley with the Blade Runner.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
  dict(date="2026-11-14", promo="aew", cat="signing", official=True, who="The Kasper Brothers", home=True, htags="roster",
       hl="The former Creed Brothers debut at Full Gear and sign with AEW",
       dek="Drew and Jacob Kasper, known in WWE as the Creed Brothers, debuted at Full Gear and attacked the Young Bucks and the Motor City Machine Guns. Tony Khan announced their signing after the show. They left WWE in early November.",
       src="Fightful", url="https://www.fightful.com/?p=339155"),

  # ---- AEW Dynamite Nov 11 (West Valley City) ----
  dict(date="2026-11-11", promo="aew", cat="event", official=True, who="Motor City Machine Guns", home=True, htags="matches rivalries",
       hl="The Motor City Machine Guns beat FTR at the bell to win the best-of-five",
       dek="The Motor City Machine Guns won their best-of-five series with FTR three matches to two on Dynamite. With a time-limit draw seconds away, Alex Shelley countered the Shatter Machine and rolled up Dax Harwood. The win earns a shot at the AEW World Tag Team Championship after Full Gear.",
       src="Fightful", url="https://www.fightful.com/?p=338666"),

  # ---- WWE Raw Nov 9 (Greenville) ----
  dict(date="2026-11-09", promo="wwe", cat="title", official=True, who="Rey Fenix",
       hl="Rey Fenix wins a triple threat to become No. 1 contender to the Intercontinental title",
       dek="Rey Fenix beat Chad Gable and Big Cass on Raw to earn a shot at Intercontinental Champion Ethan Page. Fenix pinned Gable after a splash on Cass. The 946 attacked all three men afterward.",
       src="WWE.com", url="https://www.wwe.com/shows/raw/raw-nov-9-2026/results"),
  dict(date="2026-11-09", promo="wwe", cat="event", official=True, who="Roman Reigns", home=True, htags="rivalries",
       hl="Roman Reigns declares WarGames on The 946 after a truck goes up in flames",
       dek="Jacob Fatu, Solo Sikoa and The Usos set The 946's truck on fire, and a brawl followed. Roman Reigns then closed Raw by challenging The 946 to a WarGames match.",
       src="Fightful", url="https://www.fightful.com/?p=338246"),
  dict(date="2026-11-09", promo="wwe", cat="event", official=True, who="Becky Lynch",
       hl="Becky Lynch earns a Women's World Title match with Liv Morgan at Survivor Series",
       dek="IYO SKY and Becky Lynch beat Roxanne Perez and Raquel Rodriguez on Raw. Lynch then challenged Liv Morgan, and Adam Pearce booked the title match for Survivor Series. Pearce also set SKY against Rodriguez for the Women's Intercontinental title the next week.",
       src="Fightful", url="https://www.fightful.com/?p=338246"),

  # ---- WWE SmackDown Nov 13 ----
  dict(date="2026-11-13", promo="wwe", cat="event", official=True, who="Gunther",
       hl="Gunther beats Finn Balor with a low blow in the SmackDown main event",
       dek="Gunther pushed Finn Balor into the referee, hit a low blow while the official was down, and finished him with a powerbomb.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-13/results"),
  dict(date="2026-11-13", promo="wwe", cat="title", official=True, who="Tiffany Stratton",
       hl="Tiffany Stratton turns on Chelsea Green with the Crown Jewel ring",
       dek="Tiffany Stratton, WWE Women's Champion after cashing in Money in the Bank at Crown Jewel, knocked out her best friend Chelsea Green with the Crown Jewel ring on SmackDown.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-13/results"),
  dict(date="2026-11-13", promo="wwe", cat="media", official=True, who="John Cena",
       hl="John Cena invites Charlotte Flair to the John Cena Classic",
       dek="John Cena returned to SmackDown and asked Charlotte Flair to join the John Cena Classic as a standard bearer. Kevin Owens also demanded an Undisputed WWE Title match, citing his win over CM Punk, and hit Johnny Gargano with a Stunner.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-13/results"),

  # ---- WWE NXT Nov 10 ----
  dict(date="2026-11-10", promo="nxt", cat="return", official=True, who="Mason Rook",
       hl="Mason Rook returns to attack Grayson Waller as The Vanity Project keeps the tag titles",
       dek="Grayson Waller came out to CM Punk's music to mock him, and Mason Rook returned to attack the NXT Champion. The Vanity Project retained the NXT Tag Team Titles over Hank and Tank when Brad Baylor rolled up Hank.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-11-10/results"),

  # ---- TNA iMPACT Nov 12 (Dothan) + Destination X Nov 15 (Edmonton) ----
  dict(date="2026-11-12", promo="tna", cat="event", official=True, who="Nic Nemeth",
       hl="Nic Nemeth beats Elijah to keep his TNA World title rematch",
       dek="Santino Marella ruled that Nic Nemeth would lose his contractual TNA World Championship rematch with a loss to Elijah. Nemeth won with a second Danger Zone in Dothan, Alabama.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2315009/tna-thursday-night-impact-november-12-2026-results/"),
  dict(date="2026-11-15", promo="tna", cat="title", official=True, who="Leon Slater",
       hl="Leon Slater retains the TNA World title over Trey Miguel at Destination X",
       dek="Leon Slater kept the TNA World Championship against Trey Miguel at Destination X in Edmonton. Tasha Steelz and KC Navarro won Ultimate X matches for Knockouts and X-Division title shots. Ricky Sosa won the World X-Cup.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2316787/tna-destination-x-november-15-2026-results/"),

  # ---- Business ----
  dict(date="2026-11-10", promo="wwe", cat="business", official=False, who="WWE Raw",
       hl="Raw climbs to fifth among English TV shows on Netflix",
       dek="The November 2 Raw drew 2.3 million global views and 4.5 million hours in its first week on Netflix, per Wrestlenomics. It ranked fifth among English TV shows both globally and in the U.S.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2312748/wwe-raw-viewership-ratings-report-november-2-2026/"),
  # =============== end week of November 9 - November 15, 2026 ===============
'''

def patch(path, anchor, block, markers):
    full = os.path.join(ROOT, path)
    s = open(full, encoding="utf-8").read()
    for marker in markers:
        if marker in s:
            print("  already present, skipping:", marker); return
    if anchor not in s:
        raise SystemExit("ANCHOR NOT FOUND in %s" % path)
    open(full, "w", encoding="utf-8").write(s.replace(anchor, anchor + block, 1))
    print("  inserted:", " + ".join(markers))

patch("build/build_lorefeed.py", "DISPATCHES = [", DISPATCH_BLOCK,
      ["WEEK OF NOVEMBER 9 - NOVEMBER 15, 2026", "WEEK OF NOVEMBER 16 - NOVEMBER 22, 2026"])
print("done")
