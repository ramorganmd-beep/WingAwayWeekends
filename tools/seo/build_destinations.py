"""Build the destination directory: docs/destinations/index.html (every guide, by region) and one page per
state, province or country with at least MIN_GUIDES guides (docs/destinations/<state-slug>/index.html).

Usage: python3 tools/seo/build_destinations.py
Run after adding or removing a guide or a Fly to Lunch spot, then tools/guides/seo.py on all guides (its
"nearby" section links each guide's state page) and tools/seo/build_sitemap.py (it picks up the state pages).
The homepage cards are drawn by JavaScript; these pages give search engines (and readers) ordinary links.
Everything on a state page comes from destinations.js, the Fly to Lunch SPOTS list and the trip pages:
no new claims are written here. The header, newsletter box and footer are copied from docs/family/index.html.
"""
import html, json, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://wingawayweekends.com'
MIN_GUIDES = 4
ORDER = ['Northeast', 'Mid-Atlantic', 'Southeast', 'Florida', 'Midwest', 'Heartland', 'Texas', 'Great Plains',
         'Mountain West', 'Southern California', 'Central California', 'Northern California', 'Pacific Northwest',
         'Alaska', 'Hawaii', 'Canada', 'Bahamas']
e = lambda x: html.escape(str(x), quote=True)


def slugify(r):
    r = unicodedata.normalize('NFKD', r).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', r.lower()).strip('-')


def place(state):
    return 'the Bahamas' if state == 'Bahamas' else state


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
desc:s.desc||'',water:!!s.water,st:a?a[4]:null,airport:a?a[2]:''}})))'''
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
.ds-crumb{font-size:14px;color:#647784}.ds-crumb a{color:inherit}
.ds-int{display:grid;grid-template-columns:200px 1fr;gap:8px 20px;margin:12px 0 0}.ds-int dt{font-weight:700}.ds-int dd{margin:0}@media(max-width:600px){.ds-int{grid-template-columns:1fr;gap:2px}.ds-int dd{margin:0 0 10px}}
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
        out.append((f'Which {W} fly-in airports have no fuel?', f'{names(nf)}. Arrive with fuel for the next leg.'))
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
        a += 'Each guide has a border checklist with the details.'
        if country == 'Canada':
            a += ' Flights within Canada are domestic, with no customs.'
        out.append((f'Do I need to clear customs to fly to {where}?', a))
    return out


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
    pages = {}
    for code, L in states.items():
        if len(L) < MIN_GUIDES:
            continue
        name = L[0]['state']
        pages[code] = (name, slugify(name))
    for code, (name, slug) in pages.items():
        L = sorted(states[code], key=lambda d: d['name'])
        n, where = len(L), place(name)
        region = max({d['region'] for d in L}, key=lambda r: sum(d['region'] == r for d in L))
        url = f'{SITE}/destinations/{slug}/'
        rw = [d['rwy'] for d in L if d.get('rwy')]
        aps = sorted({d['airport'] for d in L})
        sp = [s for s in spots if s['st'] == code]
        tr = [t for t in trips if any(by_slug.get(x, {}).get('stateCode') == code for x in t['stops'])]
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
        body = (f'<main class="ds"><p class="ds-crumb"><a href="../../">Home</a> › <a href="../">Destinations</a> › {e(where[0].upper() + where[1:])}</p>'
                f'<span class="eyebrow">{e(region)}</span><h1>Fly-in weekend getaways in {e(where)}</h1>'
                f'<p class="lede">{e(intro)}</p><p>{e(facts)} Enter your home airport on the <a href="../../">homepage</a> or the '
                f'<a href="../../map/">map</a> for flight times.</p>'
                f'<section class="ds-group"><h2>{e(where[0].upper() + where[1:])} fly-in weekend guides</h2><ul class="ds-list">'
                + ''.join(li(d, '../../') for d in L) + '</ul></section>')
        groups_i = [(lab, [d for d in L if t in d.get('tags', [])]) for t, lab in INTERESTS]
        fam = [d for d in L if d.get('family')]
        pets = [d for d in L if d.get('pets')]
        groups_i += [('Family-friendly', fam if len(fam) < len(L) else []), ('Pet-friendly', pets)]
        groups_i = [(lab, G) for lab, G in groups_i if G]
        if groups_i:
            body += (f'<section class="ds-group"><h2>{e(where[0].upper() + where[1:])} fly-ins by interest</h2><dl class="ds-int">'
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
                     + ' · '.join(f'<a href="../{s}/">{e(place(nm))}</a>' for nm, s in nb)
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
        sts = sorted({pages[c] for c in {d.get('stateCode') or d['state'] for d in L} if c in pages})
        stl = ('<p class="ds-states">By state: ' + ' · '.join(f'<a href="{s}/">{e(place(nm))}</a>' for nm, s in sts) + '</p>') if sts else ''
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
            'For a longer trip, see the <a href="../trips/">multi-stop trips</a>; for a day trip, <a href="../fly-to-lunch/">Fly to Lunch</a>.</p>\n'
            f'<p class="ds-nav">{nav}</p>\n{body}\n</main>')
    page('docs/destinations/index.html', title, desc, SITE + '/destinations/', ld, body, header, tail, 1)
    print(f'destinations page: {n} guides in {len(groups)} regions; {len(pages)} state pages')


if __name__ == '__main__':
    main()
