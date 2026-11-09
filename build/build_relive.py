#!/usr/bin/env python3
"""build_relive.py - stamp the homepage "Relive the Moment" spotlight from build/relive.py.

Writes between <!-- RELIVE:START --> and <!-- RELIVE:END --> in /index.html. On the
first run it inserts the markers directly before the This Week section (#hp-week).
Idempotent. Uses the site's existing .facade player (js/main.js), so the video only
loads when the visitor presses play. Refuses to stamp an incomplete FEATURED.
"""
import html, importlib.util, os, sys

ROOT = os.environ.get("WL_ROOT", os.getcwd())
spec = importlib.util.spec_from_file_location("relive", os.path.join(ROOT, "build", "relive.py"))
cfg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg)
f = cfg.FEATURED
missing = [k for k in ("slug", "title", "teaser", "blurb", "yt", "yt_label", "date_line") if not f.get(k)]
if missing:
    sys.exit("relive.py incomplete, not stamping: %s" % ", ".join(missing))
page = "/moments/%s/" % f["slug"]
if not os.path.isfile(os.path.join(ROOT, page.strip("/"), "index.html")):
    sys.exit("moment page %s does not exist" % page)
e = lambda s: html.escape(s, quote=True)
block = (
 '<!-- RELIVE:START -->\n'
 '<section id="hp-relive" data-hpnav class="section relive" aria-labelledby="relive-h">\n'
 '  <div class="wrap relive__grid">\n'
 '    <div class="embed relive__video">\n'
 '      <button class="facade" data-provider="youtube" data-id="%(yt)s" aria-label="Play the official WWE clip: %(lab)s">'
 '<img class="facade__poster" src="https://i.ytimg.com/vi/%(yt)s/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
 '<span class="facade__ph">%(lab)s</span><span class="facade__btn" aria-hidden="true">&#9654;</span></button>\n'
 '    </div>\n'
 '    <div class="relive__copy">\n'
 '      <p class="relive__kicker">%(kicker)s</p>\n'
 '      <h2 class="relive__title" id="relive-h"><a href="%(page)s">%(title)s</a></h2>\n'
 '      <p class="relive__date">%(date)s</p>\n'
 '      <p class="relive__blurb">%(blurb)s</p>\n'
 '      <p class="relive__modes"><span>Kayfabe</span> or <span>Reality</span>: read it as the TV story or as what happened behind it.</p>\n'
 '      <a class="relive__cta" href="%(page)s">Read the full story</a>\n'
 '      <a class="relive__more" href="/moments/">More moments</a>\n'
 '    </div>\n'
 '  </div>\n'
 '</section>\n'
 '<!-- RELIVE:END -->'
 ) % dict(yt=e(f["yt"]), lab=e(f["yt_label"]), kicker=e(f["kicker"]), page=page, title=e(f["title"]),
          date=e(f["date_line"]), blurb=e(f["blurb"]))
p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
a, b = s.find("<!-- RELIVE:START -->"), s.find("<!-- RELIVE:END -->")
if a >= 0 and b > a:
    s = s[:a] + block + s[b + len("<!-- RELIVE:END -->"):]
else:
    i = s.find('<section id="hp-week"')
    if i < 0: sys.exit("no #hp-week anchor on the homepage")
    s = s[:i] + block + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("relive spotlight stamped: %s" % page)
