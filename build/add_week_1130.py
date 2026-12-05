#!/usr/bin/env python3
"""add_week_1130.py - open the week of Nov 30 - Dec 6, 2026 (Ospreay vacates,
Final Battle in San Antonio).

    WL_ROOT="$PWD" python3 build/add_week_1130.py

Idempotent. One insert into build/build_lorefeed.py, guarded by its marker
"WEEK OF NOVEMBER 30 - DECEMBER 6, 2026", placed right after `DISPATCHES = [`
(newest week on top). Re-running prints "already present, skipping".

Week grouping in build_lorefeed.py is by date (monday() of each dispatch's date),
so where a block sits in the list does not matter for rendering. Placement is
for human readability only.

ASSEMBLY DECISIONS (researched Dec 5, 2026):
 - LEAD = Will Ospreay vacating the AEW World Championship on the Dec 2
   Dynamite/Collision special in Laredo (Fightful + Wrestling Inc). A vacated
   world title outranks the ROH title change and Rey Mysterio's tour news.
 - home=True: FIVE (Ospreay lead, Rey Mysterio retirement tour, Mark Davis ROH
   World title, Owens vs. Zayn at Wrestlepalooza, AEW Revolution at SoFi).
 - Covered: Raw Nov 30, NXT Dec 1, Dynamite/Collision Dec 2 (C2 results and
   standings), iMPACT Dec 3 (Calgary), SmackDown Dec 4, ROH Final Battle Dec 4
   (San Antonio), Raw Nov 23 Netflix numbers, Revolution 2027 at SoFi.
   Collision Dec 5 airs tonight and is skipped.
 - C2 STANDINGS: Wrestling Inc printed the pre-show table only. The post-show
   points in the C2 card add three per win on Dec 2 to that table.
 - ROH is filed under promo="aew" (no "roh" key in PROMO).
 - OMITTED / UNCONFIRMED: the ROH World Tag Team title result (POST Wrestling
   lists Mistico & Mascara Dorada as champions retaining over Brian Cage & El
   Clon; PWMania calls El Sky Team's win a title change from the Don Callis
   Family). Purrazzo, Moriarty, Athena and The Lethal Twist retained. Wrestlepalooza
   card beyond Green vs. Stratton and Owens vs. Zayn (Balor vs. Gunther is only
   inferred from video titles). Thea Hail's hair segment (left out by choice, as
   on Nov 24). Bronson Reed's death (Nov 27) belongs to the Nov 23 week and is
   NOT in this block.
"""
import os

ROOT = os.environ.get("WL_ROOT", os.getcwd())
LF = "build/build_lorefeed.py"
MARKER = "WEEK OF NOVEMBER 30 - DECEMBER 6, 2026"

NOV30_WEEK = '''
  # ================= WEEK OF NOVEMBER 30 - DECEMBER 6, 2026 (Ospreay vacates, Final Battle) =================
  # Assembled Dec 5. Will Ospreay gives up the AEW World title, Mark Davis wins the
  # ROH World title in San Antonio, Rey Mysterio starts his retirement tour, and
  # Kevin Owens gets Sami Zayn in Perth. AEW books SoFi Stadium for Revolution.
  # See build/add_week_1130.py.

  # ---- ROH Final Battle Dec 4 (San Antonio) ----
  dict(date="2026-12-04", promo="aew", cat="title", official=False, who="Mark Davis", home=True, htags="titles",
       hl="Mark Davis wins the ROH World title at Final Battle and ends Bandido's 607-day reign",
       dek="Mark Davis pinned Bandido with a Tsunami to win the Survival of the Fittest match for the ROH World Championship in San Antonio. Hechicero, Beast Mortos, Matt Sydal and Marcus Mathers were also in the six-man elimination match. Bandido had held the title for 607 days.",
       src="POST Wrestling", url="https://www.postwrestling.com/2026/12/05/roh-final-battle-2026-results-mark-davis-becomes-roh-world-champion-after-survival-of-the-fittest/"),
  dict(date="2026-12-04", promo="aew", cat="title", official=False, who="Adam Priest and Mina Shirakawa",
       hl="Adam Priest and Mina Shirakawa leave Final Battle with ROH TV titles",
       dek="Adam Priest beat champion Action Andretti and El Phantasmo for the ROH World Television Championship. Mina Shirakawa beat Zayda Steel for the vacant ROH Women's World Television Championship, which Red Velvet had given up.",
       src="PWMania", url="https://www.pwmania.com/roh-final-battle-results-december-4-2026"),
  dict(date="2026-12-04", promo="aew", cat="title", official=False, who="Athena",
       hl="Athena, Deonna Purrazzo and Lee Moriarty keep their ROH titles",
       dek="Athena retained the ROH Women's World Championship over Hyan. Deonna Purrazzo kept the Women's Pure title against Emi Sakura, and Lee Moriarty made Wheeler Yuta submit to keep the Pure Championship.",
       src="PWMania", url="https://www.pwmania.com/roh-final-battle-results-december-4-2026"),

  # ---- WWE SmackDown Dec 4 ----
  dict(date="2026-12-04", promo="wwe", cat="event", official=True, who="Kevin Owens", home=True, htags="rivalries",
       hl="Kevin Owens challenges Sami Zayn for the Undisputed WWE title at Wrestlepalooza",
       dek="Kevin Owens hit Sami Zayn with a Stunner, and Penta pinned Johnny Gargano with the Mexican Destroyer as Penta and Cody Rhodes beat Zayn and Gargano. Owens then challenged Zayn for the Undisputed WWE Championship at Wrestlepalooza in Perth.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-12-04"),
  dict(date="2026-12-04", promo="wwe", cat="event", official=True, who="Chelsea Green",
       hl="Chelsea Green pins Tiffany Stratton and gets a WWE Women's title match in Perth",
       dek="Chelsea Green and Paige beat Tiffany Stratton and Blake Monroe, with Green pinning the WWE Women's Champion. Green faces Stratton for the title at Wrestlepalooza on December 12 in Perth.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-12-04"),
  dict(date="2026-12-04", promo="wwe", cat="title", official=True, who="Jacy Jayne",
       hl="Jacy Jayne keeps the Women's United States title with help from Fatal Influence",
       dek="Jacy Jayne retained the Women's United States Championship over Tatum Paxley after Fatal Influence got involved. Paxley nearly won with a 450. The Irresistible Forces then attacked Paxley and Charlotte Flair. Rey Fenix also beat Damian Priest by disqualification when Priest hit him with a TV monitor.",
       src="WWE.com", url="https://www.wwe.com/shows/smackdown/2026-12-04"),

  # ---- TNA iMPACT Dec 3 (Calgary) ----
  dict(date="2026-12-03", promo="tna", cat="event", official=True, who="Rich Swann",
       hl="Rich Swann wins the Triple Threat Revolver and earns a shot at Leon Slater",
       dek="Rich Swann pinned Zer0 with a Phoenix Splash to win the 10-man Triple Threat Revolver in Calgary. He gets a TNA World Championship match against Leon Slater. TNA has not set a date.",
       src="TNA Wrestling", url="https://tnawrestling.com/news/tna-thursday-night-impact-on-amc-results-december-3-2026"),
  dict(date="2026-12-03", promo="tna", cat="title", official=True, who="Jason Hotch",
       hl="Jason Hotch keeps the International title, then Fabian Aichner attacks his knee",
       dek="Jason Hotch pinned Fabian Aichner with the Disaster Piece to retain the TNA International Championship. Aichner went after Hotch's leg with steel afterward. AJ Francis faces Ricky Sosa next week, and the winner gets Hotch.",
       src="TNA Wrestling", url="https://tnawrestling.com/news/tna-thursday-night-impact-on-amc-results-december-3-2026"),

  # ---- AEW Dynamite / Collision special Dec 2 (Laredo) ----
  dict(date="2026-12-02", promo="aew", cat="title", official=True, who="Will Ospreay", lead=True, mono="Dynamite in Laredo", home=True, htags="titles",
       hl="Will Ospreay gives up the AEW World title because he is not medically cleared",
       dek="Will Ospreay opened the Dynamite and Collision special in Laredo by vacating the AEW World Championship. He said he passed his eye tests after MJF's attack at Full Gear but failed two of ten clearance drills, and handed the belt to a referee. He did not give a return date.",
       src="Fightful", url="https://www.fightful.com/wrestling/will-ospreay-vacates-aew-world-title-due-to-injury/"),
  dict(date="2026-12-02", promo="aew", cat="event", official=False, who="Kyle Fletcher",
       hl="Kyle Fletcher earns the Worlds End title match against MJF",
       dek="Kyle Fletcher pinned Mark Davis with an over-the-shoulder powerslam in a three-way with Mistico. The win puts him in MJF's ladder match for the vacant AEW World Championship at Worlds End.",
       src="Wrestling Inc", url="https://www.wrestlinginc.com/2333182/aew-dynamite-collision-december-2-2026-results/"),
  dict(date="2026-12-02", promo="aew", cat="event", official=False, who="Continental Classic",
       hl="Ciampa beats Jon Moxley as the Continental Classic tightens",
       dek="Ciampa pulled off his knee brace and pinned Continental Champion Jon Moxley. Orange Cassidy beat Nick Wayne in the Gold League, while Brody King beat Jay White and Adam Page beat Konosuke Takeshita in the Blue. That leaves Ciampa and Cassidy on six points in the Gold League, and White and King on six in the Blue.",
       src="Wrestling Inc", url="https://www.wrestlinginc.com/2333182/aew-dynamite-collision-december-2-2026-results/"),
  dict(date="2026-12-02", promo="aew", cat="title", official=False, who="Mercedes Mone",
       hl="Mercedes Mone and Queen Aminata both retain in Laredo",
       dek="Mercedes Mone kept the AEW Women's World Championship over Marina Shafir with the Mone Maker. Queen Aminata retained the TBS Championship against Billie Starkz, then Athena attacked her.",
       src="Wrestling Inc", url="https://www.wrestlinginc.com/2333182/aew-dynamite-collision-december-2-2026-results/"),
  dict(date="2026-12-02", promo="aew", cat="business", official=False, who="AEW Revolution", home=True, htags="matches",
       hl="AEW books SoFi Stadium for Revolution on April 10, 2027",
       dek="Tony Khan announced that AEW Revolution will be held at SoFi Stadium in Los Angeles on Saturday, April 10, 2027. Wrestling Inc noted the date lands on what is expected to be WrestleMania weekend.",
       src="Wrestling Inc", url="https://www.wrestlinginc.com/2334021/aew-revolution-2027-sofi-stadium-wwe-wrestlemania-weekend/"),

  # ---- WWE NXT Dec 1 ----
  dict(date="2026-12-01", promo="nxt", cat="event", official=True, who="Zilla Fatu",
       hl="Zilla Fatu wins a four-way and gets Jackson Drake at TLC",
       dek="Zilla Fatu pinned Tristan Angels with the Triple Z in a four-way that also had Kam Hendrix and EK Prosper. He challenges Jackson Drake for the NXT North American Championship at TLC.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-12-01/results"),
  dict(date="2026-12-01", promo="nxt", cat="event", official=True, who="Izzi Dame",
       hl="Izzi Dame will defend in a five-way tables elimination match at TLC",
       dek="Robert Stone booked Izzi Dame to defend the NXT Women's North American Championship against Zaria, Wren Sinclair, Kali Armstrong and Lizzy Rain in a Fatal 5-Way Tables Elimination match at TLC. Grayson Waller and Mason Rook also had a heated face-off ahead of their NXT title match.",
       src="WWE.com", url="https://www.wwe.com/shows/wwenxt/2026-12-01/results"),

  # ---- WWE Raw Nov 30 ----
  dict(date="2026-11-30", promo="wwe", cat="retirement", official=True, who="Rey Mysterio", home=True, htags="roster",
       hl="Rey Mysterio announces his retirement tour",
       dek="Rey Mysterio came out with Team Mexico after its Survivor Series win and said his retirement tour starts now. He talked about Eddie Guerrero and lucha libre. WWE has not announced dates.",
       src="WWE.com", url="https://www.wwe.com/shows/raw/2026-11-30/results"),
  dict(date="2026-11-30", promo="wwe", cat="title", official=True, who="IYO SKY",
       hl="IYO SKY keeps the Women's Intercontinental title over Sol Ruca",
       dek="IYO SKY retained the Women's Intercontinental Championship with the Over the Moonsault, and Lyra Valkyria attacked her afterward. Penta and Je'Von Evans also kept the World Tag Team Championship against Los Americanos.",
       src="WWE.com", url="https://www.wwe.com/shows/raw/2026-11-30/results"),
  dict(date="2026-11-30", promo="wwe", cat="event", official=True, who="Roman Reigns",
       hl="The 946 beat down Roman Reigns again after he comes for them alone",
       dek="World Heavyweight Champion Roman Reigns went after The 946 by himself and was attacked. Earlier, Bronco Nima and Lucien Price beat Otis and Akira Tozawa with Paid in Full. LA Knight and Seth Rollins also teamed up to beat Dominik Mysterio and JD McDonagh.",
       src="WWE.com", url="https://www.wwe.com/shows/raw/2026-11-30/results"),

  # ---- Business ----
  dict(date="2026-12-01", promo="wwe", cat="business", official=False, who="WWE Raw",
       hl="Raw slips to 2.2 million Netflix views for the Nov. 23 episode",
       dek="The November 23 Raw drew 2.2 million views in its first week on Netflix, down from 2.3 million, per Wrestlenomics. It ranked 10th worldwide and sixth in the U.S., its lowest weekly total this fall.",
       src="Wrestling Inc", url="https://www.wrestlinginc.com/2333065/wwe-raw-viewership-ratings-report-november-23-2026/"),
  # =============== end week of November 30 - December 6, 2026 ===============
'''

ANCHOR = "DISPATCHES = ["


def main():
    full = os.path.join(ROOT, LF)
    s = open(full, encoding="utf-8").read()
    if ANCHOR not in s:
        raise SystemExit("ANCHOR NOT FOUND in %s" % LF)
    if MARKER in s:
        print("  already present, skipping: " + MARKER)
    else:
        s = s.replace(ANCHOR, ANCHOR + NOV30_WEEK, 1)
        open(full, "w", encoding="utf-8").write(s)
        print("  inserted: " + MARKER)
    print("done")


if __name__ == "__main__":
    main()
