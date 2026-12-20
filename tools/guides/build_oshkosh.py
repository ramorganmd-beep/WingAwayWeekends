"""Generate docs/oshkosh/index.html: Oshkosh, Wisconsin (KOSH), home of EAA and AirVenture."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'oshkosh', 'name': 'Oshkosh & the EAA Aviation Museum', 'state': 'Wisconsin', 'number': 373,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'KOSH', 'nm': 764, 'flight_time': '~5 hr 21 <small>min</small>', 'style': 'FBO courtesy car or rental; museum next to the field',
    'place': 'Oshkosh, Wisconsin',
    'description': 'The home of EAA: fly into Wittman Regional any summer weekend for the EAA Aviation Museum and Pioneer Airport rides, then downtown restaurants, a brewpub on the Fox River and a Wisconsin supper club. AirVenture 2027 runs July 26 to August 1.',
    'lede': 'Every pilot’s pilgrimage, without the crowds.',
    'intro': 'For one week every summer, Wittman Regional becomes one of the busiest airports in the world during EAA AirVenture. The rest of the year, it’s a calm, towered field with long runways, and the EAA Aviation Museum is right next door: more than enough aviation for a weekend. In summer, the museum’s grass-strip Pioneer Airport offers rides in vintage aircraft when volunteer pilots are flying. Oshkosh itself is a friendly small city on Lake Winnebago, with a lively Main Street, a waterfront brewpub and old-school supper clubs nearby. Come for the museum on a quiet weekend, or come back for AirVenture.',
    'pills': ['Aviation', 'Museum', 'Lake'],
    'flight': {
        'title': 'Long runways and a calm tower, most of the year.',
        'intro': 'KOSH, Wittman Regional, sits at about 808 ft, 2 miles south of Oshkosh. Runway 18/36 is 8,002 ft by 150 ft with an ILS; runway 9/27 is 6,179 ft by 150 ft, with PAPI on every runway end. The tower is on 118.5, open 0600–2200 local from mid-March through October and 0600–2100 in winter; outside those hours 118.5 becomes the CTAF. ATIS is on 125.9. Confirm everything in the Chart Supplement and NOTAMs.',
        'fbo': ['Basler Flight Service', 'FBO at KOSH · 525 W 20th Ave · 100LL and Jet A', '920-236-7827', 'http://www.baslerflightservice.com/'],
        'notes': ['Basler lists courtesy transportation; ask about it when you call. Fuel is available after hours for a fee.',
                  'During AirVenture (July 26 to August 1, 2027), the airport runs under a special FAA NOTAM with its own arrival procedures, published each spring. Read the whole NOTAM, plan alternates and fuel, and expect long holds.',
                  'Rooms for AirVenture week sell out far ahead, many as far as an hour away. Many pilots camp with the airplane instead; check EAA’s rules for aircraft camping.',
                  'Summer afternoon thunderstorms; cold, snowy winters.'],
        'around_title': 'Courtesy car, rental or rideshare.',
        'around': 'Enterprise has an office in Oshkosh (920-236-6777); ask about pickup at the FBO. Downtown is about 10 minutes from the field, and the EAA Aviation Museum is on the airport’s west side, a few minutes by car from Basler.',
    },
    'stay': {
        'title': 'Downtown on the river, or close to the airport.',
        'intro': 'Rates need travel dates. For AirVenture week, book as early as you can.',
        'cards': [
            ('Our pick · Downtown', 'Oshkosh Marriott Waterfront', 'A riverside hotel at the foot of Main Street, walkable to downtown restaurants. 920-230-3200.', 'https://www.marriott.com/en-us/hotels/atwom-oshkosh-marriott-waterfront-hotel-and-convention-center/overview/'),
            ('Near the airport', 'Hilton Garden Inn Oshkosh', 'A short drive from the FBO and the museum. 920-966-1300.', 'https://www.hilton.com/en/hotels/oshgigi-hilton-garden-inn-oshkosh/'),
            ('Suites · West side', 'Cobblestone Suites Oshkosh', 'A simple, well-reviewed hotel south of the airport. 920-303-1133.', 'http://www.staycobblestone.com/wi/oshkosh'),
        ],
    },
    'eat': {
        'title': 'Main Street, a brewpub and a supper club.',
        'intro': 'Downtown Oshkosh has the best restaurants; a Friday fish fry is a Wisconsin tradition.',
        'cards': [
            ('Dinner · Downtown', 'Fox and Crow Bistro', 'A small, top-rated bistro on Main Street. 920-203-6939.', 'http://facbistro.com/'),
            ('Dinner · Downtown', 'Truffle Pig', 'A popular downtown restaurant on State Street. 920-230-3050.', 'https://trufflepigwi.com/'),
            ('Supper club · Downtown', 'The Roxy Supper Club', 'A classic Wisconsin supper club on Main Street. 920-231-1980.', 'https://www.roxysupperclub.com/'),
            ('Brewpub · On the river', 'Fox River Brewing Company', 'A big brewpub with a patio on the Fox River. 920-232-2337.', 'http://www.foxriverbrewing.com/'),
            ('Beer · South Main', 'Fifth Ward Brewing', 'A top-rated local taproom. 920-479-1876.', 'http://fifthwardbrewing.com/'),
            ('Supper club · Malone', 'Cedar Lodge Supper Club', 'A well-loved supper club on the far side of Lake Winnebago, about 45 minutes by car. 920-795-4574.', 'http://www.thecedarlodge.com/'),
        ],
    },
    'explore': {
        'title': 'A world-class aviation museum, and a lake.',
        'intro': 'Give the museum most of a day; it’s bigger than most people expect.',
        'items': [
            ('EAA Aviation Museum', 'Homebuilts, warbirds, racers, aerobatic aircraft and a hangar of WWII aircraft. EAA lists hours of 10 a.m. to 5 p.m. daily, with extended hours during AirVenture.', 'https://www.eaa.org/eaa-museum', 'EAA Museum'),
            ('Pioneer Airport', 'The museum’s grass-strip airport, with vintage hangars and rides in vintage aircraft, weather and volunteer pilots permitting. Open daily from Memorial Day to Labor Day and on weekends in May, September and October; call after 10:30 a.m. on the day to check on rides.', 'https://www.eaa.org/eaa-museum/museum-exhibits/pioneer-airport', 'Pioneer Airport'),
            ('EAA AirVenture', 'The world’s biggest fly-in, July 26 to August 1, 2027: daily air shows, thousands of aircraft, forums and workshops.', 'https://www.eaa.org/airventure', 'AirVenture'),
            ('Paine Art Center & Gardens', 'A lumber baron’s Tudor-style mansion with art collections and formal gardens.', 'http://www.thepaine.org/', 'The Paine'),
            ('Menominee Park', 'A big lakefront park on Lake Winnebago, with a small zoo and summer rides for kids.', gmap('Menominee Park Oshkosh WI'), 'Map'),
            ('Leach Amphitheater', 'An outdoor concert venue on the Fox River downtown, busy on summer evenings.', 'http://www.leachamphitheater.com/', 'Leach'),
        ],
    },
    'events': {
        'url': 'https://www.eaa.org/airventure', 'button': 'See EAA AirVenture',
        'cards': [
            ('June to early July', 'Best quiet weekends', 'Warm weather, Pioneer Airport rides, and none of the AirVenture rush.'),
            ('July 26 – August 1, 2027', 'EAA AirVenture', 'Special NOTAM procedures; book rooms or camping far ahead.'),
            ('Winter', 'Museum only', 'The museum stays open; Pioneer Airport is closed.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend outside AirVenture week. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KOSH and park with Basler, subject to weather and your actual flight plan.'),
                ('Afternoon', 'A first look at the EAA Aviation Museum.'),
                ('Evening', 'Dinner downtown at Fox and Crow, then a nightcap on Main Street.')]),
            ('DAY 2', 'Aviation day', [
                ('Morning', 'Back to the museum, then Pioneer Airport for a vintage ride if they’re flying.'),
                ('Afternoon', 'The Paine Art Center, or a walk at Menominee Park on the lake.'),
                ('Evening', 'Supper club: The Roxy downtown, or Cedar Lodge on the far side of the lake.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast in town, then back to the field.'),
                ('Fly', 'Fly home, with a fuel stop on the way.')]),
        ],
    },
    'know': [
        ('AirVenture', 'July 26 – August 1, 2027: read the NOTAM.'),
        ('Museum', 'Open daily, 10 a.m. to 5 p.m.'),
        ('Rides', 'Pioneer Airport rides depend on weather and volunteers.'),
        ('Time zone', 'Central time, an hour behind Eastern.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
