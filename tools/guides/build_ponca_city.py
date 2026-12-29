"""Generate docs/ponca-city/index.html: Ponca City & the Marland Mansion (KPNC).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'ponca-city',
 'name': 'Ponca City & the Marland Mansion',
 'state': 'Oklahoma',
 'number': 445,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KPNC',
 'nm': 909,
 'flight_time': '~6 hr 11 <small>min</small>',
 'style': 'Car needed',
 'place': 'Ponca City, Oklahoma',
 'description': 'A northern Oklahoma oil town with a grand Italian-style mansion and a pioneer museum, from a 24-hour 100LL field with an approach '
                'lighting system.',
 'lede': 'An oil baron’s mansion and a pioneer museum.',
 'intro': 'Ponca City is a northern Oklahoma town shaped by the oil boom, with the Marland Mansion, the Pioneer Woman Museum and a Main Street of '
          'restaurants. Ponca City Regional (KPNC) is a non-towered field with an approach lighting system on runway 17, 100LL available around the '
          'clock and a Fuel PNC FBO on the field.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A 7,201-ft runway, an approach lighting system and 24-hour 100LL.',
            'intro': 'KPNC has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 134.075. Field elevation is about 1,009 ft. Runway '
                     '17/35 is lit with a MALSR on runway 17, an ODALS on runway 35 and PAPIs on both ends. AirNav lists 100LL and Jet A+, with '
                     '100LL available 24 hours, service from 0700 to dusk and after hours by calling 580-767-0429, and major airframe service. '
                     'Ultralights operate on and near the airport. The FAA data was effective December 24, 2026.',
            'fbo': ['Fuel PNC', 'The FBO on the field; sources list 580-767-0429', '580-767-0429', 'https://www.airnav.com/airport/KPNC'],
            'notes': ['AirNav notes ultralights on and near the airport.',
                      'For a clearance when you cannot reach flight service, contact Kansas City Center at 913-254-8508.',
                      'Fuel prices in directories conflict widely; call for current prices, ramp fees and courtesy cars. We did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Ponca City is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Ponca City.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Holiday Inn Express · 4.4 stars',
                     'Holiday Inn Express & Suites Ponca City',
                     '2809 N 14th St, 580-762-3700. Google lists it at 4.4 stars from about 319 reviews.',
                     None),
                    ('Hampton · 4.2 stars',
                     'Hampton Inn & Suites Ponca City',
                     '2805 N 14th St, 580-765-3700. Google lists it at 4.2 stars from about 341 reviews.',
                     None),
                    ('La Quinta · 4.1 stars',
                     'La Quinta Inn & Suites Ponca City',
                     '3413 N 14th St, 580-352-5096. Google lists it at 4.1 stars from about 480 reviews.',
                     None),
                    ('Comfort Inn · 4.1 stars',
                     'Comfort Inn & Suites Ponca City near Marland Mansion',
                     '3101 N 14th St, 580-910-5211. Google lists it at 4.1 stars from about 398 reviews.',
                     None)]},
 'eat': {'title': 'Greek, a supper club and steaks.',
         'intro': 'These have the best Google ratings among Ponca City restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Greek · 4.8 stars',
                    'Greek Island Restaurant',
                    '202 Grand Ave E, 580-576-8989. Google lists it at 4.8 stars from about 241 reviews.',
                    None),
                   ('Supper club · 4.6 stars',
                    'Rusty Barrell Supper Club',
                    '2005 N 14th St, 580-765-6689. Google lists it at 4.6 stars from about 672 reviews.',
                    'https://www.rustybarrellsupperclub.com/'),
                   ('Restaurant · 4.5 stars',
                    'Garrett Wrangler Restaurant',
                    '421 S 14th St, 580-767-8880. Google lists it at 4.5 stars from about 784 reviews.',
                    'https://garrettwranglerrestaurant.com/'),
                   ('Restaurant · 4.5 stars',
                    'JW Cobbs',
                    '3200 N 14th St, 580-762-8525. Google lists it at 4.5 stars from about 1,340 reviews.',
                    'https://www.jwcobbsrestaurant.com/')]},
 'explore': {'title': 'A mansion and a pioneer museum.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('Marland Mansion',
                        'A large Italian-style mansion built by an oilman; check its hours and tours.',
                        'https://www.marlandmansion.com/',
                        'Marland Mansion'),
                       ('Pioneer Woman Museum',
                        'A museum about women of the Oklahoma land run era, with a famous statue nearby; check its hours.',
                        'https://www.pioneerwomanmuseum.com/',
                        'Pioneer Woman Museum'),
                       ('Downtown Ponca City',
                        'Grand Avenue and nearby blocks; we did not verify individual hours.',
                        'https://www.poncacity.com/',
                        'Ponca City')]},
 'events': {'url': 'https://www.poncacity.com/',
            'button': 'See Ponca City',
            'cards': [('Fall', 'Mild weather', 'Fall is a comfortable time to visit.'),
                      ('Spring', 'Storm season', 'Spring storms are common; check weather.'),
                      ('Summer', 'Heat', 'Summer is hot; plan indoor stops.')]},
 'itinerary': {'intro': 'A sample Ponca City weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The mansion',
                         [('Morning', 'Land at KPNC, fuel up, pick up a car.'),
                          ('Afternoon', 'The Marland Mansion.'),
                          ('Evening', 'Dinner at the Rusty Barrell.')]),
                        ('SUNDAY', 'The museum and home', [('Morning', 'The Pioneer Woman Museum.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Ultralights', 'Ultralights operate on and near the airport.'),
          ('After-hours fuel', '100LL is available 24 hours; call 580-767-0429 for service after hours.'),
          ('Car needed', 'Town is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · An oil baron’s mansion and a pioneer museum · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
