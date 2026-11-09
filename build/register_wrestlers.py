"""register_wrestlers.py: put every built wrestler page on the roster and in the sitemap.

A new dossier written by build_dossier.py is an orphan until the /wrestlers/
roster links it and sitemap.xml lists it. This finds every wrestlers/<slug>/
index.html missing from either and adds it: a roster card inserted in
alphabetical order by name (the roster is A-Z), and a sitemap <url>.
Idempotent. Pass the finished slugs (python3 build/register_wrestlers.py rikishi ...);
with no arguments it registers every page on disk. Name comes from the page's <title>.
"""
import glob, html, os, re, sys

ROOT = os.environ.get("WL_ROOT", os.getcwd())
SITE = "https://wrestlelore.com"

def name_of(slug):
    h = open(os.path.join(ROOT, "wrestlers", slug, "index.html"), encoding="utf-8").read(30000)
    m = re.search(r"<title>([^<:|]+)", h)
    return html.unescape(m.group(1)).strip() if m else slug.replace("-", " ").title()

def initials(name):
    w = [x for x in re.split(r"[\s-]+", name.replace("The ", "")) if x and x[0].isalnum()]
    return (w[0][0] + (w[-1][0] if len(w) > 1 else "")).upper()

def sort_key(name):
    return re.sub(r"^the\s+", "", name.lower())

def main():
    # Explicit slugs only when given: pages still being written must not be linked.
    allp = sorted(os.path.basename(os.path.dirname(p))
                  for p in glob.glob(os.path.join(ROOT, "wrestlers", "*", "index.html")))
    slugs = [a for a in sys.argv[1:] if a in allp] if len(sys.argv) > 1 else allp
    rp = os.path.join(ROOT, "wrestlers", "index.html"); r = open(rp, encoding="utf-8").read(); r0 = r
    card_rx = re.compile(r'<article class="card" data-letter="[^"]*"><a class="card__media" href="/wrestlers/([a-z0-9-]+)/" aria-label="([^"]*)">.*?</article>\n?', re.S)
    added = []
    for slug in slugs:
        if 'href="/wrestlers/%s/"' % slug in r:
            continue
        name = name_of(slug)
        letter = sort_key(name)[0].upper()
        card = ('<article class="card" data-letter="%s"><a class="card__media" href="/wrestlers/%s/" aria-label="%s">'
                '<span class="card__initials">%s</span></a><div class="card__body"><h3 class="card__title">'
                '<a class="card__link" href="/wrestlers/%s/">%s</a></h3></div></article>\n'
                % (letter, slug, html.escape(name), initials(name), slug, html.escape(name)))
        cards = list(card_rx.finditer(r))
        if not cards:
            print("WARN roster has no cards; skipped", slug); continue
        nxt = next((m for m in cards if sort_key(html.unescape(m.group(2))) > sort_key(name)), None)
        pos = nxt.start() if nxt else cards[-1].end()
        r = r[:pos] + card + r[pos:]
        added.append(slug)
    if r != r0:
        n = len(re.findall(r'<article class="card" data-letter=', r))
        r = re.sub(r'All Wrestlers \(\d+\)', 'All Wrestlers (%d)' % n, r)
        r = re.sub(r'"numberOfItems":\d+', '"numberOfItems":%d' % n, r, count=1)
        open(rp, "w", encoding="utf-8").write(r)
    sp = os.path.join(ROOT, "sitemap.xml"); s = open(sp, encoding="utf-8").read(); s0 = s
    for slug in slugs:
        loc = "<loc>%s/wrestlers/%s/</loc>" % (SITE, slug)
        if loc not in s:
            i = s.rfind("</urlset>")
            s = s[:i] + "<url>%s<changefreq>weekly</changefreq></url>\n" % loc + s[i:]
            added.append("sitemap:" + slug)
    if s != s0:
        open(sp, "w", encoding="utf-8").write(s)
    print("registered:", ", ".join(added) or "nothing new")

if __name__ == "__main__":
    main()
