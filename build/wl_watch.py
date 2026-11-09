"""wl_watch.py: the "Watch the matches" strip on wrestler dossiers.

Single source: data/matches.json (the ranked match gallery). Every match a
wrestler takes part in, matched by participant href, becomes a card with a
click-to-play YouTube facade (js/main.js swaps it for the player on press, so
nothing loads from YouTube until the reader asks), its rating, and a link to
the full match page when one exists.

Two callers:
  - build_dossier.py calls watch_band(slug) and inserts the strip before the
    Championships section of generated dossiers.
  - this file run as a script stamps the same strip into the hand-authored
    dossiers (john-cena, triple-h, ...) between <!-- WATCH:START/END -->
    markers, placed before their Championships section on first run.

The strip carries no section number, so the dossier's ordinal and its subnav
are untouched. Only official WWE uploads are in matches.json (video.channel).
"""
import html as _html, json, os, re, sys

ROOT = os.environ.get("WL_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_CARDS = 6
OFFICIAL = {"WWE", "TNA Wrestling"}   # official promotion channels only
KIND = {"full": "Full match", "event": "Full event", "highlights": "Highlights"}
_cache = None

def esc(s):
    return _html.escape(str(s), quote=True)

def _matches():
    global _cache
    if _cache is None:
        with open(os.path.join(ROOT, "data", "matches.json"), encoding="utf-8") as f:
            _cache = json.load(f)
    return _cache

def matches_for(slug):
    href = "/wrestlers/%s/" % slug
    out = [m for m in _matches()
           if m.get("video", {}).get("id") and m.get("video", {}).get("channel") in OFFICIAL
           and (any(p.get("href") == href for p in m.get("participants", []))
                or href in m.get("also", []))]   # "also": a wrestler sharing a combined participant slot
    out.sort(key=lambda m: (-(m.get("rating") or 0), m.get("rank") or 999))
    return out

def _stars(r):
    """Gallery rating (0-5, quarter steps) as glyphs plus a screen-reader label."""
    r = float(r or 0)
    full = int(r); frac = r - full
    tail = {0.25: "&frac14;", 0.5: "&frac12;", 0.75: "&frac34;"}.get(round(frac * 4) / 4, "")
    return "&#9733;" * full + tail

def _card(m, slug):
    vid = m["video"]["id"]
    label = "Play %s, %s %s (official video)" % (m["title"], m["event"], m.get("year", ""))
    page = os.path.exists(os.path.join(ROOT, "matches", m["slug"], "index.html"))
    title = esc(m["title"])
    if page:
        title = '<a href="/matches/%s/">%s</a>' % (m["slug"], title)
    rank = ('<span class="wt-rank">#%d in the gallery</span>' % m["rank"]) if m.get("rank") else ""
    melt = ""
    mm = re.search(r"\((~?\d(?:\.\d+)?(?:\u2013\d(?:\.\d+)?)?)", m.get("meltzer") or "")
    if mm:
        melt = '<span class="wt-melt">Meltzer %s</span>' % esc(mm.group(1))
    kind = KIND.get(m["video"].get("type"), "Video")
    return (
        '<article class="wt-card">'
        '<div class="embed"><button class="facade" data-provider="youtube" data-id="%s" aria-label="%s">'
        '<img class="facade__poster" src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="480" height="360">'
        '<span class="facade__btn" aria-hidden="true">&#9654;</span>'
        '<span class="wt-kind">%s</span></button></div>'
        '<div class="wt-body">'
        '<p class="wt-ev">%s <i>&middot;</i> %s</p>'
        '<h3 class="wt-title">%s</h3>'
        '<p class="wt-meta"><span class="wt-stars" aria-label="Wrestle Lore rating %s out of 5" title="Wrestle Lore rating">%s</span>%s%s</p>'
        '</div></article>'
        % (esc(vid), esc(label), esc(vid), kind,
           esc(m["event"]), esc(m.get("date") or m.get("year", "")),
           title, m.get("rating"), _stars(m.get("rating")), melt, rank))

def watch_band(slug, name=None):
    ms = matches_for(slug)
    if not ms:
        return ""
    shown = ms[:MAX_CARDS]
    who = esc(name) if name else "this wrestler"
    more = ""
    if len(ms) > MAX_CARDS:
        more = ' <a href="/matches/">See every rated match</a>.'
    return (
        '<section class="watch reveal" id="watch" aria-labelledby="watch-h">'
        '<div class="watch-rule"><span class="watch-k">Watch</span>'
        '<span class="watch-line" aria-hidden="true"></span>'
        '<span class="watch-src">Official video</span></div>'
        '<h2 class="watch-h" id="watch-h">The matches to see</h2>'
        '<p class="watch-lead">Every match with %s in our ranked gallery, best rated first. '
        'Press play and it runs right here.%s</p>'
        '<div class="watch-grid">%s</div></section>'
        % (who, more, "".join(_card(m, slug) for m in shown)))

# ------------------------------------------------------------- hand pages
START, END = "<!-- WATCH:START -->", "<!-- WATCH:END -->"

def stamp(path, slug, name):
    s = open(path, encoding="utf-8").read()
    band = watch_band(slug, name)
    block = "%s%s%s" % (START, band, END)
    if START in s:
        s2 = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, s, flags=re.S)
    else:
        m = re.search(r'<section[^>]*\bid="titles"', s)
        if not m or not band:
            return False
        s2 = s[:m.start()] + block + "\n    " + s[m.start():]
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)
    return True

def main():
    slugs = set()
    for m in _matches():
        for p in m.get("participants", []):
            h = p.get("href") or ""
            if h.startswith("/wrestlers/"):
                slugs.add(h.split("/")[2])
    for slug in sorted(slugs):
        if os.path.exists(os.path.join(ROOT, "build", "wldata", slug.replace("-", "_") + ".py")):
            continue  # generated dossier: build_dossier.py renders it
        p = os.path.join(ROOT, "wrestlers", slug, "index.html")
        if not os.path.exists(p):
            continue
        name = None
        for m in _matches():
            for q in m["participants"]:
                if q.get("href") == "/wrestlers/%s/" % slug:
                    name = q["name"]
        print("  %-16s %s" % (slug, "stamped" if stamp(p, slug, name) else "skipped (no titles section)"))

if __name__ == "__main__":
    main()
