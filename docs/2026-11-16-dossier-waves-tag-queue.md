# 2026-11-16: dossier waves, tag-team queue

## What changed
- 54 new sourced dossiers committed across docs/WAVE-QUEUE-30.md (29 of 30), docs/WAVE-QUEUE-20.md (20 of 20) and docs/WAVE-QUEUE-20B.md (20 of 20, tag-team weighted).
- Key art (Mary, gen_wave14 to gen_wave21 in the session scratchpad) for every committed dossier. No placeholders remain.
- Linker fixes in build/build_dossier.py: removed the old _HUB_ALIASES rows that sent "Scott Steiner" and "Rick Steiner" to the team page (both have pages now); _PROTECT additions (Davey Boy Smith Jr, Harry Smith, NWE World Heavyweight Championship, Hurricane Milton, Original Midnight Express); many _LINK_ALIASES (PAC, WALTER, Faarooq, Prince Puma, Pentagon Dark, Kevin Steen, Tommy End, Malakai Black and more).
- Data fix: SuperClash III dated December 13, 1988 on Jerry Lawler.
- Young Bucks team page now links Matt and Nick.

## Decisions
- Logan Paul stays held: core facts sourced, but five record rows and the Prime mat claim rest on headlines only.
- Sensitive single-source allegations (Michael Hayes lawsuit, Superstar Billy Graham Donahue episode, Kerry Von Erich arrests) are kept in the .md files only.
- El Grande Americano: Chad Gable's unmasking as the original is printed; the second wearer is not named (no WWE/AAA confirmation).

## Traps found
- _HUB_ALIASES override wrestler aliases: when a wrestler gets a page, remove any hub alias for that name.
- Art prefixes collide (mhy = mark-henry, adr = alberto-del-rio, njk = new-jack, alb = alexa-bliss): grep assets/art before assigning.
- Researchers: WebFetch works best on URLs a WebSearch has already returned; Wikiwand mirrors work when en.wikipedia.org is refused.
- Running build_dossier.py on a single slug without the post-passes shrinks committed pages; always run the full batch pipeline.

## Next steps
1. Deploy (needs Jay's "deploy"): 110+ commits ahead of origin/main.
2. Jay's keep/cut call on sensitive lines: Tommy Dreamer, Montez Ford, 2 Cold Scorpio, Jimmy Snuka, JBL, Jack Swagger, Jim Neidhart, Andrade.
3. Fix pass: FTR page lacks the Briscoes trilogy; NXT title page PAC reign 286 vs 287; Rey Mysterio LWO revival year (2023); Lyra Valkyria 165-day figure; Rick Rude "first pinfall loss" claim; Barry Windham 1985 tag date; Jerry Lawler vs Superstar Billy Graham CWA date (Nov 8 vs 12, 1979).
4. Logan Paul final sourcing pass.

## Round two (afternoon)
- docs/WAVE-QUEUE-20C.md: 20 of 20 committed, all with key art (Mary waves 22a, 22b, 23).
- FTR team page: links Dax Harwood and Cash Wheeler; new Briscoes trilogy section. data/ftr.md corrected (first NXT title over The Vaudevillains).
- Trap: sed edits by line number in build/build_dossier.py silently missed after lines shifted. Edit by content anchor, then grep to confirm.
- Trap: committing `git add -u wrestlers` while an art agent is mid-run inlines draft SVGs; rebuild after the art lands.
- To recheck after Raw 2026-11-16: Raquel Rodriguez vs Iyo Sky (Women's IC title).
- Fix list additions: Penta page still previews a match he has since won; Midnight Express page says Stan Lane wrestled in 2011 (his last match was Dec 6, 2008).
