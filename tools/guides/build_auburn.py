"""Generate docs/auburn/index.html: Auburn & the Loveliest Village (KAUO).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); operations phone from the university and AirNav.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'auburn',
 'name': 'Auburn & the Loveliest Village',
 'state': 'Alabama',
 'number': 434,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KAUO',
 'nm': 333,
 'flight_time': '~2 hr 16 <small>min</small>',
 'style': 'Car needed',
 'place': 'Auburn, Alabama',
 'description': 'A college town with an art museum, a nature preserve and a famous drugstore, from a towered university airport with an approach-lit '
                'runway and after-hours fuel service.',
 'lede': 'A college town and a famous drugstore.',
 'intro': 'Auburn is the home of Auburn University, a college town in east Alabama with a downtown of restaurants and shops and a well-known local '
          'drugstore. Auburn University Regional (KAUO) is a towered airport with a 5,264-ft runway and an approach lighting system on runway 36, '
          'operated by the university, a short drive from downtown. Football weekends fill every room in town.',
 'pills': ['Dining', 'Stays', 'Shopping'],
 'flight': {'title': 'A towered university airport with a 5,264-ft runway.',
            'intro': 'KAUO has a control tower; the CTAF is 123.875 when it is closed and UNICOM is 123.0. Field elevation is about 777 ft. Runway '
                     '18/36 is 5,264 by 100 ft of grooved asphalt with a MALSF on runway 36, and runway 11/29 is 4,000 by 75 ft. AirNav lists 100LL '
                     'and Jet A, attendance Monday to Friday 0700 to 2100 and weekends 0800 to 1700, and 100LL service after hours and on holidays '
                     'by calling 334-501-3100. The FAA data was effective December 24, 2026.',
            'fbo': ['Auburn University Airport',
                    'Operated by the university; the operations line is listed at 334-844-4597',
                    '334-844-4597',
                    'https://www.airnav.com/airport/KAUO'],
            'notes': ['AirNav notes heavy flight-student activity within 35 nm of the airport and jet-start capability.',
                      'The university publishes FBO fees and holiday schedules; check them before you go.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Auburn is a short drive from the field. Ask the airport about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Auburn.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.Home football weekends sell out '
                   'lodging; book far ahead.',
          'cards': [('Campus hotel · 4.7 stars',
                     'The Hotel at Auburn University & Dixon Conference Center',
                     'Auburn University campus, 833-975-1221. Google lists it at 4.7 stars from about 1,200 reviews.',
                     'https://auhcc.com/'),
                    ('Staybridge · 4.6 stars',
                     'Staybridge Suites Auburn – University Area',
                     '2061 S College St, 334-591-8300. Google lists it at 4.6 stars from about 260 reviews.',
                     None),
                    ('Graduate · 4.5 stars',
                     'Graduate by Hilton Auburn',
                     '202 W Magnolia Ave, 334-752-4100. Google lists it at 4.5 stars from about 314 reviews.',
                     None),
                    ('Courtyard · 4.3 stars',
                     'Courtyard by Marriott Auburn',
                     '2420 W Pace Blvd, 334-502-0111. Google lists it at 4.3 stars from about 585 reviews.',
                     None)]},
 'eat': {'title': 'Mac and cheese, a market and a bistro.',
         'intro': 'These have the best Google ratings among Auburn restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Mac bar · 4.8 stars',
                    'Roni’s Mac Bar',
                    '138 N College St, 334-203-4295. Google lists it at 4.8 stars from about 289 reviews.',
                    'https://www.ronismacbar.com/locations/auburn'),
                   ('Market · 4.8 stars',
                    'Hey Day Market',
                    '211 S College St. Google lists it at 4.8 stars from about 849 reviews.',
                    'https://heydaymarketauburn.com/'),
                   ('Restaurant · 4.7 stars',
                    'The Hound',
                    '124 Tichenor Ave, 334-246-3300. Google lists it at 4.7 stars from about 2,060 reviews.',
                    'http://www.thehound-auburn.com/'),
                   ('Restaurant · 4.7 stars',
                    'Olivine',
                    '146 N Gay St, 334-539-9200. Google lists it at 4.7 stars from about 293 reviews.',
                    'https://www.olivineauburn.com/')]},
 'explore': {'title': 'Campus and downtown.',
             'intro': 'We did not verify hours or schedules, so check before you go.',
             'items': [('Downtown Auburn',
                        'College Street and the blocks around it have the restaurants and shops, including a well-known local drugstore; we did not '
                        'verify individual hours.',
                        'https://www.alabama.travel/places-to-go/cities-and-towns/auburn',
                        'Alabama Tourism'),
                       ('Jule Collins Smith Museum of Fine Art',
                        'The university’s art museum; we could not find current hours, so check its site.',
                        'https://jcsm.auburn.edu/',
                        'Jule Collins Smith Museum'),
                       ('Kreher Preserve and the Davis Arboretum',
                        'Nature areas on and near campus; we did not verify access or hours.',
                        'https://www.alabama.travel/places-to-go/cities-and-towns/auburn',
                        'Alabama Tourism')]},
 'events': {'url': 'https://www.alabama.travel/places-to-go/cities-and-towns/auburn',
            'button': 'See Auburn',
            'cards': [('Fall', 'Football Saturdays', 'Home games fill rooms and roads; book far ahead.'),
                      ('Spring', 'Mild weather', 'Spring is a pleasant time to walk campus.'),
                      ('Summer', 'Heat', 'Summer is hot; plan indoor stops.')]},
 'itinerary': {'intro': 'A sample Auburn weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Campus and dinner',
                         [('Morning', 'Land at KAUO, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk downtown and campus.'),
                          ('Evening', 'Dinner at The Hound or Olivine.')]),
                        ('SUNDAY',
                         'A market breakfast and home',
                         [('Morning', 'Hey Day Market, then the art museum.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'When the tower is closed, use CTAF 123.875.'),
          ('Student pilots', 'Heavy flight-student activity within 35 nm.'),
          ('After-hours fuel', '100LL service after hours by calling 334-501-3100.'),
          ('Football weekends', 'Lodging fills on home game weekends.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A college town and a famous drugstore · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
