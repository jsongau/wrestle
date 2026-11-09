# -*- coding: utf-8 -*-
"""relive.py - the ONE place that says which moment the homepage spotlights.

To rotate the "Relive the Moment" spotlight: change FEATURED, then run
    WL_ROOT="$PWD" python3 build/build_relive.py && python3 build/apply_shell.py
Every field must come from the moment page's sourced fact file
(data/moments/<slug>.md, "## Homepage spotlight"). yt must be an id verified
as an official WWE upload via YouTube oEmbed.
"""
FEATURED = dict(
    slug="triple-h-vs-scott-steiner-2002",
    kicker="Relive the moment",
    title="",        # filled from the fact file once research lands
    teaser="",
    blurb="",
    yt="",
    yt_label="",
    date_line="",
)
