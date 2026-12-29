"""Pilot Q&A section for a destination guide, built only from facts the guide already states.

Usage: python3 tools/guides/faq.py docs/<slug>/index.html [...]
Run after ground.py (it reads the "Getting into town" block) and before seo.py (seo.py puts the
"nearby" section after this one). Idempotent: the section sits between <!--wa-faq--> markers.

Questions (each skipped when the guide has nothing to answer it with):
  1. Which airport do I fly into for <Name>?       <- the aviation section's lead paragraph
  2. Which FBO is at <ICAO>?                         <- the FBO panel(s), with phone numbers
  3. Is there a courtesy (crew) car at <ICAO>?       <- "Crew car" in the Getting into town block, plus its checked date
  4. How do I get from <ICAO> into town?             <- rental car, rideshare and "into town" lines
  5. Do I need a rental car for a <Name> weekend?     <- "No rental car needed?" line, else the Getting around aside
  6. What should pilots know before flying into <ICAO>?  <- the aviation section's notes
Adds FAQPage JSON-LD. No new facts are written here: fix a fact in the builder or ground.py, then rerun.
"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from border import CBP_RETURN  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
s = (ROOT / 'docs/destinations.js').read_text()
BY = {d['guide'].strip('/'): d for d in json.loads(s[s.index('['):s.rindex(']') + 1]) if d.get('guide')}


def txt(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


def sentence(x):
    x = x.strip()
    return x if not x or x[-1] in '.!?)' else x + '.'


def strip(s):
    return re.sub(r'<!--wa-faq-->.*?<!--/wa-faq-->', '', s, flags=re.S)


def prep(name):
    if name in ('The Homestead', 'The Greenbrier', 'Harris Ranch', 'Halter Ranch Fly-In Winery'):
        return 'at'
    return 'on' if re.fullmatch(r"[\w .’']+ Island", name) else 'in'


def customs(d, page):
    """Canada and Bahamas guides: one answer from the border checklist (border.py / the Bahamas builder)."""
    m = re.search(r'<section id="border".*?</section>', page, re.S)
    if not m:
        return None
    b = m.group(0)
    us = re.search(r'<div class="wa-bx-us">(.*)', b, re.S)
    body = us.group(1) if us else b
    intro = re.search(r'<p[^>]*>(.*?)</p>', body, re.S)
    intro = txt(intro.group(1)) if intro else ''
    intro = re.split(r'\s*(?:A trip to Canada takes|Flying there takes|Here is the checklist)', intro)[0].strip()
    lists = {txt(sm): [txt(x) for x in re.findall(r'<li>(.*?)</li>', ul, re.S)]
             for sm, ul in re.findall(r'<summary[^>]*>(.*?)</summary>\s*<ul[^>]*>(.*?)</ul>', b, re.S)}
    going = next((v for k, v in lists.items() if k.startswith('Flying into')), [])
    home = next((v for k, v in lists.items() if k.startswith('Coming home')), [])
    before = lists.get('Before you go', [])
    pick = [x for x in going if re.search(r'eAPIS|CANPASS|first landing|Clear Bahamas Customs', x)]
    if any('isn’t listed as an airport of entry' in x for x in pick):
        intro = ''
    med = [m2.group(0) for x in before[:1] for m2 in [re.search(r'(Canada does not accept BasicMed[^.]*\.|the Bahamas accepts FAA BasicMed)', x)] if m2]
    if med and med[0].startswith('the Bahamas'):
        med = ['The Bahamas accepts FAA BasicMed.']
    back = [x for x in home if x.startswith('Land first')]
    parts = [sentence(intro)] if intro else []
    parts += [sentence(x) for x in pick] + med
    if home:
        # Same CBP wording as the checklists (border.CBP_RETURN): permission to land before leaving the foreign airport.
        parts.append('Coming home to the U.S.: ' + re.sub(r'<[^>]+>', '', CBP_RETURN))
        parts += [sentence(x) for x in back[:1]]
    if d.get('region') == 'Canada':
        parts.append('Flying from within Canada is a domestic flight, with no customs.')
    country = 'Canada' if d.get('region') == 'Canada' else 'the Bahamas'
    return (f'How do I clear customs flying to {d["name"]} from the U.S.?', ' '.join(parts)) if pick else None


def qa(d, page):
    f = re.search(r'<section id="flight">(.*?)</section>', page, re.S)
    if not f:
        return []
    f = f.group(1)
    ap, name = d['airport'], d['name']
    out = []
    lead = re.search(r'(?:<!--/wa-h-->|</h2>)</div><p>(.*?)</p>', f, re.S)
    if lead:
        out.append((f'Which airport do I fly into for {name}?', txt(lead.group(1))))
    if d.get('region') in ('Canada', 'Bahamas'):
        c = customs(d, page)
        if c:
            out.append(c)
    fbos = []
    for blk in re.findall(r'<div class="fbo">(.*?)</div>(?=<!--wa-ground|<div class="fbo"|</div>|<p|<h3)', f, re.S):
        nm = re.search(r'<strong>(.*?)</strong>', blk, re.S)
        tel = re.search(r'href="tel:[^"]*">([^<]*)</a>', blk)
        if nm:
            fbos.append(txt(nm.group(1)) + (f' ({tel.group(1)})' if tel else ''))
    nofbo = bool(re.search(r'\b(no FBO|there is no FBO)\b', txt(f), re.I))
    if fbos:
        if nofbo:
            a = f'There is no FBO at {ap}. The airport contact is {fbos[0]}.'
        elif len(fbos) == 1:
            a = f'{fbos[0]}. Call ahead about parking, fuel and fees.'
        else:
            a = 'The guide covers ' + ', '.join(fbos[:-1]) + f' and {fbos[-1]}. Call ahead about parking, fuel and fees.'
        out.append((f'What FBO is at {ap}?', a))
    g = re.search(r'<div class="wa-ground".*?<dl>(.*?)</dl><p>(.*?)</p>', f, re.S)
    rows = dict((txt(a), txt(b)) for a, b in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', g.group(1))) if g else {}
    checked = re.search(r'Checked ([A-Z][a-z]+ \d{4})', g.group(2)) if g else None
    when = f' (Checked {checked.group(1)}; crew cars change often, so call the FBO before you go.)' if checked else ' Call the FBO before you go.'
    crew = rows.get('Crew car', '')
    if crew and not re.match(r'(Ask|Not confirmed)', crew):
        out.append((f'Is there a courtesy car (crew car) at {ap}?',
                    ('No crew car is listed.' if crew.strip(' .') == 'None' else sentence(crew))
                    + ('' if re.match(r'(None|No)\b', crew) else when)))
    parts = [f'{k}: {sentence(rows[k])}' for k in ('Rental car', 'Rideshare', 'Into town') if rows.get(k)]
    if parts:
        out.append((f'How do I get from {ap} into town?', ' '.join(parts)))
    aside = re.search(r'<aside><span class="eyebrow">Getting around</span><h3>(.*?)</h3>(.*?)</aside>', f, re.S)
    if rows.get('No rental car needed?'):
        out.append((f'Can I visit {name} without a rental car?', sentence(rows['No rental car needed?'])))
    elif aside:
        ps = [txt(p) for p in re.findall(r'<p>(.*?)</p>', aside.group(2), re.S)]
        h = txt(aside.group(1))
        out.append((f'Do I need a car {prep(name)} {name}?', ' '.join(([sentence(h)] if len(h.split()) > 3 else []) + ps[:2])))
    notes = [txt(n) for n in re.findall(r'<p class="note">(.*?)</p>', f, re.S)]
    keep = lambda n: not re.search(r'No live (fuel )?price|Myrtle Beach|KMYR|from home|^A long nonstop leg', n)
    sents = [x for n in notes[:2] for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])', n) if keep(x)]
    if sents:
        a = re.sub(r'\s+and no live (fuel )?price', '', re.sub(r'[;,]\s*no live (fuel )?price (or parking quote )?is shown', '', ' '.join(sents), flags=re.I))
        out.append((f'What should pilots know before flying into {ap}?', a))
    return out


def block(d, items):
    e = lambda x: html.escape(x, quote=False)
    qs = ''.join(f'<details class="wa-faq-q"><summary><h3>{e(q)}</h3></summary><p>{e(a)}</p></details>' for q, a in items)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}
    return ('<!--wa-faq--><style>#faq .wa-faq-q{padding:14px 18px;margin:0 0 10px}'
            '.wa-faq-q summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:baseline}'
            '.wa-faq-q summary::-webkit-details-marker{display:none}.wa-faq-q summary::after{content:"+";font-size:22px;color:#647784}'
            '.wa-faq-q[open] summary::after{content:"–"}.wa-faq-q h3{font-size:19px;margin:0;line-height:1.3}'
            '.wa-faq-q p{margin:10px 0 4px;color:#41535f;font-size:16px;max-width:760px}</style>'
            '<section id="faq"><div class="section-head"><div><span class="eyebrow">Pilot Q&amp;A</span>'
            f'<h2>Flying to {e(d["name"])}: pilot questions</h2></div>'
            f'<p>Quick answers from this guide. Airport details change: check {"Mexico’s AIP and NOTAMs" if d.get("region") == "Mexico" else "the Chart Supplement and NOTAMs"}, and call the FBO before you go.</p></div>'
            f'{qs}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script></section><!--/wa-faq-->')


def process(path):
    p = Path(path)
    d = BY.get(p.parent.name)
    if not d:
        print('skip (not a guide):', path)
        return
    page = strip(p.read_text())
    items = qa(d, page)
    if len(items) < 3:
        print('skip (too little to answer):', path, len(items))
        p.write_text(page)
        return
    b = block(d, items)
    k = page.find('<section id="know"')
    if k >= 0:
        j = page.index('</section>', k) + len('</section>')
        page = page[:j] + b + page[j:]
    else:
        i = page.rindex('</main>')
        page = page[:i] + b + page[i:]
    p.write_text(page)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        process(f)
