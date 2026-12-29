"""Generate docs/silver-city/index.html: Silver City & the Gila (KSVC).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'silver-city',
 'name': 'Silver City & the Gila',
 'state': 'New Mexico',
 'number': 447,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KSVC',
 'nm': 1465,
 'flight_time': '~9 hr 58 <small>min</small>',
 'style': 'Car needed',
 'place': 'Silver City, New Mexico',
 'description': 'A historic mining town and art community near the gateway to the Gila Wilderness and the Gila Cliff Dwellings, from a 6,803-ft '
                'runway.',
 'lede': 'A mining town on the edge of the Gila.',
 'intro': 'Silver City is a high-desert former mining town with a historic downtown of galleries, restaurants and old hotels, and the gateway to the '
          'Gila National Forest and the Gila Cliff Dwellings. Grant County Airport (KSVC) is a non-towered field southeast of town with a 6,803-ft paved '
          'runway and several dirt runways.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A 6,803-ft paved runway at 5,446 ft elevation.',
            'intro': 'KSVC has no control tower; the CTAF and UNICOM are 122.8, with an AWOS-3 on 126.725. Field elevation is about 5,446 ft. Runway '
                     '8/26 is 6,803 by 100 ft of grooved asphalt with a MALS on runway 26; the other runways are dirt. AirNav lists 100LL and Jet '
                     'A-1 and attendance from 0600 to 1700. The FAA data was effective December 24, 2026.',
            'fbo': ['Grant County Airport FBO', 'The FBO line is listed at 575-388-4554', '575-388-4554', 'https://www.airnav.com/airport/KSVC'],
            'notes': ['Density altitude matters here: the field sits near 5,450 ft.',
                      'AirNav lists a crane northeast of the airport and notes that taxiways A2, A3 and A4 are unusable for aircraft with a long '
                      'cockpit-to-main-gear length.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them. After-hours fuel may be by prior arrangement.'],
            'around_title': 'You will want a car.',
            'around': 'Silver City is about ten miles from the field. We did not confirm a courtesy car, so plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Silver City.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Cabins · 4.7 stars',
                     'Bear Creek Motel & Cabins',
                     '88 Main St, Pinos Altos, 575-388-4501. Google lists it at 4.7 stars from about 309 reviews.',
                     'http://www.bearcreekcabins.com/'),
                    ('Comfort Inn · 4.2 stars',
                     'Comfort Inn Near Gila National Forest',
                     '1060 US-180, 575-534-1883. Google lists it at 4.2 stars from about 352 reviews.',
                     None),
                    ('Historic hotel · 4.2 stars',
                     'The Murray Hotel',
                     '200 W Broadway St, 575-956-9400. Google lists it at 4.2 stars from about 415 reviews.',
                     'http://www.murray-hotel.com/'),
                    ('Historic hotel · 4.2 stars',
                     'Historic Palace Hotel',
                     '106 W Broadway St, 575-388-1811. Google lists it at 4.2 stars from about 195 reviews.',
                     'https://www.historicpalacehotel.com/')]},
 'eat': {'title': 'A corner kitchen, a brewery and a mining-town saloon.',
         'intro': 'These have the best Google ratings among Silver City restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Kitchen · 4.7 stars',
                    'Corner Kitchen',
                    '300 S Bullard St, 575-590-2603. Google lists it at 4.7 stars from about 274 reviews.',
                    None),
                   ('Brewery · 4.5 stars',
                    'Little Toad Creek Brewery & Distillery',
                    '200 N Bullard St, 575-956-6144. Google lists it at 4.5 stars from about 1,190 reviews.',
                    'http://www.littletoadcreek.com/'),
                   ('Saloon · 4.5 stars',
                    'Buckhorn Saloon & Opera House',
                    '32 Main St, Pinos Altos, 575-538-9911. Google lists it at 4.5 stars from about 826 reviews.',
                    'https://www.buckhornpinosaltos.com/'),
                   ('Cafe · 4.4 stars',
                    'Jalisco Cafe',
                    '103 S Bullard St, 575-388-2060. Google lists it at 4.4 stars from about 1,670 reviews.',
                    None)]},
 'explore': {'title': 'Cliff dwellings, rock formations and a historic downtown.',
             'intro': 'We did not verify hours, road conditions or access, so check before you go; the cliff dwellings are a long mountain drive.',
             'items': [('Gila Cliff Dwellings National Monument',
                        'Ancient cliff dwellings reached by a long mountain road; check the National Park Service site for hours and road '
                        'conditions.',
                        'https://www.nps.gov/gicl/',
                        'NPS'),
                       ('City of Rocks State Park',
                        'A state park of tall volcanic rock formations southeast of town; check conditions.',
                        'https://www.emnrd.nm.gov/spd/',
                        'New Mexico State Parks'),
                       ('Historic downtown',
                        'Bullard Street and Broadway have galleries, shops and restaurants; we did not verify individual hours.',
                        'https://www.visitsilvercity.org/',
                        'Visit Silver City')]},
 'events': {'url': 'https://www.visitsilvercity.org/',
            'button': 'See Silver City',
            'cards': [('Fall', 'Foliage and mild weather', 'Fall is a pleasant time for the Gila.'),
                      ('Winter', 'Snow at elevation', 'Mountain roads can be icy; check conditions.'),
                      ('Summer', 'Monsoon storms', 'Afternoon storms are common in July and August.')]},
 'itinerary': {'intro': 'A sample Silver City weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Downtown and the rocks',
                         [('Morning', 'Land at KSVC, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk downtown; City of Rocks if time allows.'),
                          ('Evening', 'Dinner at Corner Kitchen.')]),
                        ('SUNDAY', 'Home', [('Morning', 'Breakfast, then a short drive.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Density altitude', 'The field sits near 5,450 ft.'),
          ('Taxiways', 'A2, A3 and A4 are unusable for aircraft with long cockpit-to-main-gear lengths.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A mining town on the edge of the Gila · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
