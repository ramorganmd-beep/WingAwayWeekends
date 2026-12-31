"""Generate docs/ramona/index.html: Ramona & the Ramona Valley (KRNM). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'ramona',
 'name': 'Ramona & the Ramona Valley',
 'state': 'California',
 'number': 504,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': 'KRNM',
 'nm': 1894,
 'flight_time': '~12 hr 53 <small>min</small>',
 'style': 'Car needed',
 'place': 'Ramona, California',
 'description': 'San Diego County’s wine-country backcountry: the Ramona Valley wine region, grasslands and Julian nearby, from a towered airport '
                'with two FBOs.',
 'lede': 'Backcountry wine country, an hour from San Diego.',
 'intro': 'Ramona, in San Diego County’s backcountry, sits in the Ramona Valley, a federally designated wine region (an American Viticultural Area '
          'since 2006) with dozens of tasting rooms. The town has a small Main Street of well-rated restaurants, and open grasslands and the '
          'mountain town of Julian are close. Ramona Airport (KRNM) is a towered field with a 5,001-ft runway and two FBOs, two miles west of town. '
          'Rooms in town are limited, so we list a few options nearby.',
 'pills': ['Wine', 'Scenic views', 'Dining'],
 'flight': {'title': 'A towered field with two FBOs.',
            'intro': 'KRNM is at 1,395 ft with a control tower (tower 119.875, ground 121.65, both 0800 to 2000; ATIS 132.025). When the tower is '
                     'closed use CTAF 119.875 or UNICOM 122.95. Runway 9/27 is 5,001 x 150 ft, asphalt, in good condition, with PAPIs on both ends. '
                     'Fuel is 100LL and Jet A. Pattern altitude is 1,000 ft for singles and 1,500 ft for multi-engine. SoCal Approach is 132.2. '
                     'AirNav lists two FBOs, below, with fuel prices updated in late December 2026: Chuck Hall Aviation 100LL $7.37 and Jet A $8.45 '
                     '(December 23), and Pacific Executive Aviation 100LL $7.59 full service and $7.39 self service (December 21). We did not verify '
                     'them.',
            'fbos': [['Chuck Hall Aviation',
                      'Fuel, tiedowns, rental cars delivered, per AirNav',
                      '760-789-8178',
                      'https://www.airnav.com/airport/KRNM'],
                     ['Pacific Executive Aviation',
                      'Fuel, tiedowns, terminal and lounge, per AirNav',
                      '760-789-6384',
                      'https://www.airnav.com/airport/KRNM']],
            'notes': ['Tower 0800 to 2000; after that, use CTAF 119.875.',
                      'Busy Southern California airspace: review the SoCal Approach and local procedures.',
                      'Chuck Hall Aviation lists rental cars delivered; call ahead to arrange one.'],
            'around_title': 'You will want a car.',
            'around': 'Ramona’s Main Street is about two miles from the airport and the wineries are spread across the valley. Chuck Hall Aviation '
                      'lists rental cars delivered, per AirNav; ask about it when you call.'},
 'stay': {'title': 'Where to stay near Ramona.',
          'intro': 'Lodging in Ramona itself is limited. Ratings and addresses are from Google listings in December 2026; confirm rates and '
                   'availability.',
          'cards': [('Our pick · 4.6 stars',
                     'San Diego Country Estates',
                     'A resort community in Ramona. Google lists it at 4.6 stars from about 595 reviews. 866-936-7090.',
                     'http://sdthegoodlife.com/'),
                    ('Resort · 4.5 stars',
                     'Riviera Oaks Resort & Racquet Club',
                     '25382 Pappas Rd, Ramona. Google lists it at 4.5 stars from about 893 reviews.',
                     'https://www.rivieraoaksresort.com/'),
                    ('Lodge · 4.9 stars',
                     'Hideout Mountain',
                     'In Santa Ysabel, a drive from Ramona. Google lists it at 4.9 stars from about 126 reviews. 619-359-0507.',
                     'https://www.hideoutmountainlodge.com/')]},
 'eat': {'title': 'Main Street restaurants.',
         'intro': 'These have the best Google ratings among Ramona restaurants with a good number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.7 stars',
                    'Marinade on Main',
                    '865 Main St. Google lists it at 4.7 stars from about 1,153 reviews. 760-440-3171.',
                    'http://www.marinadeonmain.com/'),
                   ('Thai · 4.7 stars',
                    'Pinto Thai Ramona',
                    '2330 Main St. Google lists it at 4.7 stars from about 679 reviews. 760-788-4478.',
                    'http://www.pintothairamona.com/'),
                   ('Mexican · 4.6 stars',
                    'La Cocina',
                    '681 Main St. Google lists it at 4.6 stars from about 731 reviews. 760-789-8332.',
                    'http://lacocinamexfood.com/'),
                   ('Café · 4.5 stars',
                    'Ramona Cafe',
                    '628 Main St. Google lists it at 4.5 stars from about 1,324 reviews. 760-789-8656.',
                    'https://www.ramonacafe.com/')]},
 'explore': {'title': 'Wine, grasslands and the mountains.',
             'intro': 'We did not verify tasting-room hours or access, so check before you go.',
             'items': [('Ramona Valley wine tasting',
                        'A federally designated wine region since 2006, with many tasting rooms; hours change, so check each winery.',
                        'https://www.sandiego.org/article/wine-tasting-in-ramona-valley',
                        'San Diego Tourism'),
                       ('Ramona Grasslands',
                        'Open grassland and habitat for rare species, with recreation; check access and trail rules before you go.',
                        'https://www.google.com/maps/search/?api=1&query=Ramona%20Grasslands%2C%20Ramona%2C%20CA',
                        'Map'),
                       ('Julian',
                        'A mountain town to the east, known for apple pie; a drive from Ramona.',
                        'https://www.google.com/maps/search/?api=1&query=Julian%2C%20CA',
                        'Map')]},
 'events': {'url': 'https://www.sandiego.org/beaches-neighborhoods/ramona',
            'button': 'See Ramona on San Diego Tourism',
            'cards': [('Spring', 'Green hills', 'Grasslands are greenest after winter rain.'),
                      ('Fall', 'Harvest', 'Wine and apple season; confirm events.'),
                      ('Summer', 'Heat', 'Backcountry days run hot; plan morning flights.')]},
 'itinerary': {'intro': 'A sample Ramona weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Wine country',
                         [('Morning', 'Fly in and pick up a car.'),
                          ('Afternoon', 'Tasting rooms in the Ramona Valley.'),
                          ('Evening', 'Dinner at Marinade on Main.')]),
                        ('SUNDAY',
                         'Grasslands and home',
                         [('Morning', 'Breakfast on Main Street, then the Ramona Grasslands.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Car', 'You need a car.'), ('Tower', 'Open 0800 to 2000.'), ('Two FBOs', 'Compare fuel prices.'), ('Airspace', 'Busy SoCal airspace.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Backcountry wine country · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
