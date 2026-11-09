#!/usr/bin/env python3
"""unlink_protected.py - remove auto-links that the linker's current guards forbid.

When a new false positive is found (an event or move name that contains a wrestler's
name, a faith word, another promotion's title) the guard goes into build_dossier.py
(_PROTECT / _PROTECT_RX / alias removal). Generated pages heal on their next build;
hand-authored pages keep the old bad link. This pass unwraps any auto-link whose
surrounding plain text matches a protected phrase, or whose target was withdrawn
from the alias map. Idempotent.

    WL_ROOT="$PWD" python3 build/unlink_protected.py
"""
import glob, html, importlib.util, os, re
ROOT = os.environ.get("WL_ROOT", os.getcwd())
spec = importlib.util.spec_from_file_location("bd", os.path.join(ROOT, "build", "build_dossier.py"))
bd = importlib.util.module_from_spec(spec); spec.loader.exec_module(bd)
bd._name_index()
# Only auto-links (class="opp-link"); hand-written links are deliberate and stay.
A = re.compile(r'<a class="opp-link" href="(/(?:wrestlers|tag-teams|titles|factions|events|promotions)/[a-z0-9-]+/)">([^<]*)</a>')
WITHDRAWN = {("/factions/judgment-day/", "Judgment Day")}
total = 0
for p in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith(("zh/", "china/", "_", "docs/", "assets/")):
        continue
    s = open(p, encoding="utf-8").read()
    out, last, n = [], 0, 0
    for m in A.finditer(s):
        href, text = m.group(1), m.group(2)
        # context = the same text run only (never across tags / table cells)
        pre = s[max(0, m.start() - 60):m.start()]; pre = pre[pre.rfind(">") + 1:]
        post = s[m.end():m.end() + 60]; post = post[:post.find("<")] if "<" in post else post
        ctx = pre + text + post
        bad = (href, text) in WITHDRAWN
        if not bad:
            for pm in bd._PROTECT_RE.finditer(ctx):
                if pm.start() <= len(pre) + len(text) and pm.end() >= len(pre):
                    bad = True; break
        if not bad and re.search(r"(?:'s |’s |&#x27;s )$", pre):
            bad = True
        if bad:
            out.append(s[last:m.start()]); out.append(text); last = m.end(); n += 1
    if n:
        out.append(s[last:]); open(p, "w", encoding="utf-8").write("".join(out)); total += n
        print("  %-60s -%d" % (rel, n))
print("unwrapped %d protected auto-links" % total)
