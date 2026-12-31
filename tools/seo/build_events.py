"""Generate docs/fly-in-events/index.html: the 2027 fly-in calendar, with nearby WingAway guides for each event.

Dates come only from each event's own website (checked date in CHECKED). Nearby guides are worked out from
docs/destinations.js. Re-run after adding guides, and update EVENTS when organisers announce new dates.
Run: python3 tools/seo/build_events.py
"""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_destinations import ROOT, SITE, e, shell, page, crumbs, load  # noqa: E402

CHECKED = 'December 20, 2026'
# (start, end, name, airport id, town, lat, lon, what, pilot note, official url, address region)
EVENTS = [
    ('2027-04-06', '2027-04-11', 'SUN ’n FUN Aerospace Expo', 'KLAL', 'Lakeland, Florida', 27.9876, -82.0190,
     'The big spring fly-in: daily air shows, hundreds of exhibitors, forums and workshops, and thousands of visiting aircraft.',
     'Special FAA NOTAM with set arrival procedures; read it in full, and book rooms or aircraft camping early.',
     'https://www.flysnf.org/', 'FL'),
    ('2027-07-26', '2027-08-01', 'EAA AirVenture Oshkosh', 'KOSH', 'Oshkosh, Wisconsin', 43.9844, -88.5570,
     'The world’s biggest fly-in: a week of air shows, forums, workshops and about 10,000 visiting aircraft.',
     'Special FAA NOTAM, published each spring, with its own arrival procedures; expect holds, and plan fuel and alternates.',
     'https://www.eaa.org/airventure', 'WI'),
    ('2027-09-01', '2027-09-05', 'AAA/APM Homecoming Fly-In', 'Antique Airfield', 'near Ottumwa, Iowa', 40.9775, -92.5873,
     'The Antique Airplane Association’s grass-roots fly-in at its own grass airfield and Airpower Museum; the 2027 theme is legacy homebuilts.',
     'A grass field: check the organiser’s pilot information and arrival notes before you go.',
     'https://antiqueairfield.com/', 'IA'),
    ('2027-09-20', '2027-09-26', 'Triple Tree Fly-In', 'SC00', 'Woodruff, South Carolina', 34.67, -82.10,
     'A week-long fly-in on a big, beautiful private grass runway, with camping under the trees.',
     'A private grass airport: read the fly-in’s pilot information and arrival procedures first.',
     'https://tta.aero/', 'SC'),
    ('2027-10-16', '2027-10-17', 'Wings Over Houston Airshow', 'KEFD', 'Ellington Airport, Houston, Texas', 29.6073, -95.1588,
     'A Commemorative Air Force airshow with vintage WWII aircraft and modern military demonstrations.',
     'Expect airspace restrictions around the show; check NOTAMs and plan to fly in to a nearby airport.',
     'https://wingsoverhouston.com/', 'TX'),
]
PENDING = [
    ('Valdez May Day Fly-In & Air Show', 'Valdez, Alaska', 'STOL competition and bush flying at Valdez Pioneer Field.', 'https://valdezflyin.com/'),
    ('WACO Fly-In', 'Troy, Ohio', 'The WACO Air Museum’s big fundraiser, held in mid-to-late September (September 19–21 in 2025). Waco Field is a short turf strip; see our Troy guide.', 'https://www.aviationtrailinc.org/post/annual-waco-fly-in-event'),
    ('Dawn Patrol Rendezvous', 'Springfield, Ohio', 'A World War I fly-in at Springfield-Beckley Municipal (KSGH), held in September (September 25–27 in 2026); see our Springfield guide.', 'https://dawnpatrolww1.com/'),
    ('COPA Migration', 'Location varies', 'The Cirrus Owners and Pilots Association’s annual gathering.', 'https://cirruspilots.org/'),
]
CSS = '''<style>.ev{list-style:none;margin:20px 0 0;padding:0}.ev>li{border-top:1px solid #dbe3e9;padding:22px 0}
.ev-date{font-weight:700;color:#8a5a12;letter-spacing:.02em}.ev h2{margin:4px 0 4px;font-size:26px}.ev-where{color:#51666f;margin:0 0 8px}
.ev p{max-width:780px}.ev-note{font-size:15px;color:#41535f;background:#f1f5f8;border-left:3px solid #c8861e;padding:8px 12px;margin:10px 0}
.ev-near{font-size:15px;margin:8px 0 0}.ev-near a{font-weight:600}</style>'''


def nm(a, b, c, d):
    p = math.radians
    return 3440.065 * 2 * math.asin(math.sqrt(math.sin(p(c - a) / 2) ** 2 + math.cos(p(a)) * math.cos(p(c)) * math.sin(p(d - b) / 2) ** 2))


def dist(x):
    return 'at the event airport' if x < 3 else f'~{round(x):,} nm'


def nice(s, t):
    import datetime as dt
    a, b = dt.date.fromisoformat(s), dt.date.fromisoformat(t)
    if a.month == b.month:
        return f'{a:%B} {a.day}–{b.day}, {a.year}'
    return f'{a:%B} {a.day} – {b:%B} {b.day}, {a.year}'


def main():
    header, tail = shell()
    G = [d for d in load() if d.get('guide')]
    items, ld_events = '', []
    for s, t, name, apt, town, lat, lon, what, note, url, reg in EVENTS:
        near = sorted(G, key=lambda d: nm(lat, lon, d['lat'], d['lon']))[:3]
        near = [d for d in near if nm(lat, lon, d['lat'], d['lon']) <= 200] or near[:1]
        links = ', '.join(f'<a href="../{e(d["guide"])}">{e(d["name"])}</a> <span class="ds-meta">({e(d["airport"])}, {dist(nm(lat, lon, d["lat"], d["lon"]))})</span>' for d in near)
        items += (f'<li><span class="ev-date">{nice(s, t)}</span><h2>{e(name)}</h2><p class="ev-where">{e(apt)} · {e(town)}</p>'
                  f'<p>{e(what)}</p><p class="ev-note"><b>Pilot note:</b> {e(note)}</p>'
                  f'<p><a href="{e(url)}" target="_blank" rel="noopener">Official site</a></p>'
                  f'<p class="ev-near">Nearby WingAway guides: {links}</p></li>\n')
        ld_events.append({'@type': 'Event', 'name': name, 'startDate': s, 'endDate': t, 'eventStatus': 'https://schema.org/EventScheduled',
                          'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'url': url, 'description': what,
                          'location': {'@type': 'Place', 'name': f'{apt}, {town}', 'address': {'@type': 'PostalAddress', 'addressLocality': town.split(',')[0].replace('near ', ''), 'addressRegion': reg, 'addressCountry': 'US'}},
                          'organizer': {'@type': 'Organization', 'name': name, 'url': url}})
    pend = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a> <span class="ds-meta">{e(w)}</span><span class="ds-desc">{e(d)} 2027 dates not yet announced.</span></li>' for n, w, d, u in PENDING)
    title = '2027 Fly-In Calendar: SUN ’n FUN, AirVenture & More | WingAway Weekends'
    desc = 'The big 2027 fly-ins for private pilots, with dates from each event’s own site: SUN ’n FUN (April 6–11), EAA AirVenture (July 26 – August 1), Triple Tree and more, plus a nearby weekend guide for each.'
    canon = SITE + '/fly-in-events/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': canon, 'url': canon, 'name': title, 'description': desc,
         'isPartOf': {'@type': 'WebSite', 'name': 'WingAway Weekends', 'url': SITE + '/'}},
        crumbs(('Home', SITE + '/'), ('2027 fly-in calendar', canon))] + ld_events}
    body = (f'{CSS}<main class="ds"><p class="ds-crumb"><a href="../">Home</a> › 2027 fly-in calendar</p><span class="eyebrow">Fly-in events</span>'
            '<h1>The 2027 fly-in calendar</h1>\n'
            '<p class="lede">The big fly-ins worth planning a trip around, with a WingAway weekend guide nearby for each one.</p>\n'
            f'<p>Dates are from each event’s own website, checked {CHECKED}. Organisers sometimes change plans, so confirm on the official site, '
            'and read the event NOTAM before you fly in. Know of an event we should add? <a href="mailto:hello@wingawayweekends.com?subject=Fly-in%20event%20suggestion">Tell us</a>.</p>\n'
            f'<ul class="ev">{items}</ul>\n'
            f'<section class="ds-group"><h2>Watch for 2027 dates</h2><p class="ds-sub">Annual events whose 2027 dates weren’t on their sites yet.</p><ul class="ds-list">{pend}</ul></section>\n'
            '<p style="margin-top:36px">Looking for something closer to home? Browse <a href="../destinations/">all destinations</a>, '
            '<a href="../trips/">multi-stop trips</a> or <a href="../fly-to-lunch/">Fly to Lunch</a>.</p></main>')
    page('docs/fly-in-events/index.html', title, desc, canon, ld, body, header, tail, 1)
    print('events page:', len(EVENTS), 'events')


if __name__ == '__main__':
    main()
