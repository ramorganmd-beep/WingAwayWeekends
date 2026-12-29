"""Generate docs/idaho-falls/index.html: Idaho Falls & the Snake River (KIDA).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'idaho-falls',
 'name': 'Idaho Falls & the Snake River',
 'state': 'Idaho',
 'number': 450,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KIDA',
 'nm': 1650,
 'flight_time': '~11 hr 14 <small>min</small>',
 'style': 'Car needed',
 'place': 'Idaho Falls, Idaho',
 'description': 'A Snake River city on the road to Yellowstone and the Tetons, from a towered field with a 9,002-ft runway and a full-service FBO.',
 'lede': 'A river city on the way to Yellowstone and the Tetons.',
 'intro': 'Idaho Falls sits on the Snake River in eastern Idaho, with a riverfront greenbelt and falls in the middle of town, and it is a common '
          'gateway toward Yellowstone and Grand Teton. Idaho Falls Regional (KIDA) is a towered field just northwest of town with a 9,002-ft runway '
          'and Aero Mark as the FBO.',
 'pills': ['Dining', 'Outdoors', 'Scenic views'],
 'flight': {'title': 'A towered field with a 9,002-ft runway at 4,744 ft elevation.',
            'intro': 'KIDA has a control tower; the ATIS is 135.325 and the CTAF is 118.5 when the tower is closed. Field elevation is about 4,744 '
                     'ft. Runway 3/21 is 9,002 by 150 ft of grooved asphalt, with a MALSR on runway 21 when the tower is closed, and 17/35 is 3,964 '
                     'by 75 ft. AirNav lists 100LL and Jet A-1 and notes a cold temperature airport, with an altitude correction required at or '
                     'below +2C. Attendance is 0530 to 2130, on call 24 hours. The FAA data was effective December 24, 2026.',
            'fbo': ['Aero Mark', '2000 International Way, per airport directories', '208-524-1202', 'https://www.airnav.com/airport/KIDA/AERO_MARK'],
            'notes': ['AirNav marks KIDA as a cold temperature airport; apply the altitude correction at or below +2C on instrument approaches.',
                      'Birds are noted on and near the field; check the remarks.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Town and the riverfront are a few minutes from the field. Ask Aero Mark about a crew car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Idaho Falls.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Riverfront · 4.6 stars',
                     'Best Western Driftwood Inn',
                     '575 River Pkwy, 208-523-2242. Google lists it at 4.6 stars from about 1,690 reviews.',
                     None),
                    ('SpringHill · 4.6 stars',
                     'SpringHill Suites by Marriott Idaho Falls',
                     '665 River Walk Dr, 208-552-7000. Google lists it at 4.6 stars from about 918 reviews.',
                     None),
                    ('Home2 · 4.6 stars',
                     'Home2 Suites by Hilton Idaho Falls',
                     '1160 Whitewater Dr, 208-529-0400. Google lists it at 4.6 stars from about 1,040 reviews.',
                     None),
                    ('Holiday Inn · 4.4 stars',
                     'Holiday Inn & Suites Idaho Falls',
                     '3005 S Frk Blvd, 208-227-9800. Google lists it at 4.4 stars from about 518 reviews.',
                     None)]},
 'eat': {'title': 'Himalayan, riverfront and pub fare.',
         'intro': 'These have the best Google ratings among Idaho Falls restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Himalayan · 4.9 stars',
                    'Himalayan Flavor',
                    '501 Park Ave, 208-346-8316. Google lists it at 4.9 stars from about 4,575 reviews.',
                    'https://himalayanflavorif.com/'),
                   ('Riverfront · 4.7 stars',
                    'Copper Rill Restaurant',
                    '415 River Pkwy, 208-529-5800. Google lists it at 4.7 stars from about 1,010 reviews.',
                    'http://www.copperrill.com/'),
                   ('Brazilian · 4.6 stars',
                    'Rodizio Grill Brazilian Steakhouse',
                    '2394 E Sunnyside Rd, 208-529-3997. Google lists it at 4.6 stars from about 2,720 reviews.',
                    'https://www.rodiziogrill.com/idaho-falls/'),
                   ('Mexican · 4.6 stars',
                    'Morenita’s Restaurant',
                    '450 Whittier St, 208-522-9319. Google lists it at 4.6 stars from about 2,320 reviews.',
                    None)]},
 'explore': {'title': 'A riverfront greenbelt and a gateway to the Tetons.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Snake River Greenbelt',
                        'A riverside path through the center of town beside the falls.',
                        'https://www.idahofallsidaho.gov/',
                        'City of Idaho Falls'),
                       ('Museum of Idaho', 'A museum in town with changing exhibits; check hours.', 'https://museumofidaho.org/', 'Museum of Idaho'),
                       ('Grand Teton and Yellowstone',
                        'Both parks are a drive east and northeast; check road and park conditions.',
                        'https://www.nps.gov/grte/',
                        'NPS')]},
 'events': {'url': 'https://www.idahofallsidaho.gov/',
            'button': 'See Idaho Falls',
            'cards': [('Summer', 'Long days and the parks', 'Summer is the main season for the Tetons and Yellowstone.'),
                      ('Fall', 'Cool and clear', 'Fall is quieter and cooler.'),
                      ('Winter', 'Cold and snow', 'Winter is cold; expect icing and snow, and check forecasts.')]},
 'itinerary': {'intro': 'A sample Idaho Falls weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The river and downtown',
                         [('Morning', 'Land at KIDA, fuel up, get into town.'),
                          ('Afternoon', 'Walk the Snake River Greenbelt.'),
                          ('Evening', 'Dinner at Copper Rill.')]),
                        ('SUNDAY',
                         'A scenic drive and home',
                         [('Morning', 'A drive toward the Tetons if time allows.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'The tower hours are limited; use CTAF 118.5 when it is closed.'),
          ('Cold weather', 'This is a cold temperature airport; apply the altitude correction.'),
          ('Birds', 'Birds are noted on and near the field.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river city on the way to Yellowstone and the Tetons · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
