"""Generate docs/minden-carson/index.html: Minden, Carson Valley & Genoa (KMEV).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); SoaringNV's own site (rides, prices, phone, address); Carson Valley Inn's
own site; Travel Nevada listings (Nevada State Railroad Museum hours, admission and phone; Genoa Bar & Saloon; Genoa's 1851 founding).
The airport's own site, Hutt Aviation, Genoa and several museum sites would not load. Not verified, so left out: Nevada State Museum hours,
David Walley's address and rates, other hotels and restaurants, and drive times from the airport.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'minden-carson', 'name': 'Minden, Carson Valley & Genoa', 'state': 'Nevada', 'number': 390, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KMEV', 'nm': 1983, 'flight_time': '~13 hr 30 <small>min</small>', 'style': 'Car needed',
    'place': 'Minden, Nevada',
    'description': 'A Sierra weekend with a pilot’s twist: land at Minden-Tahoe, a famous soaring airport with a full-service FBO, take a glider ride over Carson Valley, then see Genoa, Nevada’s oldest settlement, and Carson City’s railroad museum.',
    'lede': 'Gliders, Genoa and the Sierra, 20 minutes from Tahoe.',
    'intro': 'Minden-Tahoe Airport (KMEV) is a busy soaring airport at 4,724 ft in Carson Valley, with a 7,399-ft runway, 100LL and Jet A, and Hutt Aviation on the field. You can book a glider ride there, drive a few miles south to Genoa, Nevada’s oldest settlement, or head north to Carson City, the state capital. Lake Tahoe is roughly 20 minutes away, per Carson Valley Inn.',
    'pills': ['Scenic views', 'History', 'Dining'],
    'flight': {
        'title': 'A long runway at altitude, shared with gliders.',
        'intro': 'KMEV has no control tower. Runway 16/34 is 7,399 by 100 ft of asphalt in excellent condition, runway 12/30 is 5,299 by 75 ft, and AirNav also lists a 2,050-ft strip. Field elevation is 4,724 ft, so density altitude matters in summer. CTAF/UNICOM is 123.05 and the AWOS-3PT is 119.325. AirNav lists 100LL and Jet A. The FAA data was effective December 24, 2026; Hutt’s details below come from its ForeFlight listing.',
        'fbo': ['Hutt Aviation Inc.', '1151 Airport Road · Full service · 8 a.m. to 5 p.m. daily, 24-hour call-out (fees apply) · ASRI 130.65', '775-782-8277', 'https://www.airnav.com/airport/KMEV'],
        'notes': ['AirNav remarks list glider, ultralight, skydiving, sailplane and balloon activity on and near the airport, with sailplane right-traffic patterns. Listen on CTAF and look for gliders and tow planes.',
                  'AirNav says a noise abatement procedure is in effect (airport office 775-782-9871) and that men and equipment are occasionally on the runways and taxiways.',
                  'Hutt’s ForeFlight listing (Dec 2026) shows normal hours of 8:00 to 5:00, seven days a week, with 24-hour availability and call-out fees. It lists a pilot lounge and conference room, lavatory service, oxygen and nitrogen service, hangar rental and tiedown, aircraft rental, a cafe and a Redbird FMX simulator. Call ahead for after-hours service.',
                  'Ask Hutt about a courtesy car or rental car, and call for current fuel prices.'],
        'around_title': 'You will want a car.',
        'around': 'Genoa, Gardnerville and Carson City are each a drive from the airport, and Lake Tahoe is farther up the mountain. Ask Hutt about a courtesy car or a rental car, or arrange a taxi or ride share. Carson Valley Inn says it is about 15 minutes from Carson City and 20 minutes from Lake Tahoe.',
    },
    'stay': {
        'title': 'A valley casino hotel, or a hot springs resort in Genoa.',
        'intro': 'Carson Valley Inn is checked against its own site. David Walley’s is from a tourism listing only. Confirm location, rates and parking before you book.',
        'cards': [
            ('Casino hotel · Minden', 'Carson Valley Inn & Casino', 'At 1627 US Hwy 395, Minden, 775-782-9711 or 800-321-6983. Its site lists hotel rooms, a hotel and suites building, an RV park, two restaurants and no resort fees, and says it is near Minden Mill Estate Distillery.', 'https://www.carsonvalleyinn.com/'),
            ('Resort · Genoa', 'David Walley’s Resort', 'A hot springs resort in Genoa. Travel Nevada mentions its 1862 Restaurant & Saloon. We could not open its own site for an address or phone, so check it before you book.', 'https://travelnevada.com/cities/genoa/'),
            ('Plan more', 'Visit Carson Valley', 'The local tourism site lists hotels, inns and events in Genoa, Gardnerville and Minden. We have not verified other properties.', 'https://visitcarsonvalley.org/'),
            ('Plan more', 'Visit Carson City', 'For a hotel in the capital, start with the city’s tourism site.', 'https://visitcarsoncity.com/'),
        ],
    },
    'eat': {
        'title': 'A steakhouse, country cooking and Nevada’s oldest saloon.',
        'intro': 'We verified only these. Check hours before you go.',
        'cards': [
            ('Steakhouse · Minden', 'CV Steakhouse', 'At Carson Valley Inn. Its site calls it an award-winning steakhouse with something for everyone; check its menus and hours.', 'https://www.carsonvalleyinn.com/'),
            ('Casual · Minden', 'Katie’s Country Kitchen', 'Also at Carson Valley Inn, listed on its dining page. Check its hours and menu.', 'https://www.carsonvalleyinn.com/'),
            ('Saloon · Genoa', 'Genoa Bar & Saloon', 'Travel Nevada says it opened in 1853, which makes it Nevada’s oldest saloon, and lists it open every day from 10 a.m. until the last patron leaves. Admission is free.', 'https://travelnevada.com/bars/genoa-bar-saloon/'),
            ('Plan more', 'Genoa restaurants', 'Travel Nevada also mentions Genoa Station Bar & Grille and The Pink House. We have not verified them.', 'https://travelnevada.com/cities/genoa/'),
        ],
    },
    'explore': {
        'title': 'Glider rides, Genoa and the railroad museum.',
        'intro': 'Plan the glider ride first, since it depends on weather, and the rest around it.',
        'items': [
            ('SoaringNV glider rides', 'At 1142 Airport Rd, on the field. Rides are arranged by phone at (775) 790-8041 or by email, per its site (other listings show 775-782-9595, so confirm). In December 2026 its site listed: Big Sky Ride, about 30 minutes, $219 (bring a friend for $35 more); Tahoe Sky Ride, about 45 minutes, $319; Emerald Bay Adventure, about 60 minutes, $530; and a Discovery Flight with an instructor, $219. Two passengers are limited to 320 lb combined, flights are weather dependent, and every passenger signs a waiver.', 'https://www.soaringnv.com/', 'SoaringNV'),
            ('Genoa', 'Travel Nevada and other sources describe Genoa as the first settlement in what became Nevada, founded in 1851, with the Mormon Station State Historical Park commemorating it. It is a small historic town a few miles south of Carson City on Highway 395.', 'https://travelnevada.com/cities/genoa/', 'Travel Nevada'),
            ('Nevada State Railroad Museum, Carson City', 'At 2180 South Carson St, (775) 687-6953. Open daily, 8:30 a.m. to 4:30 p.m., and closed Christmas and New Year’s Day, per the owner’s check. Admission is $10 for adults and free for ages 17 and under. Train rides cost extra and, per the museum’s timetable, generally run May through November, with Santa trains in early December. Check the current schedule.', 'https://carsonrailroadmuseum.org/hours-and-location/', 'Nevada State Railroad Museum'),
            ('Carson City', 'The state capital has more museums and historic sites; the city’s tourism site is the place to start. We did not verify the Nevada State Museum’s hours.', 'https://visitcarsoncity.com/', 'Visit Carson City'),
        ],
    },
    'events': {
        'url': 'https://visitcarsonvalley.org/', 'button': 'See Carson Valley events',
        'cards': [
            ('May to November', 'Railroad museum train rides', 'Rides generally run May through November, per the museum.'),
            ('Summer', 'Soaring season', 'Summer is prime glider season, but also the highest density altitude; plan performance accordingly.'),
            ('Winter', 'Snow in the Sierra', 'Sierra weather can close mountain routes; check conditions and the forecast.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Minden weekend. No bookings or availability confirmed; check hours and weather first.',
        'days': [
            ('SATURDAY', 'Fly in and take a glider ride', [
                ('Morning', 'Land at KMEV, listen for gliders on CTAF, fuel at Hutt.'),
                ('Midday', 'A SoaringNV ride, booked ahead, if weather allows.'),
                ('Afternoon', 'Check in at Carson Valley Inn or Genoa, then see Genoa.'),
                ('Evening', 'Dinner at the steakhouse, or a drink at the Genoa Bar.')]),
            ('SUNDAY', 'Carson City and home', [
                ('Morning', 'The Nevada State Railroad Museum, open daily.'),
                ('Afternoon', 'Fuel and fly home, watching for glider traffic.')]),
        ],
    },
    'know': [
        ('Glider traffic', 'AirNav lists frequent glider and sailplane activity and right-traffic patterns.'),
        ('High field', 'The field is at 4,724 ft; summer density altitude matters.'),
        ('Book rides ahead', 'Glider rides are arranged by phone or email and depend on weather.'),
        ('Car needed', 'Genoa, Gardnerville and Carson City are each a drive from the airport.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Soaring and history · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
