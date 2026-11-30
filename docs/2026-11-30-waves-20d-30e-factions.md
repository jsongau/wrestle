# 2026-11-30: weekly catch-up, waves 20D + 30E, 12 factions

## What changed and why
- Weekly content brought current through Survivor Series: gallery weeks Nov 16 (full) and Nov 23, Lore Feed Nov 16-29 plus Crown Jewel, next event moved to NXT TLC (Dec 12) with Royal Rumble 2027 queued (bell time placeholder flagged in build/eventsdata.py).
- 48 new wrestler dossiers (docs/WAVE-QUEUE-20D.md, docs/WAVE-QUEUE-30E.md), each with a sourced data/<slug>.md and animated key art.
- 12 new faction pages via build/facdata (Nation of Domination, Ministry of Darkness, Legacy, The Hurt Business, The Undisputed Era, The Wyatt Family, Imperium, Damage CTRL, The Elite, The Dangerous Alliance, The Heenan Family, Latino World Order).

## Generator fixes (build/build_dossier.py, build/build_factions.py)
- esc() now unescapes before escaping. Research modules write entities (&amp;, &middot;, &aacute;) into escaped fields; they used to render as literal "&amp;" text. Old pages benefit too.
- Hero stats count up only when the value is a number. "1st", "No. 4" and "710+" used to render as NaN.
- vitals_tagline is unescaped before .upper(), which used to print "&MIDDOT;".
- Rivalry-card hand links only render when the target page is on disk and not pending. A held page can no longer leave a dead link.
- New aliases (Luke Harper, Bad News Barrett, The Mountie, Madusa, Meng, Big Bubba Rogers, Sensuous/Sister Sherri, Mr. Wonderful, Ted DiBiase Jr, Robert Roode and more); "Blake Christian" and "Dusty Rhodes Tag Team Classic" protected; Eddie Kingston's trainer Kevin Knight never links to the AEW wrestler.
- build_factions: DATA["active"]=True omits dissolutionDate from JSON-LD and shows "present" on the hub card (The Elite, LWO).

## Decisions
- Held (not committed, parked in the session scratchpad `held/`): Jimmy Garvin, Bobby Fish, Rocky Johnson (sources blocked, too thin), Wendi Richter (5 record rows, Jay's call), Logan Paul (earlier hold).
- Ludwig Kaiser: a pending 2026 misdemeanor case removed from page and fact file (site rule: legal matters only when career-defining; unresolved).
- JD McDonagh: a 2020 Speaking Out allegation, denied and never ruled on, kept off the page.
- Sensational Sherri: cause of death kept after a second source (2007 Wrestling Inc autopsy report) was found.
- Dennis Condrey's age at death is disputed (74 early reports, 76 Wikipedia/POST); his page says 76, the Midnight Express page now matches, the team .md files flag it.

## Traps found
- The session caps at 20 concurrent agents, and WebFetch/WebSearch budgets are shared by all of them; 20 parallel researchers mostly wait on the hourly reset. A second thread is the real way to add throughput.
- WebFetch only works on URLs that appeared in a search result (PROVENANCE_REQUIRED); Wikipedia person pages are sometimes blocked by a permission prompt nobody answers.
- Faction test builds patch sitemap.xml and factions/index.html in place; final assembly regenerates them.

## Next steps
- Second sourcing pass for the four held pages, then ship.
- Open items in the 30E fix list not done here: TNA and NXT title page updates (Leon Slater holder, Joe Hendry reign), WWE tag title page (London and Kendrick reign), pointing "Ted DiBiase" on the Legacy-era PAGE_NOLINK pages at the Jr. page.
- Second thread (branch wave-f-20) to merge when it reports.
- Deploy waits for Jay.
