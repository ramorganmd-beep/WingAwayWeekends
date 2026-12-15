"""Search and sharing tags for a destination guide.

Usage: python3 tools/guides/seo.py docs/<slug>/index.html [...]

Idempotent. For each guide listed in docs/destinations.js it:
- sets the <title> to "<Name> Fly-In Weekend (<ICAO>) | WingAway Weekends"
  (guides whose title already says "Fly-In" or "Overnight" keep theirs);
- adds Open Graph and Twitter card tags (link previews on Facebook and elsewhere);
- adds JSON-LD structured data: TouristDestination, the Airport (ICAO code), and a BreadcrumbList;
- adds a "Nearby fly-in getaways" section linking the six closest guides by airport distance.
Run it last in the guide loop (after social).
"""
import html, json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://wingawayweekends.com'
COUNTRY = {'Canada': 'CA', 'Bahamas': 'BS'}


def load_dests():
    s = (ROOT / 'docs/destinations.js').read_text()
    s = s[s.index('['):s.rindex(']') + 1]
    return json.loads(s)


DESTS = [d for d in load_dests() if d.get('guide')]
BY = {d['guide'].strip('/'): d for d in DESTS}


def nm(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 3440.065 * 2 * math.asin(math.sqrt(h))


def image(d):
    p = d.get('photo') or {}
    if p.get('remote'):
        return p['remote'] + ('&' if '?' in p['remote'] else '?') + 'w=1200&h=630&fit=crop&q=80'
    if p.get('slug'):
        return f'{SITE}/assets/destinations/{p["slug"]}-960.jpg'
    return f'{SITE}/apple-touch-icon.png'


def mark(name, body):
    return f'<!--wa-{name}-->{body}<!--/wa-{name}-->'


def strip(s, name):
    return re.sub(re.escape(f'<!--wa-{name}-->') + '.*?' + re.escape(f'<!--/wa-{name}-->'), '', s, flags=re.S)


def head_block(d, slug, title, desc):
    url = f'{SITE}/{slug}/'
    img = image(d)
    alt = (d.get('photo') or {}).get('alt', d['name'])
    e = lambda x: html.escape(x, quote=True)
    tags = (f'<meta property="og:type" content="article"><meta property="og:site_name" content="WingAway Weekends">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{e(img)}"><meta property="og:image:alt" content="{e(alt)}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">'
            f'<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(img)}">')
    place = {'@type': 'TouristDestination', '@id': url + '#destination', 'name': d['name'], 'description': d.get('desc') or desc,
             'url': url, 'image': img,
             'geo': {'@type': 'GeoCoordinates', 'latitude': d['lat'], 'longitude': d['lon']},
             'address': {'@type': 'PostalAddress', 'addressRegion': d.get('stateCode') or d.get('state'),
                         'addressCountry': COUNTRY.get(d.get('region'), 'US')},
             'touristType': ['General aviation pilots', 'Couples', 'Families'] if d.get('family') else ['General aviation pilots', 'Couples']}
    airport = {'@type': 'Airport', '@id': url + '#airport', 'name': f'{d["airport"]} airport for {d["name"]}', 'icaoCode': d['airport'],
               'geo': {'@type': 'GeoCoordinates', 'latitude': d['lat'], 'longitude': d['lon']}}
    page = {'@type': 'WebPage', '@id': url, 'url': url, 'name': title, 'description': desc, 'about': {'@id': url + '#destination'},
            'mentions': {'@id': url + '#airport'}, 'isPartOf': {'@type': 'WebSite', 'name': 'WingAway Weekends', 'url': SITE + '/'},
            'primaryImageOfPage': img}
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'WingAway Weekends', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Destinations', 'item': SITE + '/destinations/'},
        {'@type': 'ListItem', 'position': 3, 'name': d['name'], 'item': url}]}
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [page, place, airport, crumbs]}, ensure_ascii=False).replace('</', '<\\/')
    return mark('seo-head', tags + f'<script type="application/ld+json">{ld}</script>')


def nearby_block(d, slug):
    near = sorted((x for x in DESTS if x is not d), key=lambda x: nm(d, x))[:6]
    e = html.escape
    items = ''
    for x in near:
        dist = nm(d, x)
        dtxt = 'same airport' if dist < 3 else f'about {round(dist / 5) * 5 if dist >= 20 else round(dist)} nm'
        items += (f'<li style="margin:0 0 10px"><a href="../{x["guide"]}" style="font-weight:600">{e(x["name"])}</a> '
                  f'<span style="color:#647784">({e(x["airport"])} · {dtxt})</span><br>'
                  f'<span style="font-size:15px;color:#41535f">{e(x.get("desc", ""))}</span></li>')
    body = ('<section id="nearby"><div class="section-head"><div><span class="eyebrow">More nearby</span>'
            f'<h2>Fly-in getaways near {e(d["name"])}</h2></div>'
            f'<p>The closest WingAway guides to {e(d["airport"])}, by straight-line distance between airports. Add one for a longer trip, or save it for next time.</p></div>'
            f'<ul style="list-style:none;margin:0;padding:0;columns:2 320px;column-gap:36px">{items}</ul>'
            '<p style="margin:14px 0 0"><a href="../destinations/">Browse all destinations by region →</a> · <a href="../map/">See them on the map →</a></p></section>')
    return mark('nearby', body)


def process(path):
    p = Path(path)
    slug = p.parent.name
    d = BY.get(slug)
    if not d:
        print('skip (not a guide):', path)
        return
    s = p.read_text()
    s = strip(strip(s, 'seo-head'), 'nearby')
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    old = html.unescape(m.group(1)) if m else ''
    ours = f'{d["name"]} Fly-In Weekend ({d["airport"]})'
    if re.search(r'Fly-In|Overnight', old) and not old.startswith(ours):
        title = old
    else:
        # Google shows about 60-65 characters; drop the brand when the name is long.
        title = ours + ' | WingAway Weekends' if len(ours) <= 46 else ours
    if m:
        s = s[:m.start()] + f'<title>{html.escape(title, quote=False)}</title>' + s[m.end():]
    dm = re.search(r'<meta name="description" content="([^"]*)"', s)
    desc = html.unescape(dm.group(1)) if dm else d.get('desc', '')
    s = s.replace('</head>', head_block(d, slug, title, desc) + '</head>', 1)
    # nearby section: after "Good to know" when present, else before </main>
    k = s.find('<section id="know"')
    if k >= 0:
        j = s.index('</section>', k) + len('</section>')
        s = s[:j] + nearby_block(d, slug) + s[j:]
    elif '</main>' in s:
        i = s.rindex('</main>')
        s = s[:i] + nearby_block(d, slug) + s[i:]
    p.write_text(s)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        process(f)
