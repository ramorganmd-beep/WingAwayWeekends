"""Generate docs/las-cruces/index.html: Las Cruces & Mesilla (KLRU).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'las-cruces',
 'name': 'Las Cruces & Mesilla',
 'state': 'New Mexico',
 'number': 448,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KLRU',
 'nm': 1408,
 'flight_time': '~9 hr 35 <small>min</small>',
 'style': 'Car needed',
 'place': 'Las Cruces, New Mexico',
 'description': 'A Rio Grande valley city with a historic plaza village, wineries and the Organ Mountains, from a field with three long runways and '
                'three FBOs.',
 'lede': 'A historic plaza, wineries and the Organ Mountains.',
 'intro': 'Las Cruces is a Rio Grande valley city under the Organ Mountains, with the historic village of Mesilla beside it, local wineries and '
          'green-chile restaurants. Las Cruces International (KLRU) is a non-towered field with runways up to 7,506 ft and several FBOs on the '
          'field, including Southwest Aviation and Frost Aviation.',
 'pills': ['Dining', 'Wine', 'Scenic views'],
 'flight': {'title': 'Three long runways, an approach lighting system and several FBOs.',
            'intro': 'KLRU has no control tower; the CTAF and UNICOM are 122.7, with an AWOS-3PT on 119.025. Field elevation is about 4,457 ft. '
                     'Runway 12/30 is 7,506 by 100 ft of grooved concrete with a MALSR on runway 30, runway 4/22 is 7,501 by 105 ft of asphalt but '
                     'currently limited to taxi only, and runway 8/26 is 6,069 by 100 ft. AirNav lists 100LL and Jet A-1+, major airframe service '
                     'and continuous attendance. The FAA data was effective December 24, 2026.',
            'fbo': ['Southwest Aviation',
                    'One of the FBOs on the field; listings give 575-524-8047',
                    '575-524-8047',
                    'https://www.airnav.com/airport/KLRU'],
            'notes': ['AirNav says runway operations on runways 4 and 22 are limited to taxi only, with no arrivals or departures.',
                      'AirNav notes birds on and near the airport from September to March and unmanned aircraft training on the airport.',
                      'Frost Aviation (575-521-8000) lists a crew car for fuel customers by prior request; we did not verify it. Call about fuel '
                      'prices and ramp fees.'],
            'around_title': 'You will want a car.',
            'around': 'Mesilla and Las Cruces are a short drive from the field. Ask an FBO about a crew car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Las Cruces.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Home2 · 4.6 stars',
                     'Home2 Suites by Hilton Las Cruces',
                     '1120 N Telshor Blvd, 575-527-6491. Google lists it at 4.6 stars from about 675 reviews.',
                     None),
                    ('Comfort Suites · 4.6 stars',
                     'Comfort Suites Las Cruces I-25 North',
                     '236 N Telshor Blvd, 575-323-8587. Google lists it at 4.6 stars from about 904 reviews.',
                     None),
                    ('Drury · 4.5 stars',
                     'Drury Inn & Suites Las Cruces',
                     '1631 Hickory Loop, 575-523-4100. Google lists it at 4.5 stars from about 946 reviews.',
                     'https://www.druryhotels.com/'),
                    ('Courtyard · 4.5 stars',
                     'Courtyard by Marriott Las Cruces at NMSU',
                     '456 E University Ave, 575-526-1722. Google lists it at 4.5 stars from about 559 reviews.',
                     None)]},
 'eat': {'title': 'A winery bistro, green-chile classics and a taproom.',
         'intro': 'These have the best Google ratings among Las Cruces restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Winery · 4.7 stars',
                    'D. H. Lescombes Winery & Bistro',
                    '1720 Avenida de Mesilla, 575-524-2408. Google lists it at 4.7 stars from about 2,880 reviews.',
                    'https://lescombeswinery.com/'),
                   ('Restaurant · 4.7 stars',
                    'ChaChi’s Downtown',
                    '340 N Main St, 575-259-6492. Google lists it at 4.7 stars from about 222 reviews.',
                    None),
                   ('New Mexican · 4.6 stars',
                    'The Shed',
                    '810 S Valley Dr, 575-525-2636. Google lists it at 4.6 stars from about 1,770 reviews.',
                    None),
                   ('Mesilla · 4.6 stars',
                    'Andele’s Dog House',
                    '1983 Calle Del Norte, Mesilla, 575-526-1271. Google lists it at 4.6 stars from about 2,560 reviews.',
                    'https://www.andelerestaurante.com/')]},
 'explore': {'title': 'A plaza village, wineries and mountains.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Mesilla Plaza',
                        'A historic plaza village beside Las Cruces with shops, restaurants and a church; we did not verify individual hours.',
                        'https://www.mesillavalley.com/',
                        'Mesilla Valley'),
                       ('Organ Mountains-Desert Peaks National Monument',
                        'A national monument of jagged mountains east of town with trails; check conditions.',
                        'https://www.blm.gov/',
                        'BLM'),
                       ('White Sands National Park',
                        'The white gypsum dunes are a drive east of Las Cruces; check hours and road closures.',
                        'https://www.nps.gov/whsa/',
                        'NPS')]},
 'events': {'url': 'https://www.mesillavalley.com/',
            'button': 'See Mesilla Valley',
            'cards': [('Fall', 'Chile harvest', 'Chile roasting is a local fall tradition; confirm.'),
                      ('Spring', 'Mild weather', 'Spring is the best hiking season.'),
                      ('Summer', 'Heat and monsoon', 'Summer is hot with afternoon storms.')]},
 'itinerary': {'intro': 'A sample Las Cruces weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Mesilla and the winery',
                         [('Morning', 'Land at KLRU, fuel up, pick up a car.'),
                          ('Afternoon', 'Mesilla Plaza.'),
                          ('Evening', 'Dinner at Lescombes.')]),
                        ('SUNDAY',
                         'The mountains and home',
                         [('Morning', 'A drive into the Organ Mountains.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.7; check NOTAMs.'),
          ('Runways 4/22', 'These runways are limited to taxi only.'),
          ('Birds', 'Birds are on and near the airport from September to March.'),
          ('Car needed', 'Town and the mountains are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A historic plaza, wineries and the Organ Mountains · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
