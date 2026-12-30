"""Rebuild docs/sitemap.xml from destinations.js, the trip pages and the site's main pages.

Usage: python3 tools/seo/build_sitemap.py
Run after adding or removing a guide. Keeps each URL's existing <lastmod> unless the page is new
(new pages get today's date). The Cirrus page is left out on purpose (it is for Cirrus, not search).
"""
import datetime, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BASE = 'https://wingawayweekends.com/'
PAGES = ['', 'map/', 'weekend-map/', 'wx/', 'search/', 'destinations/', 'trips/', 'fly-to-lunch/', 'fly-in-events/', 'family/', 'flying-to-the-bahamas/', 'bahamas-in-winter/', 'flying-to-the-us-from-canada/', 'flying-to-mexico/', 'mexico-routes-from-florida/', 'how-it-works/']
EXCLUDE = {'cirrus/'}

def main():
    today = datetime.date.today().isoformat()
    old = {}
    p = ROOT / 'docs/sitemap.xml'
    if p.exists():
        for loc, mod in re.findall(r'<loc>' + re.escape(BASE) + r'([^<]*)</loc><lastmod>([^<]*)</lastmod>', p.read_text()):
            old[loc] = mod
    s = (ROOT / 'docs/destinations.js').read_text(); s = s[s.index('['):s.rindex(']') + 1]
    guides = [d['guide'] for d in json.loads(s) if d.get('guide') and not d.get('draft')]
    states = sorted('destinations/' + x.name + '/' for x in (ROOT / 'docs/destinations').iterdir() if (x / 'index.html').exists())
    trips = sorted(x.name + '/' for x in (ROOT / 'docs/trips').iterdir() if (x / 'index.html').exists())
    urls, seen = [], set()
    for u in PAGES + states + guides + ['trips/' + t for t in trips] + [k for k in old if k not in EXCLUDE]:
        if u in seen or u in EXCLUDE or not (ROOT / 'docs' / u / 'index.html').exists() and u != '':
            continue
        seen.add(u); urls.append(u)
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines += [f'  <url><loc>{BASE}{u}</loc><lastmod>{old.get(u, today)}</lastmod></url>' for u in urls]
    lines.append('</urlset>')
    p.write_text('\n'.join(lines) + '\n')
    new = [u for u in urls if u not in old]
    print(f'sitemap: {len(urls)} URLs, {len(new)} new: {new}')

if __name__ == '__main__':
    main()
