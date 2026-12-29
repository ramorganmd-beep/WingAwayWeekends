"""Generate docs/flying-to-mexico/index.html: what changed for private aircraft flying to Mexico, and the CBP steps.

Deliberately an overview, not a step-by-step checklist: Mexico's rules for foreign private aircraft changed several
times in 2024-2026 and AOPA reports they are applied inconsistently. Re-check sources (CHECKED) before editing.
Run: python3 tools/seo/build_mexico.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'guides'))
from build_destinations import SITE, e, shell, page, crumbs  # noqa: E402
from border import CBP_RETURN, CBP_DEPART, CBP_LINK  # noqa: E402

CHECKED = 'December 21, 2026'
AOPA = 'https://www.aopa.org/travel/international-travel/mexico'
AOPA26 = 'https://www.aopa.org/news-and-media/all-news/2026/june/04/updated-entry-procedures-in-effect-in-mexico'
STATE = 'https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories/mexico-travel-advisory.html'
EAPIS = 'https://eapis.cbp.dhs.gov/'

CHANGES = [
    ('Approval for every flight', 'AOPA reports that since mid-2026, Mexico’s civil aviation agency (AFAC) has asked U.S.-registered aircraft to email a package of documents to its Mexico City office and get approval before each flight: the entry, every leg inside Mexico and the departure. AOPA says it is being applied inconsistently from airport to airport, and that replies have taken more than two hours.'),
    ('The 180-day permit', 'From 2024, private aircraft entered on a single entry authorization (AIU) good for 180 days. AOPA’s June 2026 update suggests that approach is being replaced, but the details are not settled. Ask your handler what applies on your dates.'),
    ('Military-run airports', 'AOPA reports that Mexico’s military now operates the civil airports, and pilots have reported ramp checks. Have every document on board and matching exactly, down to the registered owner’s name on the insurance.'),
    ('Two manifests', 'Mexico has its own electronic passenger and crew list, in two steps since September 2025: once before departure and again after the doors close. That is separate from U.S. eAPIS.'),
    ('Fees', 'AOPA reports a per-flight fee of about US$160 now applies to private flights both in and out, plus airport charges that vary. Budget a few hundred dollars per trip on top of fuel.'),
]
DOCS = ['Airworthiness and registration certificates, and your radio station licence.',
        'Pilot certificate (private or higher, with English proficiency) and a current medical.',
        'Insurance that covers Mexico, showing the registration number. AOPA still recommends a Mexican liability policy, because some officials may not accept a U.S. one.',
        'Passports for everyone; tourist entry forms are handled at the first airport of entry.',
        'A 406 MHz ELT, a Mode C transponder, and ADS-B Out (1090 ES) for controlled airspace.',
        'An ICAO flight plan. AOPA says you must stay on a flight plan the whole time you are in Mexico.']
RULES = ['Land first at a Mexican airport of entry: no stops before it.',
         'Night VFR is prohibited, with limited exceptions near the border.',
         'Foreign aircraft may not use airstrips classed as “private use”; plan on airports in Mexico’s AIP.',
         'U.S.-registered amateur-built (experimental) aircraft are currently prohibited, per AOPA.']


def main():
    header, tail = shell()
    ch = ''.join(f'<dt>{e(k)}</dt><dd>{e(v)}</dd>' for k, v in CHANGES)
    docs = ''.join(f'<li>{e(x)}</li>' for x in DOCS)
    rules = ''.join(f'<li>{e(x)}</li>' for x in RULES)
    title = 'Flying to Mexico in a Private Plane: What Changed in 2026 | WingAway Weekends'
    desc = ('What changed for private pilots flying to Mexico: AFAC approval for every flight, the 180-day permit, military-run airports, '
            'fees and manifests, plus the CBP steps to leave and come home. Checked ' + CHECKED + '.')
    canon = SITE + '/flying-to-mexico/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': canon, 'url': canon, 'headline': 'Flying to Mexico in a private plane: what changed in 2026',
         'description': desc, 'dateModified': '2026-12-21', 'author': {'@type': 'Organization', 'name': 'WingAway Weekends', 'url': SITE + '/'},
         'publisher': {'@type': 'Organization', 'name': 'WingAway Weekends', 'url': SITE + '/'}},
        crumbs(('Home', SITE + '/'), ('Flying to Mexico', canon))]}
    body = (f'<main class="ds"><p class="ds-crumb"><a href="../">Home</a> › Flying to Mexico</p><span class="eyebrow">International</span>'
            '<h1>Flying to Mexico: what changed in 2026</h1>\n'
            '<p class="lede">Mexico’s rules for private aircraft have changed several times since 2024, and they are still changing. '
            'Here is what’s different, what to have ready, and the U.S. customs steps both ways.</p>\n'
            f'<p style="background:#fff6e6;border-left:3px solid #c8861e;padding:10px 14px;max-width:820px"><b>Read this first.</b> This page is an overview, '
            'not a checklist. AOPA reports that the newest requirements are applied differently from airport to airport. Before you go, check '
            f'<a href="{AOPA}" target="_blank" rel="noopener">AOPA’s Mexico page</a>, and consider a Mexico handling company: many pilots are using one while the '
            f'rules settle. Last checked {CHECKED}.</p>\n'
            f'<section class="ds-group"><h2>What changed</h2><dl class="ds-ov">{ch}</dl>'
            f'<p class="ds-sub">Source: <a href="{AOPA26}" target="_blank" rel="noopener">AOPA, “Latest Mexico entry procedures clarified” (June 2026)</a> and '
            f'<a href="{AOPA}" target="_blank" rel="noopener">AOPA’s Mexico page</a>.</p></section>\n'
            f'<section class="ds-group"><h2>Have these ready</h2><ul style="max-width:820px">{docs}</ul>'
            f'<h2 style="margin-top:28px">Rules that catch pilots out</h2><ul style="max-width:820px">{rules}</ul></section>\n'
            '<section class="ds-group"><h2>U.S. customs: leaving and coming home</h2>'
            f'<dl class="ds-ov"><dt>Leaving the U.S.</dt><dd>{e(CBP_DEPART)}</dd>'
            f'<dt>Coming home</dt><dd>{e(CBP_RETURN)} Land first at that U.S. airport of entry and stay with the aircraft until CBP clears you.</dd></dl>'
            f'<p class="ds-sub"><a href="{EAPIS}" target="_blank" rel="noopener">CBP eAPIS</a> · {CBP_LINK}</p></section>\n'
            '<section class="ds-group"><h2>Where is it safe to go?</h2>'
            '<p style="max-width:820px">The U.S. State Department rates each Mexican state separately, from Level 1 (normal precautions) to Level 4 (do not travel). '
            'As reported for its May 2026 update, Yucatán was Level 1, and Baja California Sur and Quintana Roo, home to Los Cabos, La Paz, Loreto and Cancún, were Level 2. '
            f'Several states were Level 4. Check the <a href="{STATE}" target="_blank" rel="noopener">current advisory</a> for every state you will land in or overfly.</p></section>\n'
            '<section class="ds-group"><h2>Mexico weekend guides</h2>'
            '<p style="max-width:820px">Our Mexico weekend guides so far are <a href="../cabo-san-lucas/">Cabo San Lucas</a>, <a href="../cancun/">Cancún</a>, <a href="../cozumel/">Cozumel</a> and <a href="../merida/">Mérida</a>. We are holding other Mexico guides, for places such as Loreto and La Paz, until the entry rules settle. '
            'Flying from Florida? Read <a href="../mexico-routes-from-florida/">routes, Cuba and overwater precautions</a>. Meanwhile, the <a href="../flying-to-the-bahamas/">Bahamas</a> and <a href="../flying-to-the-us-from-canada/">Canada</a> checklists cover '
            'the other international weekends, and the <a href="../fly-in-events/">2027 fly-in calendar</a> lists the big U.S. events, where Mexico forums are common. '
            'Flown to Mexico recently? <a href="mailto:hello@wingawayweekends.com?subject=Flying%20to%20Mexico%20report">Tell us what happened</a>; we will update this page.</p></section>\n'
            '</main>')
    page('docs/flying-to-mexico/index.html', title, desc, canon, ld, body, header, tail, 1)
    print('mexico page written')


if __name__ == '__main__':
    main()
