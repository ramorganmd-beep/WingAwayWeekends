"""Build the destination directory: docs/destinations/index.html (every guide, by region) and one page per
state, province or country with at least MIN_GUIDES guides (docs/destinations/<state-slug>/index.html).

Usage: python3 tools/seo/build_destinations.py
Run after adding or removing a guide or a Fly to Lunch spot, then tools/guides/seo.py on all guides (its
"nearby" section links each guide's state page) and tools/seo/build_sitemap.py (it picks up the state pages).
The homepage cards are drawn by JavaScript; these pages give search engines (and readers) ordinary links.
Everything on a state page comes from destinations.js, the Fly to Lunch SPOTS list and the trip pages:
no new claims are written here. The header, newsletter box and footer are copied from docs/family/index.html.
"""
import html, json, re, sys, unicodedata
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'guides'))
from border import CBP_RETURN  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from state_overviews import OVERVIEWS, CHECKED  # noqa: E402
SITE = 'https://wingawayweekends.com'
MIN_GUIDES = 4
# Provinces with too few guides for a page of their own share one regional page (only while every member is under MIN_GUIDES).
GROUPS = {'ATL': ('Atlantic Canada', ('NS', 'NB', 'PE', 'NL')), 'PRA': ('Canadian Prairies', ('SK', 'MB'))}
ORDER = ['Northeast', 'Mid-Atlantic', 'Southeast', 'Florida', 'Midwest', 'Heartland', 'Texas', 'Great Plains',
         'Mountain West', 'Southern California', 'Central California', 'Northern California', 'Pacific Northwest',
         'Alaska', 'Hawaii', 'Canada', 'Bahamas', 'Mexico']
e = lambda x: html.escape(str(x), quote=True)


def slugify(r):
    r = unicodedata.normalize('NFKD', r).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', r.lower()).strip('-')


def short_label(state):
    """Short label for link lists (no leading 'the' for the regional pages)."""
    return state if state in [g[0] for g in GROUPS.values()] else place(state)


def place(state):
    return {'Bahamas': 'the Bahamas', 'Canadian Prairies': 'the Canadian Prairies'}.get(state, state)


def load():
    s = (ROOT / 'docs/destinations.js').read_text()
    dests = [d for d in json.loads(s[s.index('['):s.rindex(']') + 1]) if d.get('guide') and not d.get('draft')]
    return dests


def load_spots():
    """Fly to Lunch spots with their airport's state (via airports-us.js). Parsed with node, as SPOTS is a JS literal."""
    import subprocess
    js = r'''
const fs=require('fs');const h=fs.readFileSync('docs/fly-to-lunch/index.html','utf8');const i=h.indexOf('const SPOTS = [');
const j=h.indexOf('\n];',i);const SPOTS=eval(h.slice(i+14,j+3));global.window={};
eval(fs.readFileSync('docs/airports-us.js','utf8'));const m={};(window.WINGAWAY_AIRPORTS||[]).forEach(a=>{m[a[0]]=a;if(a[1])m[a[1]]=a});
console.log(JSON.stringify(SPOTS.map(s=>{const a=m[s.code]||m['K'+s.code];return {code:s.code,name:s.name,food:s.food||'',where:s.where||'',
desc:s.desc||'',water:!!s.water,st:a?a[4]:null,airport:a?a[2]:'',lat:a?a[5]:null,lon:a?a[6]:null}})))'''
    out = subprocess.run(['node', '-e', js], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [s for s in json.loads(out) if s and s.get('st')]


def load_trips(by_slug):
    trips = []
    for p in sorted((ROOT / 'docs/trips').glob('*/index.html')):
        t = p.read_text()
        m = re.search(r'TRIP=(\{.*?\})(?:;|</script>)', t)
        if p.parent.name == 'build' or not m:
            continue
        trip = json.loads(m.group(1))
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
        trips.append({'id': p.parent.name, 'name': re.sub(r'<[^>]+>', '', h1.group(1)).strip() if h1 else p.parent.name,
                      'stops': [r[0] for r in trip['route']]})
    return trips


def shell():
    fam = (ROOT / 'docs/family/index.html').read_text()
    header = fam[fam.index('<header>'):fam.index('</header>') + len('</header>')]
    tail = fam[fam.index('<!--wa-newsletter-->'):fam.index('</footer>') + len('</footer>')]
    tail = re.sub(r'subject=[^"]*"', 'subject=WingAway%20feedback%3A%20Destinations"', tail, count=1)
    tail = tail.replace('>Suggest a family destination<', '>Suggest a destination<')
    return header, tail


CSS = '''<style>
.ds{max-width:1080px;padding-top:52px;padding-bottom:60px}.ds h1{margin:10px 0 12px}.ds-nav{line-height:2;font-size:15px;margin:18px 0 0}.ds-n{color:#7a8a96;font-size:13px}
.ds-group{margin:40px 0 0}.ds-group h2{margin:0 0 2px}.ds-sub{margin:0 0 14px;color:#51666f;font-size:15px}
.ds-list{list-style:none;margin:0;padding:0;columns:2 340px;column-gap:40px}.ds-list li{break-inside:avoid;margin:0 0 14px}.ds-list a{font-weight:600}
.ds-meta{color:#647784;font-size:14px}.ds-desc{display:block;font-size:15px;color:#41535f;margin-top:2px}.ds-states{font-size:15px;margin:-6px 0 14px;color:#51666f}
@media(max-width:480px){header{flex-wrap:wrap;row-gap:8px}header .header-right{flex-wrap:wrap;row-gap:4px;justify-content:flex-end}}.ds-crumb{font-size:14px;color:#647784}.ds-crumb a{color:inherit}
.ds-int{display:grid;grid-template-columns:200px 1fr;gap:8px 20px;margin:12px 0 0}.ds-int dt{font-weight:700}.ds-int dd{margin:0}@media(max-width:600px){.ds-int{grid-template-columns:1fr;gap:2px}.ds-int dd{margin:0 0 10px}}
.ds-fig{margin:26px 0 0;height:auto;min-height:0;overflow:visible;background:none;border:0;padding:0}.ds-map{width:100%;height:auto;display:block;border:1px solid #dbe3e9;border-radius:3px}.ds-lbl{font:600 11.5px system-ui,-apple-system,sans-serif;fill:#18303f;paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}.ds-legend{font-size:14px;color:#51666f;margin:8px 0 0}.ds-dot{display:inline-block;width:11px;height:11px;border-radius:50%;background:#c8861e;vertical-align:-1px;margin-left:4px}.ds-dot-l{background:#fff;border:2px solid #1f5f8b;width:8px;height:8px;margin-left:10px}
.ds-ov{margin:12px 0 0}.ds-ov dt{font-weight:700;margin:14px 0 2px}.ds-ov dd{margin:0;max-width:780px;color:#41535f}.ds-ov+.ds-sub{margin-top:18px}
.ds-q{font-size:20px;margin:22px 0 6px}.ds-a{margin:0;max-width:780px;color:#41535f}.ds-a+.ds-sub{margin-top:20px}
</style>'''


def page(path, title, desc, canon, ld, body, header, tail, depth):
    up = '../' * depth
    head = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="theme-color" content="#102d40"><meta name="description" content="{e(desc)}">\n<title>{e(title)}</title>'
            f'<link rel="canonical" href="{canon}"><link rel="icon" type="image/png" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
            f'<link rel="stylesheet" href="{up}style.css">\n<meta property="og:type" content="website"><meta property="og:site_name" content="WingAway Weekends">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">'
            f'<meta property="og:image" content="{SITE}/assets/share-wingaway.jpg"><meta name="twitter:card" content="summary_large_image">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>\n{CSS}</head><body>\n')
    if depth > 1:  # header/footer links are written relative to a one-level-deep page
        header = re.sub(r'(href|src)="(?!https?:|/|#|mailto:|\.\./)', r'\1="../', header)
        header = header.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
        tail = tail.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + header + '\n' + body + '\n' + tail + '\n<script src="/contact.js" defer></script></body></html>\n')


def crumbs(*items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}


def li(d, up):
    rwy = f' · {d["rwy"]:,} ft' if d.get('rwy') else ''
    return (f'<li><a href="{up}{e(d["guide"])}">{e(d["name"])}</a> <span class="ds-meta">{e(d["airport"])}{rwy}</span>'
            f'<span class="ds-desc">{e(d.get("desc", ""))}</span></li>')


def fit(t, lim=160):
    if len(t) <= lim:
        return t
    t = t[:lim - 1]
    return t[:t.rfind(' ')].rstrip(' ,;:') + '.'


INTERESTS = [('Beach', 'Beach weekends'), ('Lake', 'Lake weekends'), ('Wine', 'Wine country'), ('Golf', 'Golf trips'),
             ('Hiking', 'Hiking and the outdoors'), ('Spa', 'Spa weekends'), ('Romance', 'Romantic getaways'),
             ('History', 'History and historic towns'), ('Aviation museums', 'Aviation museums'), ('No rental car', 'No rental car needed')]


def ground_rows(d):
    """The guide's own "Getting into town" rows (crew car, rental, ...), as written by ground.py."""
    try:
        t = (ROOT / 'docs' / d['guide'] / 'index.html').read_text()
    except OSError:
        return {}
    g = re.search(r'<div class="wa-ground".*?<dl>(.*?)</dl>', t, re.S)
    clean = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
    return dict((clean(a), clean(b)) for a, b in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', g.group(1))) if g else {}


def names(L, extra=None):
    items = [f'{d["name"]} ({d["airport"]}' + (f', {extra(d)}' if extra else '') + ')' for d in L]
    sep = '; ' if any(',' in d['name'] for d in L) else ', '
    return items[0] if len(items) == 1 else sep.join(items[:-1]) + (';' if sep == '; ' else '') + ' and ' + items[-1]


def state_qa(where, L, sp, code):
    W = where[4:] if where.startswith('the ') else where
    cs = 'the Canada Flight Supplement' if L[0]['region'] == 'Canada' else 'the Chart Supplement'
    out = [(f'How many fly-in weekend getaways are there in {where}?',
            f'WingAway Weekends has {len(L)} fly-in weekend guides in {where}: ' + ('; ' if any(',' in d['name'] for d in L) else ', ').join(d['name'] for d in L) + '.')]
    nr = [d for d in L if 'No rental car' in d.get('tags', [])]
    if nr:
        out.append((f'Which {W} fly-in getaways work without a rental car?',
                    f'{names(nr)}. Each guide explains how to get from the airport into town.'))
    crew = []
    for d in L:
        c = ground_rows(d).get('Crew car', '')
        if c and not re.match(r'(Ask|None|No\b|Not)', c):
            crew.append((d, c))
    if crew:
        out.append((f'Which {W} fly-in airports list a crew car?',
                    ' '.join(f'{d["name"]} ({d["airport"]}): {c.rstrip(".")}.' for d, c in crew)
                    + ' Crew cars change often, so call the FBO before you go.'))
    rw = sorted((d for d in L if d.get('rwy')), key=lambda d: d['rwy'])
    if len(rw) >= 2:
        a = (f'The longest listed runway is {rw[-1]["rwy"]:,} ft at {rw[-1]["airport"]} ({rw[-1]["name"]}); '
             f'the shortest is {rw[0]["rwy"]:,} ft at {rw[0]["airport"]} ({rw[0]["name"]}).')
        short = [d for d in rw if d['rwy'] < 3500]
        if short:
            ft = lambda d: f'{d["rwy"]:,} ft'
            a += f' Runways under 3,500 ft: {names(short, ft)}; run your takeoff and landing numbers.'
        out.append((f'How long are the runways at {W} fly-in airports?', a + f' Always check {cs} for your aircraft.'))
    nf = [d for d in L if d.get('nofuel')]
    if nf:
        out.append((f'Which {W} fly-in airports have no avgas?', f'{names(nf)}. Arrive with fuel for the next leg.'))
    if sp:
        out.append((f'Where can I fly for lunch in {where}?',
                    'Fly to Lunch lists ' + ', '.join(f'{s["name"]} ({s["code"]})' for s in sp) + '. Call ahead for hours.'))
    if L[0]['region'] in ('Canada', 'Bahamas'):
        country = 'Canada' if L[0]['region'] == 'Canada' else 'the Bahamas'
        no = [d for d in L if d.get('noaoe')]
        a = f'Yes, flying from the U.S. you clear {"Canadian" if country == "Canada" else "Bahamas"} customs on arrival and U.S. customs on the way home. '
        if no:
            a += (f'{names(no)} is not an airport of entry, so land first at one that is. ' if len(no) == 1 else
                  f'These are not airports of entry, so land first at one that is: {names(no)}. ')
        a += 'Coming home to the U.S.: ' + CBP_RETURN + ' Each guide has a border checklist with the details.'
        if country == 'Canada':
            a += ' Flights within Canada are domestic, with no customs.'
        out.append((f'Do I need to clear customs to fly to {where}?', a))
    return out


# ---------- static SVG maps (no JS, no tiles): shapes from docs/map/*.json (us-atlas, Natural Earth) ----------
import math
_SHAPES = None


def _topo(path):
    t = json.loads((ROOT / path).read_text())
    sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
    arcs = []
    for arc in t['arcs']:
        x = y = 0; pts = []
        for dx, dy in arc:
            x += dx; y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)

    def ring(idx):
        out = []
        for i in idx:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(a if not out else a[1:])
        return out

    feats = []
    for o in t['objects'].values():
        for g in o.get('geometries', []):
            polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']] if g['type'] == 'Polygon' else []
            rings = [ring(r) for poly in polys for r in poly]
            feats.append(((g.get('properties') or {}).get('name', ''), rings))
    return feats


def shapes():
    global _SHAPES
    if _SHAPES is None:
        us = [f for f in _topo('docs/map/states-10m.json') if f[0]]
        ca = [f for f in _topo('docs/map/canada-50m.json')]
        _SHAPES = us + ca
    return _SHAPES


def _bbox(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def state_map(name, L, sp, up):
    W, H = 640, 420
    pts = [(d['lon'], d['lat']) for d in L]
    feats = shapes()
    target = [r for n, rings in feats if n == name for r in rings]
    if target and name not in ('Alaska',):
        b = _bbox([p for r in target for p in r])
        b = (min(b[0], *[p[0] for p in pts]), min(b[1], *[p[1] for p in pts]), max(b[2], *[p[0] for p in pts]), max(b[3], *[p[1] for p in pts]))
        m = 0.06
    else:
        b = _bbox(pts)
        m = 0.25
    w, h = b[2] - b[0], b[3] - b[1]
    pad = max(w, h * 1.4, 1.2) * m
    lon0, lat0 = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    c = math.cos(math.radians(lat0))
    vw, vh = (w + 2 * pad) * c, (h + 2 * pad)
    k = min((W - 30) / vw, (H - 30) / vh)
    proj = lambda lon, lat: (W / 2 + (lon - lon0) * c * k, H / 2 - (lat - lat0) * k)
    vb = (b[0] - pad - 2, b[1] - pad - 2, b[2] + pad + 2, b[3] + pad + 2)
    paths = {'t': [], 'o': []}
    for n, rings in feats:
        for r in rings:
            rb = _bbox(r)
            if rb[2] < vb[0] - 3 or rb[0] > vb[2] + 3 or rb[3] < vb[1] - 3 or rb[1] > vb[3] + 3:
                continue
            out = []; last = None
            for lon, lat in r:
                x, y = proj(lon, lat)
                if last is None or abs(x - last[0]) + abs(y - last[1]) > 1.2:
                    out.append((x, y)); last = (x, y)
            if len(out) < 3:
                continue
            d = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in out) + 'Z'
            paths['t' if n == name else 'o'].append(d)
    svg = [f'<svg class="ds-map" viewBox="0 0 {W} {H}" role="img" aria-label="Map of WingAway fly-in airports in {e(place(name))}" xmlns="http://www.w3.org/2000/svg">',
           f'<rect width="{W}" height="{H}" fill="#e9f1f6"/>',
           f'<path d="{"".join(paths["o"])}" fill="#f6f7f4" stroke="#c9d3d9" stroke-width=".8"/>' if paths['o'] else '',
           f'<path d="{"".join(paths["t"])}" fill="#fffdf7" stroke="#8a9ba6" stroke-width="1.3"/>' if paths['t'] else '']
    placed = []

    def free(x0, y0, x1, y1):
        if x0 < 2 or x1 > W - 2 or y0 < 2 or y1 > H - 2:
            return False
        return all(x1 < a or x0 > c2 or y1 < b2 or y0 > d2 for a, b2, c2, d2 in placed)

    for s2 in sp:
        if s2.get('lat') is None:
            continue
        x, y = proj(s2['lon'], s2['lat'])
        if 0 <= x <= W and 0 <= y <= H:
            svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="#fff" stroke="#1f5f8b" stroke-width="1.8"><title>{e(s2["name"])} ({e(s2["code"])}): fly to lunch</title></circle>')
    byap = {}
    for d in L:
        byap.setdefault(d['airport'], []).append(d)
    marks = []
    for ap, G in byap.items():
        x, y = proj(G[0]['lon'], G[0]['lat'])
        placed.append((x - 6, y - 6, x + 6, y + 6))
        marks.append((x, y, ap, G))
    for x, y, ap, G in marks:
        nm = ' / '.join(re.split(r'\s*(?:&|:|,)\s*', d['name'])[0] for d in G)
        svg.append(f'<a href="{up}{e(G[0]["guide"])}"><circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#c8861e" stroke="#fff" stroke-width="2"/>'
                   f'<title>{e(" · ".join(d["name"] for d in G))} ({ap})</title></a>')
        tw = 6.4 * len(nm) + 4
        for dx, dy, anchor in ((9, 4, 'start'), (-9, 4, 'end'), (0, -11, 'middle'), (0, 19, 'middle')):
            x0 = x + dx if anchor == 'start' else x + dx - tw if anchor == 'end' else x - tw / 2
            box = (x0, y + dy - 11, x0 + tw, y + dy + 3)
            if free(*box):
                placed.append(box)
                svg.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}" class="ds-lbl">{e(nm)}</text>')
                break
    svg.append('</svg>')
    legend = ('<p class="ds-legend"><span class="ds-dot"></span> Weekend guide (tap for the guide)'
              + (' <span class="ds-dot ds-dot-l"></span> Fly to lunch' if any(s2.get('lat') is not None for s2 in sp) else '')
              + f' · <a href="{up}map/">Full map with flight times →</a></p>')
    return '<figure class="ds-fig">' + ''.join(svg) + legend + '</figure>'


def overview(code, where, region):
    pts = OVERVIEWS.get(code)
    if not pts:
        return ''
    cs = {'Canada': 'the Canada Flight Supplement', 'Bahamas': 'the Bahamas AIP, Bahamas Customs'}.get(region, 'the Chart Supplement')
    return (f'<section class="ds-group" id="flying"><h2>Flying in {e(where)}: what to know</h2><dl class="ds-ov">'
            + ''.join(f'<dt>{e(k)}</dt><dd>{e(v)}</dd>' for k, v in pts)
            + f'</dl><p class="ds-sub">Written for planning, checked {CHECKED}. It doesn’t replace a full preflight briefing: check {cs}, '
            'NOTAMs, TFRs and the current sectional before every flight.</p></section>')


def main():
    dests = load()
    spots = load_spots()
    by_slug = {d['guide'].strip('/'): d for d in dests}
    trips = load_trips(by_slug)
    header, tail = shell()
    regions = ORDER + sorted({d['region'] for d in dests} - set(ORDER))

    # state pages
    states = {}
    for d in dests:
        states.setdefault(d.get('stateCode') or d['state'], []).append(d)
    member = {}
    for g, (gname, mem) in GROUPS.items():
        GL = [d for c in mem for d in states.get(c, [])]
        if len(GL) >= MIN_GUIDES and all(len(states.get(c, [])) < MIN_GUIDES for c in mem):
            states[g] = GL
            member.update({c: g for c in mem})
    pages = {}
    for code, L in states.items():
        if len(L) < MIN_GUIDES:
            continue
        name = GROUPS[code][0] if code in GROUPS else L[0]['state']
        pages[code] = (name, slugify(name))
    page_of = lambda c: c if c in pages else member.get(c)
    for code, (name, slug) in pages.items():
        L = sorted(states[code], key=lambda d: d['name'])
        n, where = len(L), place(name)
        Cap = short_label(name)[0].upper() + short_label(name)[1:]
        region = max({d['region'] for d in L}, key=lambda r: sum(d['region'] == r for d in L))
        url = f'{SITE}/destinations/{slug}/'
        rw = [d['rwy'] for d in L if d.get('rwy')]
        aps = sorted({d['airport'] for d in L})
        codes = set(GROUPS[code][1]) if code in GROUPS else {code}
        sp = [s for s in spots if s['st'] in codes]
        tr = [t for t in trips if any(by_slug.get(x, {}).get('stateCode') in codes for x in t['stops'])]
        nb = sorted({(pages[c][0], pages[c][1]) for c, LL in states.items()
                     if c != code and c in pages and any(d['region'] == region for d in LL)})
        title = f'Fly-In Weekend Getaways in {where} ({n} Guides)'
        if len(title) <= 46:
            title += ' | WingAway Weekends'
        names = [d['name'] for d in sorted(L, key=lambda d: len(d['name']))][:3]
        desc = fit(f'{n} fly-in weekend getaways in {where} for private pilots: the airport, FBO, where to stay, eat and explore in '
                   + ', '.join(names) + ' and more.' + (f' Plus {len(sp)} fly-to-lunch spots.' if sp else ''))
        intro = (f'{n} weekend getaways in {where} for private pilots and their passengers, each with the airport and FBO, '
                 'getting into town, where to stay and eat, what to do and a sample weekend.')
        facts = f'Arrival airports: {", ".join(aps)}.'
        if len(rw) >= 2:
            facts += f' Listed runways run from {min(rw):,} to {max(rw):,} ft; always check {"the Canada Flight Supplement" if region == "Canada" else "the Chart Supplement"} for your aircraft.'
        body = (f'<main class="ds"><p class="ds-crumb"><a href="../../">Home</a> › <a href="../">Destinations</a> › {e(Cap)}</p>'
                f'<span class="eyebrow">{e(region)}</span><h1>Fly-in weekend getaways in {e(where)}</h1>'
                f'<p class="lede">{e(intro)}</p><p>{e(facts)} Enter your home airport on the <a href="../../">homepage</a> or the '
                f'<a href="../../map/">map</a> for flight times.</p>'
                + state_map(name, L, sp, '../../') +
                overview(code, where, region) +
                f'<section class="ds-group"><h2>{e(Cap)} fly-in weekend guides</h2><ul class="ds-list">'
                + ''.join(li(d, '../../') for d in L) + '</ul></section>')
        groups_i = [(lab, [d for d in L if t in d.get('tags', [])]) for t, lab in INTERESTS]
        fam = [d for d in L if d.get('family')]
        pets = [d for d in L if d.get('pets')]
        groups_i += [('Family-friendly', fam if len(fam) < len(L) else []), ('Pet-friendly', pets)]
        groups_i = [(lab, G) for lab, G in groups_i if G]
        if groups_i:
            body += (f'<section class="ds-group"><h2>{e(Cap)} fly-ins by interest</h2><dl class="ds-int">'
                     + ''.join(f'<dt>{e(lab)}</dt><dd>' + ' · '.join(f'<a href="../../{e(d["guide"])}">{e(d["name"])}</a>' for d in G) + '</dd>'
                               for lab, G in groups_i) + '</dl></section>')
        qa = state_qa(where, L, sp, code)
        body += (f'<section class="ds-group"><h2>Flying in {e(where)}: pilot questions</h2>'
                 + ''.join(f'<h3 class="ds-q">{e(q)}</h3><p class="ds-a">{e(a)}</p>' for q, a in qa)
                 + f'<p class="ds-sub">From the guides above. Airport details change: check {"the Canada Flight Supplement" if region == "Canada" else "the Chart Supplement"} and NOTAMs, and call the FBO before you go.</p></section>')
        if sp:
            items = ''.join(
                f'<li><strong>{e(s["name"])}</strong> <span class="ds-meta">{e(s["code"])} · {e(s["where"])}{" · seaplane base" if s["water"] else ""}</span>'
                f'<span class="ds-desc">{e(s["food"])}{": " if s["food"] and s["desc"] else ""}{e(s["desc"])}</span></li>' for s in sp)
            body += (f'<section class="ds-group"><h2>Fly to lunch in {e(where)}: $100 hamburger spots</h2>'
                     f'<p class="ds-sub">Restaurants at or near the airport. Hours, crew cars and walking routes are on '
                     f'<a href="../../fly-to-lunch/">Fly to Lunch</a>; call ahead.</p><ul class="ds-list">{items}</ul></section>')
        if tr:
            body += (f'<section class="ds-group"><h2>Multi-stop flying trips through {e(where)}</h2><ul class="ds-list">'
                     + ''.join(f'<li><a href="../../trips/{t["id"]}/">{e(t["name"])}</a> <span class="ds-meta">{len(t["stops"])} stops</span></li>' for t in tr)
                     + '</ul></section>')
        if nb:
            body += (f'<section class="ds-group"><h2>More {e(region)} fly-in getaways</h2><p>'
                     + ' · '.join(f'<a href="../{s}/">{e(short_label(nm))}</a>' for nm, s in nb)
                     + f' · <a href="../#{slugify(region)}">all {e(region)} guides</a></p></section>')
        body += '</main>'
        ld = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'CollectionPage', '@id': url, 'url': url, 'name': title, 'description': desc,
             'isPartOf': {'@type': 'WebSite', 'name': 'WingAway Weekends', 'url': SITE + '/'},
             'about': {'@type': 'Place', 'name': where},
             'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [
                 {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/{d["guide"]}', 'name': d['name']} for i, d in enumerate(L)]}},
            crumbs(('WingAway Weekends', SITE + '/'), ('Destinations', SITE + '/destinations/'), (where, url)),
            {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}]}
        page(f'docs/destinations/{slug}/index.html', title, desc, url, ld, body, header, tail, 2)

    # the all-destinations page
    groups = [(r, sorted((d for d in dests if d['region'] == r), key=lambda d: (d.get('state', ''), d['name']))) for r in regions]
    groups = [(r, L) for r, L in groups if L]
    n = len(dests)
    nav = ' · '.join(f'<a href="#{slugify(r)}">{e(r)}</a> <span class="ds-n">{len(L)}</span>' for r, L in groups)
    body = ''
    for r, L in groups:
        sts = sorted({pages[page_of(c)] for c in {d.get('stateCode') or d['state'] for d in L} if page_of(c)})
        stl = ('<p class="ds-states">By state: ' + ' · '.join(f'<a href="{s}/">{e(short_label(nm))}</a>' for nm, s in sts) + '</p>') if sts else ''
        items = ''.join(
            f'<li><a href="../{e(d["guide"])}">{e(d["name"])}</a> <span class="ds-meta">{e(d.get("state", ""))} · {e(d["airport"])}</span>'
            f'<span class="ds-desc">{e(d.get("desc", ""))}</span></li>' for d in L)
        body += (f'<section class="ds-group" id="{slugify(r)}"><h2>{e(r)} fly-in weekends</h2>'
                 f'<p class="ds-sub">{len(L)} guides</p>{stl}<ul class="ds-list">{items}</ul></section>')
    title = f'Fly-In Weekend Destinations by Region ({n} Guides) | WingAway Weekends'
    desc = (f'All {n} WingAway Weekends fly-in getaway guides for private pilots, by region: the airport, where to stay, '
            'where to eat and what to do, across the U.S., Canada and the Bahamas.')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': SITE + '/destinations/', 'url': SITE + '/destinations/', 'name': title, 'description': desc,
         'isPartOf': {'@type': 'WebSite', 'name': 'WingAway Weekends', 'url': SITE + '/'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/{d["guide"]}', 'name': d['name']}
             for i, d in enumerate(d for _, L in groups for d in L)]}},
        crumbs(('WingAway Weekends', SITE + '/'), ('Destinations', SITE + '/destinations/'))]}
    body = (f'<main class="ds"><span class="eyebrow">All guides</span><h1>Fly-in weekend destinations</h1>\n'
            f'<p class="lede">{n} weekend getaways for private pilots and their passengers, from the Bahamas to Alaska. Each guide covers the airport and FBO, '
            'getting into town, where to stay, where to eat, what to do and a sample weekend.</p>\n'
            '<p>Want flight times from your home airport? Use the <a href="../">homepage</a>, the <a href="../map/">map</a> or <a href="../search/">search</a>. '
            'For a longer trip, see the <a href="../trips/">multi-stop trips</a>; for a day trip, <a href="../fly-to-lunch/">Fly to Lunch</a>; '
            'for the big fly-ins, the <a href="../fly-in-events/">2027 fly-in calendar</a>; '
            'thinking of Mexico? Read <a href="../flying-to-mexico/">what changed in 2026</a>.</p>\n'
            f'<p class="ds-nav">{nav}</p>\n{body}\n</main>')
    page('docs/destinations/index.html', title, desc, SITE + '/destinations/', ld, body, header, tail, 1)
    # homepage: a crawlable "Browse by state" row above the newsletter box (between <!--wa-states--> markers)
    hp = ROOT / 'docs/index.html'
    t = re.sub(r'<!--wa-states-->.*?<!--/wa-states-->', '', hp.read_text(), flags=re.S)
    reg_of = {c: max({d['region'] for d in states[c]}, key=lambda r: sum(d['region'] == r for d in states[c])) for c in pages}
    cols = [('United States', [c for c in pages if reg_of[c] not in ('Canada', 'Bahamas')]),
            ('Canada', [c for c in pages if reg_of[c] == 'Canada']), ('Bahamas', [c for c in pages if reg_of[c] == 'Bahamas'])]
    rows = ''.join(f'<p style="margin:8px 0 0;line-height:1.9"><strong style="margin-right:6px">{lab}:</strong> '
                   + ' · '.join(f'<a href="destinations/{pages[c][1]}/" style="white-space:nowrap">{e(short_label(pages[c][0]))}</a> <span style="color:#7a8a96;font-size:.8em">{len(states[c])}</span>'
                                for c in sorted(C, key=lambda c: pages[c][0])) + '</p>' for lab, C in cols if C)
    block = ('<!--wa-states--><section class="wa-states" aria-label="Browse by state" style="border-top:1px solid #dbe3e9;padding:34px 16px">'
             '<div style="max-width:1080px;margin:0 auto;font-size:15px"><h2 style="margin:0 0 4px;font-size:26px">Browse fly-in getaways by state</h2>'
             f'<p style="margin:0;color:#51666f">Every guide, plus fly-to-lunch spots and a map for each state. Or see <a href="destinations/">all {n} destinations by region</a>.</p>'
             + rows + '</div></section><!--/wa-states-->')
    t = t.replace('<!--wa-newsletter-->', block + '<!--wa-newsletter-->', 1)
    hp.write_text(t)
    # search page: a "Browse by state" dropdown under the search box (between <!--wa-state-select--> markers).
    # States with a page open it; the few without one (under MIN_GUIDES) fill the search box instead.
    sp_ = ROOT / 'docs/search/index.html'
    t = re.sub(r'<!--wa-state-select-->.*?<!--/wa-state-select-->', '', sp_.read_text(), flags=re.S)
    reg_all = {c: max({d['region'] for d in L}, key=lambda r: sum(d['region'] == r for d in L)) for c, L in states.items()}
    opt = lambda c: (f'<option value="{pages[page_of(c)][1]}">' if page_of(c) else f'<option value="" data-q="{e(states[c][0]["state"])}">') \
        + f'{e(states[c][0]["state"])} ({len(states[c])})</option>'
    sc = [c for c in states if c not in GROUPS]
    grp = [('United States', [c for c in sc if reg_all[c] not in ('Canada', 'Bahamas')]),
           ('Canada', [c for c in sc if reg_all[c] == 'Canada']), ('Bahamas', [c for c in sc if reg_all[c] == 'Bahamas'])]
    sel = ''.join(f'<optgroup label="{lab}">' + ''.join(opt(c) for c in sorted(C, key=lambda c: slugify(states[c][0]['state']))) + '</optgroup>'
                  for lab, C in grp if C)
    block = ('<!--wa-state-select--><section class="sx-card" aria-label="Browse by state"><label for="wa-st">Or browse by state</label>'
             '<select id="wa-st" style="width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:11px 14px;border:1px solid #b9c4cc;border-radius:8px;background:#fff;color:#102d40">'
             f'<option value="">Choose a state or province</option>{sel}</select>'
             '<p class="sx-note" style="margin:8px 0 0">Each state page lists every guide there, with a map and fly-to-lunch spots. '
             f'Or see <a href="../destinations/">all {n} destinations by region</a>.</p>'
             '<script>(function(){var s=document.getElementById("wa-st");s.addEventListener("change",function(){var o=s.options[s.selectedIndex];'
             'if(s.value){location.href="../destinations/"+s.value+"/";return}var q=o.getAttribute("data-q");if(q){var b=document.getElementById("q");'
             'b.value=q;b.dispatchEvent(new Event("input"));b.scrollIntoView({block:"center"})}})})()</script></section><!--/wa-state-select-->')
    t = t.replace('<section class="sx-card" id="suggest"', block + '<section class="sx-card" id="suggest"', 1)
    sp_.write_text(t)
    print(f'destinations page: {n} guides in {len(groups)} regions; {len(pages)} state pages')


if __name__ == '__main__':
    main()
