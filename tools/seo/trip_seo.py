"""Search and sharing tags for the multi-stop trip pages.

Usage: python3 tools/seo/trip_seo.py            (every docs/trips/<id>/index.html except build/, plus trips/index.html)
Idempotent (replaces the <!--wa-seo-head--> block). Adds Open Graph and Twitter tags and JSON-LD:
a TouristTrip whose itinerary lists each stop's guide, plus a BreadcrumbList.
Run after creating or editing a trip page.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://wingawayweekends.com'
e = lambda x: html.escape(str(x), quote=True)
s = (ROOT / 'docs/destinations.js').read_text()
BY = {d['guide'].strip('/'): d for d in json.loads(s[s.index('['):s.rindex(']') + 1]) if d.get('guide')}


def image(d):
    ph = d.get('photo') or {}
    if isinstance(ph, dict) and ph.get('remote'):
        return ph['remote'].split('?')[0] + '?w=1200&h=630&fit=crop&q=80'
    if isinstance(ph, dict) and ph.get('slug'):
        return f'{SITE}/assets/destinations/{ph["slug"]}-960.jpg'
    return f'{SITE}/assets/share-wingaway.jpg'


def head(title, desc, url, img, ld):
    return ('<!--wa-seo-head--><meta property="og:type" content="website"><meta property="og:site_name" content="WingAway Weekends">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{e(img)}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">'
            f'<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(img)}">'
            '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script><!--/wa-seo-head-->')


def crumbs(*items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}


def apply(p, block):
    t = p.read_text()
    t = re.sub(r'<!--wa-seo-head-->.*?<!--/wa-seo-head-->', '', t, flags=re.S)
    p.write_text(t.replace('</head>', block + '</head>', 1))


def meta(t):
    title = html.unescape(re.search(r'<title>(.*?)</title>', t, re.S).group(1))
    m = re.search(r'<meta name="description" content="([^"]*)"', t)
    return title, html.unescape(m.group(1)) if m else ''


def main():
    trips = []
    for p in sorted((ROOT / 'docs/trips').glob('*/index.html')):
        tid = p.parent.name
        t = p.read_text()
        m = re.search(r'TRIP=(\{.*?\})</script>', t) or re.search(r'TRIP=(\{.*?\});', t)
        if tid == 'build' or not m:
            continue
        trip = json.loads(m.group(1))
        stops = [BY[r[0]] for r in trip['route'] if r[0] in BY]
        title, desc = meta(t)
        name = html.unescape(re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S).group(1))
        name = re.sub(r'<[^>]+>', '', name).strip()
        url = f'{SITE}/trips/{tid}/'
        ld = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'TouristTrip', '@id': url + '#trip', 'name': name, 'description': desc, 'url': url,
             'touristType': ['General aviation pilots', 'Couples'],
             'itinerary': {'@type': 'ItemList', 'numberOfItems': len(stops), 'itemListElement': [
                 {'@type': 'ListItem', 'position': i + 1, 'item': {
                     '@type': 'TouristDestination', 'name': d['name'], 'url': f'{SITE}/{d["guide"].strip("/")}/'}}
                 for i, d in enumerate(stops)]}},
            crumbs(('WingAway Weekends', SITE + '/'), ('Trips', SITE + '/trips/'), (name, url))]}
        apply(p, head(title, desc, url, image(stops[0]) if stops else image({}), ld))
        trips.append((name, url))
    p = ROOT / 'docs/trips/index.html'
    title, desc = meta(p.read_text())
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': SITE + '/trips/',
         'mainEntity': {'@type': 'ItemList', 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'url': u, 'name': n} for i, (n, u) in enumerate(trips)]}},
        crumbs(('WingAway Weekends', SITE + '/'), ('Trips', SITE + '/trips/'))]}
    apply(p, head(title, desc, SITE + '/trips/', image({}), ld))
    print('trip pages tagged:', len(trips))


if __name__ == '__main__':
    main()
