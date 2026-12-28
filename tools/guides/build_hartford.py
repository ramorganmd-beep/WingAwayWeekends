"""Generate docs/hartford/index.html: Hartford, Mark Twain & Art (KHFD).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Hartford Jet Center phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hartford',
 'name': 'Hartford, Mark Twain & Art',
 'state': 'Connecticut',
 'number': 423,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KHFD',
 'nm': 568,
 'flight_time': '~3 hr 52 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hartford, Connecticut',
 'description': 'Mark Twain’s house, the nation’s oldest public art museum and a lively downtown, from a river-side towered airport with a Hartford '
                'Jet Center FBO.',
 'lede': 'Mark Twain’s house and a great old art museum.',
 'intro': 'Hartford is Connecticut’s capital, a compact city on the Connecticut River with the Mark Twain House and Museum, the Harriet Beecher '
          'Stowe Center and the Wadsworth Atheneum, often called the oldest continuously operating public art museum in the United States. '
          'Hartford-Brainard (KHFD) is a towered airport with a 4,417-ft runway on the river, close to downtown.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered field on the river with a Hartford Jet Center FBO.',
            'intro': 'KHFD has a control tower; the CTAF is 119.6 when it is closed, the ATIS is 126.45 and UNICOM is 122.95. Field elevation is '
                     'about 18 ft. Runway 2/20 is 4,417 by 150 ft of grooved asphalt and runway 11/29 is 2,314 by 71 ft. AirNav lists 100LL and Jet '
                     'A, major airframe service and attendance April to November 0700 to 2100 and December to March 0700 to 1900. The FAA data was '
                     'effective December 24, 2026.',
            'fbo': ['Hartford Jet Center', '20 Lindbergh Drive, per airport directories', '860-548-9334', 'https://www.airnav.com/airport/KHFD'],
            'notes': ['AirNav notes the airport is in a noise-sensitive area: avoid populated areas to the south and west, and approach and depart '
                      'over the river when possible.',
                      'Birds and deer are on and near the airport.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; the prices in listings conflict and we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Hartford is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Hartford.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Downtown · 4.4 stars',
                     'Hartford Marriott Downtown',
                     '200 Columbus Blvd, 860-249-8000. Google lists it at 4.4 stars from about 2,050 reviews.',
                     None),
                    ('Downtown · 4.3 stars',
                     'Residence Inn by Marriott Hartford Downtown',
                     '942 Main St, 860-524-5550. Google lists it at 4.3 stars from about 772 reviews.',
                     None),
                    ('Historic · 4.3 stars',
                     'The Goodwin Hotel',
                     '1 Haynes St, 860-246-1881. Google lists it at 4.3 stars from about 947 reviews.',
                     'https://goodwinhartford.com/'),
                    ('East Hartford · 4.3 stars',
                     'Hampton Inn & Suites Hartford/East Hartford',
                     '351 Pitkin St, East Hartford, 860-282-2500. Google lists it at 4.3 stars from about 1,490 reviews.',
                     None)]},
 'eat': {'title': 'Italian, steak and a market.',
         'intro': 'These have the best Google ratings among Hartford restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Italian · 4.7 stars',
                    'Salute',
                    '100 Trumbull St, 860-899-1350. Google lists it at 4.7 stars from about 2,700 reviews.',
                    'http://www.salutehartford.com/'),
                   ('Steakhouse · 4.7 stars',
                    'The Capital Grille',
                    '44 Front St, 860-244-0075. Google lists it at 4.7 stars from about 1,940 reviews.',
                    None),
                   ('Market · 4.7 stars',
                    'Parkville Market',
                    '1400 Park St, 860-470-4511. Google lists it at 4.7 stars from about 2,730 reviews.',
                    'https://www.parkvillemarket.com/'),
                   ('Pub · 4.6 stars',
                    'Primavera Pub',
                    '283 Newington Ave, 860-953-7411. Google lists it at 4.6 stars from about 932 reviews.',
                    'https://primavera-pub.com/')]},
 'explore': {'title': 'Twain, Stowe and a big old museum.',
             'intro': 'We did not verify hours or admission for any of these, so check before you go.',
             'items': [('Mark Twain House & Museum',
                        'The Hartford home where Mark Twain lived and wrote, and a museum next door. We did not verify hours; check its site.',
                        'https://marktwainhouse.org/',
                        'Mark Twain House'),
                       ('Wadsworth Atheneum Museum of Art',
                        'Described as the oldest continuously operating public art museum in the country; check its hours before you go.',
                        'https://www.thewadsworth.org/',
                        'Wadsworth Atheneum'),
                       ('Harriet Beecher Stowe Center',
                        'The author’s Hartford home is next to the Twain house; we did not verify hours.',
                        'https://www.harrietbeecherstowecenter.org/',
                        'Stowe Center')]},
 'events': {'url': 'https://www.discovercentralct.com/',
            'button': 'See Hartford events',
            'cards': [('Winter', 'Quiet season', 'Museums keep reduced winter hours; check ahead.'),
                      ('Spring', 'Gardens', 'Hartford’s parks bloom in spring.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Hartford weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Authors and art',
                         [('Morning', 'Land at KHFD, fuel up, pick up a car.'),
                          ('Afternoon', 'The Mark Twain House, then the Wadsworth Atheneum.'),
                          ('Evening', 'Dinner at Salute.')]),
                        ('SUNDAY', 'Market breakfast and home', [('Morning', 'Parkville Market.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 126.45; when the tower is closed, use CTAF 119.6.'),
          ('Noise-sensitive', 'Avoid populated areas south and west; use the river approach.'),
          ('Seasonal attendance', 'Attendance hours are shorter December to March.'),
          ('Car needed', 'Attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mark Twain’s house and a great old art museum · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
