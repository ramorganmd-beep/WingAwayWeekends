"""Generate docs/hot-springs-sd/index.html: Hot Springs, the Mammoth Site & Wind Cave (KHSR).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); airport line from AirNav and airport directories; Mammoth Site winter hours and prices from its site. Hotel and restaurant ratings come from Google Places listings (Dec 2026). Not verified, so left out: Wind Cave tour times, Evans Plunge hours, courtesy cars, restaurant hours. Fuel: AirNav lists 100LL only (no Jet A).
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hot-springs-sd',
 'name': 'Hot Springs, the Mammoth Site & Wind Cave',
 'state': 'South Dakota',
 'number': 413,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KHSR',
 'nm': 1281,
 'flight_time': '~8 hr 43 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hot Springs, South Dakota',
 'description': 'A sandstone-built spa town in the southern Black Hills with an Ice Age mammoth dig site and Wind Cave nearby, from a small field '
                'with a 4,506-ft runway and 100LL only.',
 'lede': 'A sandstone spa town and an Ice Age dig.',
 'intro': 'Hot Springs sits in the southern Black Hills, about 1,281 nm from Myrtle Beach, a long two-leg trip. Hot Springs Municipal (KHSR) is a '
          'small non-towered field with a 4,506-ft runway and 100LL only. The Mammoth Site, a working Ice Age dig, is in town, and Wind Cave '
          'National Park is a drive away.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A small field at 3,150 ft with 100LL only.',
            'intro': 'KHSR has no control tower; the CTAF and UNICOM are 122.8 (automated UNICOM), with an AWOS-3PT on 118.575. Field elevation is '
                     'about 3,150 ft. Runway 1/19 is 4,506 by 100 ft of asphalt and runway 6/24 is a 3,926-ft turf strip. AirNav lists 100LL only, '
                     'available 24 hours with a credit card, and attendance 0800 to 1700 Monday to Friday. The FAA data was effective December 24, '
                     '2026. Check density altitude on a warm day.',
            'fbo': ['Hot Springs Municipal Airport',
                    'Airport line; self-serve 100LL, per AirNav and airport directories',
                    '605-745-3555',
                    'https://www.airnav.com/airport/KHSR'],
            'notes': ['AirNav notes birds and glider operations on and near the field, and a high volume of aircraft near Mount Rushmore and Crazy '
                      'Horse.',
                      'There is a ground communications outlet on 121.725 for clearance and flight service.',
                      'Fuel prices and operator vary between listings; call to confirm. Jet A is not listed.'],
            'around_title': 'You will want a car.',
            'around': 'The town is a short drive from the field and Wind Cave and the Mammoth Site are each a drive. We did not confirm a courtesy '
                      'car, so plan on a rental car or a ride share.'},
 'stay': {'title': 'Small inns in town.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Local · 4.6 stars',
                     'Hot Springs Hills Inn',
                     '640 S 6th St, 605-745-3130. Google lists it at 4.6 stars from about 336 reviews.',
                     'https://hotspringshillsinn.com/'),
                    ('Lodge · 4.1 stars',
                     'Springs Lodge & Cafe',
                     '602 Sulphur Springs St, 605-745-4292. Google lists it at 4.1 stars from about 503 reviews.',
                     'https://www.springslodgeandcafe.com/'),
                    ('Wyndham · 4.1 stars',
                     'Super 8 by Wyndham Hot Springs',
                     '800 Mammoth St, 605-745-3888. Google lists it at 4.1 stars from about 632 reviews.',
                     None),
                    ('Resort · 4.1 stars',
                     'Red Rock River Resort',
                     '603 N River St, 605-745-4400. Google lists it at 4.1 stars from about 197 reviews.',
                     'http://www.redrockriverresort.com/')]},
 'eat': {'title': 'A creamery, a general store and a cafe.',
         'intro': 'These have the best Google ratings among Hot Springs restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Cafe · 4.8 stars',
                    'Springs Lodge & Cafe (cafe)',
                    '602 Sulphur Springs St, 605-745-5553. Google lists it at 4.8 stars from about 276 reviews.',
                    'https://www.springscoffeesd.com/'),
                   ('Restaurant · 4.8 stars',
                    '309 General Restaurant & Bar',
                    '309 N River St. Google lists it at 4.8 stars from about 223 reviews.',
                    'http://www.309general.com/'),
                   ('Creamery · 4.6 stars',
                    'Two Cows Creamery and Bistro',
                    '237 N River St, 605-745-3838. Google lists it at 4.6 stars from about 606 reviews.',
                    'http://twocowsbistro.com/'),
                   ('Bar and grill · 4.5 stars',
                    'Whiskey River',
                    '445 N River St, 605-745-2739. Google lists it at 4.5 stars from about 290 reviews.',
                    'https://www.whiskeyriverhs.com/')]},
 'explore': {'title': 'The Mammoth Site and Wind Cave.',
             'intro': 'Hours and prices are from the sites as reported in December 2026; confirm before you go.',
             'items': [('The Mammoth Site',
                        'A working Ice Age dig in town. Its site lists winter hours of 9:00 a.m. to 3:30 p.m. from November 1 to February 28, open '
                        'year round, with admission listed at $15 for ages 13 to 59, $14 for 60 and over, $13 for ages 4 to 12, and free for 3 and '
                        'under. Winter reservations usually are not needed.',
                        'https://mammothsite.org/visit/',
                        'Mammoth Site'),
                       ('Wind Cave National Park',
                        'A national park of caves and prairie; cave tour times change with the season and the park notes winter storms can close '
                        'roads, so check its hours page before you go.',
                        'https://www.nps.gov/wica/planyourvisit/hours.htm',
                        'Wind Cave hours'),
                       ('Downtown Hot Springs',
                        'River Street has the creamery, 309 General and Whiskey River; the town is known for its mineral springs and sandstone '
                        'buildings, and we did not verify other attractions or spa hours.',
                        'https://hotsprings-sd.com/',
                        'Hot Springs')]},
 'events': {'url': 'https://hotsprings-sd.com/',
            'button': 'See Hot Springs events',
            'cards': [('Winter', 'Shorter hours', 'The Mammoth Site closes at 3:30; Wind Cave tours are seasonal.'),
                      ('Summer', 'Peak season', 'Book lodging and Mammoth Site tickets early.'),
                      ('Year round', 'Cold and wind', 'Check the forecast; Black Hills weather changes fast.')]},
 'itinerary': {'intro': 'A sample Hot Springs weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The dig and downtown',
                         [('Morning', 'Land at KHSR, self-serve 100LL, pick up a car.'),
                          ('Afternoon', 'The Mammoth Site.'),
                          ('Evening', 'Dinner at Two Cows Creamery and Bistro.')]),
                        ('SUNDAY',
                         'Wind Cave and home',
                         [('Morning', 'Wind Cave National Park, if tours are running.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('100LL only', 'No Jet A is listed; confirm fuel.'),
          ('Short runway', '4,506 ft at 3,150 ft elevation; check density altitude.'),
          ('Busy airspace', 'AirNav notes heavy traffic near Mount Rushmore.'),
          ('Car needed', 'Attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Black Hills spa town · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
