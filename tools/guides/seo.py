"""Search and sharing tags for a destination guide.

Usage: python3 tools/guides/seo.py docs/<slug>/index.html [...]

Idempotent. For each guide listed in docs/destinations.js it:
- sets the <title> to "<Name> Fly-In Weekend (<ICAO>) | WingAway Weekends"
  (guides whose title already says "Fly-In" or "Overnight" keep theirs);
- adds Open Graph and Twitter card tags (link previews on Facebook and elsewhere);
- adds JSON-LD structured data: TouristDestination, the Airport (ICAO code), and a BreadcrumbList;
- replaces the meta description with a ~160-character "<Name> fly-in weekend (<ICAO>): ..." built from destinations.js desc;
- turns each section's small eyebrow into a keyword <h2> ("02 / Where to stay in Key West") and keeps the tagline,
  styled the same, as <p class="wa-tagline">. Reversible: the next run restores the builder markup first;
- adds a "Nearby fly-in getaways" section linking the six closest guides by airport distance.
Run it last in the guide loop (after social).
"""
import html, json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://wingawayweekends.com'
COUNTRY = {'Canada': 'CA', 'Bahamas': 'BS', 'Mexico': 'MX'}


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
    sp = state_page(d)
    if sp:
        crumbs['itemListElement'].insert(2, {'@type': 'ListItem', 'position': 3, 'name': sp[0], 'item': f'{SITE}/destinations/{sp[1]}/'})
        crumbs['itemListElement'][3]['position'] = 4
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [page, place, airport, crumbs]}, ensure_ascii=False).replace('</', '<\\/')
    return mark('seo-head', tags + HEAD_CSS + f'<script type="application/ld+json">{ld}</script>')


def state_page(d):
    """(label, slug) of the guide's state page from tools/seo/build_destinations.py, if one exists."""
    import unicodedata
    st = d.get('state', '')
    slug = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', st).encode('ascii', 'ignore').decode().lower()).strip('-')
    if slug and (ROOT / 'docs/destinations' / slug / 'index.html').exists():
        return ('the Bahamas' if st == 'Bahamas' else st), slug
    # provinces that share a regional page (GROUPS in tools/seo/build_destinations.py)
    for label, gslug, codes in (('Atlantic Canada', 'atlantic-canada', ('NS', 'NB', 'PE', 'NL')),
                                ('the Canadian Prairies', 'canadian-prairies', ('SK', 'MB'))):
        if d.get('stateCode') in codes and (ROOT / 'docs/destinations' / gslug / 'index.html').exists():
            return label, gslug
    return None


def nearby_block(d, slug):
    near = sorted((x for x in DESTS if x is not d), key=lambda x: nm(d, x))[:6]
    sp = state_page(d)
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
            '<p style="margin:14px 0 0">' + (f'<a href="../destinations/{sp[1]}/">More fly-in getaways in {e(sp[0])} →</a> · ' if sp else '')
            + '<a href="../destinations/">Browse all destinations by region →</a> · <a href="../map/">See them on the map →</a></p></section>')
    return mark('nearby', body)


LABELS = {  # eyebrow label -> keyword heading ({n} = destination name, {a} = airport, {i} = "in"/"at")
    'Aviation & getting around': 'Flying into {n} ({a})',
    'Where to stay': 'Where to stay {i} {n}', 'Where to eat': 'Where to eat {i} {n}',
    'Things to do': 'Things to do {i} {n}', 'Golf & things to do': 'Golf & things to do {i} {n}',
    'Shopping & take home': 'Shopping {i} {n}', 'Shopping & boutiques': 'Shopping {i} {n}',
    'What’s happening': 'Events {i} {n}', 'Sports & what’s happening': 'Sports & events {i} {n}',
    'Wineries': 'Wineries near {n}', 'Wine': 'Wineries near {n}', 'Wine & wine experiences': 'Wineries near {n}',
    'Wine & drinks': 'Wine & drinks {i} {n}', 'Wine, spirits & cocktails': 'Wine, spirits & cocktails {i} {n}',
    'Breweries & craft drinks': 'Breweries {i} {n}', 'Drinks': 'Drinks {i} {n}', 'Music & sights': 'Music & sights {i} {n}',
    'Suggested itinerary': '{n} weekend itinerary', 'Good to know': 'Good to know before you fly to {n}',
}
HEAD_CSS = ('<style>h2.eyebrow{font-family:inherit;line-height:inherit;font-size:12px;letter-spacing:1.8px;text-transform:uppercase}'
            '.section-head p.wa-tagline,p.wa-tagline{color:inherit;font-family:Georgia,"Times New Roman",serif;font-weight:normal;line-height:1.15;margin:0;font-size:36px;letter-spacing:-.6px}'
            '@media(max-width:760px){.section-head p.wa-tagline,p.wa-tagline{font-size:31px}}@media(max-width:480px){header{flex-wrap:wrap;row-gap:8px}header .header-right{flex-wrap:wrap;row-gap:4px;justify-content:flex-end}}</style>')
SEC_RE = re.compile(r'<h2 class="eyebrow" data-wa-eb="([^"]*)">([^<]*)</h2><p class="wa-tagline"([^>]*)>(.*?)</p><!--/wa-h-->', re.S)
EB_RE = re.compile(r'(<div class="section-head"><div>)<span class="eyebrow">(\d{2}) / ([^<]*)</span><h2([^>]*)>(.*?)</h2>', re.S)


def unheadings(s):
    """Restore the builder markup (eyebrow span + tagline h2) so other post-processors can rerun."""
    def back(m):
        num = m.group(2).split(' / ')[0]
        return f'<span class="eyebrow">{num} / {m.group(1)}</span><h2{m.group(3)}>{m.group(4)}</h2>'
    return SEC_RE.sub(back, s)


def headings(s, d):
    """Make each section's eyebrow a keyword h2 ("Where to stay in X") and keep the tagline, styled the same, as a <p>."""
    n = html.escape(d['name'], quote=False)
    i = ('at' if d['name'] in ('The Homestead', 'The Greenbrier', 'Harris Ranch', 'Halter Ranch Fly-In Winery')
         else 'on' if re.fullmatch(r"[\w .’']+ Island", d['name']) else 'in')

    def rep(m):
        label = m.group(3)
        tpl = LABELS.get(html.unescape(label))
        if not tpl:
            return m.group(0)
        kw = tpl.format(n=n, a=d['airport'], i=i).replace(' & ', ' &amp; ').replace('&amp;amp;', '&amp;')
        return (f'{m.group(1)}<h2 class="eyebrow" data-wa-eb="{label}">{m.group(2)} / {kw}</h2>'
                f'<p class="wa-tagline"{m.group(4)}>{m.group(5)}</p><!--/wa-h-->')
    return EB_RE.sub(rep, s)


TAILS = [' Airport, FBO, hotels, dining and a sample weekend for pilots.', ' Airport, hotels, dining and a sample weekend.', ' A weekend guide for pilots.']


def description(d, lim=160):
    """About 160 characters, which is what Google shows: "<Name> fly-in weekend (<ICAO>): <short desc>." plus a tail if it fits."""
    pre = f'{d["name"]} fly-in weekend ({d["airport"]}): '
    t = pre + d.get('desc', '').strip()
    if not t.endswith('.'):
        t += '.'
    if len(t) > lim:
        cut = t[:lim - 1]
        for sep in ['; ', ': ', ', ', ' and ', ' ']:
            k = cut.rfind(sep)
            if k > len(pre) + 30:
                cut = cut[:k]
                break
        t = cut.rstrip(' ,;:') + '.'
    for tl in TAILS:
        if len(t) + len(tl) <= lim:
            t += tl
            break
    return t


def process(path):
    p = Path(path)
    slug = p.parent.name
    d = BY.get(slug)
    if not d:
        print('skip (not a guide):', path)
        return
    s = p.read_text()
    s = unheadings(strip(strip(s, 'seo-head'), 'nearby'))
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
    desc = description(d)
    dm = re.search(r'<meta name="description" content="[^"]*">', s)
    if dm:
        s = s[:dm.start()] + f'<meta name="description" content="{html.escape(desc, quote=True)}">' + s[dm.end():]
    s = s.replace('</head>', head_block(d, slug, title, desc) + '</head>', 1)
    # header: a Destinations link after Search (the directory and state pages)
    if '>Destinations</a>' not in s[:s.find('</header>')]:
        s = s.replace('<a class="header-link" href="../search/">Search</a>',
                      '<a class="header-link" href="../search/">Search</a><a class="header-link" href="../destinations/">Destinations</a>', 1)
    s = headings(s, d)
    # nearby section: after "Good to know" when present, else before </main>
    k = s.find('<section id="know"')
    if '<!--/wa-faq-->' in s:
        j = s.index('<!--/wa-faq-->') + len('<!--/wa-faq-->')
        s = s[:j] + nearby_block(d, slug) + s[j:]
    elif k >= 0:
        j = s.index('</section>', k) + len('</section>')
        s = s[:j] + nearby_block(d, slug) + s[j:]
    elif '</main>' in s:
        i = s.rindex('</main>')
        s = s[:i] + nearby_block(d, slug) + s[i:]
    p.write_text(s)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        process(f)
