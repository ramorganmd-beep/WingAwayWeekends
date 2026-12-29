"""Generate docs/livingston-mt/index.html: Livingston & the Yellowstone Gateway (KLVM).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'livingston-mt',
 'name': 'Livingston & the Yellowstone Gateway',
 'state': 'Montana',
 'number': 451,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KLVM',
 'nm': 1611,
 'flight_time': '~10 hr 58 <small>min</small>',
 'style': 'Car needed',
 'place': 'Livingston, Montana',
 'description': 'A railroad town on the Yellowstone River, with a historic main street and the north approach toward Yellowstone, from a 5,701-ft '
                'runway and an FBO with 24-hour self-serve fuel.',
 'lede': 'A historic railroad town on the Yellowstone River.',
 'intro': 'Livingston is a small railroad town on the Yellowstone River, known for its brick main street, galleries, restaurants and fly fishing, '
          'with the Paradise Valley road leading south toward Yellowstone. Mission Field (KLVM) is a non-towered field east of town with a 5,701-ft '
          'paved runway, two turf runways and Yellowstone Air Service as the FBO.',
 'pills': ['Dining', 'History', 'Outdoors'],
 'flight': {'title': 'A 5,701-ft paved runway with 24-hour self-serve fuel.',
            'intro': 'KLVM has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 135.275. Field elevation is about 4,659 ft. Runway '
                     '4/22 is 5,701 by 75 ft of asphalt; the two other runways are turf. AirNav lists 100LL and Jet A, attendance from 0800 to 1700, '
                     'and fuel on weekends and after hours by calling 406-222-6504. Directories list a 24-hour self-serve credit card terminal. The '
                     'FAA data was effective December 24, 2026.',
            'fbo': ['Yellowstone Air Service',
                    '82 Airport Rd, per airport directories',
                    '406-222-6504',
                    'https://www.airnav.com/airport/KLVM/YELLOWSTONE_AIR_SVC'],
            'notes': ['AirNav notes a mountain about one mile from runway 31 and wildlife on and near the airport; agricultural operations April to '
                      'September.',
                      'AirNav notes a cold temperature airport; apply the altitude correction on instrument approaches.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Town is a short drive from the field. We did not confirm a courtesy car, so plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Livingston.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Home2 · 4.7 stars',
                     'Home2 Suites by Hilton Livingston Yellowstone',
                     '1625 W Park St, 406-222-4648. Google lists it at 4.7 stars from about 160 reviews.',
                     None),
                    ('Inn · 4.6 stars',
                     'Yellowstone River Inn & Suites',
                     '114 Loves Ln, 406-222-4400. Google lists it at 4.6 stars from about 438 reviews.',
                     'http://yrsinn.com/'),
                    ('Inn · 4.5 stars',
                     'Livingston Inn',
                     '5 Rogers Ln, 406-717-4644. Google lists it at 4.5 stars from about 393 reviews.',
                     'http://thelivingstoninn.com/'),
                    ('Historic · 4.5 stars',
                     'The Historic Murray Hotel',
                     '201 W Park St, 406-222-1350. Google lists it at 4.5 stars from about 479 reviews.',
                     'http://www.murrayblock.com/')]},
 'eat': {'title': 'Main Street dining and a brewery.',
         'intro': 'These have the best Google ratings among Livingston restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Italian · 4.8 stars',
                    'Campione',
                    '101 N Main St, 406-333-2427. Google lists it at 4.8 stars from about 411 reviews.',
                    'http://www.eatcampione.com/'),
                   ('Brewery · 4.7 stars',
                    'Katabatic Brewing Company',
                    '117 W Park St. Google lists it at 4.7 stars from about 275 reviews.',
                    'http://www.katabaticbrewing.com/'),
                   ('Mexican · 4.7 stars',
                    'Los Pinos Mexican Restaurant',
                    '102 Rogers Ln, 406-946-1286. Google lists it at 4.7 stars from about 836 reviews.',
                    None),
                   ('Pizza · 4.6 stars',
                    'Engine Room Deep Dish Pizza',
                    '102 N 2nd St, 406-595-8202. Google lists it at 4.6 stars from about 249 reviews.',
                    'http://engineroompizza.com/')]},
 'explore': {'title': 'A brick main street and a river valley.',
             'intro': 'We did not verify hours, road conditions or park access, so check before you go.',
             'items': [('Historic downtown',
                        'Brick storefronts, galleries and a restored railroad depot area; we did not verify individual hours.',
                        'https://www.visitlivingstonmontana.com/',
                        'Visit Livingston'),
                       ('Yellowstone River',
                        'Fly fishing and river views are a draw; check conditions and any regulations.',
                        'https://www.visitlivingstonmontana.com/',
                        'Visit Livingston'),
                       ('Paradise Valley and Yellowstone',
                        'The valley road runs south toward Yellowstone National Park; check road and park conditions.',
                        'https://www.nps.gov/yell/',
                        'NPS')]},
 'events': {'url': 'https://www.visitlivingstonmontana.com/',
            'button': 'See Livingston',
            'cards': [('Summer', 'Fishing and the park', 'Summer is the main season for the river and Yellowstone.'),
                      ('Fall', 'Cool and quiet', 'Fall brings color and fewer visitors.'),
                      ('Winter', 'Cold and wind', 'Winter is cold and Livingston is known for wind; check forecasts.')]},
 'itinerary': {'intro': 'A sample Livingston weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Main Street',
                         [('Morning', 'Land at KLVM, fuel up, get into town.'),
                          ('Afternoon', 'Walk Main Street and the river.'),
                          ('Evening', 'Dinner at Campione.')]),
                        ('SUNDAY', 'The valley and home', [('Morning', 'A drive into Paradise Valley.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Wind', 'Livingston is windy; check winds and gusts.'),
          ('Terrain', 'A mountain sits about a mile from runway 31.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A historic railroad town on the Yellowstone River · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
