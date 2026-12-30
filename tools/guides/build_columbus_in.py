"""Generate docs/columbus-in/index.html: Columbus & the Modern Architecture Town (KBAK).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, tour hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'columbus-in',
 'name': 'Columbus & the Modern Architecture Town',
 'state': 'Indiana',
 'number': 485,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KBAK',
 'nm': 475,
 'flight_time': '~3 hr 14 <small>min</small>',
 'style': 'Car needed',
 'place': 'Columbus, Indiana',
 'description': 'A small southern Indiana city known for modern architecture: churches, a library with a Henry Moore sculpture, The Commons and the '
                'Miller House, plus an inn in a garden and a good downtown dining scene, from a towered airport with a 6,401-ft concrete runway.',
 'lede': 'Modern architecture in a small Indiana city.',
 'intro': 'Columbus, Indiana is a city of about 50,000 that is widely known for the modern buildings that local patrons commissioned from well-known '
          'architects, including churches, schools, a library and the downtown Commons. Walking and driving tours run from a visitors center, and '
          'many of the buildings can be seen from the street. Columbus Municipal (KBAK) is a towered airport about three miles north of town, with a '
          '6,401-ft runway and a full FBO.',
 'pills': ['History', 'Stays', 'Dining'],
 'flight': {'title': 'A towered field with a 6,401-ft concrete runway.',
            'intro': 'KBAK is at 656 ft with a control tower (118.6, listed 0630 to 2200). Runway 5/23 is 6,401 x 150 ft, grooved concrete, with a '
                     'MALSR on runway 23, and runway 14/32 is 5,000 x 100 ft, also concrete. AWOS-3 is 119.75, UNICOM 122.95. Fuel is 100LL and '
                     'Jet-A+. Jet Access Columbus is the FBO, 812-372-1819, listed as attended from 24 hours Sunday through Thursday and 0600 to '
                     '2300 Friday and Saturday. AirNav’s remarks note heavy bird activity in August and September. We did not verify fuel prices or '
                     'fees.',
            'fbo': ['Jet Access Columbus', 'The FBO on the field; hours per AirNav', '812-372-1819', 'https://www.airnav.com/airport/KBAK'],
            'notes': ['Birds: AirNav’s remarks note heavy bird activity on and near the airport in August and September.',
                      'Tower hours are listed as 0630 to 2200; at other times it is a non-towered field, so use CTAF 118.6.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The town is about three miles south of the airport. We did not verify a courtesy car or taxi; ask the FBO, and plan on a '
                      'rental car or a ride. Downtown is walkable once you are there.'},
 'stay': {'title': 'Where to stay near Columbus.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Inn at Irwin Gardens',
                     'A small inn beside the Irwin Gardens. Google lists it at 4.8 stars from about 187 reviews. 812-376-3663.',
                     'https://www.irwingardens.com/'),
                    ('Downtown · 4.5 stars',
                     'Hotel Indigo Columbus Architectural Center',
                     'Google lists it at 4.5 stars from about 1,030 reviews. 812-375-9100.',
                     'https://www.ihg.com/hotelindigo/hotels/us/en/columbus/'),
                    ('Suites · 4.5 stars',
                     'Home2 Suites by Hilton Columbus',
                     'Google lists it at 4.5 stars from about 417 reviews. 812-375-2399.',
                     'https://www.hilton.com/'),
                    ('Suites · 4.5 stars',
                     'Residence Inn by Marriott Columbus',
                     'Google lists it at 4.5 stars from about 488 reviews. 812-342-2400.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Indian, a downtown social club and brunch.',
         'intro': 'These have the best Google ratings among Columbus restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Indian · 4.8 stars',
                    'Masala Magic',
                    'Google lists it at 4.8 stars from about 503 reviews. 812-799-0050.',
                    'https://masalamagic.shop/'),
                   ('Restaurant · 4.7 stars',
                    'Henry Social Club',
                    'Google lists it at 4.7 stars from about 447 reviews. 812-799-1371.',
                    'http://www.henrysocialclub.com/'),
                   ('Brunch · 4.7 stars',
                    'For the Love of Brunch',
                    'Google lists it at 4.7 stars from about 231 reviews. 812-418-8106.',
                    'https://www.fortheloveofbrunch.com/'),
                   ('Japanese · 4.6 stars',
                    'Misora',
                    'Google lists it at 4.6 stars from about 476 reviews. 812-418-8528.',
                    'http://www.eatmisora.com/')]},
 'explore': {'title': 'Architecture tours and a garden.',
             'intro': 'We did not verify tours, hours or admission, so check before you go.',
             'items': [('Columbus Area Visitors Center',
                        'A starting point for architecture tours; check which tours run and when.',
                        'https://columbus.in.us/',
                        'Visit Columbus'),
                       ('North Christian Church',
                        'A modern church with a tall spire, designed by Eero Saarinen.',
                        'https://www.google.com/maps/search/?api=1&query=North%20Christian%20Church%20Columbus%20Indiana',
                        'Map'),
                       ('First Christian Church',
                        'A modern church with a tall clock tower, also by Eero Saarinen.',
                        'https://www.google.com/maps/search/?api=1&query=First%20Christian%20Church%20Columbus%20Indiana',
                        'Map'),
                       ('Cleo Rogers Memorial Library',
                        'A modern library with a large Henry Moore sculpture in front.',
                        'https://www.google.com/maps/search/?api=1&query=Cleo%20Rogers%20Memorial%20Library%20Columbus%20Indiana',
                        'Map'),
                       ('The Commons',
                        'A downtown civic space with a large play sculpture; check what is open.',
                        'https://www.google.com/maps/search/?api=1&query=The%20Commons%20Columbus%20Indiana',
                        'Map')]},
 'events': {'url': 'https://columbus.in.us/',
            'button': 'See Visit Columbus',
            'cards': [('Spring–Fall', 'Walking weather', 'Spring and fall are the most pleasant seasons for walking tours.'),
                      ('Summer', 'Heat', 'Summer can be hot and humid.'),
                      ('Winter', 'Quiet season', 'Some tours and sites run on reduced schedules.')]},
 'itinerary': {'intro': 'A sample Columbus weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Architecture',
                         [('Morning', 'Fly in, check in and start at the visitors center.'),
                          ('Afternoon', 'North Christian Church, First Christian Church and the library.'),
                          ('Evening', 'Dinner at Henry Social Club.')]),
                        ('SUNDAY',
                         'Brunch and home',
                         [('Morning', 'Brunch, then a walk at the Commons.'), ('Afternoon', 'Return to the airport and fly home.')])]},
 'know': [('Car', 'A rental car or ride helps with the spread-out sites.'),
          ('Tours', 'Check which architecture tours run.'),
          ('Birds', 'Heavy bird activity in August and September.'),
          ('Tower', 'Tower hours are limited.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Modern architecture in a small Indiana city · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
