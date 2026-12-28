"""Generate docs/hannibal/index.html: Hannibal & Mark Twain’s Hometown (KHAE).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone and courtesy car from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hannibal',
 'name': 'Hannibal & Mark Twain’s Hometown',
 'state': 'Missouri',
 'number': 441,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KHAE',
 'nm': 702,
 'flight_time': '~4 hr 47 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hannibal, Missouri',
 'description': 'Mark Twain’s boyhood town on the Mississippi, with a boyhood home museum, a famous cave and a river-front Main Street, from a field '
                'with a courtesy car and a 4,400-ft runway.',
 'lede': 'Mark Twain’s boyhood town on the river.',
 'intro': 'Hannibal is the Mississippi River town where Samuel Clemens grew up, and it is built around the Mark Twain Boyhood Home and Museum, Mark '
          'Twain Cave and a historic Main Street along the river. Hannibal Regional (KHAE) is a non-towered field with a 4,400-ft runway, run by the '
          'city, with fuel and a courtesy car listed.',
 'pills': ['History', 'Dining', 'Scenic views'],
 'flight': {'title': 'A 4,400-ft runway with a courtesy car listed by directories.',
            'intro': 'KHAE has no control tower; the CTAF and UNICOM are 122.8, with an AWOS-3PT on 120.775. Field elevation is about 769 ft. Runway '
                     '17/35 is 4,400 by 100 ft of concrete with PAPIs and REILs. AirNav lists 100LL and Jet A, major airframe service and attendance '
                     'from 0800 to dusk. The FAA data was effective December 24, 2026.',
            'fbo': ['City of Hannibal (airport)',
                    'The FBO is run by the city; sources list 573-406-3728 and 573-221-0111',
                    '573-406-3728',
                    'https://www.airnav.com/airport/KHAE'],
            'notes': ['AirNav says to keep clear of the hospital area when departing runway 17, and notes glider activity on the airport and deer '
                      'near the movement areas.',
                      'Directories list a pilot lounge and a courtesy car, but older listings name a former operator; call to confirm.',
                      'Call about fuel prices and ramp fees; listed prices conflict and we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Hannibal is a short drive from the field. Ask the FBO about the courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Hannibal.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Holiday Inn Express · 4.8 stars',
                     'Holiday Inn Express & Suites Hannibal - Medical Center',
                     '120 Shinn Ln, 573-248-3000. Google lists it at 4.8 stars from about 597 reviews.',
                     None),
                    ('Sleep Inn · 4.7 stars',
                     'Sleep Inn & Suites Hannibal West',
                     '105 Lakeside Dr, 573-629-1132. Google lists it at 4.7 stars from about 564 reviews.',
                     None),
                    ('Riverside Inn · 4.4 stars',
                     'Riverside Inn Hannibal',
                     '111 Bird St, 573-795-7774. Google lists it at 4.4 stars from about 180 reviews.',
                     'http://lighthousehannibal.com/'),
                    ('Riverfront · 4.2 stars',
                     'Best Western On the River',
                     '401 N 3rd St, 573-248-1150. Google lists it at 4.2 stars from about 1,460 reviews.',
                     None)]},
 'eat': {'title': 'Coffee on Main Street, a pub and a diner.',
         'intro': 'These have the best Google ratings among Hannibal restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Coffee · 4.7 stars',
                    'Java Jive',
                    '211 N Main St, 573-221-1017. Google lists it at 4.7 stars from about 1,330 reviews.',
                    'http://javajive.coffee/'),
                   ('Pub · 4.6 stars',
                    'Ole Wolfhound Pub',
                    '316 N Main St, 573-719-3087. Google lists it at 4.6 stars from about 282 reviews.',
                    'http://olewolfhoundpub.com/'),
                   ('Restaurant · 4.5 stars',
                    'Fiddlestiks Food & Spirits Company',
                    '8945 US-36, 573-406-0493. Google lists it at 4.5 stars from about 3,490 reviews.',
                    'http://fiddlestiksrestaurant.com/'),
                   ('Diner · 4.4 stars',
                    'Becky Thatcher’s Diner',
                    '213 N 3rd St, 573-719-3602. Google lists it at 4.4 stars from about 1,100 reviews.',
                    'https://beckythatchersdiner.shop/')]},
 'explore': {'title': 'A boyhood home, a cave and the river.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('Mark Twain Boyhood Home & Museum',
                        'Mark Twain’s boyhood home and a museum on Main Street; check its hours and admission.',
                        'https://marktwainmuseum.org/',
                        'Mark Twain Museum'),
                       ('Mark Twain Cave',
                        'A cave that inspired scenes in Twain’s books; we did not verify tour times.',
                        'https://www.marktwaincave.com/',
                        'Mark Twain Cave'),
                       ('Historic Main Street and the river',
                        'Shops and restaurants along Main Street and the riverfront; we did not verify individual hours.',
                        'https://www.visithannibal.com/',
                        'Visit Hannibal')]},
 'events': {'url': 'https://www.visithannibal.com/',
            'button': 'See Hannibal',
            'cards': [('Summer', 'Tom Sawyer Days', 'A long-running local festival in early July; confirm the dates.'),
                      ('Fall', 'Foliage', 'Fall color along the river is the busy season.'),
                      ('Winter', 'Quiet season', 'Many seasonal places keep reduced hours.')]},
 'itinerary': {'intro': 'A sample Hannibal weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Twain’s town',
                         [('Morning', 'Land at KHAE, fuel up, pick up a car.'),
                          ('Afternoon', 'The Boyhood Home and Museum.'),
                          ('Evening', 'Dinner on Main Street.')]),
                        ('SUNDAY', 'The cave and home', [('Morning', 'Mark Twain Cave.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Hospital', 'Keep clear of the hospital area when departing runway 17.'),
          ('Gliders', 'Glider activity is on the airport.'),
          ('Car needed', 'Town is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mark Twain’s boyhood town on the river · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
