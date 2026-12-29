"""Generate docs/vernal/index.html: Vernal & Dinosaur Country (KVEL).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'vernal',
 'name': 'Vernal & Dinosaur Country',
 'state': 'Utah',
 'number': 458,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KVEL',
 'nm': 1512,
 'flight_time': '~10 hr 17 <small>min</small>',
 'style': 'Car needed',
 'place': 'Vernal, Utah',
 'description': 'Dinosaurland: a fossil quarry wall, a field house of dinosaurs and the Green River country, from a 7,000-ft runway with two FBOs '
                'one mile from town.',
 'lede': 'Dinosaur fossils and canyon country.',
 'intro': 'Vernal is a small city in northeastern Utah, the base for Dinosaur National Monument, with a natural-history museum, dinosaur statues '
          'along Main Street and river and canyon country nearby. Vernal Regional (KVEL) is a non-towered field about a mile southeast of town with '
          'a 7,000-ft runway and two FBOs, Dinaland Aviation and Classic Aviation.',
 'pills': ['Outdoors', 'History', 'Scenic views'],
 'flight': {'title': 'A 7,000-ft runway one mile from town, with two FBOs.',
            'intro': 'KVEL has no control tower; the CTAF and UNICOM are 122.7, with an ASOS on 118.125. Field elevation is about 5,274 ft. Runway '
                     '17/35 is 7,000 by 100 ft of grooved asphalt with PAPI and REIL on both ends; runway 7/25 is decommissioned. AirNav lists 100LL '
                     'and Jet A, major airframe service and attendance from dawn to dusk, with after-hours operations by calling 435-789-8494 or '
                     '435-261-9000. AirNav marks KVEL a cold temperature airport. The FAA data was effective December 24, 2026.',
            'fbo': ['Classic Aviation',
                    'Full-service FBO; directories list 435-789-8494',
                    '435-789-8494',
                    'https://www.airnav.com/airport/KVEL/CLASSIC'],
            'notes': ['Dinaland Aviation is the other FBO; directories list 435-261-9000 and an alternate number, so call to confirm.',
                      'Density altitude matters at 5,274 ft; summer afternoons can be demanding. AirNav marks KVEL a cold temperature airport.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them. After-hours fuel is by call-out.'],
            'around_title': 'You will want a car.',
            'around': 'Town is about a mile from the field. Ask an FBO about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Vernal.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.6 stars',
                     'Dinosaur Inn & Suites',
                     '251 E Main St, 435-789-2660. Google lists it at 4.6 stars from about 716 reviews.',
                     'http://dinoinn.com/'),
                    ('Hotel · 4.6 stars',
                     'Ledgestone Suites Hotel Vernal',
                     '679 W Main St, 435-789-4200. Google lists it at 4.6 stars from about 251 reviews.',
                     'http://ledgestonehotel.com/vernal'),
                    ('Microtel · 4.5 stars',
                     'Microtel by Wyndham Vernal / Naples',
                     '1041 S 1500 E, Naples, 435-363-0113. Google lists it at 4.5 stars from about 756 reviews.',
                     None),
                    ('SpringHill · 4.4 stars',
                     'SpringHill Suites by Marriott Vernal',
                     '1205 US-40, 435-781-9000. Google lists it at 4.4 stars from about 681 reviews.',
                     None)]},
 'eat': {'title': 'Main Street cafes, Thai and pizza.',
         'intro': 'These have the best Google ratings among Vernal restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Thai · 4.9 stars',
                    'Khao Hom Thai Kitchen',
                    '56 W Main St, 435-219-7892. Google lists it at 4.9 stars from about 403 reviews.',
                    None),
                   ('Cafe · 4.6 stars',
                    'Betty’s Cafe',
                    '416 W Main St, 435-781-2728. Google lists it at 4.6 stars from about 1,040 reviews.',
                    'http://www.bettys-cafe.com/'),
                   ('Cafe · 4.6 stars', 'Abby’s Cafe', '73 W Main St, 435-781-2229. Google lists it at 4.6 stars from about 669 reviews.', None),
                   ('Pizza and Italian · 4.5 stars',
                    'Antica Forma',
                    '251 E Main St, 435-374-4138. Google lists it at 4.5 stars from about 1,130 reviews.',
                    'http://www.anticaforma.com/')]},
 'explore': {'title': 'Fossils, a field house and river country.',
             'intro': 'We did not verify hours, entry rules or road conditions, so check before you go.',
             'items': [('Dinosaur National Monument',
                        'A national monument with a fossil quarry wall and canyon country; check the National Park Service site for hours and '
                        'access.',
                        'https://www.nps.gov/dino/',
                        'NPS'),
                       ('Utah Field House of Natural History',
                        'A state museum in town with dinosaurs and a garden of life-size statues; check hours.',
                        'https://stateparks.utah.gov/',
                        'Utah State Parks'),
                       ('Flaming Gorge and the Green River',
                        'Red-rock canyon and reservoir country north of town; check conditions.',
                        'https://www.fs.usda.gov/',
                        'USDA Forest Service')]},
 'events': {'url': 'https://www.dinoland.com/',
            'button': 'See Dinosaurland',
            'cards': [('Summer', 'Warm and dry', 'Summer is the main season for the monument and river.'),
                      ('Fall', 'Cool and clear', 'Fall is quiet and bright.'),
                      ('Winter', 'Cold', 'Winter is cold; some visitor services reduce hours.')]},
 'itinerary': {'intro': 'A sample Vernal weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Dinosaurs',
                         [('Morning', 'Land at KVEL, fuel up, pick up a car.'),
                          ('Afternoon', 'Dinosaur National Monument.'),
                          ('Evening', 'Dinner at Antica Forma.')]),
                        ('SUNDAY',
                         'The field house and home',
                         [('Morning', 'Utah Field House of Natural History.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.7; check NOTAMs.'),
          ('Density altitude', 'The field sits above 5,200 ft.'),
          ('Cold weather', 'AirNav marks KVEL a cold temperature airport.'),
          ('Car needed', 'The monument is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Dinosaur fossils and canyon country · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
