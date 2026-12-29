"""Generate docs/kahului/index.html: Kahului & Maui (PHOG).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'kahului',
 'name': 'Kahului & Maui',
 'state': 'Hawaii',
 'number': 455,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PHOG',
 'nm': 4114,
 'flight_time': '~27 hr 59 <small>min</small>',
 'style': 'Car needed',
 'place': 'Kahului, Maui, Hawaii',
 'description': 'Maui’s main airport, with two FBOs on the field and Haleakala, Iao Valley and Wailuku close by, for Hawaii-based pilots and '
                'visitors flying with a local operator.',
 'lede': 'Maui’s gateway, with a volcano and a valley nearby.',
 'intro': 'Kahului is Maui’s commercial center and the island’s main airport. Kahului Airport (PHOG) is a towered airline field with two runways and '
          'general aviation FBOs on the field. Wailuku and Iao Valley are a short drive, and Haleakala National Park is a longer drive up the '
          'volcano. This is a planning guide for Hawaii-based pilots and visitors who rent or fly with a local operator.',
 'pills': ['Outdoors', 'Scenic views', 'Dining'],
 'flight': {'title': 'A towered field with a 6,998-ft runway and two FBOs.',
            'intro': 'PHOG has a control tower; the ATIS is 128.6 and the CTAF is 118.7 when the tower is closed. Field elevation is about 55 ft. '
                     'Runway 2/20 is 6,998 by 150 ft and 5/23 is 4,980 by 150 ft, both grooved asphalt. AirNav lists 100 octane and Jet A: Jet A '
                     'from 0700 to 1800 and at other times by prior arrangement with the FBO, and 100 octane self-service 24 hours. AirNav notes a '
                     'lighted 570-ft tower about three miles west and says fixed-wing operations on the helipad need prior permission. The FAA data '
                     'was effective December 24, 2026.',
            'fbo': ['Atlantic Aviation', 'Directories list 808-871-5572', '808-871-5572', 'https://www.airnav.com/airport/PHOG/ATLANTIC'],
            'notes': ['Hawaiian flying: steady trade winds with strong gusts and mechanical turbulence near terrain and in the channels between '
                      'islands, afternoon showers and low clouds over the mountains, and long over-water legs. Carry life vests and consider a raft. '
                      'Hawaii is about 2,100 nm of open ocean from California, beyond the range of most light aircraft. This guide is for '
                      'Hawaii-based pilots and for visitors who rent or fly with a local operator.',
                      'Signature Aviation is the other FBO on the field; directories list 808-873-6060. Directories disagree on hours; call to '
                      'confirm.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Wailuku and Iao Valley are a short drive from the field; Haleakala is a longer one. Plan on a rental car.'},
 'stay': {'title': 'Where to stay near Kahului.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.7 stars',
                     'The Historic Wailuku Inn',
                     '2199 Kahookele St, Wailuku, 808-244-5897. Google lists it at 4.7 stars from about 362 reviews.',
                     'https://www.mauiinn.com/'),
                    ('Hotel · 4.5 stars',
                     'Hampton Inn & Suites Maui North Shore',
                     '130 W Kaahumanu Ave, Kahului, 808-736-3444. Google lists it at 4.5 stars from about 189 reviews.',
                     None),
                    ('Resort · 4.5 stars',
                     'Maui Island Sands Resort',
                     '150 Hauoli St, Wailuku, 800-367-6084. Google lists it at 4.5 stars from about 157 reviews.',
                     None),
                    ('Courtyard · 4.3 stars',
                     'Courtyard by Marriott Maui Kahului Airport',
                     '532 Keolani Pl, 808-871-1800. Google lists it at 4.3 stars from about 1,134 reviews.',
                     None)]},
 'eat': {'title': 'Local plate lunches, burgers and harborside dining.',
         'intro': 'These have the best Google ratings among Kahului restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Burgers · 4.9 stars',
                    'Velzyland Burger Co.',
                    '50 Maui Lani Pkwy, Wailuku, 808-459-8888. Google lists it at 4.9 stars from about 155 reviews.',
                    'https://velzylandburgerco.com/'),
                   ('Plate lunch · 4.8 stars',
                    'Faithful Grinds',
                    '34 Lono Ave, Kahului, 808-856-0155. Google lists it at 4.8 stars from about 268 reviews.',
                    'http://faithfulgrinds.com/'),
                   ('Market · 4.7 stars',
                    'SixtyTwo MarcKet',
                    '62 N Market St, Wailuku, 808-793-2277. Google lists it at 4.7 stars from about 389 reviews.',
                    'http://sixtytwomarcket.com/'),
                   ('Harborside · 4.6 stars',
                    'Havens Harborside',
                    '300 Maalaea Rd, Wailuku, 808-214-6503. Google lists it at 4.6 stars from about 332 reviews.',
                    'https://www.havensharborside.com/')]},
 'explore': {'title': 'A volcano, a valley and an old mill town.',
             'intro': 'We did not verify hours, reservation rules or road conditions, so check before you go; Haleakala requires planning.',
             'items': [('Haleakala National Park',
                        'A volcano summit with sunrise viewing; check the park site for reservations, hours and road conditions.',
                        'https://www.nps.gov/hale/',
                        'NPS'),
                       ('Iao Valley State Monument',
                        'A green valley and the Iao Needle near Wailuku; check hours and any entry rules.',
                        'https://dlnr.hawaii.gov/dsp/',
                        'Hawaii State Parks'),
                       ('Historic Wailuku',
                        'Market Street has shops, cafes and old storefronts; we did not verify individual hours.',
                        'https://www.gohawaii.com/',
                        'Go Hawaii')]},
 'events': {'url': 'https://www.gohawaii.com/',
            'button': 'See Go Hawaii',
            'cards': [('Winter', 'Whale season', 'Humpback whales are offshore in winter; confirm the season.'),
                      ('Summer', 'Dry and warm', 'Summer is warm and dry.'),
                      ('Year-round', 'Trade winds', 'Gusty trades and showers are common.')]},
 'itinerary': {'intro': 'A sample Kahului weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Wailuku and the valley',
                         [('Morning', 'Land at PHOG, fuel up, pick up a car.'),
                          ('Afternoon', 'Iao Valley and Market Street.'),
                          ('Evening', 'Dinner at Havens Harborside.')]),
                        ('SUNDAY',
                         'The volcano and home',
                         [('Morning', 'Haleakala, if you have a reservation.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'Use CTAF 118.7 when the tower is closed; expect airline traffic.'),
          ('Over water', 'Inter-island legs are over water; carry life vests.'),
          ('Trade winds', 'Expect gusts and turbulence near terrain.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Maui’s gateway, with a volcano and a valley nearby · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
