# Ross brief: one faction page (build/facdata module)

Working copy: /home/claude/wl. No git commands. Never run build/apply_shell.py. Only touch build/facdata/<slug>.py and data/<slug>.md (build_factions.py writes factions/<slug>/index.html and patches the sitemap and /factions/ index; Mike rebuilds those at assembly, so a messy diff there is fine).

Read first, in this order:
1. .claude/agents/ross.md (role and rules) and CLAUDE.md sections 6 and 7.
2. The docstring and verify() of build/build_factions.py (the schema, sections_for(), the rules it enforces).
3. Worked examples: build/facdata/the-new-nexus.py, build/facdata/the-second-city-saints.py, build/facdata/straight-edge-society.py, and their pages under factions/.
4. data/john-cena.md for the .md fact-file format.

Depth target: match the richest existing faction page. Every section the template supports that the faction can honestly fill: hero and lede, members (every member, linked when /wrestlers/<slug>/ exists), the formation story, a full dated timeline, championships held while in the group, signature moments, personas or eras, rivalries, the breakup or current status, FAQ (8+ entries, FAQ HTML and FAQPage JSON-LD stay 1:1), related links. A section with nothing true to put in it is dropped, and the prose says why.

Facts: web-search and fetch. Wikipedia is a starting point; cross-check WWE.com, AEW, Cagematch (may be blocked), ProFightDB, Fightful, PWInsider, ESPN, SI. Current status as of 2026-11-30 must be searched, not recalled. Every claim in the .md carries a URL. Disputes flagged ⚑. Web budget is shared across many agents: prefer WebSearch, cap WebFetch near 10, open the fact-dense pages first, and flag a gap ⚑ rather than fill it from memory.

Links: only to pages that exist on disk (ls wrestlers/ tag-teams/ factions/ events/ titles/). Never link Chris Benoit. TV-PG throughout. Deaths stated plainly with sources, no speculation.

Copy style (binding): no em dashes as sentence separators, no arrows in visible text, no banned words (seamless, empower, unlock, elevate, comprehensive, leverage, curated, journey, delve, testament, tapestry). Plain American English, exact nouns, one idea per sentence.

Done means: WL_ROOT=/home/claude/wl python3 build/build_factions.py <slug> builds the page with no verify failure.

Report (under 300 words per faction): sections, member count (linked/unlinked), timeline rows, FAQ count, source count, ⚑ flags, status as of 2026-11-30 with source, and a CROSSLINK list (existing wrestler pages that should link to this faction, with the sentence).
