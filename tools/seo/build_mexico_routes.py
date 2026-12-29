"""Generate docs/mexico-routes-from-florida/index.html: route options from Florida to the Yucatan and the Cuba question.

An overview built from secondary sources (AOPA, BIS, NBAA, OPSGROUP, AvWeb, pilot forums). Do not turn it into a route
or procedure. Re-check sources (CHECKED) before editing. Run: python3 tools/seo/build_mexico_routes.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'guides'))
from build_destinations import SITE, e, shell, page, crumbs  # noqa: E402

CHECKED = 'December 29, 2026'
A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>'
AOPA = 'https://www.aopa.org/Flight-Planning/Mexico'
AOPA26 = 'https://aopa.org/news-and-media/all-news/2026/june/04/updated-entry-procedures-in-effect-in-mexico'
AOPA14 = 'https://www.aopa.org/news-and-media/all-news/2014/january/17/answers-for-pilots'
OPSBAN = 'https://ops.group/blog/total-ban-on-us-private-flights-to-cuba/'
OPSFEES = 'https://ops.group/blog/clarifying-cuba-overflight-permits-and-nav-fees/'
CDS = 'https://www.cdsltd.ky/cuba-overflight-permits-private-aviation-guide/'
BIS = 'https://media.bis.gov/media/documents/cuba-frequently-asked-questions'
NBAA = 'https://nbaa.org/aircraft-operations/international/caribbean-mexico/cuba/'
OPS = 'https://ops.group/blog/cuba-ops-guide/'
FAA = 'https://www.faa.gov/air_traffic/publications/us_restrictions'
AVWEB = 'https://avweb.com/flight-safety/the-overwater-argument/'
AOPAWATER = 'https://www.aopa.org/news-and-media/all-news/2012/september/pilot/technique-water-water-everywhere'
FLYING = 'https://www.flyingmag.com/over-water-risks/'
CST = 'https://www.caribbeanskytours.com/members/forums/ubbthreads.php?ubb=showflat&Main=209&Number=382'
AVIATOR = 'https://www.aviator.zone/pireps/2020/5/2/flying-to-mexico-in-general-aviation-aircraft'

CUBA = [
    ('Landing in Cuba', f'BIS says {A(BIS, "a license is required to fly private or corporate aircraft to Cuba")}, even with a stop in another country first. OPSGROUP reports a {A(OPSBAN, "ban on U.S. private flights to Cuba")} since 2019 and says license applications are routinely denied. An older {A(NBAA, "NBAA page")} (2021) describes a different position for N-registered aircraft, so the sources conflict; treat landing as off the table for a private flight unless an attorney or permit specialist tells you otherwise.'),
    ('Do you need a permit to overfly?', f'{A(OPSFEES, "OPSGROUP")} says routes through the Havana FIR (MUFH) that enter Cuba’s inner ADIZ or cross the island need an overflight permit, plus fees. A few overwater airways in the northwest of Cuban airspace need no permit but still carry navigation fees, and OPSGROUP names B646, B764, B879, M346 and UM463. It warns that unpaid fees can build up and get a tail number blocked later. We could not verify that those airways serve a Key West to Yucatán route today.'),
    ('How a permit works', f'The permit comes from Cuba’s civil aviation authority (IACC). Sources say U.S. operators must use an approved third-party vendor to arrange the permit and pay the fees, with CST Flight Services named as one. Lead times quoted range from 24–72 hours to at least three working days, and applications are handled in weekday working hours. A {A(CDS, "permit-service guide")} says Cuba wants proof of insurance that covers Cuban airspace and of handling support. Fees are reported to be paid in euros, and a source says light-aircraft exemptions have been tightened or removed. Fees and timing here are from commercial guides, not Cuban authorities.'),
    ('Is it legal for a U.S. private pilot?', 'This is where sources disagree most. Some say U.S. operators need specific OFAC licensing to enter Cuban airspace, and an older AOPA page said a 2013 rule allowed paying for overflight permits without one. The rules have changed over the years and we could not confirm the current position, so check with an aviation attorney or your permit vendor before applying for any Cuba permit.'),
    ('Staying clear', f'{A(AOPA14, "AOPA’s older guidance")} (2014) for VFR flights from Florida is to stay out of Cuba’s inner ADIZ and more than 12 NM off the coast unless you have contact with and clearance from Cuban ATC. Treat that as background, not current procedure.'),
    ('What is going on now', f'News reports from December 26–27, 2026 describe a NOTAM with hazard areas near Cuba on scheduled windows through January 7, 2027, and an activated military warning area. Outlets disagree on the cause, and we found no confirmed FAA ban on U.S. operators in the Havana FIR. Read the NOTAMs and the {A(FAA, "FAA’s Prohibitions, Restrictions and Notices page")} yourself before any flight near Cuba.'),
]
WATER = [
    ('Key West to Cozumel', f'Pilot reports describe the crossing skirting the western tip of Cuba, and one {A(CST, "charter operator’s forum post")} (about 2013) describes IFR routing agreed between the Mérida and Havana centers. Airways may have changed since, so treat it as a clue for asking a handler, not a route to file.'),
    ('First landing in Mexico', f'An {A(AVIATOR, "AOPA-sourced guide")} says a 2008 Mexican NOTAM required aircraft arriving from the Caribbean or Central and South America to make their first Mexican landing at Cozumel or Tapachula. Whether it applies to a Florida departure, and whether it is still in effect, needs confirming with your handler.'),
    ('Limit the water', f'{A(AVWEB, "AvWeb")} and {A(AOPAWATER, "AOPA")} both suggest routing to limit time over open water, for example by staging through the Keys, so that an engine failure leaves you closer to an airport. {A(FLYING, "Flying Magazine")} describes a 2010 Piper Malibu that ditched in the Gulf after about 25 minutes of gliding; it is a reminder of how far from land this kind of route can put you.'),
]
GEAR = ['Life vests for everyone aboard, and AOPA suggests considering wearing them en route in a piston single.',
        'A life raft, a GPS-enabled personal locator beacon and basic water and food. No federal rule requires survival equipment on a private piston aircraft, so this is your call.',
        'Tell someone your plan, stay on a flight plan and keep flight following as far as you can.',
        'Fuel for the water leg plus a diversion, and a go/no-go rule you set before departure.',
        'Cirrus owners: check your POH and Cirrus safety material for guidance on CAPS over water. We found nothing authoritative to quote.']
LAND = ('Over land: Texas and the Gulf coast', 'This route avoids both Cuba and the long water legs, but it adds hundreds of miles and several fuel stops. We found no route-specific guidance for it, such as Brownsville, Tampico, Veracruz and Villahermosa. Whichever airports you use, they must be Mexican airports of entry listed in the AIP, not private-use strips, and Mexican entry rules apply at the first landing.')
ALL = ['A Mexican entry permit (single or multiple entry) from the civil aviation authority. The original payment receipt must travel with it, and review of aircraft and crew documents can take up to a week.',
       'U.S. eAPIS manifests going out and coming back, plus Mexico’s own APIS submissions.',
       'Matching fuel-release paperwork where required. One pilot report says the dates and details must match exactly.',
       'A handler. AOPA’s June 2026 update says the new entry procedures are being applied inconsistently from airport to airport.']


def main():
    header, tail = shell()
    dl = lambda rows: '<dl class="ds-ov">' + ''.join(f'<dt>{e(k)}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'
    ul = lambda xs: '<ul style="max-width:820px">' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
    title = 'Flying to Mexico from Florida: Routes, Cuba and Overwater Precautions | WingAway Weekends'
    desc = ('Route options from Key West and Florida to the Yucatán: over the water, over land, and what to know about Cuba. '
            'An overview from secondary sources, checked ' + CHECKED + '. Confirm with a handler and current NOTAMs.')
    canon = SITE + '/mexico-routes-from-florida/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': canon, 'url': canon, 'headline': 'Flying to Mexico from Florida: routes, Cuba and overwater precautions',
         'description': desc, 'dateModified': '2026-12-29', 'author': {'@type': 'Organization', 'name': 'WingAway Weekends', 'url': SITE + '/'},
         'publisher': {'@type': 'Organization', 'name': 'WingAway Weekends', 'url': SITE + '/'}},
        crumbs(('Home', SITE + '/'), ('Flying to Mexico', SITE + '/flying-to-mexico/'), ('From Florida', canon))]}
    body = ('<main class="ds"><p class="ds-crumb"><a href="../">Home</a> › <a href="../flying-to-mexico/">Flying to Mexico</a> › From Florida</p>'
            '<span class="eyebrow">International</span><h1>Flying to Mexico from Florida: routes and precautions</h1>\n'
            '<p class="lede">From Key West or South Florida, the Yucatán is close on a map, with Cuba and open water in between. '
            'Here are the route options, the Cuba question, and the overwater precautions.</p>\n'
            '<p style="background:#fff6e6;border-left:3px solid #c8861e;padding:10px 14px;max-width:820px"><b>Read this first.</b> This page is an overview built from '
            'secondary sources, and several are years old. It is not a route, a procedure or legal advice. Cuba rules and airspace notices change quickly. '
            f'Before you go, check current NOTAMs, {A(AOPA, "AOPA’s Mexico page")} and our <a href="../flying-to-mexico/">Mexico overview</a>, and use a Mexico handling company. '
            f'Last checked {CHECKED}.</p>\n'
            f'<section class="ds-group"><h2>The Cuba question</h2>{dl(CUBA)}</section>\n'
            f'<section class="ds-group"><h2>Over the water</h2>{dl(WATER)}<h2 style="margin-top:28px">Overwater precautions</h2>{ul(GEAR)}</section>\n'
            f'<section class="ds-group"><h2>{e(LAND[0])}</h2><p style="max-width:820px">{e(LAND[1])}</p></section>\n'
            f'<section class="ds-group"><h2>On any route</h2>{ul(ALL)}'
            f'<p class="ds-sub">Sources: {A(AOPA, "AOPA Mexico")} · {A(AOPA26, "AOPA, June 2026 entry update")} · {A(BIS, "BIS Cuba FAQ")} · {A(NBAA, "NBAA Cuba")} · {A(OPS, "OPSGROUP Cuba ops guide")}.</p></section>\n'
            '<section class="ds-group"><h2>Where to go</h2><p style="max-width:820px">Our Mexico weekend guides are '
            '<a href="../cancun/">Cancún</a>, <a href="../cozumel/">Cozumel</a>, <a href="../merida/">Mérida</a> and <a href="../cabo-san-lucas/">Cabo San Lucas</a>. '
            'Flown this route? <a href="mailto:hello@wingawayweekends.com?subject=Florida%20to%20Mexico%20route%20report">Tell us what happened</a>; we will update this page.</p></section>\n'
            '</main>')
    page('docs/mexico-routes-from-florida/index.html', title, desc, canon, ld, body, header, tail, 1)
    print('routes page written')


if __name__ == '__main__':
    main()
