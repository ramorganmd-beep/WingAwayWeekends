"""Generate docs/millville/index.html: Millville & the WWII Air Field Museum (KMIV).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Big Sky Aviation phone from AirNav and directories; museum and WheatonArts hours as reported by their sites.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'millville',
 'name': 'Millville & the WWII Air Field Museum',
 'state': 'New Jersey',
 'number': 429,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMIV',
 'nm': 389,
 'flight_time': '~2 hr 39 <small>min</small>',
 'style': 'Car needed',
 'place': 'Millville, New Jersey',
 'description': 'A restored World War II airfield museum on the field, a glassmaking arts center and a diner at the airport, from a 6,003-ft runway '
                'with an approach lighting system.',
 'lede': 'A WWII fighter field and glass art.',
 'intro': 'Millville is a southern New Jersey city with a glassmaking history. Millville Executive Airport (KMIV) is a non-towered field with a '
          '6,003-ft runway, a MALSR on runway 10, Big Sky Aviation and a restaurant on the field. The Millville Army Air Field Museum is on the '
          'airport, and a glass arts center is a short drive away.',
 'pills': ['Aviation museums', 'History', 'Dining'],
 'flight': {'title': 'A 6,003-ft runway, an approach lighting system and self-serve 100LL.',
            'intro': 'KMIV has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 119.6. Field elevation is about 85 ft. Runway 10/28 '
                     'is 6,003 by 150 ft of grooved asphalt with a MALSR on runway 10, and runway 14/32 is 5,058 by 150 ft of concrete. AirNav lists '
                     '100LL and Jet A, attendance 0800 to 1600, 100LL self-serve available 24 hours with a credit card and no airframe service. The '
                     'FAA data was effective December 24, 2026.',
            'fbo': ['Big Sky Aviation', 'The FBO on the field, per airport directories', '856-825-3160', 'https://www.airnav.com/airport/KMIV'],
            'notes': ['AirNav notes that surface conditions are not reported from 0800 to 1600, a calm-wind runway 10 and a fence line 44 ft north '
                      'of the taxiway centerline.',
                      'The main apron is closed to transient aircraft north of Taxiway K.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The museum is on the airport, and downtown and the arts center are a short drive away. We did not confirm a courtesy car, so '
                      'plan on a rental car or a ride share for town.'},
 'stay': {'title': 'Where to stay near Millville.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Fairfield · 4.2 stars',
                     'Fairfield by Marriott Inn & Suites Millville Vineland',
                     '301 Bluebird Ln, Millville, 856-776-2400. Google lists it at 4.2 stars from about 602 reviews.',
                     None),
                    ('Hampton · 4.2 stars',
                     'Hampton Inn & Suites Vineland',
                     '2134 W Landis Ave, Vineland, 856-405-0600. Google lists it at 4.2 stars from about 1,100 reviews.',
                     None),
                    ('Holiday Inn Express · 4.0 stars',
                     'Holiday Inn Express & Suites Vineland Millville',
                     '398 Smith St, Vineland, 856-293-8888. Google lists it at 4.0 stars from about 692 reviews.',
                     None)]},
 'eat': {'title': 'A diner on the airport and downtown cafes.',
         'intro': 'These have the best Google ratings among Millville restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Airport diner · 4.7 stars',
                    'Verna’s Flight Line Restaurant & Catering',
                    'Millville Executive Airport, 302 Beacon St, 856-825-3200. Google lists it at 4.7 stars from about 544 reviews.',
                    'http://www.facebook.com/vernasflightlinerest'),
                   ('Breakfast · 4.7 stars',
                    'Bruni’s Breakfast & Burgers',
                    '432 N High St, 856-765-5063. Google lists it at 4.7 stars from about 343 reviews.',
                    None),
                   ('Greek · 4.7 stars',
                    'Olympia Restaurant',
                    '739 S Delsea Dr, Vineland, 856-691-6095. Google lists it at 4.7 stars from about 938 reviews.',
                    'http://olympiagreek.com'),
                   ('Cafe · 4.6 stars',
                    'Full Potatoes',
                    '201 N High St, 856-765-5940. Google lists it at 4.6 stars from about 182 reviews.',
                    'http://fullpotatoes.com/')]},
 'explore': {'title': 'A fighter museum and a glass center.',
             'intro': 'Hours differ by season and we did not verify winter schedules, so check before you go.',
             'items': [('Millville Army Air Field Museum',
                        'On the airport at 1 Leddon St. Sources list Tuesday to Sunday, 10 a.m. to 4 p.m., closed Mondays, with a suggested '
                        'donation. Check before you go.',
                        'https://p47millville.org/',
                        'Millville Army Air Field Museum'),
                       ('WheatonArts and Cultural Center',
                        'A glassmaking and arts campus. Its site lists April through December hours of Thursday to Sunday, 11 a.m. to 4 p.m., with a '
                        'separate winter schedule; check it before you go.',
                        'https://www.wheatonarts.org/visit/',
                        'WheatonArts'),
                       ('Downtown Millville',
                        'High Street has cafes and shops; we did not verify other attractions.',
                        'https://www.wheatonarts.org/',
                        'WheatonArts')]},
 'events': {'url': 'https://p47millville.org/',
            'button': 'See the museum',
            'cards': [('Year-round', 'Airfield museum', 'The museum is open most of the year; confirm hours.'),
                      ('Summer', 'Fly-in season', 'Check the museum for events on the airport.'),
                      ('Winter', 'Winter schedule', 'WheatonArts keeps a separate winter schedule.')]},
 'itinerary': {'intro': 'A sample Millville weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Fighters and glass',
                         [('Morning', 'Land at KMIV and breakfast at Verna’s on the field.'),
                          ('Afternoon', 'The Army Air Field Museum, then WheatonArts if open.'),
                          ('Evening', 'Dinner downtown or in Vineland.')]),
                        ('SUNDAY', 'Brunch and home', [('Morning', 'Breakfast at Bruni’s.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('24-hour 100LL', 'Self-serve 100LL with a credit card, per AirNav.'),
          ('Apron closure', 'The main apron is closed to transient aircraft north of Taxiway K.'),
          ('Car needed', 'Town is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A WWII fighter field and glass art · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
