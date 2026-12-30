"""Generate docs/shipshewana/index.html: Shipshewana & Amish Country (KGSH).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, attraction hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'shipshewana',
 'name': 'Shipshewana & Amish Country',
 'state': 'Indiana',
 'number': 495,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KGSH',
 'nm': 573,
 'flight_time': '~3 hr 54 <small>min</small>',
 'style': 'Car needed',
 'place': 'Goshen, Indiana',
 'description': 'Northern Indiana’s Amish country: a famous flea market town, buggy-lined country roads, big family restaurants and the Menno-Hof '
                'museum, from a 6,008-ft runway near Goshen.',
 'lede': 'Amish country with a good runway.',
 'intro': 'Northern Indiana has one of the largest Amish communities in the U.S. The town of Shipshewana is best known for its flea market and '
          'auction, its quilt and furniture shops and its family restaurants, and nearby Middlebury and Goshen add more. Goshen Municipal (KGSH) is '
          'a non-towered airport with a 6,008-ft runway and a turf strip. Treat the communities and their buggies with respect: ask before taking '
          'photos of people.',
 'pills': ['Shopping', 'Dining', 'History'],
 'flight': {'title': 'A 6,008-ft runway and a turf strip, no tower.',
            'intro': 'KGSH is at 826 ft with no control tower; CTAF/UNICOM is 123.05. Runway 9/27 is 6,008 x 100 ft, grooved asphalt, lighted, with '
                     'REIL and PAPI, and a turf runway 5/23 is 2,267 x 175 ft. Fuel is 100LL and Jet A. AirNav lists attendance Monday to Saturday '
                     '0700 to 1800 and Sunday 0900 to 1700, and after-hours fuel by prior arrangement. Sweet Aviation is listed as the FBO, with '
                     '574-533-8245 on iFlightPlanner; older listings name Goshen Air Center at that number, so confirm by phone. We did not verify '
                     'fuel prices or fees.',
            'fbo': ['Sweet Aviation',
                    'Listed as the FBO; older listings name Goshen Air Center at the same number',
                    '574-533-8245',
                    'https://www.airnav.com/airport/KGSH'],
            'notes': ['Attended Monday to Saturday 0700 to 1800 and Sunday 0900 to 1700; call for after-hours fuel.',
                      'No tower; use CTAF 123.05.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or taxi; ask the FBO, and plan on a rental car or a ride. The Amish country towns are spread '
                      'out along country roads.'},
 'stay': {'title': 'Where to stay near Goshen.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Farmstead Inn & Conference Center',
                     'In Shipshewana. Google lists it at 4.7 stars from about 1,786 reviews. 260-768-4595.',
                     'https://shipshewanatradingplace.com/farmstead-inn/'),
                    ('Inn · 4.7 stars',
                     'Essenhaus Inn & Conference Center',
                     'In Middlebury. Google lists it at 4.7 stars from about 919 reviews. 574-825-9471.',
                     'https://essenhaus.com/rooms-amenities/'),
                    ('Inn · 4.6 stars',
                     'Blue Gate Garden Inn & Conference Center',
                     'In Shipshewana. Google lists it at 4.6 stars from about 2,087 reviews. 260-768-4725.',
                     'https://www.bluegategardeninn.com/'),
                    ('Hotel · 4.3 stars',
                     'Van Buren Hotel at Shipshewana',
                     'Google lists it at 4.3 stars from about 770 reviews. 260-768-7780.',
                     'http://www.vanburenhotel.com/')]},
 'eat': {'title': 'Pretzels, burgers and a very large family restaurant.',
         'intro': 'These have the best Google ratings among Goshen restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Family dining · 4.8 stars',
                    'Sizzle Family Dining',
                    'In LaGrange. Google lists it at 4.8 stars from about 193 reviews. 260-585-8041.',
                    None),
                   ('Restaurant · 4.7 stars',
                    'Howies Six Mile Restaurant',
                    'Google lists it at 4.7 stars from about 481 reviews. 260-463-2381.',
                    None),
                   ('Pretzels · 4.7 stars',
                    'JoJo’s Pretzels',
                    'In Shipshewana. Google lists it at 4.7 stars from about 558 reviews. 260-768-7759.',
                    'https://www.jojospretzels.com/'),
                   ('Family dining · 4.6 stars',
                    'Das Dutchman Essenhaus',
                    'In Middlebury. Google lists it at 4.6 stars from about 12,750 reviews. 574-825-9471.',
                    'http://www.essenhaus.com/')]},
 'explore': {'title': 'A flea market, a museum and quilt country.',
             'intro': 'We did not verify hours or seasons, so check before you go. Many Amish-run places are closed on Sundays.',
             'items': [('Shipshewana Flea Market and Auction',
                        'A large flea market and auction; it runs on set days in the warm months, so check the calendar.',
                        'https://shipshewanatradingplace.com/',
                        'Trading Place'),
                       ('Menno-Hof',
                        'A museum on Amish and Mennonite history in Shipshewana; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Menno-Hof%20Shipshewana',
                        'Map'),
                       ('Pumpkinvine Nature Trail',
                        'A rail trail between Goshen and Middlebury; check access.',
                        'https://www.google.com/maps/search/?api=1&query=Pumpkinvine%20Nature%20Trail%20Middlebury%20Indiana',
                        'Map'),
                       ('Downtown Goshen',
                        'Shops, murals and restaurants about three miles from the airport.',
                        'https://www.google.com/maps/search/?api=1&query=Downtown%20Goshen%20Indiana',
                        'Map')]},
 'events': {'url': 'https://www.amishcountry.org/',
            'button': 'See Amish Country tourism',
            'cards': [('May–Oct', 'Flea market season', 'The flea market runs on set days in the warm months; check the calendar.'),
                      ('Fall', 'Foliage', 'Fall colours and harvest season are popular.'),
                      ('Winter', 'Quiet season', 'Many seasonal events close; check hours.')]},
 'itinerary': {'intro': 'A sample Shipshewana weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The market',
                         [('Morning', 'Fly in, pick up a car and head to the flea market.'),
                          ('Afternoon', 'Shops and Menno-Hof.'),
                          ('Evening', 'Dinner at Essenhaus.')]),
                        ('SUNDAY',
                         'Country roads and home',
                         [('Morning', 'A drive or a ride on the Pumpkinvine Trail; many Amish-run places are closed.'),
                          ('Afternoon', 'Return to the airport and fly home.')])]},
 'know': [('Car', 'You need a car.'),
          ('Sundays', 'Many Amish-run places are closed.'),
          ('Photos', 'Ask before photographing people.'),
          ('No tower', 'Use CTAF.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Amish country with a good runway · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
