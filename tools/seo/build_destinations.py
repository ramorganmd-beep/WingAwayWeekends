"""Build docs/destinations/index.html: a plain, crawlable list of every guide, grouped by region.

Usage: python3 tools/seo/build_destinations.py
Run after adding or removing a guide (then tools/seo/build_sitemap.py). The homepage cards are drawn
by JavaScript; this page gives search engines (and readers) ordinary links to every guide.
The header, newsletter box and footer are copied from docs/family/index.html so they stay current.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://wingawayweekends.com'
ORDER = ['Northeast', 'Mid-Atlantic', 'Southeast', 'Florida', 'Midwest', 'Heartland', 'Texas', 'Great Plains',
         'Mountain West', 'Southern California', 'Central California', 'Northern California', 'Pacific Northwest',
         'Alaska', 'Hawaii', 'Canada', 'Bahamas']
e = lambda x: html.escape(str(x), quote=True)


def slugify(r):
    return re.sub(r'[^a-z0-9]+', '-', r.lower()).strip('-')


def main():
    s = (ROOT / 'docs/destinations.js').read_text()
    dests = [d for d in json.loads(s[s.index('['):s.rindex(']') + 1]) if d.get('guide') and not d.get('draft')]
    regions = ORDER + sorted({d['region'] for d in dests} - set(ORDER))
    groups = [(r, sorted((d for d in dests if d['region'] == r), key=lambda d: (d.get('state', ''), d['name']))) for r in regions]
    groups = [(r, L) for r, L in groups if L]
    n = len(dests)
    fam = (ROOT / 'docs/family/index.html').read_text()
    header = fam[fam.index('<header>'):fam.index('</header>') + len('</header>')]
    tail = fam[fam.index('<!--wa-newsletter-->'):fam.index('</footer>') + len('</footer>')]
    tail = re.sub(r'subject=[^"]*"', 'subject=WingAway%20feedback%3A%20Destinations"', tail, count=1)
    tail = tail.replace('>Suggest a family destination<', '>Suggest a destination<')
    nav = ' · '.join(f'<a href="#{slugify(r)}">{e(r)}</a> <span class="ds-n">{len(L)}</span>' for r, L in groups)
    body = ''
    for r, L in groups:
        items = ''.join(
            f'<li><a href="../{e(d["guide"])}">{e(d["name"])}</a> <span class="ds-meta">{e(d.get("state", ""))} · {e(d["airport"])}</span>'
            f'<span class="ds-desc">{e(d.get("desc", ""))}</span></li>' for d in L)
        body += (f'<section class="ds-group" id="{slugify(r)}"><h2>{e(r)} fly-in weekends</h2>'
                 f'<p class="ds-sub">{len(L)} guides</p><ul class="ds-list">{items}</ul></section>')
    title = f'Fly-In Weekend Destinations by Region ({n} Guides) | WingAway Weekends'
    desc = (f'All {n} WingAway Weekends fly-in getaway guides for private pilots, by region: the airport, where to stay, '
            'where to eat and what to do, across the U.S., Canada and the Bahamas.')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': SITE + '/destinations/', 'url': SITE + '/destinations/', 'name': title, 'description': desc,
         'isPartOf': {'@type': 'WebSite', 'name': 'WingAway Weekends', 'url': SITE + '/'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/{d["guide"]}', 'name': d['name']}
             for i, d in enumerate(d for _, L in groups for d in L)]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'WingAway Weekends', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Destinations', 'item': SITE + '/destinations/'}]}]}
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102d40"><meta name="description" content="{e(desc)}">
<title>{e(title)}</title><link rel="canonical" href="{SITE}/destinations/"><link rel="icon" type="image/png" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="stylesheet" href="../style.css">
<meta property="og:type" content="website"><meta property="og:site_name" content="WingAway Weekends"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}/destinations/"><meta property="og:image" content="{SITE}/assets/share-wingaway.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
<style>
.ds{{max-width:1080px;padding-top:52px;padding-bottom:60px}}.ds h1{{margin:10px 0 12px}}.ds-nav{{line-height:2;font-size:15px;margin:18px 0 0}}.ds-n{{color:#7a8a96;font-size:13px}}
.ds-group{{margin:40px 0 0}}.ds-group h2{{margin:0 0 2px}}.ds-sub{{margin:0 0 14px;color:#51666f;font-size:15px}}
.ds-list{{list-style:none;margin:0;padding:0;columns:2 340px;column-gap:40px}}.ds-list li{{break-inside:avoid;margin:0 0 14px}}.ds-list a{{font-weight:600}}
.ds-meta{{color:#647784;font-size:14px}}.ds-desc{{display:block;font-size:15px;color:#41535f;margin-top:2px}}
</style></head><body>
{header}
<main class="ds"><span class="eyebrow">All guides</span><h1>Fly-in weekend destinations</h1>
<p class="lede">{n} weekend getaways for private pilots and their passengers, from the Bahamas to Alaska. Each guide covers the airport and FBO, getting into town, where to stay, where to eat, what to do and a sample weekend.</p>
<p>Want flight times from your home airport? Use the <a href="../">homepage</a>, the <a href="../map/">map</a> or <a href="../search/">search</a>. For a longer trip, see the <a href="../trips/">multi-stop trips</a>; for a day trip, <a href="../fly-to-lunch/">Fly to Lunch</a>.</p>
<p class="ds-nav">{nav}</p>
{body}
</main>
{tail}
<script src="/contact.js" defer></script></body></html>
'''
    out = ROOT / 'docs/destinations/index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(page)
    print('destinations page:', n, 'guides in', len(groups), 'regions')


if __name__ == '__main__':
    main()
