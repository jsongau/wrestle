#!/usr/bin/env python3
"""Viewing Gallery generator.
Emits, from the WEEKS data:
  /media/w/<slug>/index.html   -> one crawlable page per video (autoplay player + VideoObject schema)
  /gallery/<YYYY-MM-DD>/        -> one week's master-detail gallery (cards LINK to the video pages)
  /gallery/                     -> archive hub: full weekly TV schedule calendar + SEO copy + FAQ
Also: patches the homepage This-Week widget facades to link to the video pages,
and injects all new URLs into sitemap.xml. Run then `python3 build/apply_shell.py`.
To add a week: append a dict to WEEKS and re-run. Pages carry universal-shell stubs.
ROOT overridable: WL_ROOT=/path/to/repo python3 build/build_gallery.py
Networks verified 2026-07-28 — see data/research-weekly-schedule.md (do not "fix" back):
  Raw=Netflix · SmackDown=USA/Peacock · NXT=The CW · AEW=TBS/TNT+HBO Max · TNA=AMC/AMC+.
"""
import os, re, calendar, datetime, json

ROOT = os.environ.get("WL_ROOT", "/root/wwe")
BASE = "https://wrestlelore.com"

# ---- streaming homes, PER SHOW (US, verified 2026-07-28) ----
NETFLIX = "https://www.netflix.com/tudum/articles/how-to-watch-wwe-on-netflix"
PEACOCK = "https://www.peacocktv.com/sports/wwe"
CWAPP   = "https://www.cwtv.com/shows/wwe-nxt/"
HBOMAX  = "https://www.hbomax.com/aew"
AMCPLUS = "https://www.amcplus.com"
ESPN    = "https://www.espn.com/wwe/"  # WWE Premium Live Events (US) moved to ESPN's DTC app in 2026
FOXNATION = "https://nation.foxnews.com/real-american-freestyle-nation/"
SHOWNET = {  # show -> (streaming label, url)
  "Raw": ("Netflix", NETFLIX), "SmackDown": ("Peacock", PEACOCK), "NXT": ("The CW", CWAPP),
  "Dynamite": ("HBO Max", HBOMAX), "Collision": ("HBO Max", HBOMAX), "iMPACT": ("AMC+", AMCPLUS),
  "SummerSlam": ("ESPN", ESPN), "RAF": ("Fox Nation", FOXNATION),
  "Sunday Night's Main Event": ("Peacock", PEACOCK), "All In": ("HBO Max", HBOMAX),
  "WrestleDream": ("HBO Max", HBOMAX), "Full Gear": ("HBO Max", HBOMAX), "Crown Jewel": ("ESPN", ESPN), "Survivor Series": ("ESPN", ESPN),
  "Money in the Bank": ("ESPN", ESPN), "Halloween Havoc": ("The CW", CWAPP),
}
def shownet(label):
    return SHOWNET.get(label.split("·")[0].strip(), ("Netflix", NETFLIX))

SHOWS  = {"WWE": "Raw & SmackDown", "AEW": "Dynamite & Collision", "TNA": "iMPACT", "NXT": "NXT", "RAF": "Real American Freestyle"}
TABNET = {"WWE": "Raw · Netflix — SmackDown · USA/Peacock", "AEW": "TBS/TNT · HBO Max",
          "TNA": "iMPACT · AMC & AMC+", "NXT": "NXT · The CW", "RAF": "RAF · Fox Nation"}
WATCHLINKS = {
  "WWE": ('<a class="tw-net" href="%s" target="_blank" rel="noopener">Raw on Netflix</a>'
          '<a class="tw-net" href="%s" target="_blank" rel="noopener">SmackDown on Peacock</a>' % (NETFLIX, PEACOCK)),
  "AEW": '<a class="tw-net" href="%s" target="_blank" rel="noopener">AEW on TBS/TNT · stream on HBO Max</a>' % HBOMAX,
  "TNA": '<a class="tw-net" href="%s" target="_blank" rel="noopener">iMPACT on AMC · stream on AMC+</a>' % AMCPLUS,
  "NXT": '<a class="tw-net" href="%s" target="_blank" rel="noopener">NXT live on The CW</a>' % CWAPP,
  "RAF": '<a class="tw-net" href="%s" target="_blank" rel="noopener">RAF on Fox Nation</a>' % FOXNATION,
}
ORDER = ["WWE", "AEW", "TNA", "NXT", "RAF"]
# full creator names + show display names for the media-page one-card-per-show grid
CREATOR = {"WWE":"WWE","NXT":"WWE","AEW":"All Elite Wrestling","TNA":"TNA Wrestling","NJPW":"New Japan Pro-Wrestling","TKO":"WWE","RAF":"Real American Freestyle"}
SHOWNAME = {"Survivor Series":"WWE Survivor Series: WarGames","Raw":"WWE Raw","NXT":"WWE NXT","Dynamite":"AEW Dynamite","iMPACT":"TNA iMPACT","SmackDown":"WWE SmackDown","Collision":"AEW Collision","SummerSlam":"WWE SummerSlam","Sunday Night's Main Event":"WWE Sunday Night's Main Event","All In":"AEW All In: London","WrestleDream":"AEW WrestleDream","Full Gear":"AEW Full Gear","Crown Jewel":"WWE Crown Jewel","Money in the Bank":"WWE Money in the Bank","Halloween Havoc":"NXT Halloween Havoc","RAF":"Real American Freestyle"}
SHOWORDER = ["SummerSlam","Sunday Night's Main Event","All In","WrestleDream","Money in the Bank","Halloween Havoc","Crown Jewel","Full Gear","Survivor Series","RAF","Raw","NXT","Dynamite","iMPACT","SmackDown","Collision"]

# ---- the recurring weekly TV grid (Mon=0..Sun=6) + dated specials ----
SCHEDULE = {
  0: [("WWE", "Raw", "Netflix")],
  1: [("WWE", "NXT", "The CW")],
  2: [("AEW", "Dynamite", "TBS · HBO Max")],
  3: [("TNA", "iMPACT", "AMC · AMC+")],
  4: [("WWE", "SmackDown", "USA · Peacock")],
  5: [("AEW", "Collision", "TNT · HBO Max")],
  6: [],
}
SPECIALS = {  # date -> (company, event, note)  — PLEs/specials on their REAL dates
  datetime.date(2026, 7, 18): ("WWE", "Saturday Night's Main Event", "MSG · NBC · Peacock"),
  datetime.date(2026, 7, 26): ("AEW", "Redemption", "Montreal · HBO Max · PPV"),
  datetime.date(2026, 8, 1): ("WWE", "SummerSlam", "Night 1 · Minneapolis · ESPN"),
  datetime.date(2026, 8, 2): ("WWE", "SummerSlam", "Night 2 · Minneapolis · ESPN"),
  datetime.date(2026, 8, 30): [("AEW", "All In: London", "Wembley Stadium · HBO Max"),
                               ("WWE", "NXT Heatwave", "Edinburg, TX · The CW")],
  datetime.date(2026, 9, 6): ("WWE", "Sunday Night's Main Event", "State Farm Arena · Atlanta"),
  datetime.date(2026, 7, 11): ("RAF", "RAF Georgia", "Tbilisi · Fox Nation"),
  datetime.date(2026, 7, 18): ("RAF", "RAF 11", "Milwaukee · Fox Nation"),
  datetime.date(2026, 8, 22): ("RAF", "RAF 12", "Cleveland · Fox Nation"),
  datetime.date(2026, 9, 30): ("AEW", "A Tribute to PAC", "Dynamite special · Pittsburgh · TBS"),
  datetime.date(2026, 10, 6): ("AEW", "Grand Slam Paris", "Dynamite · Adidas Arena · TBS · HBO Max"),
  datetime.date(2026, 10, 10): [("WWE", "Money in the Bank", "New Orleans · ESPN"),
                                ("AEW", "Grand Slam Paris", "Collision · Adidas Arena · TNT · HBO Max")],
  datetime.date(2026, 10, 11): ("TNA", "Bound for Glory", "Yuengling Center · Tampa"),
  datetime.date(2026, 10, 17): ("AEW", "WrestleDream", "Orlando · PPV · HBO Max"),
  datetime.date(2026, 10, 31): ("WWE", "NXT Halloween Havoc", "Orlando · The CW"),
  datetime.date(2026, 11, 7): ("WWE", "Crown Jewel", "ANB Arena · Riyadh · ESPN"),
  datetime.date(2026, 11, 14): ("AEW", "Full Gear", "Phoenix · PPV · HBO Max"),
  datetime.date(2026, 11, 28): ("WWE", "Survivor Series: WarGames", "Daikin Park · Houston · ESPN"),
}
CHIPCLS = {"RAF": "raf", "Raw": "wwe", "SmackDown": "wwe", "NXT": "nxt", "Dynamite": "aew", "Collision": "aew", "iMPACT": "tna"}

WEEKS = [
  {"week":"2026-11-30","label":"Week of November 30, 2026","start":datetime.date(2026,11,30),"promos":{
     "WWE":[('e3kVDevHjak','2026-11-30','Raw · Seth Rollins & LA Knight vs. Dominik Mysterio & JD McDonagh'),('21EhgtERS7U','2026-11-30','Raw · LA Knight confronts Seth Rollins about Survivor Series'),('-VLObomZ9vw','2026-11-30','Raw · Stephanie Vaquer and Bayley brawl with The Judgment Day'),('tag_5lFyP4Y','2026-12-01','NXT · Dion Lennox vs. Daga vs. Lexis King in a Triple Threat'),('N7YDzBZHibc','2026-12-01',"NXT · Vanity Project's TLC Triple Threat for the NXT Tag Team Title is set"),('kbaDBhSAkAg','2026-12-04','SmackDown · Cody Rhodes & Penta vs. Sami Zayn & Johnny Gargano'),('10YHWeBAIIk','2026-12-04','SmackDown · CM Punk calls out Cody Rhodes and Penta'),('10QN2YzyE8A','2026-12-04','SmackDown · Chelsea Green & Paige vs. Tiffany Stratton & Blake Monroe')],
     "AEW":[('yP2Cx4nkXos','2026-12-02','Dynamite · Will Ospreay addresses the AEW World Championship'),('qn4J4drP8fc','2026-12-02','Dynamite · Kyle Fletcher vs. Mistico vs. Mark Davis for a Worlds End title shot')],
     "TNA":[('obOCKk1MHPU','2026-12-03','iMPACT · Triple Threat Revolver for a World Title shot'),('hO_jJnYdmWc','2026-12-03','iMPACT · The Elegance Brand poster reveal')]
  }},
  {"week":"2026-11-23","label":"Week of November 23, 2026","start":datetime.date(2026,11,23),"promos":{
     "WWE":[('ySifeUCad2I','2026-11-23','Raw · The Bloodline and The 946 stand off before WarGames'),('hEzg73WBBRs','2026-11-23','Raw · Team USA makes its final pick'),('aNsut1Wo3lw','2026-11-23','Raw · Rey Mysterio names his last Team Mexico pick'),('QMGCJm7Hmsk','2026-11-23','Raw · Liv Morgan and Becky Lynch get ready for Survivor Series'),('CBZLJly1fik','2026-11-23','Raw · Rey Mysterio and Americano vs. Dominik Mysterio and JD McDonagh'),('klvoJza2VK0','2026-11-27',"SmackDown · Danhausen's Friendsgiving"),('objDhMbRT1A','2026-11-27','SmackDown · Full highlights from the November 27 episode'),('0rgr9IBkycw','2026-11-27','SmackDown · Kevin Owens and Finn Bálor vs. Gunther and Sami Zayn'),('VqHLgVcaQzg','2026-11-27','SmackDown · CM Punk refuses to accept Seth Rollins on Team USA'),('WIBhRQFWY_s','2026-11-27',"SmackDown · Alexa Bliss and Tatum Paxley chase the Women's Tag Team Titles"),('sw3MYJ65Ork','2026-11-28','Survivor Series · Full Survivor Series: WarGames 2026 highlights from Houston'),('Jauwq--4OCQ','2026-11-28','Survivor Series · Team USA vs. Team Mexico in a traditional elimination match'),('PF7iL1uNdCU','2026-11-28',"Survivor Series · Liv Morgan vs. Becky Lynch for the Women's World Title"),('GcvrwSx88S0','2026-11-28','Survivor Series · Top 10 moments from Survivor Series: WarGames')],
     "AEW":[('8QOeq0CCbQM','2026-11-25','Dynamite · Jon Moxley vs. Kevin Knight in the Continental Classic Gold League'),('XByacdK06yg','2026-11-25','Dynamite · Orange Cassidy vs. Mike Bailey in the Continental Classic Gold League'),('dWc2HUrcO8I','2026-11-25','Dynamite · The Continental Classic field speaks on Thanksgiving Eve'),('CxJIDN3hI48','2026-11-26','Collision · Brody King vs. Ricochet in the Continental Classic Blue League'),('sc--IkewSmk','2026-11-26','Collision · The Continental Classic field speaks on Thanksgiving')],
     "NXT":[('8y8ir1Xlklg','2026-11-24','NXT · Full highlights from the November 24 episode'),('QBXVpkizHTA','2026-11-24',"NXT · Zilla Fatu and more line up for Jackson Drake's North American Title"),('7SGkZ3hxlQg','2026-11-24','NXT · Kelani Jordan and Kendal Grey set a TLC Match')],
     "TNA":[('tuDeJycAMRY','2026-11-26','iMPACT · The Hardys, Sosa and Moose in an all-star tag'),('HtMUJ23A5MI','2026-11-26',"iMPACT · Moose's war with The System turns into a street fight")]
  }},
  {"week":"2026-11-16","label":"Week of November 16, 2026","start":datetime.date(2026,11,16),"promos":{
     "WWE":[('naX0N39EI4E','2026-11-16',"Raw · IYO SKY challenges Raquel Rodriguez for the Women's Intercontinental Title"),('YPK4qyhcQm8','2026-11-16','Raw · LA Knight vs. The Miz for a spot on Team USA'),('10rpqkf_Xg4','2026-11-16','Raw · Rey Mysterio picks Dragon Lee for Team Mexico'),('JopPOvXRX8c','2026-11-16','Raw · Fatal Influence target Stephanie Vaquer and Bayley'),('1_0HI5fYQUg','2026-11-16','Raw · Oba Femi takes aim at The Vision'),('OAnL_15VvWU','2026-11-16','Raw · John Cena explains The John Cena Classic'),('JOyxbl2OubM','2026-11-20','SmackDown · Full highlights from the November 20 episode'),('oXSP23KRSh0','2026-11-20','SmackDown · Kevin Owens vs. Gunther'),('JV4XhX_h9mg','2026-11-20','SmackDown · Damian Priest and Trick Williams collide'),('_K5AsrzSEr4','2026-11-20','SmackDown · Tiffany Stratton and Chelsea Green fight over the Crown Jewel ring')],
     "AEW":[('GYOvzNRsRLk','2026-11-18','Dynamite · Jon Moxley vs. Orange Cassidy in the Continental Classic Gold League'),('X1bTcp4UJM8','2026-11-18','Dynamite · Hangman Page vs. Bandido in the Continental Classic Blue League'),('xmBIchpXIFA','2026-11-18','Dynamite · Queen Aminata, AZM, Maya World and Mina Shirakawa in a four-way for the TBS Title'),('lVLyosxbybA','2026-11-18','Dynamite · MJF lays down a challenge for Worlds End'),('tzSoqQFzlNk','2026-11-21','Collision · Ilja Dragunov vs. El Clon for the National Title'),('ckS640l7HTM','2026-11-21','Collision · Jay White vs. Ricochet in the Continental Classic Blue League'),('y2adEyymqXs','2026-11-21','Collision · Tommaso Ciampa vs. The Jet in the Continental Classic Gold League')],
     "NXT":[('W9iWGmfm3n0','2026-11-17','NXT · Full highlights from the November 17 episode'),('-sd8W5ZPLqY','2026-11-17','NXT · Mason Rook goes after Shiloh Hill over the John Cena Classic snub'),('OEC76iFf4V0','2026-11-17','NXT · Zaria confronts Izzi Dame')],
     "TNA":[('voXHjxBtJWI','2026-11-19','iMPACT · Leon Slater vs. Nic Nemeth for the TNA World Title'),('gfVVaW5H0JA','2026-11-19','iMPACT · Bear Bronson vs. KC Navarro as The System cracks'),('ofq-Pxav4Qg','2026-11-19','iMPACT · Taryn Terrell brings The Dollhouse back')]
  }},
  {"week":"2026-11-09","label":"Week of November 9, 2026","start":datetime.date(2026,11,9),"promos":{
     "WWE":[("aJkQHuA-xRY","2026-11-09","Raw \u00b7 Full highlights from Greenville"),("xvrX_qGJEUE","2026-11-09","Raw \u00b7 Oba Femi and Bron Breakker clash"),("Bay3Ww0ZMBE","2026-11-09","Raw \u00b7 CM Punk and Cody Rhodes line up Team USA"),("Ix7JZjwTDR8","2026-11-09","Raw \u00b7 Rey Fenix chases an Intercontinental Title shot"),("CCKgz9k7QLc","2026-11-13","SmackDown \u00b7 Full highlights from the November 13 episode"),("pYI4KJpPcQo","2026-11-13","SmackDown \u00b7 Finn B\u00e1lor vs. Gunther"),("QLOlyrpQdXc","2026-11-13","SmackDown \u00b7 The Bloodline challenge The 946 to WarGames")],
     "AEW":[("zRa_9RotNNg","2026-11-11","Dynamite \u00b7 Jon Moxley and Marina Shafir vs. Jay White and Mercedes Mon\u00e9"),("c6G2JInS_A8","2026-11-11","Dynamite \u00b7 Orange Cassidy vs. David Finlay"),("QAITFb3MXMs","2026-11-14","Full Gear \u00b7 Will Ospreay vs. Kyle Fletcher for the AEW World Championship"),("WXHxiBEHkag","2026-11-14","Full Gear \u00b7 Ilja Dragunov vs. Tommaso Ciampa")],
     "NXT":[("Va5NGINDLNA","2026-11-10","NXT \u00b7 Full highlights from the November 10 episode"),("Eubvjgwha2Q","2026-11-10","NXT \u00b7 Mason Rook comes for Grayson Waller")],
     "TNA":[("vBOpR6q58bU","2026-11-12","iMPACT \u00b7 Moose vs. Samuel Shaw as the war with syX escalates")]
  }},
  {"week":"2026-11-02","label":"Week of November 2, 2026","start":datetime.date(2026,11,2),"promos":{
     "WWE":[("SqB3vG388-Y","2026-11-02","Raw \u00b7 Sami Zayn, Roman Reigns and The 946 collide before Crown Jewel"),("f8HtPEBHaAY","2026-11-02","Raw \u00b7 Chad Gable vs. Ethan Page for the Intercontinental Title"),("75EZFe2FVOk","2026-11-06","SmackDown \u00b7 Full SmackDown highlights from Nov. 6"),("FNR3r7NaLr8","2026-11-06","SmackDown \u00b7 Charlotte Flair returns to bring the fight to Jade Cargill"),("Mkbj89YOvTU","2026-11-07","Crown Jewel \u00b7 Full Crown Jewel 2026 highlights from Riyadh"),("DdHUzvlSXnc","2026-11-07","Crown Jewel \u00b7 Roman Reigns vs. Sami Zayn in a Champion vs. Champion match"),("sAT0U5M-lwg","2026-11-07","Crown Jewel \u00b7 Chelsea Green vs. Liv Morgan in a Champion vs. Champion match"),("Ku1mmxs6-eU","2026-11-07","Crown Jewel \u00b7 Penta & Je\u2019Von Evans vs. The Vision for the World Tag Team Titles")],
     "AEW":[("5vfFjoED0uo","2026-11-04","Dynamite \u00b7 The Men\u2019s Blood and Guts match from Jacksonville"),("ecnoyXbF5F0","2026-11-04","Dynamite \u00b7 The first-ever Women\u2019s Blood and Guts match"),("ADlYEpfYyW8","2026-11-07","Collision \u00b7 Chris Jericho vs. Blake Christian on the Jericho Cruise"),("mRnrmSzDlrA","2026-11-07","Collision \u00b7 Andrade El Idolo vs. Tommaso Ciampa for the National Title at sea")],
     "NXT":[("nRnVEHSsXSM","2026-11-04","NXT \u00b7 Full NXT highlights from the Wednesday edition"),("h_XxIdl8UUQ","2026-11-04","NXT \u00b7 Grayson Waller vs. CM Punk for the NXT Championship")],
     "TNA":[("xMuGttlZNBg","2026-11-05","iMPACT \u00b7 A fight for leadership of The System"),("U4-o6EN1RHE","2026-11-05","iMPACT \u00b7 Matt Hardy and Moose team up to battle syX"),("Bz-IkS_SRWQ","2026-11-05","iMPACT \u00b7 Top 10 moments from the Nov. 5 episode")]
  }},
  {"week":"2026-10-26","label":"Week of October 26, 2026","start":datetime.date(2026,10,26),"promos":{
     "WWE":[("0eGXIYO-P1Q","2026-10-26","Raw \u00b7 Full Raw highlights from the road to Crown Jewel"),("YsK4AsNyxbA","2026-10-26","Raw \u00b7 Je\u2019Von Evans confronts Sami Zayn with a WWE Title match at stake"),("7M3_wXsflBs","2026-10-26","Raw \u00b7 Penta and Je\u2019Von Evans set their sights on The Vision for Crown Jewel"),("-V3MW9oek1I","2026-10-30","SmackDown \u00b7 Full SmackDown highlights from Oct. 30"),("h76JfeGwH38","2026-10-30","SmackDown \u00b7 Chelsea Green vs. Nikki Bella for the WWE Women\u2019s Title")],
     "AEW":[("htIrq90q7os","2026-10-28","Dynamite \u00b7 Persephone vs. Queen Aminata for the TBS Championship on Fright Night"),("AJ4mQSVbrxk","2026-10-28","Dynamite \u00b7 Darby Allin vs. Josh Alexander for the TNT Championship"),("EFIrwCXb42Y","2026-10-28","Dynamite \u00b7 FTR vs. MCMG in Match 3 of their best-of-five series"),("hmBXeSQBU0M","2026-10-31","Collision \u00b7 Ilja Dragunov vs. The Beast Mortos match highlights on Fright Night"),("aoaP-l94iL8","2026-10-31","Collision \u00b7 Tommaso Ciampa vs. Matt Sydal match highlights")],
     "NXT":[("NZiNpxroQFU","2026-10-27","NXT \u00b7 Full NXT highlights from Oct. 27"),("BtJr4hoOjOM","2026-10-27","NXT \u00b7 IYO SKY confronts NXT Women\u2019s Champion Kelani Jordan"),("6RYUSVFlNK8","2026-10-31","Halloween Havoc \u00b7 Full NXT Halloween Havoc 2026 highlights"),("D1PKUXWpgQQ","2026-10-31","Halloween Havoc \u00b7 CM Punk sets his sights on the NXT Championship")],
     "TNA":[("mWmg9yxqWOA","2026-10-29","iMPACT \u00b7 The Elegance Brand with the Knockouts TV Title on the line"),("64VDQTCL_qo","2026-10-29","iMPACT \u00b7 The Hardys enter the Slaughterhouse syX match")]
  }},
  {"week":"2026-10-19","label":"Week of October 19, 2026","start":datetime.date(2026,10,19),"promos":{
     "WWE":[("DzI0WJ2wAeA","2026-10-19","Raw \u00b7 Full highlights from the October 19 episode"),("pegduMc7iz0","2026-10-19","Raw \u00b7 Roman Reigns and The Bloodline brawl with The 946"),("o77YX3Y3iHw","2026-10-23","SmackDown \u00b7 Full highlights from the October 23 episode"),("J8-LoOkVlu8","2026-10-23","SmackDown \u00b7 Sami Zayn and Trick Williams in a heated war of words"),("GvTXi9FnYE0","2026-10-23","SmackDown \u00b7 Giulia vs. Blake Monroe in a Street Fight")],
     "AEW":[("NnH-WQGnWqs","2026-10-21","Dynamite \u00b7 Ilja Dragunov's first AEW match, against Speedball Mike Bailey"),("--UYvkLQ_Zo","2026-10-21","Dynamite \u00b7 Swerve Strickland challenges Hangman Page and Brodido to Texas Death"),("ezbMxvl5sww","2026-10-24","Collision \u00b7 FTR vs. MCMG, Match 2 of their best-of-five series"),("TwjzFHztZwg","2026-10-24","Collision \u00b7 Will Ospreay and Adam Copeland send messages ahead of Blood & Guts")],
     "NXT":[("goVFi-Teeco","2026-10-20","NXT \u00b7 Full highlights from the October 20 episode"),("3winZfXdUNc","2026-10-20","NXT \u00b7 Grayson Waller and Tony D'Angelo get personal before Halloween Havoc"),("k3GHL0fobTA","2026-10-20","NXT \u00b7 Cruz Montana vs. Dion Lennox, full match")],
     "TNA":[("U_nNxHDxibU","2026-10-22","iMPACT \u00b7 Top 10 moments from the October 22 episode"),("YjwtCLhHo70","2026-10-22","iMPACT \u00b7 Mustafa Ali vs. Jason Hotch, two out of three falls for the International Title")]
  }},
  {"week":"2026-10-12","label":"Week of October 12, 2026","start":datetime.date(2026,10,12),"promos":{
     "WWE":[("rHKHFFlCpls","2026-10-12","Raw \u00b7 Full highlights from the night after Money in the Bank"),("0xwh2q3TTGU","2026-10-12","Raw \u00b7 Carmelo Hayes returns and links up with The 946"),("8bRNBpRwhVw","2026-10-12","Raw \u00b7 Stephanie Vaquer and Becky Lynch come face to face"),("I7wLECprNmE","2026-10-16","SmackDown \u00b7 Full highlights from the October 16 episode"),("KuekusBw0I0","2026-10-16","SmackDown \u00b7 Trick Williams confronts Sami Zayn, full segment")],
     "AEW":[("Jmf8Q3birXI","2026-10-14","Dynamite \u00b7 Adam Copeland vs. Josh Alexander in a Clockwork Carnage qualifier"),("Ea83I7d2QKQ","2026-10-14","Collision \u00b7 Ricochet vs. Ace Austin in a Clockwork Carnage qualifier"),("xB07Mxfv2d0","2026-10-17","WrestleDream \u00b7 Eight men, 15 minutes: Clockwork Carnage for the AEW World Title"),("P0TE0pJQBEs","2026-10-17","WrestleDream \u00b7 Mercedes Mon\u00e9 vs. Thekla for the AEW Women's World Title"),("xkr1pp0td8k","2026-10-17","WrestleDream \u00b7 Jon Moxley vs. Mark Davis for the Continental Title")],
     "NXT":[("RmjVgU9xmic","2026-10-13","NXT \u00b7 Full highlights from the October 13 episode"),("FxSlmVcVrDE","2026-10-13","NXT \u00b7 Tony D'Angelo vs. Myles Borne, No. 1 contender's match"),("cBng8Dx8e-8","2026-10-13","NXT \u00b7 La Catalina puts her title on the line against Kali Armstrong")],
     "TNA":[("_D58O42useg","2026-10-15","iMPACT \u00b7 Top 10 moments from the October 15 episode"),("ggUNRxJeGus","2026-10-15","iMPACT \u00b7 Ladder match to crown a No. 1 contender for the World Title")]
  }},
  {"week":"2026-10-05","label":"Week of October 5, 2026","start":datetime.date(2026,10,5),"promos":{
     "WWE":[("JKIoKnddk6w","2026-10-05","Raw \u00b7 Full Raw highlights from October 5"),("9PujVmWmMPs","2026-10-05","Raw \u00b7 Stephanie Vaquer\u2019s title defense against Liv Morgan and Becky Lynch is set"),("sI_ybVcAoDg","2026-10-09","SmackDown \u00b7 Full SmackDown highlights from October 9"),("vntAtKBSvTU","2026-10-09","SmackDown \u00b7 Finn B\u00e1lor steps in for Danhausen against Gunther"),("tqKWX4KGCWA","2026-10-10","Money in the Bank \u00b7 Full Money in the Bank 2026 highlights from New Orleans"),("G-7EjvVBAVg","2026-10-10","Money in the Bank \u00b7 Men\u2019s Money in the Bank Ladder Match"),("GnJrAi_JNxs","2026-10-10","Money in the Bank \u00b7 Women\u2019s Money in the Bank Ladder Match")],
     "AEW":[("9sEIfT6bHxA","2026-10-06","Dynamite \u00b7 Will Ospreay vs. Kazuchika Okada for the AEW World Title in Paris"),("7nxbSmSMg9Q","2026-10-10","Collision \u00b7 Andrade El \u00cddolo vs. Michael Oku for the National Title in Paris"),("kKZYpZcAOJ4","2026-10-10","Collision \u00b7 The Young Bucks vs. The Dogs for the World Tag Team Titles")],
     "NXT":[("Cbl-XT98afg","2026-10-06","NXT \u00b7 Full NXT highlights from October 6"),("z-Ayr6Rx_kk","2026-10-06","NXT \u00b7 Women\u2019s Title No. 1 Contender\u2019s Battle Royal")],
     "TNA":[("RJQAPwjSh-g","2026-10-08","iMPACT \u00b7 The Hardys, the Nemeths and Leon Slater have the final say before Bound for Glory")]
  }},
  {"week":"2026-09-28","label":"Week of September 28, 2026","start":datetime.date(2026,9,28),"promos":{
     "WWE":[("5DqLNdXL4KY","2026-09-28","Raw \u00b7 Full Raw highlights from September 28"),("mL_qGBlNlqI","2026-09-28","Raw \u00b7 Bron Breakker goes after Penta and Je\u2019Von Evans"),("4zQriQDeXmo","2026-09-28","Raw \u00b7 The Bloodline and The 946 collide in a wild brawl"),("6oRhs4Rc2-k","2026-10-02","SmackDown \u00b7 Full SmackDown highlights from October 2"),("DneaKLfiW20","2026-10-02","SmackDown \u00b7 Tiffany Stratton fights for a spot in the Money in the Bank ladder match")],
     "AEW":[("4PiMzesL3mM","2026-09-30","Dynamite \u00b7 Will Ospreay vs. Ricochet on A Tribute to PAC"),("s0E6uWKvuXQ","2026-09-30","Dynamite \u00b7 The Elite vs. The Don Callis Family on A Tribute to PAC"),("6oV6DT_YfSA","2026-10-03","Collision \u00b7 Jon Moxley vs. Jake Doyle"),("KpsVJqa4_sU","2026-10-03","Collision \u00b7 The Death Riders vs. The Bang Bang Gang")],
     "NXT":[("bl67qUd7Tqc","2026-09-29","NXT \u00b7 Full NXT highlights from September 29"),("R1Q5clsjcVk","2026-09-29","NXT \u00b7 Zaria vs. Thea Hail for the Women\u2019s North American Title")],
     "TNA":[("BZqCi-nqckE","2026-10-01","iMPACT \u00b7 Order 4 erupt on the road to Bound for Glory"),("jRpujxrW0qU","2026-10-01","iMPACT \u00b7 BDE\u2019s first TNA singles match with a Bound for Glory spot at stake")]
  }},
  {"week":"2026-09-21","label":"Week of September 21, 2026","start":datetime.date(2026,9,21),"promos":{
     "WWE":[("Eod0YsUxGwQ","2026-09-21","Raw \u00b7 Penta fights off The Judgment Day in Raw highlights from San Antonio"),("Rkr6Yw1WOrI","2026-09-21","Raw \u00b7 Penta qualifies for Money in the Bank after Solo Sikoa\u2019s abduction")],
     "AEW":[("ETANjtz_Rmg","2026-09-23","Dynamite \u00b7 Persephone vs Hyan for the TBS Championship match highlights"),("4DrtpslLWTk","2026-09-23","Dynamite \u00b7 Jon Moxley vs Dezmond Xavier match highlights"),("n682IQt55s4","2026-09-23","Dynamite \u00b7 Cage and Cope, FTR and The Young Bucks preview All Out")],
     "NXT":[("jh8GHTPNcFE","2026-09-22","NXT \u00b7 Full highlights from the Dusty Classic premiere on The CW"),("4Quvhy8Oo7M","2026-09-22","NXT \u00b7 Top 10 NXT moments from the Dusty Classic episode")],
     "TNA":[("rWAbJEEBDhM","2026-09-24","iMPACT \u00b7 Mustafa Ali defends International Title in a triple threat classic")]
  }},
  {"week":"2026-09-14","label":"Week of September 14, 2026","start":datetime.date(2026,9,14),"promos":{
     "WWE":[("t7m12y_xvr0","2026-09-14","Raw \u00b7 Roman Reigns vs. Penta World Heavyweight Title match highlights from Mexico City"),("bXaM4W2nquo","2026-09-14","Raw \u00b7 Penta reacts to his match against Roman Reigns in a WWE digital exclusive"),("qLCQyYed-dI","2026-09-18","SmackDown \u00b7 Kevin Owens steps up to challenge new champion Sami Zayn for the WWE Title"),("efd8w7YrrR4","2026-09-18","SmackDown \u00b7 CM Punk blasts Kevin Owens with the title as Sami Zayn retains the WWE Championship")],
     "AEW":[("3nVvKLNsxyU","2026-09-16","Dynamite \u00b7 Will Ospreay fights off the Death Riders and The Dogs"),("kutouK73ozY","2026-09-19","Collision \u00b7 PAC challenges Andrade El Idolo to a National Title match at All Out"),("AfAchQFBqlU","2026-09-19","Collision \u00b7 Jon Moxley vs Zachary Wentz match highlights")],
     "NXT":[("TfC5onUse0w","2026-09-15","NXT \u00b7 Tony D'Angelo vs. Saquon Shugars vs. Mason Rook triple threat highlights")],
     "TNA":[("PUXKEyMbXpQ","2026-09-17","iMPACT \u00b7 Moose puts his TNA career on the line against Frankie Kazarian")],
     "RAF":[("IR3ZKkuwcoo","2026-09-18","RAF \u00b7 Khamzat Chimaev vs. Gilbert Burns full highlights from RAF 13")]
  }},
  {"week":"2026-09-07","label":"Week of September 7, 2026","start":datetime.date(2026,9,7),"promos":{
     "WWE":[("xqJShWjSl54","2026-09-07","Raw \u00b7 Liv Morgan vs. Stephanie Vaquer Women's World Title match"),("G4vd2W-87mI","2026-09-07","Raw \u00b7 Bayley returns; Sol Ruca qualifies for Money in the Bank"),("lNlvNejNtDE","2026-09-11","SmackDown \u00b7 Sami Zayn wins WWE Title in chaotic match against CM Punk"),("tjle7ArGJJ0","2026-09-11","SmackDown \u00b7 Full highlights from Mexico City")],
     "AEW":[("BAyFq4bb3vg","2026-09-09","Dynamite \u00b7 Will Ospreay defends against David Finlay in a world title eliminator at Rebel Heart"),("54zi-ZL557E","2026-09-12","Collision \u00b7 The Butcher Battle Royale honors Andy Williams, won by Daniel Garcia"),("WGvgsrKVQq8","2026-09-12","Collision \u00b7 Jon Moxley vs Speedball Mike Bailey in a Continental Title eliminator")],
     "NXT":[("wV2oAkgoySU","2026-09-08","NXT \u00b7 Full highlights from the September 8 episode"),("irVQC190THI","2026-09-08","NXT \u00b7 Kelani Jordan vs. Jaida Parker, NXT Women's Championship full match")],
     "TNA":[("bKPsplrBxHc","2026-09-10","iMPACT \u00b7 Nic Nemeth vs. Matt Hardy, No DQ TNA World Title match")]
  }},
  {"week":"2026-08-31","label":"Week of August 31, 2026","start":datetime.date(2026,8,31),"promos":{
     "WWE":[("LU0-WUBQNvI","2026-08-31","Raw \u00b7 Full show highlights"),("gwdABPJQsNs","2026-08-31","Raw \u00b7 Penta vs. Rey Fenix, No. 1 Contender's Match"),("zbqhZfSAF2w","2026-08-31","Raw \u00b7 Roman Reigns Superman Punches LA Knight"),("x1HDr0olLQM","2026-09-04","SmackDown \u00b7 Full SmackDown highlights: Sept. 4, 2026"),("pv64CXrsrMo","2026-09-04","SmackDown \u00b7 FULL MATCH: CM Punk vs. Johnny Gargano for the WWE Title"),("03j8KkW7r1w","2026-09-06","Sunday Night's Main Event \u00b7 Full show highlights from State Farm Arena in Atlanta"),("bzR8FA4nPl4","2026-09-06","Sunday Night's Main Event \u00b7 Cody Rhodes vs. Randy Orton main event highlights")],
     "AEW":[("s2NfvFpUCX8","2026-08-31","All In \u00b7 Ospreay and Omega share a moment after Wembley"),("VUGjamw-kQM","2026-09-02","Dynamite \u00b7 Jon Moxley vs AR Fox match highlights"),("XPZrndkFTi0","2026-09-02","Dynamite \u00b7 Austin Creed and Kofi's first match on Dynamite"),("cAOPO1nRYFk","2026-09-02","Dynamite \u00b7 Cope calls for chairs, tables and ladders for the Tag Team Titles at All Out"),("DTt20FexAik","2026-09-05","Collision \u00b7 Andrade El Idolo vs Gabe Kidd for the AEW National Championship")]
  }},
  {"week":"2026-08-24","label":"Week of August 24, 2026","start":datetime.date(2026,8,24),"promos":{
     "WWE":[("YKkV6B4XugE","2026-08-24","Raw \u00b7 Full show highlights"),("3z-lAWwmk4w","2026-08-24","Raw \u00b7 Top 10 moments"),("h2wGqoYC5nE","2026-08-24","Raw \u00b7 Royce Keys and OTM attack The Usos"),("prGteFbrO2g","2026-08-24","Raw \u00b7 Oba Femi and Bron Breakker contract signing"),("9Le3pCbsepc","2026-08-28","SmackDown \u00b7 Full show highlights"),("Ti6LMGlWzvU","2026-08-28","SmackDown \u00b7 Top 10 moments"),("q-cGhdmje6A","2026-08-28","SmackDown \u00b7 Sami Zayn ruins the No. 1 Contender's Match"),("FSyaWfLxgpA","2026-08-28","SmackDown \u00b7 Jacy Jayne vs. Paige, Women's U.S. Title")],
     "AEW":[("w0H7dv46UhY","2026-08-30","All In \u00b7 Cold open"),("LJxwEkDzc4Q","2026-08-30","All In \u00b7 Ospreay vs. Omega, AEW World Title"),("R1Aq466zfG4","2026-08-30","All In \u00b7 The Buy In pre-show"),("LfCPoPIAAJk","2026-08-30","All In \u00b7 Post-show media scrum"),("WPdoj16in-Y","2026-08-26","Dynamite \u00b7 Moxley vs. Castagnoli, Continental Challenge Cup"),("0bduV-wWUvs","2026-08-26","Dynamite \u00b7 Will Ospreay promo in Glasgow"),("0Y7ngGOI_4s","2026-08-29","Collision \u00b7 Kyle Fletcher ambushes Takeshita")],
     "TNA":[("4pGKgB9DxyI","2026-08-27","iMPACT \u00b7 Santino Marella books the Nemeths in the main event"),("dB4z9Iy0HG0","2026-08-27","iMPACT \u00b7 Zoey Serrano debuts by attacking Indi Hartwell")],
     "NXT":[("N66zv_yR-MU","2026-08-25","NXT \u00b7 Full show highlights"),("M2aCEW7dxic","2026-08-25","NXT \u00b7 Top 10 moments"),("dJqBkDltFcg","2026-08-25","NXT \u00b7 The Heatwave Summit erupts into a brawl")]
  }},
  {"week":"2026-08-17","label":"Week of August 17, 2026","start":datetime.date(2026,8,17),"promos":{
     "WWE":[("x7ZLXWnymTM","2026-08-17","Raw \u00b7 Full show highlights"),("O0OgOIuQqdE","2026-08-17","Raw \u00b7 World Title contender tournament"),("C60srGVYAF4","2026-08-17","Raw \u00b7 Je'Von Evans and Big Cass"),("lYF8Sn5n9p8","2026-08-17","Raw \u00b7 Rey Fenix and Penta backstage"),("D2eLpXiVwLU","2026-08-21","SmackDown \u00b7 Full show highlights"),("aGwyn-uPXyw","2026-08-21","SmackDown \u00b7 Nakamura and Kyoki")],
     "AEW":[("VjYPwrh18Ds","2026-08-19","Dynamite \u00b7 Moxley vs. Jay White"),("I4wfux9M0U8","2026-08-19","Dynamite \u00b7 United Empire vs. Don Callis Family"),("VVXitdVh0do","2026-08-19","Dynamite \u00b7 TBS Title four-way"),("dV5VxSbECAA","2026-08-19","Dynamite \u00b7 Mercedes Mone vs. Willow Nightingale"),("OionnecJzTg","2026-08-19","Dynamite \u00b7 Omega and Ospreay before Wembley")],
     "TNA":[("qq9G8OpeAa8","2026-08-20","iMPACT \u00b7 Eight-man main event before Lockdown")],
     "RAF":[("XYVMMGxHjIo","2026-08-22","RAF \u00b7 RAF 12 live from Cleveland")],
     "NXT":[("nRqHmvwgzSM","2026-08-18","NXT \u00b7 Full show highlights"),("AvgvkBuJxq0","2026-08-18","NXT \u00b7 Top 10 moments"),("r4PUMGY_2sk","2026-08-18","NXT \u00b7 Zilla Fatu contract signing"),("5usYW-kZ494","2026-08-18","NXT \u00b7 Three men want Zilla Fatu"),("K0uMA3NndK4","2026-08-18","NXT \u00b7 Grey and Sinclair vs. Jordan and Armstrong")]
  }},
  {"week":"2026-08-10","label":"Week of August 10, 2026","start":datetime.date(2026,8,10),"promos":{
     "WWE":[("GXCMSoIgEFg","2026-08-10","Raw \u00b7 Full show highlights"),("A5q2GrO0-uo","2026-08-10","Raw \u00b7 Top 10 moments"),("D_MqSVQ3ZL0","2026-08-10","Raw \u00b7 Oba Femi and Bron Breakker"),("Qjl4Eii-yBc","2026-08-10","Raw \u00b7 Ruca and IYO SKY vs. Rodriguez and Perez"),("pH9jJqWmicg","2026-08-10","Raw \u00b7 Gable calls out Rey Mysterio"),("VCA4KvpfGk4","2026-08-14","SmackDown \u00b7 Full show highlights"),("hkvY1Go_TBs","2026-08-14","SmackDown \u00b7 Top 10 moments"),("pKOtHY-aF4w","2026-08-14","SmackDown \u00b7 Orton and Cody Rhodes brawl"),("a-_NK-mHZM0","2026-08-14","SmackDown \u00b7 Gunther vs. Matt Cardona"),("yWycjj9S-5g","2026-08-14","SmackDown \u00b7 Stratton and the Irresistible Forces")],
     "AEW":[("00fvprMWaUQ","2026-08-12","Dynamite \u00b7 MJF vs. Bailey vs. Wayne"),("CWYrCMOAxaA","2026-08-12","Dynamite \u00b7 TNT Championship"),("mUQINvIS9Bg","2026-08-12","Dynamite \u00b7 Jay White vs. David Finlay"),("uubAu_BizZg","2026-08-12","Dynamite \u00b7 Shida and Persephone vs. Rosa and World"),("6JmBY0_uZig","2026-08-12","Dynamite \u00b7 Swerve Strickland returns"),("T0tCzEDFklI","2026-08-15","Collision \u00b7 O'Reilly vs. Roderick Strong"),("EctZp9d8b9w","2026-08-15","Collision \u00b7 Brian Cage vs. Hechicero"),("TURL-_ruzKs","2026-08-15","Collision \u00b7 Cage and Cope confront The Elite"),("16Y_oxevb4I","2026-08-15","Collision \u00b7 Hurt Syndicate in tag action"),("x9yicprWJs4","2026-08-15","Collision \u00b7 The Demand ambush the trios champions")],
     "TNA":[("SAm8zBDnOf0","2026-08-13","iMPACT \u00b7 Lethal Lockdown returns"),("C8VWnoQQME8","2026-08-13","iMPACT \u00b7 A surprise opponent for Order 4")],
     "NXT":[("hRSA9Urs2Qg","2026-08-11","NXT \u00b7 Full show highlights"),("DrPEYpTfvm0","2026-08-11","NXT \u00b7 Top 10 moments"),("EVCpmOsMPeM","2026-08-11","NXT \u00b7 Zilla Fatu crashes NXT"),("NAguQrD08Qk","2026-08-11","NXT \u00b7 Women's North American Title"),("ibIKHBvqlss","2026-08-11","NXT \u00b7 Armstrong and Grey after the announcement")]
  }},
  {"week":"2026-08-03","label":"Week of August 3, 2026","start":datetime.date(2026,8,3),"promos":{
     "WWE":[("fhccSekCjhc","2026-08-01","SummerSlam \u00b7 Saturday full show highlights"),("-Iy_6T23ttg","2026-08-02","SummerSlam \u00b7 Sunday full show highlights"),("MXIhmvodQXM","2026-08-02","SummerSlam \u00b7 World Heavyweight Title"),("vppyXi3THwo","2026-08-01","SummerSlam \u00b7 Undisputed WWE Title"),("NWG1hYXMS0M","2026-08-01","SummerSlam \u00b7 Hell in a Cell"),("9MEIl3OR1DQ","2026-08-02","SummerSlam \u00b7 Intercontinental Title"),("8f4oQURoi_w","2026-08-01","SummerSlam \u00b7 Gunther vs. Aldis"),("gVJFzfzQIvM","2026-08-01","SummerSlam \u00b7 Women's tag showdown"),("fO_-kaEop1s","2026-08-03","Raw \u00b7 Full show highlights"),("10E5heptP-Y","2026-08-03","Raw \u00b7 Reigns, Jacob Fatu and The Usos"),("QB5WuolBBcg","2026-08-03","Raw \u00b7 The Judgment Day celebration"),("SFnI09HhTI8","2026-08-03","Raw \u00b7 Becky Lynch and Stephanie Vaquer return"),("SdWPvcyHlmU","2026-08-03","Raw \u00b7 The Judgment Day and Sol Ruca"),("jYgGZcTFZjQ","2026-08-07","SmackDown \u00b7 Full show highlights"),("0o7ogpPkENA","2026-08-07","SmackDown \u00b7 Cody Rhodes confronts CM Punk"),("yU5eRUv5V2w","2026-08-07","SmackDown \u00b7 Punk and Owens on their history"),("7EFXR7DfxyI","2026-08-07","SmackDown \u00b7 Damian Priest and R-Truth"),("m0xe4kwUwb4","2026-08-07","SmackDown \u00b7 The Irresistible Forces strike")],
     "AEW":[("KEI8LBQKpAw","2026-08-05","Dynamite \u00b7 International Title at Grand Slam Mexico"),("-EF0tHYKt-0","2026-08-05","Dynamite \u00b7 Ospreay vs. Davis street fight"),("n9wQMrhMv9Q","2026-08-05","Dynamite \u00b7 MJF and the Diamond Ring"),("hw_X82Pc6XQ","2026-08-05","Dynamite \u00b7 Cage and Cope and the Bucks vs. Death Riders"),("QWiW0jjfXpc","2026-08-05","Dynamite \u00b7 Mistico at Arena Mexico"),("Jx6QVTztjj8","2026-08-08","Collision \u00b7 Castagnoli vs. Ace Austin"),("C7u-b9zrqsI","2026-08-08","Collision \u00b7 Death Riders vs. Perry and the Gang"),("Z1ATvh0WVEc","2026-08-08","Collision \u00b7 Shida and Persephone vs. Hyan and World"),("xa1nMlsgux4","2026-08-08","Collision \u00b7 Divine Dominion and the Brawling Birds")],
     "TNA":[("2b058Fl77LA","2026-08-06","iMPACT \u00b7 World Title contract signing"),("eABmN61ZDWw","2026-08-06","iMPACT \u00b7 Knockouts World Title"),("N0gZ4ni5JAM","2026-08-06","iMPACT \u00b7 The Hardys and The Nemeths"),("jIHs3Ra4tI8","2026-08-06","iMPACT \u00b7 Santino Marella and The System"),("LI4itH3MPwY","2026-08-06","iMPACT \u00b7 Mustafa Ali and Jason Hotch")],
     "NXT":[("FtZ9kIqGG4Q","2026-08-04","NXT \u00b7 Full show highlights"),("ayayN1b6MPs","2026-08-04","NXT \u00b7 Top 10 moments"),("NQIp0_tzn4g","2026-08-04","NXT \u00b7 Grayson Waller calls his shot"),("dWExqF8Ufr0","2026-08-04","NXT \u00b7 Women's Speed Title")]
  }},
  {"week":"2026-07-27","label":"Week of July 27, 2026","start":datetime.date(2026,7,27),"promos":{
     "WWE":[("mjkfX_uZUvk","2026-07-27","Raw · Full show highlights"),("--hLGjImq-0","2026-07-27","Raw · Top 10 moments"),("saKRhf4w5TE","2026-07-27","Raw · Reigns and Rollins faceoff"),("JbIeCIKWGyc","2026-07-27","Raw · Women's Intercontinental Title"),("-3a1GBuAXRc","2026-07-27","Raw · Bloodline six-man brawl"),("LodQxNV-TT0","2026-07-31","SmackDown · Full show highlights"),("6t_F6ESsunw","2026-07-31","SmackDown · Top 10 moments"),("uGv51bdBhdY","2026-07-31","SmackDown · Gunther vs. Balor and Zayn"),("eUeu2-ZUFY4","2026-07-31","SmackDown · Fenix vs. McDonagh"),("6CtI6OF9ADk","2026-07-31","SmackDown · Haku and the MFTs")],
     "AEW":[("dJOrrGy6mZs","2026-07-29","Dynamite · Ospreay vs. Omega"),("3ycNXZil3JU","2026-07-29","Dynamite · Continental Championship"),("QBzlx965dwA","2026-07-29","Dynamite · TBS Championship"),("C0bydPx_ac0","2026-07-29","Dynamite · National Title three-way")],
     "TNA":[("xnt0CfZp7vU","2026-07-30","iMPACT · Stone vs. Threat"),("_xUtugMBRms","2026-07-30","iMPACT · Rosemary vanishes")],
     "NXT":[("uue21lg-9ek","2026-07-28","NXT · Full show highlights"),("fjDZCSmQ--8","2026-07-28","NXT · North American Title"),("oEbR8Ycp5d0","2026-07-28","NXT · Lizzy Rain vs. Izzi Dame"),("N4VYaqhr8Ts","2026-07-28","NXT · Cruz Montana confrontation")]
  }},
  {"week":"2026-07-20","label":"Week of July 20, 2026","start":datetime.date(2026,7,20),"promos":{
     "WWE":[("4e_UUsgGk7I","2026-07-20","Raw · Full show highlights"),("PUvTijJM7jY","2026-07-20","Raw · Top 10 moments"),("RxI4yvWIuRU","2026-07-24","SmackDown · Full show highlights"),("yIvKS9Aub3M","2026-07-24","SmackDown · Top 10 moments")],
     "AEW":[("XFgrft96kQc","2026-07-22","Dynamite · TNT Championship"),("lKanl86PGZ8","2026-07-22","Dynamite · Women's Tag Title"),("p5ryAl5rFvI","2026-07-22","Dynamite · Tag team main event"),("C0FSDMJAHf0","2026-07-25","Collision · Main event scene")],
     "TNA":[("am_jSHkhRXM","2026-07-23","iMPACT · World Title main event"),("ciYpd4ysD8s","2026-07-23","iMPACT · Fallout"),("EbaTy6LvQ-4","2026-07-23","iMPACT · TV Title tournament")],
     "NXT":[("gt46FaNa18E","2026-07-21","NXT · Full show highlights"),("cB_XQGhra-c","2026-07-21","NXT · Title Street Fight"),("nFUnfdu326Q","2026-07-21","NXT · A new arrival"),("6BPO4g8oFFM","2026-07-21","NXT · Grudge match")]
  }},
  {"week":"2026-07-13","label":"Week of July 13, 2026","start":datetime.date(2026,7,13),"promos":{
     "RAF":[("uLSj7bv8mMQ","2026-07-18","RAF \u00b7 RAF 11 live from Milwaukee"),("-l1jyB1k3Fo","2026-07-18","RAF \u00b7 RAF 11 opening matches"),("injIWpjSTP4","2026-07-18","RAF \u00b7 Inside RAF 11 on match day")],
     "WWE":[("F5MaGPEgNpk","2026-07-13","Raw · Full show highlights"),("HoY5Q2MEulU","2026-07-13","Raw · Top 10 moments"),("to3cS-GFBhw","2026-07-13","Raw · Evans vs. Dragon Lee gauntlet"),("f0fhFVG0S6Q","2026-07-17","SmackDown · Full show highlights"),("o1H6NTSLkTM","2026-07-17","SmackDown · Top 10 moments"),("X7QbBu7nc7M","2026-07-17","SmackDown · Four-way chaos")],
     "AEW":[("-RBTRrsa8wI","2026-07-15","Dynamite · Tag team match"),("H1UiQT5SewE","2026-07-15","Dynamite · Women's tag match"),("VgH9wRLzDis","2026-07-15","Dynamite · Fletcher vs. Komander title"),("N_d-5kFe_zE","2026-07-15","Dynamite · Main event"),("La3j1kfw60o","2026-07-15","Dynamite · Title celebration"),("aTgsJgs0kfw","2026-07-18","Collision · Singles match"),("WJ_-lFglkW4","2026-07-18","Collision · Backstage"),("1zqI39P6P1Y","2026-07-18","Collision · Ospreay vs. Brooks"),("-JwJ4m7-AtI","2026-07-18","Collision · Shida vs. Aminata title"),("llqGQlMwWf4","2026-07-18","Collision · Perry vs. Wayne")],
     "TNA":[("MufGdGZQ7DA","2026-07-16","iMPACT · X-Division Championship"),("ptlVuM7K09E","2026-07-16","iMPACT · TV Title tournament"),("xFyXTGKBLqg","2026-07-16","iMPACT · In-ring segment"),("qp8XCs-MHRI","2026-07-16","iMPACT · Backstage"),("wBcD3SJX7iY","2026-07-16","iMPACT · Heavyweight collision")],
     "NXT":[("0drmI0Tx5pA","2026-07-14","NXT · Full show highlights"),("D7XrmRr-TtU","2026-07-14","NXT · Top 10 moments"),("XRkOtmOderI","2026-07-14","NXT · Triple threat match"),("xbzzpgJG6RM","2026-07-14","NXT · Tag Team Championship")]
  }},
  {"week":"2026-07-06","label":"Week of July 6, 2026","start":datetime.date(2026,7,6),"promos":{
     "RAF":[("qGYemvUYAac","2026-07-11","RAF \u00b7 RAF Georgia full show"),("_4xneZSiDC0","2026-07-11","RAF \u00b7 RAF Georgia full broadcast"),("FdAHq4V_DhE","2026-07-11","RAF \u00b7 RAF Georgia opening matches"),("6iI2OHmk4tg","2026-07-11","RAF \u00b7 Countdown to RAF Georgia")],
     "WWE":[("WLLhAIBGYes","2026-07-06","Raw · Full show highlights"),("CaO9NYMtf0Q","2026-07-06","Raw · Top 10 moments"),("oEC0G3EbTPA","2026-07-06","Raw · Punk def. Zayn for the title"),("CmYUhl_Sj40","2026-07-10","SmackDown · Full show highlights"),("7l1LecGUU0c","2026-07-10","SmackDown · Top 10 moments"),("9ByuFejfsOk","2026-07-10","SmackDown · Keys vs. Jimmy Uso")],
     "AEW":[("I3fnU7ZLh7Y","2026-07-08","Dynamite · Omega wins the AEW World Title"),("3G4Tjv9qkNw","2026-07-08","Dynamite · Fletcher vs. Takeshita"),("jffQcqkJETM","2026-07-08","Dynamite · Jericho vs. Ciampa"),("3m0YvB2Xmek","2026-07-11","Collision · Bailey vs. Davis title"),("XOM3ayF4hf8","2026-07-11","Collision · Moxley declares war")],
     "TNA":[("4uG-F-ldUc8","2026-07-09","iMPACT · Top 10 moments"),("rZzXdXzLIWo","2026-07-09","iMPACT · Lee vs. Brookside No DQ title"),("QgihHvX9b-E","2026-07-09","iMPACT · The Hardys defend the tag titles")],
     "NXT":[("_zoiUOqb3ug","2026-07-07","NXT · Full show highlights"),("N0nMHWH2SMQ","2026-07-07","NXT · Top 10 moments"),("nGp1OpcS8ao","2026-07-07","NXT · Armstrong runs wild")]
  }},
  {"week":"2026-06-29","label":"Week of June 29, 2026","start":datetime.date(2026,6,29),"promos":{
     "WWE":[("0uv4vcBggO0","2026-06-29","Raw · Full show highlights"),("azBRmfL4IqY","2026-06-29","Raw · Top 10 moments"),("REtZ4GF6hKQ","2026-06-29","Raw · Gable def. McDonagh"),("FTYASRcqDG0","2026-07-03","SmackDown · Full show highlights"),("IRhvYdhOgTM","2026-07-03","SmackDown · Top 10 moments"),("S5mZshIt-c0","2026-07-03","SmackDown · Cargill's team def. Flair's team")],
     "AEW":[("EPPJTMFjfuY","2026-07-01","Dynamite · The Switchblade era is back on"),("UgccIioF5F0","2026-07-01","Dynamite · Omega's deal with the Devil")],
     "TNA":[("FZe78ZgBjjE","2026-07-02","iMPACT · Top 10 moments"),("CLed_zO9WOc","2026-07-02","iMPACT · The future of TNA stands up")],
     "NXT":[("y8gsHGlD3EQ","2026-06-30","NXT · Full show highlights"),("ABk_DDRL244","2026-06-30","NXT · Top 10 moments"),("nYqlQZUcOqs","2026-06-30","NXT · The Kendal Grey era begins")]
  }},
  {"week":"2026-06-22","label":"Week of June 22, 2026","start":datetime.date(2026,6,22),"promos":{
     "WWE":[("mVj8KxC3ffE","2026-06-22","Raw · Full show highlights"),("M8pFl0QxCLE","2026-06-22","Raw · Top 10 moments"),("IK9fM1pVEpM","2026-06-22","Raw · Solo spikes Jimmy Uso"),("7Q6-eVp3fcc","2026-06-26","SmackDown · Full show highlights"),("FGVsRRFMV7I","2026-06-26","SmackDown · Top 10 moments"),("JLHDVfEv_3U","2026-06-26","SmackDown · Ricky Saints blasts Trick Williams")],
     "AEW":[("ZIQMzoD54eI","2026-06-24","Dynamite · Ospreay vs. ELP"),("ZT1rp-fqre4","2026-06-24","Dynamite · Omega vs. Zack Sabre Jr."),("jOPxaNjXNSE","2026-06-24","Dynamite · Briscoe stands tall vs. MJF"),("FZeg7sp6qgk","2026-06-27","Collision · The Conglomeration vs. The Opps"),("RbKHWzwmofA","2026-06-27","Collision · The Jet vs. Dezmond Xavier TNT Title")],
     "TNA":[("mCFOjYKvy2Q","2026-06-25","iMPACT · The Hardys before Slammiversary"),("YbR2GWTWpJM","2026-06-25","iMPACT · Ultimate X preview")],
     "NXT":[("FJ0qhyEUFJU","2026-06-23","NXT · Full show highlights"),("9Wu3BfrxNdM","2026-06-23","NXT · Top 10 moments"),("FckBMYW3klE","2026-06-23","NXT · Naraku's fireball")]
  }},
]

def esc(s): return s.replace("&","&amp;").replace('"',"&quot;").replace("<","&lt;")
def slugify(s):
    s = s.lower().replace("·"," ").replace("&","and")
    s = re.sub(r"[^a-z0-9]+","-",s).strip("-")
    return re.sub(r"-+","-",s)
def pretty(dstr): return datetime.date.fromisoformat(dstr).strftime("%B %-d, %Y")
def dayshort(dstr): return datetime.date.fromisoformat(dstr).strftime("%a · %b %-d").upper()

def slug(promo, date, label): return slugify("%s %s %s" % (promo, label, date))
def page_url(promo, date, label): return "/media/w/%s/" % slug(promo, date, label)
def vtitle(promo, label, date):
    t = "%s %s, %s" % (promo, label.replace(" \u00b7 ", ", "), pretty(date))
    # a promo whose tab name equals its show name (RAF) would read "RAF RAF, ..."
    return re.sub(r"^(\S+) \1\b", r"\1", t)

# ---- index for related lookups ----
INDEX = {}  # yid -> dict
for wk in WEEKS:
    for promo in ORDER:
        for (yid, date, label) in wk["promos"].get(promo, []):
            INDEX[yid] = {"promo":promo,"date":date,"label":label,"week":wk["week"],"weeklabel":wk["label"],
                          "slug":slug(promo,date,label),"url":page_url(promo,date,label)}

def facade_card(promo, yid, date, label):
    net, url = shownet(label)
    ttl = vtitle(promo, label, date)
    href = page_url(promo, date, label)
    return ('<li><article class="vcard"><div class="yt" data-yt-id="%s" data-yt-title="%s" data-yt-creator="%s" data-yt-service="%s" data-yt-service-url="%s" data-yt-page="%s">'
            '<a class="yt__link" href="%s">%s</a></div>'
            '<div class="vcard__body"><span class="telemetry"><b>%s</b></span><h3 class="vcard__title">%s</h3></div></article></li>'
            % (yid, esc(ttl), promo, esc(net), url, href, href, esc(label), dayshort(date), esc(label)))

def week_widget(wk):
    # Every promotion in ORDER gets a tab. Promos that aired this week show their
    # this-week clips; promos that have not aired yet (e.g. AEW/TNA early in the
    # week) fall back to their latest clips pulled from the gallery, so the tab is
    # never empty. The panel kicker says whether the clips are THIS WEEK or RECENT.
    tabs, panels = [], []
    n = 0
    for promo in ORDER:
        this_week = wk["promos"].get(promo)
        if this_week:
            clips = [(promo, y, d, l) for (y, d, l) in this_week]
            kk = wk["label"].upper()
        else:
            clips = latest_by_promo(WEEKS, promo, 8)  # (promo,y,d,l) across weeks
            kk = "RECENT"
        if not clips:
            continue
        sel = "true" if n==0 else "false"; ti = "" if n==0 else ' tabindex="-1"'
        tabs.append('<button class="tw-item" type="button" role="tab" id="tw-tab-%s" aria-controls="tw-panel-%s" aria-selected="%s"%s><span class="tw-item__name">%s</span><span class="tw-item__net">%s</span></button>'
                    % (promo.lower(),promo.lower(),sel,ti,promo,esc(TABNET[promo])))
        hidden = "" if n==0 else " hidden"
        cards = "\n              ".join(facade_card(p,y,d,l) for (p,y,d,l) in clips)
        panels.append('<div class="tw-panel" role="tabpanel" id="tw-panel-%s" aria-labelledby="tw-tab-%s"%s>'
          '<div class="tw-panel__head"><span class="telemetry"><b>%s · %s</b></span>'
          '<span class="tw-nets">%s</span></div>'
          '<ul class="tw-rail">\n              %s\n            </ul></div>'
          % (promo.lower(),promo.lower(),hidden,kk,promo,WATCHLINKS[promo],cards))
        n += 1
    return '<div class="tw-layout"><div class="tw-list" data-wl-tabs role="tablist" aria-label="Choose a promotion">%s</div><div class="tw-detail">%s</div></div>' % ("".join(tabs),"".join(panels))

def media_thisweek_grid(wk):
    # One card per SHOW (the full-show highlight = first clip per show), in schedule
    # order, skipping shows that haven't aired. Matches the media page's .vgrid.tw-grid.
    byshow = {}
    for promo in ORDER:
        for (y,d,l) in wk["promos"].get(promo, []):
            show = l.split("·")[0].strip()
            if show not in byshow:
                byshow[show] = (promo,y,d,l)
    ordered = [s for s in SHOWORDER if s in byshow] + [s for s in byshow if s not in SHOWORDER]
    cards = []
    for show in ordered:
        promo,y,d,l = byshow[show]
        desc = l.split("·",1)[1].strip() if "·" in l else "Highlights"
        cre = CREATOR.get(promo,"WWE")
        href = page_url(promo,d,l)
        title = "%s, %s" % (SHOWNAME.get(show, show), pretty(d))
        cards.append(
          '<article class="vcard" data-wl-item>'
          '<div class="yt" data-yt-id="%s" data-yt-title="%s" data-yt-creator="%s" data-yt-page="%s">'
          '<a class="yt__link" href="%s">%s</a></div>'
          '<div class="vcard__body"><span class="telemetry"><b>%s</b></span>'
          '<h3 class="vcard__title">%s</h3>'
          '<div class="vcard__meta"><span class="vcard__creator">%s</span><span class="dot">&#8226;</span><span>%s</span></div>'
          '</div></article>'
          % (y, esc(title), esc(cre), href, href, esc(title), dayshort(d),
             esc(SHOWNAME.get(show, show)), esc(cre), esc(desc)))
    return '<div class="vgrid tw-grid">\n    %s\n  </div>' % "\n    ".join(cards)

def gallery_week_switcher(current_week):
    # Reuses the lore-feed .lf-weekbar styles (already in css/site.css) for consistent
    # week-to-week nav. Newer/Older + a chip per gallery week, current highlighted.
    idx = next((i for i,w in enumerate(WEEKS) if w["week"]==current_week), -1)
    newer = WEEKS[idx-1] if idx>0 else None
    older = WEEKS[idx+1] if 0<=idx<len(WEEKS)-1 else None
    def navbtn(w,label):
        if w: return '<a class="lf-wb__nav" href="/gallery/%s/">%s</a>' % (w["week"],label)
        return '<span class="lf-wb__nav is-off">%s</span>' % label
    chips = []
    for w in WEEKS:
        cur = (w["week"]==current_week)
        short = datetime.date.fromisoformat(w["week"]).strftime("%b %-d")
        chips.append('<a class="lf-wb__wk%s" href="/gallery/%s/"%s>%s</a>'
                     % (" is-cur" if cur else "", w["week"], ' aria-current="page"' if cur else "", short))
    return ('<nav class="lf-weekbar" aria-label="Switch week">%s'
            '<div class="lf-wb__track">%s</div>%s</nav>'
            % (navbtn(newer,"Newer week"), "".join(chips), navbtn(older,"Older week")))

def week_page(wk, older, newer):
    nav = []
    if newer: nav.append('<a class="link-more" href="/gallery/%s/">Newer week</a>' % newer["week"])
    nav.append('<a class="link-more" href="/gallery/">All weeks</a>')
    if older: nav.append('<a class="link-more" href="/gallery/%s/">Older week</a>' % older["week"])
    main = ('<section class="section thisweek" aria-label="%s">\n<div class="wrap">\n'
      '<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/gallery/">Viewing Gallery</a></li><li aria-current="page">%s</li></ol></nav>\n'
      '%s\n'
      '<div class="section-head"><div><p class="eyebrow">The Week · Catch Up</p><h2>%s</h2><hr class="rule-gold"></div><span class="tw-dateline">%s</span></div>\n'
      '<p class="tw-lede">Every show from this week in one place. Titles give nothing away, so you can catch up without results jumping out at you. Pick a promotion, press play, and each clip opens with a link to where the full show streams.</p>\n'
      '%s\n<div class="cluster" style="gap:var(--sp-4);margin-top:var(--sp-5)">%s</div>\n</div>\n</section>'
      % (wk["label"],wk["label"],gallery_week_switcher(wk["week"]),wk["label"],wk["label"].upper(),week_widget(wk)," ".join(nav)))
    return shell(vtitle_week(wk), "Catch up on %s: WWE, AEW, TNA and NXT highlights in one spoiler-safe viewing gallery, with links to where each show streams." % wk["label"],
                 "%s/gallery/%s/" % (BASE,wk["week"]), main)

def vtitle_week(wk): return "%s — Viewing Gallery | Wrestle Lore" % wk["label"]

def video_page(promo, yid, date, label, wk):
    net, url = shownet(label)
    title = vtitle(promo, label, date)
    desc = "Catch up on %s from %s. Watch the highlight in the Wrestle Lore viewing gallery, with a link to stream the full show on %s." % (title, pretty(date), net)
    canonical = "%s%s" % (BASE, page_url(promo,date,label))
    rel = []
    for p in ORDER:
        for (y,d,l) in wk["promos"].get(p,[]):
            if y != yid: rel.append(facade_card(p,y,d,l))
    rel_html = "\n            ".join(rel)
    jsonld = (
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"VideoObject",'
      '"name":"%s","description":"%s","thumbnailUrl":"https://i.ytimg.com/vi/%s/hqdefault.jpg",'
      '"uploadDate":"%s","embedUrl":"https://www.youtube-nocookie.com/embed/%s",'
      '"contentUrl":"https://www.youtube.com/watch?v=%s","publisher":{"@type":"Organization","name":"Wrestle Lore","url":"%s/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"%s/"},'
      '{"@type":"ListItem","position":2,"name":"Viewing Gallery","item":"%s/gallery/"},'
      '{"@type":"ListItem","position":3,"name":"%s","item":"%s/gallery/%s/"},'
      '{"@type":"ListItem","position":4,"name":"%s","item":"%s"}]}</script>'
      % (esc(title),esc(desc),yid,date,yid,yid,BASE,BASE,BASE,esc(wk["label"]),BASE,wk["week"],esc(title),canonical)
    )
    main = ('<section class="section thisweek wl-vpage" aria-label="%s">\n<div class="wrap">\n'
      '<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/gallery/">Viewing Gallery</a></li>'
      '<li><a href="/gallery/%s/">%s</a></li><li aria-current="page">%s</li></ol></nav>\n'
      '<div class="wl-vp-brand"><span class="wl-modal__mark">WL</span><span class="wl-modal__gallery"><a href="/gallery/">Wrestle Lore <b>Viewing Gallery</b></a></span>'
      '<span class="wl-modal__note">Clip embedded from the official channel. Watch the full show on its home network.</span></div>\n'
      '<div class="wl-pageplay"><div class="wl-modal__frame"><div class="wl-velvet"><div class="wl-modal__stage" data-yt-page-player data-yt-id="%s"></div></div></div></div>\n'
      '<div class="wl-vp-bar"><div><p class="eyebrow">%s · %s</p><h1 class="wl-vp-title">%s</h1></div>'
      '<div class="wl-vp-links"><a class="tw-net" href="%s" target="_blank" rel="noopener">Full show on %s</a>'
      '<a class="tw-net" href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">Watch on YouTube</a>'
      '<button class="wl-modal__share" type="button" data-share-url="%s"><svg class="wl-share-ico" viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path fill="currentColor" d="M18 16.08a2.9 2.9 0 0 0-2.05.86l-6.9-4.02a3 3 0 0 0 0-1.84l6.83-3.98A3 3 0 1 0 15 5a3 3 0 0 0 .06.6L8.24 9.58a3 3 0 1 0 0 4.84l6.88 4.02A3 3 0 1 0 18 16.08z"/></svg><span>Share</span></button></div></div>\n'
      '<p class="wl-vp-ctx">%s A neutral, spoiler-safe highlight from %s. Full show streams on %s.</p>\n'
      '<div class="sec-h" style="margin-top:var(--sp-6)"><h2>More from %s</h2><a class="link-more" href="/gallery/%s/">See the full week</a></div>\n'
      '<ul class="tw-rail">\n            %s\n</ul>\n</div>\n</section>'
      % (title, wk["week"], esc(wk["label"]), esc(title), yid, promo, SHOWS[promo], esc(title), url, net, yid, esc(canonical),
         esc(title+"."), pretty(date), net, esc(wk["label"]), wk["week"], rel_html))
    return shell("%s | Wrestle Lore Viewing Gallery" % title, desc, canonical, main, extra_head=jsonld)

# ---- THE SCHEDULE CALENDAR (cal3) ----
def cal_chip(co, name, note, special=False):
    if special:
        return ('<span class="cal3-chip cal3-chip--sp"><b class="cal3-co">%s</b><span class="cal3-nm">%s</span><small>%s</small></span>'
                % (esc(co), esc(name), esc(note)))
    cls = CHIPCLS.get(name, "wwe")
    return ('<span class="cal3-chip cal3-chip--%s"><b class="cal3-co">%s</b><span class="cal3-nm">%s</span><small>%s</small></span>'
            % (cls, esc(co), esc(name), esc(note)))

def calendar_html(weeks):
    wbm = {}
    for wk in weeks:
        for i in range(7): wbm[wk["start"]+datetime.timedelta(days=i)] = wk["week"]
    first = weeks[0]["start"]
    mo_name = first.strftime("%B"); mo_year = first.strftime("%Y")
    heads = "".join('<span class="cal3-h">%s</span>' % d for d in ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"])
    cells = []
    for d in calendar.Calendar(firstweekday=0).itermonthdates(first.year, first.month):
        if d.month != first.month:
            cells.append('<span class="cal3-cell cal3-cell--empty" aria-hidden="true"></span>'); continue
        chips = "".join(cal_chip("WWE" if co=="WWE" else co, show, note) for (co, show, note) in SCHEDULE[d.weekday()])
        if d in SPECIALS:
            # A date can hold more than one special. August 30, 2026 held two:
            # AEW All In: London at Wembley and WWE NXT Heatwave in Edinburg,
            # twelve title changes between them. The original single-tuple
            # lookup could only render one, so Heatwave silently vanished from
            # the calendar. A list is accepted here and a bare tuple still is,
            # so no existing SPECIALS entry needs touching.
            _ev = SPECIALS[d]
            for (sco, sname, snote) in (_ev if isinstance(_ev, list) else [_ev]):
                chips += cal_chip(sco, sname, snote, special=True)
        head = ('<span class="cal3-d"><b>%d</b><small>%s</small></span>' % (d.day, d.strftime("%a")))
        w = wbm.get(d)
        if w:
            cells.append('<a class="cal3-cell cal3-cell--live" href="/gallery/%s/" aria-label="%s %d: open the catch-up gallery">%s%s'
                         '<span class="cal3-tag">▸ CATCH UP</span></a>' % (w, mo_name, d.day, head, chips))
        else:
            cells.append('<div class="cal3-cell">%s%s</div>' % (head, chips))
    nclips = sum(len(v) for wk in weeks for v in wk["promos"].values())
    return ('<div class="cal3" role="region" aria-label="%s %s wrestling TV schedule">'
      '<div class="cal3__top"><span class="cal3__mo">%s <b>%s</b></span>'
      '<span class="cal3__hint">Gold nights link to a spoiler-safe catch-up gallery</span></div>'
      '<div class="cal3-head">%s</div><div class="cal3-grid">%s</div>'
      '<div class="cal3__foot"><span>Weekly TV grid recurs every week · specials sit on their real dates</span>'
      '<span><b>%d weeks</b> ready to catch up · %d clips</span></div></div>'
      % (mo_name, mo_year, mo_name, mo_year, heads, "".join(cells), len(weeks), nclips))

LEGEND = ('<div class="lg3row" role="list" aria-label="Calendar key">'
  '<span class="lg3" role="listitem"><i class="lg3__d" style="background:var(--c-wwe,#c8102e)"></i>WWE · Raw / SmackDown</span>'
  '<span class="lg3" role="listitem"><i class="lg3__d" style="background:var(--c-nxt,#f5c518)"></i>WWE NXT</span>'
  '<span class="lg3" role="listitem"><i class="lg3__d" style="background:var(--c-aew,#c8a24a)"></i>AEW · Dynamite / Collision</span>'
  '<span class="lg3" role="listitem"><i class="lg3__d" style="background:var(--c-tna,#1e73be)"></i>TNA · iMPACT</span>'
  '<span class="lg3" role="listitem"><i class="lg3__d lg3__d--sp"></i>Premium Live Event</span>'
  '<span class="lg3 lg3--gold" role="listitem"><i class="lg3__d lg3__d--gold"></i>Catch-up gallery available</span></div>')

FAQS = [
  ("What wrestling airs each week?",
   "Every week: WWE Raw on Monday (Netflix), WWE NXT on Tuesday (The CW), AEW Dynamite on Wednesday (TBS, streaming on HBO Max), TNA iMPACT on Thursday (AMC and AMC+), WWE SmackDown on Friday (USA Network, streaming on Peacock) and AEW Collision on Saturday (TNT, streaming on HBO Max). Premium Live Events land on top of the weekly grid."),
  ("Where can I stream WWE, AEW, TNA and NXT?",
   "WWE Raw streams on Netflix. SmackDown airs on USA Network and streams on Peacock. NXT airs on The CW. AEW Dynamite and Collision air on TBS and TNT and stream on HBO Max. TNA iMPACT airs on AMC and streams on AMC+. Every clip in the gallery links out to the show's official home."),
  ("Is the wrestling recap spoiler-safe?",
   "Yes. Clip titles give nothing away, and a one-tap Spoilers control lets you hide thumbnails if you are catching up late, so you can pick a week and press play without results jumping out at you."),
]

def hub_jsonld(weeks):
    items = [{"@type":"ListItem","position":i+1,"name":wk["label"],
              "url":"%s/gallery/%s/" % (BASE, wk["week"])} for i, wk in enumerate(weeks)]
    coll = {"@context":"https://schema.org","@type":"CollectionPage",
      "name":"Wrestle Lore Viewing Gallery","url":"%s/gallery/" % BASE,
      "description":"The weekly wrestling TV calendar and spoiler-safe catch-up galleries for WWE, AEW, TNA and NXT.",
      "mainEntity":{"@type":"ItemList","itemListElement":items}}
    faq = {"@context":"https://schema.org","@type":"FAQPage",
      "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}
    crumbs = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Home","item":"%s/" % BASE},
      {"@type":"ListItem","position":2,"name":"Viewing Gallery","item":"%s/gallery/" % BASE}]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (coll, faq, crumbs))

# ---- media section sub-nav (section-scoped, generated; shell contract intact) ----
SUBNAV = [
  ("This Week",    "/gallery/",          "week"),
  ("Shows",        "/media/",            "/media/"),
  ("By Promotion", "/promotions/",       "/promotions/"),
  ("Moments",      "/moments/",          "/moments/"),
  ("Interviews",   "/media/interviews/", "/media/interviews/"),
]
def subnav(active):
    lis = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if k==active else "", esc(l))
                  for (l, h, k) in SUBNAV)
    return ('<nav class="wl-subnav" aria-label="Media sections"><div class="wrap wl-subnav__inner">'
            '<span class="wl-subnav__tag">MEDIA // DESK</span><ul class="wl-subnav__list">%s</ul></div></nav>\n' % lis)

def latest_by_promo(weeks, promo, n=8):
    out = []
    for wk in weeks:
        for (y, d, l) in wk["promos"].get(promo, []):
            out.append((promo, y, d, l))
            if len(out) >= n: return out
    return out

def gv_rail(title, kk, clips, more_href=None, more_label=None):
    if not clips: return ""
    cards = "".join(facade_card(p, y, d, l) for (p, y, d, l) in clips)
    more = ('<a class="gv-more" href="%s">%s</a>' % (more_href, esc(more_label))) if more_href else ""
    return ('<section class="gv-sec" aria-label="%s"><div class="gv-sec__head"><div>'
            '<span class="gv-sec__kk">%s</span><h2>%s</h2></div>%s</div>'
            '<ul class="tw-rail">%s</ul></section>\n' % (esc(title), esc(kk), esc(title), more, cards))

def gv_hero(wk):
    first = None
    for p in ORDER:
        if wk["promos"].get(p):
            y, d, l = wk["promos"][p][0]; first = (p, y, d, l); break
    if not first: return ""
    p, y, d, l = first
    show = l.split("·")[0].strip()
    net, _ = shownet(l)
    href = page_url(p, d, l)
    desc = l.split("·", 1)[1].strip() if "·" in l else "Highlights"
    return ('<section class="gv-hero">'
      '<div class="yt gv-hero__art" data-yt-id="%s" data-yt-title="%s" data-yt-creator="%s" data-yt-page="%s">'
      '<a class="yt__link" href="%s">%s</a><span class="gv-hero__tag">Just aired // %s</span></div>'
      '<div class="gv-hero__meta"><span class="gv-sec__kk">Featured this week</span>'
      '<h2 class="gv-hero__h">%s</h2><p class="gv-hero__sub">%s · %s · %s</p>'
      '<a class="gv-hero__cta" href="%s">Press play to watch here, spoiler-safe</a></div></section>\n'
      % (y, esc(vtitle(p, l, d)), esc(CREATOR.get(p, "WWE")), href, href, esc(l), dayshort(d),
         esc(SHOWNAME.get(show, show)), esc(desc), esc(net), dayshort(d), href))

def hub_page(weeks):
    wk0 = weeks[0]
    # New this week (WEEKS[0], all aired promos)
    ntw = [(p, y, d, l) for p in ORDER for (y, d, l) in wk0["promos"].get(p, [])]
    new_row = gv_rail("New this week", "Just aired // %s" % wk0["label"], ntw)
    # Per-promotion latest rails (cross-week) so WWE, AEW, TNA and NXT always show
    promo_rows = ""
    for p in ORDER:
        promo_rows += gv_rail("%s highlights" % p, "Catch up // %s" % p,
                              latest_by_promo(weeks, p, 8), "/gallery/%s/" % wk0["week"], "See the week")
    # Browse-by-week index
    cards = []
    for i, wk in enumerate(weeks):
        badge = '<span class="gwk-badge">Latest</span>' if i==0 else ""
        n = sum(len(v) for v in wk["promos"].values())
        cards.append('<a class="gwk" href="/gallery/%s/">%s<span class="gwk-date">%s</span><span class="gwk-meta">%d clips</span></a>' % (wk["week"], badge, wk["label"], n))
    faq_html = "".join('<div class="gfaq__item"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)) for q, a in FAQS)
    main = (subnav("week")
      + '<section class="section" aria-label="This Week in Wrestling">\n<div class="wrap">\n'
      '<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">This Week in Wrestling</li></ol></nav>\n'
      '<div class="gv-mast"><p class="eyebrow">Weekly recap · Updated nightly</p><h1>This Week in Wrestling</h1>'
      '<p class="gv-mast__sub">Every WWE, AEW, TNA and NXT show in one place. Spoiler-safe highlights, what aired each night, and where to stream it.</p></div>\n'
      + gv_hero(wk0) + new_row + promo_rows
      + '<section class="gv-sec" id="schedule" aria-label="Weekly TV schedule"><div class="gv-sec__head"><div>'
        '<span class="gv-sec__kk">When to tune in</span><h2>The wrestling week</h2></div></div>'
      + LEGEND + calendar_html(weeks) + '</section>\n'
      + '<section class="gv-sec" id="archive" aria-label="Browse by week"><div class="gv-sec__head"><div>'
        '<span class="gv-sec__kk">The vault</span><h2>Browse by week</h2></div></div>'
        '<div class="gwk-list">%s</div></section>\n' % "".join(cards)
      + '<div class="gfaq"><h2>Wrestling recap FAQ</h2>%s</div>\n' % faq_html
      + '</div>\n</section>')
    title = "This Week in Wrestling: WWE, AEW, TNA and NXT Recaps and Highlights | Wrestle Lore"
    desc = ("Your weekly wrestling recap hub. Spoiler-safe highlights for WWE Raw, SmackDown and NXT, AEW Dynamite and Collision, and TNA iMPACT, plus what aired each night and where to stream every show.")
    hero_id = ntw[0][1] if ntw else "mjkfX_uZUvk"
    og = {"image": "https://i.ytimg.com/vi/%s/hqdefault.jpg" % hero_id}
    return shell(title, desc, "%s/gallery/" % BASE, main, extra_head=hub_jsonld(weeks), og=og)

def shell(title, desc, canonical, main, extra_head="", og=None):
    if og:
        extra_head += (
          '<meta property="og:type" content="website"><meta property="og:site_name" content="Wrestle Lore">'
          '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s"><meta property="og:image" content="%s">'
          '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s">'
          '<meta name="twitter:image" content="%s">'
          '<meta name="robots" content="index,follow,max-image-preview:large,max-video-preview:-1">'
          % (esc(title), esc(desc), canonical, og["image"], esc(title), og["image"]))
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
      '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n%s<link rel="stylesheet" href="/css/site.css">\n</head>\n<body>\n'
      '<header class="site-header nav7"></header>\n<main id="main">\n%s\n</main>\n<footer class="site-footer site-footer--fat"></footer>\n'
      '<script src="/js/media.js" defer></script>\n</body>\n</html>\n' % (esc(title),esc(desc),canonical,extra_head,main))

# Internal links: every page this script writes goes through the shared linking
# engine (build/wl_links.py), so it links wrestlers, teams, titles, factions and
# events like every other page family. Safe to remove only with intent.
def _wl_link(htmlstr, path):
    import sys as _s, os as _o
    _b = _o.path.join(_o.environ.get("WL_ROOT", _o.getcwd()), "build")
    if _b not in _s.path: _s.path.insert(0, _b)
    import wl_links
    return wl_links.link_page(htmlstr, path)

def write(path, html):
    full = os.path.join(ROOT, path.lstrip("/")); os.makedirs(os.path.dirname(full), exist_ok=True)
    if full.endswith("index.html"):
        html = _wl_link(html, os.path.relpath(full, ROOT))
    open(full,"w",encoding="utf-8").write(html)

def patch_thisweek_file(path):
    # Single source of truth: ANY page carrying <!-- TW:START --> ... <!-- TW:END -->
    # markers gets its This-Week block regenerated from WEEKS[0]. Marker style:
    #   <!-- TW:START -->        -> homepage master-detail widget (week_widget)
    #   <!-- TW:START:grid -->   -> media one-card-per-show grid (media_thisweek_grid)
    # so the homepage, the media page, and the gallery all draw from the one WEEKS list.
    if not os.path.exists(path): return
    html = open(path,encoding="utf-8").read(); orig = html
    wk = WEEKS[0]
    def repl(m):
        raw = m.group(1) or ""
        if "grid" in raw:
            tag, inner = "<!-- TW:START:grid -->", media_thisweek_grid(wk)
        else:
            tag = "<!-- TW:START (generated from build/build_gallery.py WEEKS[0] — do not hand-edit) -->"
            inner = week_widget(wk)
        return "%s\n      %s\n      <!-- TW:END -->" % (tag, inner)
    html = re.sub(r"<!-- TW:START(:grid| [^>]*)? -->.*?<!-- TW:END -->", repl, html, flags=re.S)
    html = re.sub(r'<span class="tw-dateline">[^<]*</span>',
                  '<span class="tw-dateline">%s</span>' % wk["label"], html)
    if html != orig:
        open(path,"w",encoding="utf-8").write(html)
        print("regenerated This-Week block(s) from WEEKS[0] (%s) in %s" % (wk["week"], os.path.basename(path)))

def patch_homepage():
    # Patch every site page that hosts a This-Week block from the single WEEKS source.
    for rel in ("index.html", "media/index.html"):
        patch_thisweek_file(os.path.join(ROOT, rel))

def update_sitemap():
    p = os.path.join(ROOT,"sitemap.xml"); xml = open(p,encoding="utf-8").read()
    urls = ["/gallery/"] + ["/gallery/%s/" % wk["week"] for wk in WEEKS] + [info["url"] for info in INDEX.values()]
    add = ""
    for u in urls:
        loc = BASE + u
        if loc not in xml: add += '  <url><loc>%s</loc><changefreq>weekly</changefreq></url>\n' % loc
    if add:
        xml = xml.replace("</urlset>", add + "</urlset>"); open(p,"w",encoding="utf-8").write(xml); print("sitemap +%d urls" % add.count("<url>"))

# ==================== V2 APP PAGES (hub + per-week static SEO pages) ====================
APP_TEMPLATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gallery_app.html")

def weeks_json():
    data=[]
    for i,w in enumerate(WEEKS):
        data.append({"week":w["week"],"label":w["label"],"start":w["week"],"live":(i==0),
                     "promos":{p:[list(c) for c in w["promos"][p]] for p in ORDER if w["promos"].get(p)}})
    return json.dumps(data, ensure_ascii=False)

def wk_span(wk):
    a=datetime.date.fromisoformat(wk["week"]); b=a+datetime.timedelta(days=6)
    if a.month==b.month: return "%s %d to %d, %d" % (a.strftime("%B"), a.day, b.day, a.year)
    return "%s %d to %s %d, %d" % (a.strftime("%B"), a.day, b.strftime("%B"), b.day, b.year)

def app_jsonld(wk, canonical, is_hub):
    vids=[]
    pos=1
    for p in ORDER:
        for (y,d,l) in wk["promos"].get(p,[]):
            show=l.split("\u00b7")[0].strip() if "\u00b7" in l else l.split("·")[0].strip()
            vids.append({"@type":"ListItem","position":pos,"item":{"@type":"VideoObject",
              "name":vtitle(p,l,d),"description":"Official %s highlight from %s." % (SHOWNAME.get(show,show), pretty(d)),
              "thumbnailUrl":"https://i.ytimg.com/vi/%s/hqdefault.jpg" % y,"uploadDate":d,
              "embedUrl":"https://www.youtube-nocookie.com/embed/%s" % y,
              "contentUrl":"https://www.youtube.com/watch?v=%s" % y,
              "publisher":{"@type":"Organization","name":"Wrestle Lore","url":BASE+"/"}}}); pos+=1
    name = "This Week in Wrestling" if is_hub else "Wrestling recaps, %s" % wk_span(wk)
    coll={"@context":"https://schema.org","@type":"CollectionPage","name":name,"url":canonical,
          "description":"Spoiler-safe WWE, AEW, TNA and NXT highlights for %s." % wk["label"],
          "mainEntity":{"@type":"ItemList","numberOfItems":len(vids),"itemListElement":vids}}
    crumbs={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},
      {"@type":"ListItem","position":2,"name":"This Week in Wrestling","item":BASE+"/gallery/"}]}
    if not is_hub:
        crumbs["itemListElement"].append({"@type":"ListItem","position":3,"name":wk["label"],"item":canonical})
    aired=sorted({(l.split("·")[0].strip(), d) for p in ORDER for (y,d,l) in wk["promos"].get(p,[])}, key=lambda t:t[1])
    faq=[{"@type":"Question","name":"What wrestling highlights are in the %s recap?" % wk["label"].lower(),
          "acceptedAnswer":{"@type":"Answer","text":"Official highlights from %s, all embedded from each promotion's official channel." % (", ".join("%s (%s)" % (SHOWNAME.get(s,s), pretty(d)) for s,d in aired) or "the week's shows")}},
         {"@type":"Question","name":"Where can I stream WWE, AEW, TNA and NXT this week?",
          "acceptedAnswer":{"@type":"Answer","text":"WWE Raw streams on Netflix, SmackDown on Peacock, NXT airs on The CW, AEW Dynamite and Collision stream on HBO Max, and TNA iMPACT streams on AMC+."}}]
    faqpage={"@context":"https://schema.org","@type":"FAQPage","mainEntity":faq}
    return "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in (coll,crumbs,faqpage))

def app_head_extra(wk, i, canonical, is_hub, title, desc):
    hero=None
    for p in ORDER:
        if wk["promos"].get(p): hero=wk["promos"][p][0][0]; break
    img="https://i.ytimg.com/vi/%s/hqdefault.jpg" % (hero or "mjkfX_uZUvk")
    h=('<link rel="canonical" href="%s">'
       '<meta property="og:type" content="website"><meta property="og:site_name" content="Wrestle Lore">'
       '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
       '<meta property="og:url" content="%s"><meta property="og:image" content="%s">'
       '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:image" content="%s">'
       '<meta name="robots" content="index,follow,max-image-preview:large,max-video-preview:-1">'
       % (canonical, esc(title), esc(desc), canonical, img, esc(title), img))
    if i>0: h+='<link rel="prev" href="%s/gallery/%s/">' % (BASE, WEEKS[i-1]["week"])
    if i+1<len(WEEKS): h+='<link rel="next" href="%s/gallery/%s/">' % (BASE, WEEKS[i+1]["week"])
    return h+app_jsonld(wk, canonical, is_hub)+"\n"

def app_backbone(wk, i, is_hub):
    # Crawlable server-rendered content; the client app replaces it on load.
    h1 = "This Week in Wrestling" if is_hub else "This Week in Wrestling: %s" % wk_span(wk)
    aired=[]
    for p in ORDER:
        for (y,d,l) in wk["promos"].get(p,[]):
            show=l.split("·")[0].strip(); aired.append((d,show,p,y,l))
    aired.sort()
    shows_seen=[]
    for d,show,p,y,l in aired:
        if (show,d) not in shows_seen: shows_seen.append((show,d))
    intro=("Every WWE, AEW, TNA and NXT show from %s in one place: official, spoiler-safe highlights, what aired each night, and where to stream it. "
           % wk["label"].lower())
    if shows_seen:
        intro+="This week so far: "+", ".join("%s on %s" % (SHOWNAME.get(s,s), pretty(d)) for s,d in shows_seen)+"."
    out=['<div class="gv-mast"><p class="eyebrow">Weekly recap · Updated nightly</p><h1>%s</h1><p class="gv-mast__sub">%s</p></div>' % (esc(h1), esc(intro))]
    cur=None
    for d,show,p,y,l in aired:
        if (show,d)!=cur:
            if cur: out.append("</ul></section>")
            net,_=shownet(l)
            out.append('<section class="gv-sec"><h2>%s, %s</h2><p class="telemetry" style="font-size:10px">STREAMS ON %s</p><ul class="tw-rail">' % (esc(SHOWNAME.get(show,show)), pretty(d), esc(net.upper())))
            cur=(show,d)
        out.append(facade_card(p,y,d,l))
    if cur: out.append("</ul></section>")
    links=['<a href="/gallery/%s/">%s</a>' % (w["week"], w["label"]) for w in WEEKS]
    out.append('<nav class="gv-sec" aria-label="All recap weeks"><h2>Browse every week</h2><p>%s</p><p><a href="/lore-feed/%s/">Read the written news recap for this week</a></p></nav>' % (" · ".join(links), wk["week"]))
    return "\n".join(out)

def app_page(i, is_hub):
    wk=WEEKS[i]
    canonical = BASE+"/gallery/" if is_hub else "%s/gallery/%s/" % (BASE, wk["week"])
    if is_hub:
        title="This Week in Wrestling: WWE, AEW, TNA and NXT Recaps and Highlights | Wrestle Lore"
        desc=("Your weekly wrestling recap hub. Spoiler-safe official highlights for WWE Raw, SmackDown and NXT, AEW Dynamite and Collision, and TNA iMPACT, plus what airs each night and where to stream it.")
        crumb="This Week"
    else:
        title="WWE, AEW, TNA and NXT Recaps: %s | Wrestle Lore" % wk["label"]
        desc=("Spoiler-safe wrestling recap for %s: official highlights from Raw, NXT, Dynamite, iMPACT, SmackDown and Collision as they air, with streaming homes for every show." % wk["label"].lower())
        crumb=wk["label"]
    t=open(APP_TEMPLATE_PATH,encoding="utf-8").read()
    t=t.replace("{{TITLE}}",esc(title)).replace("{{DESC}}",esc(desc)).replace("{{CRUMB}}",esc(crumb))
    t=t.replace("{{HEAD_EXTRA}}",app_head_extra(wk,i,canonical,is_hub,title,desc))
    t=t.replace("{{SUBNAV}}",subnav("week"))
    t=t.replace("{{WEEKS_JSON}}",weeks_json())
    t=t.replace("{{INIT_WEEK}}",str(i))
    t=t.replace("{{BACKBONE}}",app_backbone(wk,i,is_hub))
    return t
# ==================== END V2 APP PAGES ====================

if __name__ == "__main__":
    nv = 0
    for wk in WEEKS:
        for promo in ORDER:
            for (y,d,l) in wk["promos"].get(promo, []):
                write("/media/w/%s/index.html" % slug(promo,d,l), video_page(promo,y,d,l,wk)); nv += 1
    for i, wk in enumerate(WEEKS):
        newer = WEEKS[i-1] if i>0 else None; older = WEEKS[i+1] if i+1<len(WEEKS) else None
        write("/gallery/%s/index.html" % wk["week"], app_page(i, False))
    write("/gallery/index.html", app_page(0, True))
    patch_homepage(); update_sitemap()
    print("done: %d video pages + %d week pages + hub (ROOT=%s)" % (nv, len(WEEKS), ROOT))
