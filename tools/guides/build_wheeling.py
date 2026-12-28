"""Generate docs/wheeling/index.html: Wheeling & Oglebay (KHLG).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'wheeling',
 'name': 'Wheeling & Oglebay',
 'state': 'West Virginia',
 'number': 436,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KHLG',
 'nm': 399,
 'flight_time': '~2 hr 43 <small>min</small>',
 'style': 'Car needed',
 'place': 'Wheeling, West Virginia',
 'description': 'A river city with a historic suspension bridge, a large resort park and a revived downtown, from a towered airport with a 5,002-ft '
                'runway.',
 'lede': 'A suspension bridge and a resort park.',
 'intro': 'Wheeling sits on the Ohio River in West Virginia’s northern panhandle, with the Wheeling Suspension Bridge, the historic Capitol Theatre '
          'and Oglebay Resort in the hills above town. Wheeling Ohio County Airport (KHLG) is a towered airport with a 5,002-ft runway and an '
          'approach lighting system, on a ridge east of the city.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered field with a 5,002-ft runway and an approach-lit runway 3.',
            'intro': 'KHLG has a control tower; the CTAF is 118.1 when it is closed and UNICOM is 122.95. Field elevation is about 1,194 ft. Runway '
                     '3/21 is 5,002 by 150 ft of grooved asphalt with a MALSF on runway 3, and runway 16/34 is 4,499 by 150 ft. AirNav lists 100LL '
                     'and Jet A+, attendance Monday to Friday 0700 to 2200 and weekends 0800 to 2000. The FAA data was effective December 24, 2026.',
            'fbo': ['Ohio County Aviation Center',
                    'The FBO on the field; sources list 304-277-3499',
                    '304-277-3499',
                    'https://www.airnav.com/airport/KHLG'],
            'notes': ['AirNav notes birds and deer on and near the airport.',
                      'One listing names a second operator with a different phone number; call ahead to confirm.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The city is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Wheeling.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hampton · 4.8 stars',
                     'Hampton Inn Wheeling',
                     '795 National Rd, 304-233-0440. Google lists it at 4.8 stars from about 1,670 reviews.',
                     None),
                    ('Hawthorn · 4.6 stars',
                     'Hawthorn Suites by Wyndham Wheeling at the Highlands',
                     '20 Bob Wise Dr, Triadelphia, 304-218-2500. Google lists it at 4.6 stars from about 366 reviews.',
                     None),
                    ('Fairfield · 4.5 stars',
                     'Fairfield by Marriott Inn & Suites Wheeling at The Highlands',
                     '660 Cabela Dr, Triadelphia, 304-219-2020. Google lists it at 4.5 stars from about 526 reviews.',
                     None),
                    ('Lodge · 4.5 stars',
                     'Palace Lodge',
                     '3759 McCreary’s Ridge Rd, Moundsville, 304-843-1600. Google lists it at 4.5 stars from about 234 reviews.',
                     'http://www.palacelodge.com/')]},
 'eat': {'title': 'A downtown bistro, a bar and a wine bar on Market Street.',
         'intro': 'These have the best Google ratings among Wheeling restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.7 stars',
                    'Elle & Jack’s',
                    '1201 Chapline St, 304-905-0468. Google lists it at 4.7 stars from about 309 reviews.',
                    None),
                   ('Restaurant · 4.6 stars',
                    'Later Alligator',
                    '2145 Market St, 304-233-1606. Google lists it at 4.6 stars from about 1,390 reviews.',
                    None),
                   ('Restaurant · 4.6 stars',
                    'Abbey’s Restaurant & Lounge',
                    '145 Zane St, 304-233-0729. Google lists it at 4.6 stars from about 783 reviews.',
                    'http://abbeysrestaurant.com/'),
                   ('Wine bar · 4.6 stars',
                    'The Market Vines',
                    '2251 Market St, 304-230-1140. Google lists it at 4.6 stars from about 348 reviews.',
                    'https://themarketvines.com/')]},
 'explore': {'title': 'A bridge, a theatre and a park.',
             'intro': 'We did not verify hours or schedules, so check before you go.',
             'items': [('Wheeling Suspension Bridge',
                        'An 1849 suspension bridge over the Ohio River, still in use; we did not verify access details.',
                        'https://www.wheelingtourism.com/',
                        'Wheeling Tourism'),
                       ('Oglebay Resort',
                        'A large resort park with gardens, trails and lodging in the hills above Wheeling; check its seasonal offerings.',
                        'https://oglebay.com/',
                        'Oglebay Resort'),
                       ('Capitol Theatre',
                        'A historic theatre downtown; check its schedule for shows.',
                        'https://www.wheelingtourism.com/',
                        'Wheeling Tourism')]},
 'events': {'url': 'https://www.wheelingtourism.com/',
            'button': 'See Wheeling',
            'cards': [('Winter', 'Festival of Lights', 'Oglebay is known for a winter holiday lights event; confirm dates.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season.'),
                      ('Summer', 'River and gardens', 'Gardens and trails are at their best.')]},
 'itinerary': {'intro': 'A sample Wheeling weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The bridge and downtown',
                         [('Morning', 'Land at KHLG, fuel up, pick up a car.'),
                          ('Afternoon', 'The Suspension Bridge and downtown.'),
                          ('Evening', 'Dinner on Market Street.')]),
                        ('SUNDAY', 'Oglebay and home', [('Morning', 'Gardens and trails at Oglebay.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'When the tower is closed, use CTAF 118.1.'),
          ('Ridge field', 'The airport sits near 1,194 ft; check density altitude in summer.'),
          ('Wildlife', 'Birds and deer are on and near the airport.'),
          ('Car needed', 'The city and resort are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A suspension bridge and a resort park · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
