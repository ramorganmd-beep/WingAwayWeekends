"""Generate docs/springfield-mo/index.html: Springfield & the Wonders of Wildlife (KSGF).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone and address from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'springfield-mo',
 'name': 'Springfield & the Wonders of Wildlife',
 'state': 'Missouri',
 'number': 443,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KSGF',
 'nm': 738,
 'flight_time': '~5 hr 1 <small>min</small>',
 'style': 'Car needed',
 'place': 'Springfield, Missouri',
 'description': 'The Ozarks’ biggest city, with a huge wildlife museum, Route 66 history and a good restaurant scene, from a towered airport with '
                '8,000-ft runways and a full FBO.',
 'lede': 'The Ozarks’ biggest city and a giant wildlife museum.',
 'intro': 'Springfield is the largest city in the Missouri Ozarks, with the Wonders of Wildlife museum and aquarium, Route 66 history and a lively '
          'downtown. Springfield-Branson National (KSGF) is a towered airport with an 8,000-ft runway and a 7,003-ft crosswind runway, and Midwest '
          'Premier SGF Aviation is the FBO on the field.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered airport with an 8,000-ft runway and a full-service FBO.',
            'intro': 'KSGF has a control tower; the ATIS is 135.125 and UNICOM is 122.95. Field elevation is about 1,268 ft. Runway 14/32 is 8,000 '
                     'by 150 ft and runway 2/20 is 7,003 by 150 ft, both grooved concrete. AirNav lists 100LL and Jet A, major airframe service and '
                     'continuous attendance. The FAA data was effective December 24, 2026.',
            'fbo': ['Midwest Premier SGF Aviation',
                    '2801 N General Aviation Ave, per airport directories',
                    '417-868-0590',
                    'https://www.airnav.com/airport/KSGF'],
            'notes': ['AirNav notes Army National Guard operations on the field; check the remarks for prior-permission details if you plan to use '
                      'military facilities.',
                      'Directories list only one FBO at the field; services at other fields, such as Branson Jet Center at KBBG, are not available '
                      'here.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Springfield is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Springfield.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Homewood · 4.7 stars',
                     'Homewood Suites by Hilton Springfield Medical District',
                     '4340 S National Ave, 417-501-1525. Google lists it at 4.7 stars from about 451 reviews.',
                     None),
                    ('Hampton · 4.6 stars',
                     'Hampton Inn Springfield-Southeast',
                     '3370 E Montclair St, 417-882-1003. Google lists it at 4.6 stars from about 919 reviews.',
                     None),
                    ('Drury · 4.5 stars',
                     'Drury Inn & Suites Springfield',
                     '2715 N Glenstone Ave, 417-863-8400. Google lists it at 4.5 stars from about 1,400 reviews.',
                     'https://www.druryhotels.com/'),
                    ('Hampton · 4.5 stars',
                     'Hampton Inn & Suites Springfield',
                     '2750 N Glenstone Ave, 417-869-5548. Google lists it at 4.5 stars from about 941 reviews.',
                     None)]},
 'eat': {'title': 'Burgers, a downtown kitchen and a steakhouse.',
         'intro': 'These have the best Google ratings among Springfield restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Kitchen · 4.7 stars',
                    'Mama G’s Kitchen Downtown',
                    '210 S Market Ave, 417-771-5168. Google lists it at 4.7 stars from about 971 reviews.',
                    'http://mamagskitchens.com/'),
                   ('Burgers · 4.7 stars',
                    'Black Sheep Burgers',
                    '209 E Walnut St, 417-319-5905. Google lists it at 4.7 stars from about 4,780 reviews.',
                    'http://blaaacksheep.com/'),
                   ('Restaurant · 4.6 stars',
                    'The Table Restaurant',
                    '610 N Prospect Ave, 417-812-7388. Google lists it at 4.6 stars from about 842 reviews.',
                    'http://thetable.restaurant/'),
                   ('Grillhouse · 4.6 stars',
                    'FD’s Grillhouse',
                    '245 E Monastery St, 417-720-4433. Google lists it at 4.6 stars from about 4,310 reviews.',
                    'https://www.fdspringfield.com/')]},
 'explore': {'title': 'Wildlife and the Mother Road.',
             'intro': 'We did not verify hours or admission for any of these, so check before you go.',
             'items': [('Wonders of Wildlife National Museum & Aquarium',
                        'A large wildlife museum and aquarium near Bass Pro Shops; check its hours and tickets.',
                        'https://wondersofwildlife.org/',
                        'Wonders of Wildlife'),
                       ('Route 66',
                        'The Mother Road passes through Springfield; we did not verify specific stops.',
                        'https://www.springfieldmo.org/',
                        'Springfield MO'),
                       ('Downtown Springfield',
                        'Walnut Street and the surrounding blocks have restaurants and shops; we did not verify individual hours.',
                        'https://www.springfieldmo.org/',
                        'Springfield MO')]},
 'events': {'url': 'https://www.springfieldmo.org/',
            'button': 'See Springfield',
            'cards': [('Fall', 'Foliage', 'The Ozarks’ fall color is the busy season.'),
                      ('Spring', 'Mild weather', 'Spring is a pleasant time to visit.'),
                      ('Summer', 'Heat and storms', 'Summer is hot and storm-prone; check weather.')]},
 'itinerary': {'intro': 'A sample Springfield weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Wildlife and downtown',
                         [('Morning', 'Land at KSGF, fuel up, pick up a car.'),
                          ('Afternoon', 'Wonders of Wildlife.'),
                          ('Evening', 'Dinner downtown.')]),
                        ('SUNDAY',
                         'The Mother Road and home',
                         [('Morning', 'Brunch, then a Route 66 stop.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 135.125.'),
          ('Guard base', 'Army National Guard operations are on the field.'),
          ('Elevation', 'The field sits at about 1,268 ft.'),
          ('Car needed', 'Downtown and the museum are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The Ozarks’ biggest city and a giant wildlife museum · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
