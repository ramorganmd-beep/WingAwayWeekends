"""Generate docs/waterton/index.html: Waterton Lakes National Park (CZPC).

Facts checked Dec 29, 2026 from: AirNav, airport directories (airport), Parks Canada and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'waterton',
 'name': 'Waterton Lakes National Park',
 'state': 'Alberta',
 'number': 468,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CZPC',
 'nm': 1815,
 'flight_time': '~12 hr 21 <small>min</small>',
 'style': 'Car needed',
 'place': 'Waterton Park, Alberta',
 'description': 'Where the prairie meets the Rockies: Waterton Lake, the Prince of Wales Hotel on its bluff, the Red Rock Parkway and small-town '
                'lodging, reached from the Pincher Creek airport.',
 'lede': 'Mountains rising straight out of the prairie.',
 'intro': 'Waterton Lakes National Park is in the southwest corner of Alberta, on the U.S. border and joined with Glacier National Park as an '
          'international peace park. The mountains rise abruptly from the prairie, and the small Waterton townsite sits on the lake beneath the 1927 '
          'Prince of Wales Hotel. The nearest airport is Pincher Creek (CZPC), a 6,600-ft paved runway about 50 km from the park gate. Canada is an '
          'international flight, so read the border box first, and check Parks Canada for what is open before you go.',
 'pills': ['Mountains', 'Lake', 'National park', 'Hiking'],
 'flight': {'title': 'A long paved runway near Pincher Creek, no tower.',
            'intro': 'CZPC is 3 miles northwest of Pincher Creek, at about 3,903 ft. Runway 7/25 is asphalt, 6,600 x 100 ft, with displaced '
                     'thresholds of 400 ft on runway 7 and 1,200 ft on runway 25, so check the usable landing length. It is open to the public with '
                     'no control tower and no published instrument procedures; the traffic frequency is 123.2. AirNav’s Canadian data is thin, so we '
                     'show no fuel prices. Directories list avgas and jet fuel, which we could not confirm. Confirm runway data, frequencies and '
                     'hours in the Canada Flight Supplement and NOTAMs; we did not have FAA or AirNav data for this field.',
            'fbo': ['Pincher Creek Airport', 'Municipal District of Pincher Creek · operator', '403-627-3130', ''],
            'notes': ['This is not listed as an airport of entry in our sources. From the U.S., clear Canadian customs first at an airport of entry, '
                      'such as Calgary/Springbank (CYBW).',
                      'Mountain weather and wind can change quickly near the Rockies; compute density altitude and leave room to turn back.',
                      'Fuel: gasoline is sold in Waterton townsite in summer (no diesel); the nearest other fuel is in Pincher Creek. We did not '
                      'verify aviation fuel at the airport.'],
            'around_title': 'You will want a car.',
            'around': 'The park gate is about 50 km south of Pincher Creek on Highway 6, and the townsite is a few more kilometers on Highway 5. We '
                      'did not find a rental car desk or a taxi we could confirm at the airport, so arrange a ride or a car ahead. A Parks Canada '
                      'pass is required in the park.'},
 'stay': {'title': 'Where to stay near Waterton.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.Many Waterton lodgings are '
                   'seasonal, so check that they are open for your dates.',
          'cards': [('Our pick · 4.5 stars',
                     'Prince of Wales Hotel',
                     'The 1927 hotel on the bluff above the lake. Google lists it at 4.5 stars from about 2,460 reviews. 403-859-2231.',
                     'https://www.pursuit.com/stays/prince-of-wales-hotel/'),
                    ('Motel · 4.5 stars',
                     'Bear Mountain Motel',
                     'Rooms in the townsite. Google lists it at 4.5 stars from about 310 reviews. 403-859-2366.',
                     'https://bearmountainmotel.com/'),
                    ('Lodge · 4.4 stars',
                     'Kilmorey Lodge',
                     'A lodge in the townsite with a restaurant and pub. Google lists it at 4.4 stars from about 450 reviews. 403-859-2334.',
                     'https://www.kilmoreylodge.com/'),
                    ('Suites · 4.2 stars',
                     'Waterton Glacier Suites',
                     'Suites in the townsite. Google lists it at 4.2 stars from about 335 reviews. 403-859-2004.',
                     'https://www.watertonsuites.com/')]},
 'eat': {'title': 'A short list in the townsite.',
         'intro': 'These have the best Google ratings among Waterton restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Casual · 4.5 stars',
                    'Wieners of Waterton',
                    'A hot-dog stand and shop in the townsite. Google lists it at 4.5 stars from about 780 reviews.',
                    'http://www.wienersofwaterton.com/'),
                   ('Lodge dining · 4.4 stars',
                    'Kilmorey Lodge restaurant and pub',
                    'Dining at the lodge in the townsite. Google lists it at 4.4 stars from about 450 reviews. 403-859-2334.',
                    'https://www.kilmoreylodge.com/'),
                   ('Italian · 4.3 stars',
                    'Red Rock Trattoria',
                    'A restaurant in the townsite. Google lists it at 4.3 stars from about 300 reviews. 403-859-2004.',
                    'https://www.redrockcafe.ca/'),
                   ('Hotel · 4.5 stars',
                    'Prince of Wales Hotel',
                    'Google also lists the hotel for dining; we did not verify what it serves.',
                    'https://www.google.com/maps/search/?api=1&query=Prince%20of%20Wales%20Hotel%20Waterton')]},
 'explore': {'title': 'The lake, the parkways and the trails.',
             'intro': 'Parks Canada lists seasonal openings, so check what is open before you go.',
             'items': [('Waterton townsite and the lake',
                        'The small townsite sits on the shore, with shops and the lake views; check boat tour operators and schedules.',
                        'https://www.parks.canada.ca/pn-np/ab/waterton/visit',
                        'Parks Canada'),
                       ('Red Rock Parkway',
                        'A scenic drive up to Red Rock Canyon; Parks Canada lists it open from about early May to early November.',
                        'https://www.parks.canada.ca/pn-np/ab/waterton/securite-safety/conduire-driving',
                        'Driving info'),
                       ('Prince of Wales Hotel',
                        'A historic hotel on the bluff, worth a look even if you stay elsewhere.',
                        'https://www.google.com/maps/search/?api=1&query=Prince%20of%20Wales%20Hotel%20Waterton',
                        'Map'),
                       ('Hiking',
                        'Trails start from the townsite and the parkways; check trail and wildlife notices.',
                        'https://www.parks.canada.ca/pn-np/ab/waterton/visit',
                        'Parks Canada')]},
 'events': {'url': 'https://www.parks.canada.ca/pn-np/ab/waterton/visit',
            'button': 'See Parks Canada',
            'cards': [('Early summer', 'Wildflowers', 'The park is known for wildflowers in early summer; check for a festival and its dates.'),
                      ('Summer', 'Peak season', 'Lodging fills early; many businesses are seasonal.'),
                      ('Winter', 'Quiet season', 'Services are limited and some roads close.')]},
 'itinerary': {'intro': 'A sample Waterton weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The lake and the bluff',
                         [('Morning', 'Fly to Pincher Creek, drive to the townsite.'),
                          ('Afternoon', 'Walk the townsite and the lakeshore.'),
                          ('Evening', 'Dinner at the lodge.')]),
                        ('SUNDAY',
                         'The parkway and home',
                         [('Morning', 'Drive the Red Rock Parkway if it is open.'),
                          ('Afternoon', 'Return to the airport, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Pass', 'A Parks Canada pass is required in the park.'),
          ('Wind', 'Mountain weather and wind change quickly.'),
          ('Seasons', 'Many roads and businesses are seasonal.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mountains rising straight out of the prairie · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
