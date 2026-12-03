"""Add a "Search" link (the guide search page, /search/) to the top menu of a page, right after its "Weather" link.

Usage: python3 tools/guides/search_nav.py docs/index.html docs/*/index.html docs/trips/*/index.html
Idempotent. The link's path and style copy the page's own "Weather" menu link, so it matches each header.
Pages without a "Weather" link (the weather page itself) get it after their last menu link.
Run after wx_nav.py when rebuilding guides.
"""
import re, sys
from pathlib import Path

for path in map(Path, sys.argv[1:]):
    if path.parent.name in ('search', 'hero-options', 'photo-options'):
        continue
    s = path.read_text()
    m = re.search(r'<header\b.*?</header>', s, re.S)
    if not m or 'search/"' in m.group(0):
        continue
    head = m.group(0)
    links = list(re.finditer(r'<a class="header-link" href="([^"]*)"([^>]*)>([^<]*)</a>', head))
    if not links:
        continue
    ref = next((l for l in links if l.group(3) == 'Weather'), links[-1])
    href = ref.group(1)
    if ref.group(3) == 'Weather':
        base = href[:-len('wx/')]
    else:  # weather page: its links look like ../map/
        base = href[:href.rstrip('/').rfind('/') + 1]
    link = f'<a class="header-link" href="{base}search/"{ref.group(2)}>Search</a>'
    path.write_text(s[:m.start()] + head[:ref.end()] + link + head[ref.end():] + s[m.end():])
    print('added', path)
