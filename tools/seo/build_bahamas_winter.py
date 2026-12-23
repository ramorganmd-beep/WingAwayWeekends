"""Generate docs/bahamas-in-winter/index.html: flying to the Bahamas in winter (fronts, crowds, which guide for what).

Facts here come from our own Bahamas guides plus sources named on the page; Bahamas fees live on /flying-to-the-bahamas/.
Run: python3 tools/seo/build_bahamas_winter.py
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'guides'))
from build_destinations import SITE, e, shell, page, crumbs, load  # noqa: E402

CHECKED = 'December 21, 2026'
MET = 'https://met.gov.bs/'
WWG = 'https://www.waterwayguide.com/knowledge-center/news-post/12489/the-christmas-winds'
SEASON = [
    ('Cold fronts are the weather to plan around', 'Winter weather in the Bahamas is mostly settled, but cold fronts push down the island chain regularly. Cruising guides call the strong northerly winds behind them the “Christmas Winds” and describe a front roughly every ten days or less from early December into spring, with the northern islands hit hardest. Fly the day after a front clears, not the day of it.'),
    ('Wind against the Gulf Stream', 'A strong north wind blowing against the Gulf Stream’s northward current can make the crossing from Florida rough. Rough water is the last thing you want under you over open sea, so on a windy day wait, or pick the shortest crossing (Bimini is about 50 nm from Palm Beach or Fort Lauderdale; Grand Bahama about 60). Carry a life jacket for everyone aboard, as the checklist says.'),
    ('Mild air, not hot', 'The Bahamas Department of Meteorology’s February 2025 log reports a mean daytime high of about 81°F and a mean low of about 69°F. That is pleasant for flying and beaches, but pack a light jacket and expect cooler evenings behind a front.'),
    ('No hurricane season', 'Hurricane season runs June to November, so winter flights skip it. That is one reason December to April is the busy season.'),
    ('Fewer daylight hours', 'Only Nassau and Freeport have runway lights and instrument approaches for night arrivals, and customs hours are typically 9 a.m. to 5 p.m. With short winter days, plan to land on the island early, and keep a spare day in case a front delays you.'),
    ('Book early', 'Rooms on the small islands are scarce in winter. Our Harbour Island, Staniel Cay, Abaco and George Town guides all tell readers to book early for winter and spring.'),
]
WHERE = {
    'bimini': 'Closest to Florida, so the shortest crossing. Great hammerhead dives run roughly December through March.',
    'grand-bahama': 'The easiest first crossing: a long lighted runway with a tower, customs and fuel.',
    'marsh-harbour': 'The Abacos hub in the main sailing season. Exposed to northern fronts, so watch the forecast.',
    'treasure-cay': 'Quieter Abaco beaches and boating; book early.',
    'harbour-island': 'Pink sand beaches, and the busiest time of year: reserve rooms and dinner early.',
    'exumas': 'Elizabeth Harbour fills with cruising sailboats; fuel and customs on Great Exuma.',
    'staniel-cay': 'Swimming pigs and busy boating. A tiny runway and few rooms, so book early.',
    'long-island': 'Pink sand and reef diving at Stella Maris, with fuel and customs listed at the airport; a quieter, longer island to explore by car.',
    'andros': 'Prime bonefishing and diving season, in the largest and least developed island.',
}


def main():
    header, tail = shell()
    D = {d['guide'].strip('/'): d for d in load() if d.get('region') == 'Bahamas' and d.get('guide') and not d.get('draft')}
    season = ''.join(f'<dt>{e(k)}</dt><dd>{e(v)}</dd>' for k, v in SEASON)
    cards = ''
    for slug, why in WHERE.items():
        d = D[slug]
        nf = ' <b>No fuel on the island, per our guide.</b>' if d.get('nofuel') else ''
        cards += (f'<li><a href="../{slug}/"><b>{e(d["name"])}</b></a> · {e(d["airport"])} · {e(why)}{nf}</li>')
    title = 'Flying to the Bahamas in Winter: Cold Fronts, Crowds and Where to Go | WingAway Weekends'
    desc = ('Winter is the best time to fly your own plane to the Bahamas, and the busiest. What cold fronts mean for the Gulf Stream crossing, '
            'daylight and customs hours, booking early, and which island guide to start with. Checked ' + CHECKED + '.')
    canon = SITE + '/bahamas-in-winter/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': canon, 'url': canon, 'headline': 'Flying to the Bahamas in winter',
         'description': desc, 'dateModified': '2026-12-21', 'author': {'@type': 'Organization', 'name': 'WingAway Weekends', 'url': SITE + '/'},
         'publisher': {'@type': 'Organization', 'name': 'WingAway Weekends', 'url': SITE + '/'}},
        crumbs(('Home', SITE + '/'), ('Flying to the Bahamas', SITE + '/flying-to-the-bahamas/'), ('In winter', canon))]}
    body = (f'<main class="ds"><p class="ds-crumb"><a href="../">Home</a> › <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> › In winter</p>'
            '<span class="eyebrow">International</span><h1>Flying to the Bahamas in winter</h1>\n'
            '<p class="lede">December to April is the best time to fly your own plane to the islands: no hurricanes, mild air and the main boating season. '
            'It is also the busiest, and cold fronts decide which days are good flying days.</p>\n'
            '<p style="background:#fff6e6;border-left:3px solid #c8861e;padding:10px 14px;max-width:820px"><b>Paperwork first.</b> The customs, FCC, eAPIS and '
            'life-jacket steps are on the <a href="../flying-to-the-bahamas/">Bahamas checklist</a>, including the fees. Rules and fees change; confirm them with the official sources before every trip. '
            f'Last checked {CHECKED}.</p>\n'
            f'<section class="ds-group"><h2>What winter changes</h2><dl class="ds-ov">{season}</dl>'
            f'<p class="ds-sub">Sources: <a href="{WWG}" target="_blank" rel="noopener">Waterway Guide, “The Christmas Winds”</a>; '
            f'<a href="{MET}" target="_blank" rel="noopener">Bahamas Department of Meteorology</a> weather log, February 2025; and our own island guides.</p></section>\n'
            f'<section class="ds-group"><h2>Which island for winter</h2><ul style="max-width:820px;line-height:1.7">{cards}</ul>'
            '<p class="ds-sub">Several out-island airports have no fuel; plan the round trip or a fuel stop. '
            'See also the <a href="../trips/bahamas/">multi-stop Bahamas trip</a>.</p></section>\n'
            '<section class="ds-group"><h2>Before you go</h2><ul style="max-width:820px">'
            '<li>Check the forecast for the Gulf Stream crossing and for fronts moving down the chain, and have a plan B day.</li>'
            '<li>File your flight plan and eAPIS, and have your return CBP arrangement settled before you leave the U.S.</li>'
            '<li>Reserve rooms, dinners and boat trips early; the small islands fill up.</li>'
            '<li>Events: Nassau’s Junkanoo parades traditionally run on Boxing Day and New Year’s Day, and the National Family Island Regatta at George Town is usually in late April; confirm dates with the Ministry of Tourism.</li>'
            '</ul></section>\n</main>')
    page('docs/bahamas-in-winter/index.html', title, desc, canon, ld, body, header, tail, 1)
    print('bahamas winter page written')


if __name__ == '__main__':
    main()
