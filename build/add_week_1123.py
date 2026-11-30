#!/usr/bin/env python3
"""add_week_1123.py - finish the week of Nov 16 - Nov 22, 2026, open the week of
Nov 23 - Nov 29, 2026 (Survivor Series: WarGames), and backfill the Crown Jewel
(Nov 7) results that the Nov 2 week was missing.

    WL_ROOT="$PWD" python3 build/add_week_1123.py

Idempotent. Three independent inserts into build/build_lorefeed.py, each guarded
by its own marker, plus two optional text fixes that only fire if the old text is
still present:

  1. NOV 16 FILL     inserted just above the "end week of November 16" comment
                     (falls back to right after `DISPATCHES = [`).
  2. NOV 23 WEEK     inserted right after `DISPATCHES = [` (newest week on top).
  3. CROWN JEWEL     inserted just above the "end week of November 2" comment.
  4. FIX: the Nov 16 Survivor Series preview card said "(Preview. The event has
     not taken place.)", which is false after Nov 28. Swapped for
     "(Preview, filed before the event.)".
  5. FIX: drops the "(in progress)" label from the two Nov 16 week comment lines.
     These are comments only (build_lorefeed renders nothing from them), and the
     add_week_1109.py marker "WEEK OF NOVEMBER 16 - NOVEMBER 22, 2026" survives,
     so re-running add_week_1109.py still skips cleanly.

Week grouping in build_lorefeed.py is by date (monday() of each dispatch's date),
so where a block sits in the list does not matter for rendering. Placement is
for human readability only.

ASSEMBLY DECISIONS (researched Nov 30, 2026):
 - NOV 16 WEEK (12 added): NXT Nov 17 (Jordan keeps the women's title by DQ;
   Hendrix over D'Angelo), Dynamite Nov 18 Denver (C2 night one, MJF challenge,
   Aminata retains TBS), iMPACT Nov 19 Calgary (Slater over Nemeth, Dollhouse
   return), SmackDown Nov 20 (Owens over Gunther, Cargill earns the WarGames
   edge), Collision Nov 21 Green Bay (Dragunov over El Clon, Garcia hurt), plus
   two viewership items. No lead change: IYO SKY stays the week's lead.
   home=True: +2 (MJF challenge, Owens-Gunther) for a week total of FIVE.
 - NOV 23 WEEK (19): LEAD = Survivor Series: WarGames (Sat Nov 28, Daikin Park,
   Houston). Bloodline beat The 946 in the men's WarGames main event; Team Mexico
   beat Team USA with Penta sole survivor; Liv Morgan retained over Becky Lynch;
   Team Flair won women's WarGames. WWE announced 40,279. Cena named Kevin Owens
   the final John Cena Classic entrant; The Rock marked 30 years.
   Title changes on TV: Izzi Dame (NXT Women's North American, Nov 24) and
   Alexa Bliss & Tatum Paxley (WWE Women's Tag Team, SmackDown Nov 27).
   home=True: FIVE (lead, Penta, Izzi Dame, Bliss & Paxley, Ospreay ladder match).
 - CROWN JEWEL (5): Reigns over Zayn (Men's Crown Jewel title), Green over Liv
   (Women's Crown Jewel title), Stratton cash-in on Green (WWE Women's title),
   Penta & Evans over Breakker & Theory (World Tag titles), Rhodes over Orton
   (Last Man Standing). Reigns card carries lead=True, mono="Crown Jewel": a PLE
   outranks the Cena return as the week's main event, the same call made for
   Full Gear. To keep Cena as lead, delete `lead=True, mono="Crown Jewel", ` from
   that one line. No home=True (the Nov 2 week already has five).
 - OMITTED / UNCONFIRMED: Liv Morgan's "521 cumulative days" record and the
   "largest Survivor Series crowd" claim (Wrestling Headlines, citing Cagematch;
   the 2025 Petco Park figure was reported at 45,644, so the crowd claim looks
   wrong). Orange Cassidy's finish vs Moxley (AEW.com says Seat Belt pin,
   WrestlingInc says Beach Break). Kasper Brothers' Nov 18 opponents (sources
   differ). Trick Williams being ruled out of Survivor Series (only in a WWE video
   caption). Thea Hail's head-shaving segment (left out by choice). TNA's Nov 26
   card was a Thanksgiving special billed as unaired vault matches, so it is filed
   once and framed that way, with no results presented as live. No Raw Nov 16 or
   later Netflix numbers were published in time.
"""
import os

ROOT = os.environ.get("WL_ROOT", os.getcwd())
LF = "build/build_lorefeed.py"

# ------------------------------------------------------------------ 1. NOV 16 FILL
NOV16_FILL = '''
  # ---- NOV 16 FILL (add_week_1123) : NXT, Dynamite, iMPACT, SmackDown, Collision, business ----
  # Added Nov 30. See build/add_week_1123.py.

  # ---- WWE NXT Nov 17 ----
  dict(date="2026-11-17", promo="nxt", cat="title", official=True, who="Kelani Jordan",
       hl="Kelani Jordan slaps the referee and keeps the NXT Women's title by disqualification",
       dek="Kendal Grey, back after months away, had Kelani Jordan trapped in the Ankle Lock when Jordan slapped the referee. Grey won by disqualification, so Jordan kept the NXT Women's Championship. Jordan had also pulled the pad off a turnbuckle earlier in the match.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-11-17/results"),
  dict(date="2026-11-17", promo="nxt", cat="event", official=True, who="Kam Hendrix",
       hl="Kam Hendrix beats Tony D'Angelo after Myles Borne gets involved",
       dek="Myles Borne distracted Tony D'Angelo, and Kam Hendrix slammed him onto a steel chair. Hendrix won back in the ring with Lights, Kam, Action. Earlier, Zilla Fatu beat Dion Lennox as Los Perros del Mal brawled with DarkState.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-11-17/results"),

  # ---- AEW Dynamite Nov 18 (Denver) ----
  dict(date="2026-11-18", promo="aew", cat="event", official=True, who="MJF", home=True, htags="rivalries",
       hl="MJF calls out Will Ospreay for a winner-take-all match at Worlds End",
       dek="MJF claimed to be the real face of AEW and challenged Will Ospreay to put the AEW World Championship on the line at Worlds End on December 19 in Minneapolis. Ospreay was not at the show. AEW said he had not been cleared to travel after MJF's attack at Full Gear.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-dynamite-results-november-18-2026"),
  dict(date="2026-11-18", promo="aew", cat="event", official=True, who="Continental Classic",
       hl="The Continental Classic opens with Orange Cassidy beating Jon Moxley",
       dek="Night one of the Continental Classic went to Orange Cassidy over Jon Moxley and Nick Wayne over Mike Bailey in the Gold League. In the Blue League, Bandido beat Adam Page with the 21 Plex. Each winner banked three points.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-dynamite-results-november-18-2026"),
  dict(date="2026-11-18", promo="aew", cat="title", official=True, who="Queen Aminata",
       hl="Queen Aminata keeps the TBS title in a four-way",
       dek="Queen Aminata retained the TBS Championship against AZM, Mina Shirakawa and Maya World, pinning Shirakawa. Samoa Joe also beat Jack Perry with the Coquina Clutch and shook his hand afterward.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-dynamite-results-november-18-2026"),

  # ---- TNA iMPACT Nov 19 (Calgary) ----
  dict(date="2026-11-19", promo="tna", cat="title", official=True, who="Leon Slater",
       hl="Leon Slater beats Nic Nemeth to keep the TNA World title in Calgary",
       dek="Leon Slater retained the TNA World Championship over Nic Nemeth, the TNA World Tag Team Champion, with the Swanton 450. Santino Marella set a Triple Threat Revolver match to name the next No. 1 contender.",
       src="TNA Wrestling", url="https://tnawrestling.com/news/thursday-night-impact-on-amc-results-november-19-2026"),
  dict(date="2026-11-19", promo="tna", cat="return", official=True, who="The Dollhouse",
       hl="The Dollhouse returns to iMPACT",
       dek="Taryn Terrell, Harley Hudson and Mila Moore came back as The Dollhouse in Calgary. Allie was found down backstage and missed the eight-Knockout tag, which Apex and Fire 'N Flava won.",
       src="TNA Wrestling", url="https://tnawrestling.com/news/thursday-night-impact-on-amc-results-november-19-2026"),

  # ---- WWE SmackDown Nov 20 ----
  dict(date="2026-11-20", promo="wwe", cat="event", official=True, who="Kevin Owens", home=True, htags="matches",
       hl="Kevin Owens beats Gunther, then eats a Helluva Kick from Sami Zayn",
       dek="Finn Balor hit Gunther with a low blow, and Kevin Owens finished him with a Stunner. Undisputed WWE Champion Sami Zayn then blindsided Owens with a Helluva Kick.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-20/results"),
  dict(date="2026-11-20", promo="wwe", cat="event", official=True, who="Jade Cargill",
       hl="Jade Cargill beats Charlotte Flair to earn the women's WarGames advantage",
       dek="Jade Cargill pulled the pad off a turnbuckle, sent Charlotte Flair into the steel and pinned her. The win gave her team the advantage in the women's WarGames match at Survivor Series. Damian Priest also hit United States Champion Trick Williams in the knee with the ring bell.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-20/results"),

  # ---- AEW Collision Nov 21 (Green Bay) ----
  dict(date="2026-11-21", promo="aew", cat="title", official=True, who="Ilja Dragunov",
       hl="Ilja Dragunov makes his first National title defense against El Clon",
       dek="Ilja Dragunov pinned El Clon of the Don Callis Family with the D-Bomb in Green Bay. It was his first defense of the AEW National Championship since winning it at Full Gear.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-collision-results-november-21-2026"),
  dict(date="2026-11-21", promo="aew", cat="event", official=True, who="Daniel Garcia",
       hl="Daniel Garcia hurts his arm and the referee stops his Continental Classic match",
       dek="Brody King beat Daniel Garcia when the referee stopped the match after a cannonball left Garcia unable to continue. Konosuke Takeshita later took Garcia's place in the Blue League. Jay White made Ricochet tap in the main event.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-collision-results-november-21-2026"),

  # ---- Business ----
  dict(date="2026-11-17", promo="wwe", cat="business", official=False, who="WWE Raw",
       hl="Raw rises to fourth among English TV shows in the U.S. on Netflix",
       dek="The November 9 Raw drew 2.4 million global views in its first week on Netflix, up from 2.3 million, per Wrestlenomics. It ranked fourth among English TV shows in the U.S. and seventh worldwide.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2319841/wwe-raw-viewership-ratings-report-november-9-2026/"),
  dict(date="2026-11-16", promo="aew", cat="business", official=False, who="AEW Dynamite",
       hl="The Full Gear go-home Dynamite draws 742,000 viewers",
       dek="The November 11 Dynamite averaged 742,000 viewers and a 0.16 rating in the 18-49 demo, per Wrestlenomics. Collision drew 500,000 and a 0.12.",
       src="WrestlingInc", url="https://www.wrestlinginc.com/2317305/aew-dynamite-collision-viewership-ratings-report-november-11-2026/"),
  # ---- end NOV 16 FILL (add_week_1123) ----
'''

# ------------------------------------------------------------------ 2. NOV 23 WEEK
NOV23_WEEK = '''
  # ================= WEEK OF NOVEMBER 23 - NOVEMBER 29, 2026 (Survivor Series: WarGames) =================
  # Assembled Nov 30. The Bloodline survives WarGames in Houston, Penta outlasts
  # three Americans, Liv Morgan holds off Becky Lynch. Izzi Dame and Bliss & Paxley
  # win titles on TV. Ospreay vs. MJF becomes a ladder match.
  # See build/add_week_1123.py.

  # ---- WWE Survivor Series: WarGames (Nov 28, Houston) ----
  dict(date="2026-11-28", promo="wwe", cat="event", official=True, who="The Bloodline", lead=True, mono="Survivor Series", home=True, htags="matches rivalries",
       hl="The Bloodline wins WarGames in Houston, then The 946 handcuffs Roman Reigns to the cage",
       dek="Solo Sikoa and Roman Reigns combined a Spike and a Spear on Lucien Price to win the men's WarGames main event at Survivor Series. After the bell, The 946 locked the cage, cuffed Reigns to it, and Royce Keys smashed the World Heavyweight Championship into his face.",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
  dict(date="2026-11-28", promo="wwe", cat="event", official=True, who="Penta", home=True, htags="matches",
       hl="Penta is the sole survivor as Team Mexico beats Team USA",
       dek="Penta pinned Seth Rollins with the Mexican Destroyer to win the Survivor Series elimination match for Team Mexico. He had been left alone against Rollins, Cody Rhodes and CM Punk, and beat all three. He dedicated the match to Bronson Reed.",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
  dict(date="2026-11-28", promo="wwe", cat="title", official=True, who="Liv Morgan",
       hl="Liv Morgan retains the Women's World title over Becky Lynch",
       dek="Liv Morgan kept the Women's World Championship with Oblivion. Raquel Rodriguez put Morgan's foot on the rope to stop one pin, and Lynch accidentally hit Roxanne Perez with a TV monitor meant for Morgan.",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
  dict(date="2026-11-28", promo="wwe", cat="event", official=True, who="Stephanie Vaquer",
       hl="Team Flair wins women's WarGames a member short",
       dek="Stephanie Vaquer hit the Vaquer Inferno on Jade Cargill while Charlotte Flair held her in the Figure-Four, giving Team Flair the win. Alexa Bliss left the cage hurt before Vaquer entered, and Jacy Jayne's misfire on Cargill split Team Cargill apart.",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
  dict(date="2026-11-28", promo="wwe", cat="media", official=True, who="John Cena",
       hl="John Cena names Kevin Owens the last entrant in the John Cena Classic",
       dek="John Cena appeared at Survivor Series and named Kevin Owens the final entrant in the John Cena Classic, the December 14 Raw special.",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
  dict(date="2026-11-28", promo="wwe", cat="media", official=True, who="The Rock",
       hl="The Rock marks 30 years since his WWE debut",
       dek="The Rock looked back on his career at Survivor Series, 30 years after his WWE debut, and left his microphone and sunglasses in the ring.",
       src="WWE.com", url="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
  dict(date="2026-11-28", promo="wwe", cat="business", official=False, who="Survivor Series",
       hl="WWE announces 40,279 at Daikin Park",
       dek="WWE announced a crowd of 40,279 for Survivor Series: WarGames at Daikin Park in Houston. Alicia Taylor gave the figure during the show.",
       src="Fightful", url="https://www.fightful.com/wrestling-news/wwe-announces-40279-attendance-for-wwe-survivor-series"),

  # ---- WWE SmackDown Nov 27 ----
  dict(date="2026-11-27", promo="wwe", cat="title", official=True, who="Alexa Bliss and Tatum Paxley", home=True, htags="titles",
       hl="Alexa Bliss and Tatum Paxley take back the WWE Women's Tag Team titles",
       dek="Alexa Bliss hit Michin with Sister Abigail to regain the WWE Women's Tag Team Championship from Michin and B-Fab. Charlotte Flair had thrown Jade Cargill over the announce table moments earlier. Fatal Influence attacked the new champions after the match.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-27/results"),
  dict(date="2026-11-27", promo="wwe", cat="event", official=True, who="Gunther",
       hl="Gunther steals the pin as he and Sami Zayn beat Owens and Balor",
       dek="Finn Balor had Sami Zayn beat when Gunther tagged himself in, stomped Balor and powerbombed him for the win. Earlier, CM Punk walked out again over Seth Rollins joining Team USA.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-11-27/results"),

  # ---- AEW Collision Thanksgiving Nov 26 (Omaha) ----
  dict(date="2026-11-26", promo="aew", cat="title", official=True, who="Swerve Strickland",
       hl="The Dangerous New Level keeps the Trios titles against the Don Callis Family",
       dek="Swerve Strickland, Austin Creed and Kofi retained the AEW World Trios Championship over Hechicero, Josh Alexander and Rocky Romero. Strickland pinned Romero with the Swerve Stomp.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-collision-thanksgiving-results-november-26-2026"),
  dict(date="2026-11-26", promo="aew", cat="event", official=True, who="Ilja Dragunov",
       hl="Ilja Dragunov tears up Don Callis's seven-figure offer",
       dek="Don Callis tripled his offer to bring National Champion Ilja Dragunov into the Don Callis Family. Dragunov ripped up the check and blew the pieces at him. Konosuke Takeshita and Bandido also went to a 20-minute draw in the Continental Classic.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-collision-thanksgiving-results-november-26-2026"),

  # ---- TNA iMPACT Thanksgiving Special Nov 26 ----
  dict(date="2026-11-26", promo="tna", cat="event", official=True, who="The Hardys",
       hl="TNA airs a Thanksgiving special of unseen vault matches",
       dek="TNA's Thanksgiving iMPACT was billed as never-before-seen matches from the vault. It closed with The Hardys, Ricky Sosa and Moose beating The Nemeths, Frankie Kazarian and AJ Francis. Moose also beat Bear Bronson in a Mile High Street Fight.",
       src="TNA Wrestling", url="https://tnawrestling.com/news/tna-thursday-night-impact-on-amc-thanksgiving-special-results-november-26-2026"),

  # ---- AEW Thanksgiving Eve Dynamite Nov 25 (Omaha) ----
  dict(date="2026-11-25", promo="aew", cat="event", official=True, who="Will Ospreay", home=True, htags="rivalries",
       hl="Will Ospreay answers MJF with a ladder match for Worlds End",
       dek="Still unable to travel, Will Ospreay answered MJF by video and proposed a ladder match for the AEW World Championship at Worlds End on December 19 at the Target Center. MJF protested, but AEW lists the ladder match for the show.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-thanksgiving-eve-dynamite-results-november-25-2026"),
  dict(date="2026-11-25", promo="aew", cat="title", official=True, who="Kris Statlander and Harley Cameron",
       hl="Statlander and Cameron keep the women's tag titles against Divine Dominion",
       dek="Kris Statlander pinned Lena Kross to retain the AEW Women's World Tag Team Championship with Harley Cameron. Divine Dominion grabbed the belts afterward until the Brawling Birds ran them off.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-thanksgiving-eve-dynamite-results-november-25-2026"),
  dict(date="2026-11-25", promo="aew", cat="event", official=True, who="Kyle Fletcher",
       hl="Kyle Fletcher beats Andrade as Don Callis says Adam Copeland is retired",
       dek="Kyle Fletcher put Andrade away with a second Sheerdrop Brainbuster. Earlier, Don Callis declared Adam Copeland retired and said the Don Callis Family will hold a retirement celebration on next week's Dynamite.",
       src="AEW", url="https://www.allelitewrestling.com/news/aew-thanksgiving-eve-dynamite-results-november-25-2026"),

  # ---- WWE NXT Nov 24 ----
  dict(date="2026-11-24", promo="nxt", cat="title", official=True, who="Izzi Dame", home=True, htags="titles",
       hl="Izzi Dame beats Zaria to become the first two-time Women's North American Champion",
       dek="Izzi Dame reversed a Super F-5 into a top-rope Codebreaker, then finished Zaria with a running knee to win the NXT Women's North American Championship. She is the first woman to hold it twice.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-11-24/results"),
  dict(date="2026-11-24", promo="nxt", cat="event", official=True, who="Mason Rook",
       hl="Mason Rook earns an NXT title shot as TLC takes shape",
       dek="Mason Rook beat Shiloh Hill with a moonsault to become No. 1 contender to Grayson Waller's NXT Championship, then hit Waller with a Blue Thunder Bomb. Robert Stone also booked Kelani Jordan against Kendal Grey in a Tables, Ladders and Chairs match at TLC.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-11-24/results"),

  # ---- WWE Raw Nov 23 ----
  dict(date="2026-11-23", promo="wwe", cat="title", official=True, who="Ethan Page",
       hl="Ethan Page rakes Rey Fenix's mask to keep the Intercontinental title",
       dek="Ethan Page raked at Rey Fenix's mask to block the Mexican Muscle Buster and won with the Ego-Plex, keeping the Intercontinental Championship.",
       src="WWE.com", url="https://www.wwe.com/shows/raw/2026-11-23/results"),
  dict(date="2026-11-23", promo="wwe", cat="roster", official=True, who="Seth Rollins",
       hl="Seth Rollins joins Team USA and El Grande Americano joins Team Mexico",
       dek="Cody Rhodes named Seth Rollins the fifth member of Team USA, and CM Punk left in disgust. Rey Mysterio named AAA Mega Champion El Grande Americano the fifth member of Team Mexico, then teamed with him to beat Dominik Mysterio and JD McDonagh.",
       src="WWE.com", url="https://www.wwe.com/shows/raw/2026-11-23/results"),
  # =============== end week of November 23 - November 29, 2026 ===============
'''

# ------------------------------------------------------------------ 3. CROWN JEWEL FILL
CROWN_JEWEL = '''
  # ---- CROWN JEWEL FILL (add_week_1123) : WWE Crown Jewel results (Nov 7, Riyadh) ----
  # Added Nov 30. The Nov 2 block only carried the preview. See build/add_week_1123.py.
  dict(date="2026-11-07", promo="wwe", cat="title", official=True, who="Roman Reigns", lead=True, mono="Crown Jewel",
       hl="Roman Reigns beats Sami Zayn to become Men's Crown Jewel Champion",
       dek="World Heavyweight Champion Roman Reigns beat Undisputed WWE Champion Sami Zayn with a second Spear in Riyadh to win the Men's Crown Jewel Championship. Zayn kicked out of several Spears before that, and the two embraced after the match.",
       src="WWE.com", url="https://www.wwe.com/shows/crownjewel/2026/results"),
  dict(date="2026-11-07", promo="wwe", cat="title", official=True, who="Tiffany Stratton",
       hl="Tiffany Stratton cashes in on Chelsea Green to win the WWE Women's title",
       dek="Moments after Chelsea Green won the Women's Crown Jewel Championship, Liv Morgan attacked her and Tiffany Stratton cashed in Money in the Bank. Stratton hit Green with the briefcase and won the WWE Women's Championship with the Prettiest Moonsault Ever.",
       src="WWE.com", url="https://www.wwe.com/shows/crownjewel/2026/results"),
  dict(date="2026-11-07", promo="wwe", cat="title", official=True, who="Chelsea Green",
       hl="Chelsea Green rolls up Liv Morgan to win the Women's Crown Jewel title",
       dek="Chelsea Green reversed Oblivion into a rollup to beat Liv Morgan in the champion vs. champion match and become Women's Crown Jewel Champion. Roxanne Perez and Raquel Rodriguez were sent to the back during the match.",
       src="WWE.com", url="https://www.wwe.com/shows/crownjewel/2026/results"),
  dict(date="2026-11-07", promo="wwe", cat="title", official=True, who="Penta and Je'Von Evans",
       hl="Penta and Je'Von Evans win the World Tag Team titles from Breakker and Theory",
       dek="Je'Von Evans hit Austin Theory with the OG Cutter to win the World Tag Team Championship with Penta. Oba Femi threw Bronson Reed off the stage through a table after Reed interfered.",
       src="WWE.com", url="https://www.wwe.com/shows/crownjewel/2026/results"),
  dict(date="2026-11-07", promo="wwe", cat="event", official=True, who="Cody Rhodes",
       hl="Cody Rhodes punts Randy Orton to win their Last Man Standing match",
       dek="Cody Rhodes punted Randy Orton in the head, and Orton could not beat the count, giving Rhodes the Last Man Standing win at Crown Jewel.",
       src="WWE.com", url="https://www.wwe.com/shows/crownjewel/2026/results"),
  # ---- end CROWN JEWEL FILL (add_week_1123) ----
'''

# ------------------------------------------------------------------ text fixes
PREVIEW_OLD = "(Preview. The event has not taken place.)"
PREVIEW_NEW = "(Preview, filed before the event.)"
LABEL_FIXES = [
    ("WEEK OF NOVEMBER 16 - NOVEMBER 22, 2026 (in progress) =================",
     "WEEK OF NOVEMBER 16 - NOVEMBER 22, 2026 ================="),
    ("end week of November 16 - November 22, 2026 (in progress) ===============",
     "end week of November 16 - November 22, 2026 ==============="),
]

NOV16_END = "  # =============== end week of November 16 - November 22, 2026"
NOV2_END = "  # =============== end week of November 2 - November 6, 2026 ==============="
ANCHOR = "DISPATCHES = ["


def main():
    full = os.path.join(ROOT, LF)
    s = open(full, encoding="utf-8").read()
    if ANCHOR not in s:
        raise SystemExit("ANCHOR NOT FOUND in %s" % LF)
    orig = s

    # 1. Nov 16 fill: before the Nov 16 end comment, else after the anchor.
    if "NOV 16 FILL (add_week_1123)" in s:
        print("  already present, skipping: NOV 16 FILL")
    else:
        i = s.find(NOV16_END)
        if i >= 0:
            s = s[:i] + NOV16_FILL.lstrip("\n") + "\n" + s[i:]
        else:
            s = s.replace(ANCHOR, ANCHOR + NOV16_FILL, 1)
        print("  inserted: NOV 16 FILL")

    # 3. Crown Jewel fill: before the Nov 2 end comment, else after the anchor.
    if "CROWN JEWEL FILL (add_week_1123)" in s:
        print("  already present, skipping: CROWN JEWEL FILL")
    else:
        i = s.find(NOV2_END)
        if i >= 0:
            s = s[:i] + CROWN_JEWEL.lstrip("\n") + "\n" + s[i:]
        else:
            s = s.replace(ANCHOR, ANCHOR + CROWN_JEWEL, 1)
        print("  inserted: CROWN JEWEL FILL")

    # 2. Nov 23 week: right after the anchor (newest on top).
    if "WEEK OF NOVEMBER 23 - NOVEMBER 29, 2026" in s:
        print("  already present, skipping: WEEK OF NOVEMBER 23 - NOVEMBER 29, 2026")
    else:
        s = s.replace(ANCHOR, ANCHOR + NOV23_WEEK, 1)
        print("  inserted: WEEK OF NOVEMBER 23 - NOVEMBER 29, 2026")

    # 4./5. Text fixes (no-ops once applied).
    if PREVIEW_OLD in s:
        s = s.replace(PREVIEW_OLD, PREVIEW_NEW)
        print("  fixed: Survivor Series preview note")
    for old, new in LABEL_FIXES:
        if old in s:
            s = s.replace(old, new)
            print("  fixed: dropped (in progress) label")

    if s != orig:
        open(full, "w", encoding="utf-8").write(s)
    print("done")


if __name__ == "__main__":
    main()
