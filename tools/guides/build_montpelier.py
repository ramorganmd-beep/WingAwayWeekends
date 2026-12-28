"""Generate docs/montpelier/index.html: Montpelier & the State House (KMPV).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Vermont Flying Service phone from the Vermont Agency of Transportation airport page; State House hours from the legislature and Friends of the State House sites (they differ on weekends). Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, courtesy cars, Morse Farm hours, granite-quarry tours, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'montpelier',
 'name': 'Montpelier & the State House',
 'state': 'Vermont',
 'number': 414,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMPV',
 'nm': 698,
 'flight_time': '~4 hr 45 <small>min</small>',
 'style': 'Car needed',
 'place': 'Montpelier, Vermont',
 'description': 'The smallest state capital in the country, with a gold-domed State House, maple sugarworks and a granite town next door, from a '
                'state airport with a 5,000-ft runway and Vermont Flying Service.',
 'lede': 'A small capital with a gold dome and good food.',
 'intro': 'Montpelier is Vermont’s capital, a walkable town on the Winooski River in the middle of the state. Edward F. Knapp State Airport (KMPV) '
          'is a non-towered field with a 5,000-ft runway and an approach lighting system on runway 17, and Vermont Flying Service is on the field. '
          'The gold-domed State House is open for self-guided visits, and the town is known for its independent restaurants.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A state airport with a 5,000-ft runway and an FBO.',
            'intro': 'KMPV has no control tower; the CTAF and UNICOM are 122.8, with an ASOS on 132.675. Field elevation is about 1,166 ft. Runway '
                     '17/35 is 5,000 by 100 ft of asphalt with a MALSR on runway 17, and runway 5/23 is 3,001 by 75 ft. AirNav lists 100LL and Jet '
                     'A+, attendance 0800 to 1700, and major airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Vermont Flying Service',
                    'Fuel and services, per the Vermont Agency of Transportation',
                    '802-223-2221',
                    'https://www.airnav.com/airport/KMPV'],
            'notes': ['AirNav notes that field conditions are not monitored when the airport is unattended, and that this is a cold-temperature '
                      'airport that needs an altitude correction at or below −8°C.',
                      'For a clearance, AirNav lists Boston Center at 603-879-6859.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Montpelier is a short drive from the field. Ask Vermont Flying Service about a courtesy car, or plan on a rental car '
                      'or a ride share.'},
 'stay': {'title': 'A chain hotel, an inn in town and a country inn nearby.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability. The top-rated inn is in '
                   'Waterbury, a short drive north.',
          'cards': [('Inn · 4.8 stars',
                     'Old Stagecoach Inn',
                     '18 N Main St, Waterbury, 802-244-5056. Google lists it at 4.8 stars from about 334 reviews.',
                     'https://oldstagecoach.com/'),
                    ('Choice · 4.5 stars',
                     'Comfort Inn & Suites Montpelier-Berlin',
                     '213 Paine Turnpike N, Montpelier, 802-229-2222. Google lists it at 4.5 stars from about 672 reviews.',
                     None),
                    ('Hilton · 4.3 stars',
                     'Capitol Plaza Hotel Montpelier, Tapestry Collection by Hilton',
                     '100 State St, Montpelier, 802-223-5252. Google lists it at 4.3 stars from about 798 reviews.',
                     None),
                    ('Inn · 4.2 stars',
                     'The Inn at Montpelier',
                     '147 Main St, Montpelier, 802-223-2727. Google lists it at 4.2 stars from about 343 reviews.',
                     'http://www.innatmontpelier.com/')]},
 'eat': {'title': 'Thai, Indian, a vegetarian cafe and Italian.',
         'intro': 'These have the best Google ratings among Montpelier restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Thai · 4.9 stars',
                    'Wilaiwan’s Kitchen',
                    '34 State St, 802-613-3587. Google lists it at 4.9 stars from about 245 reviews.',
                    'https://wilaiwanskitchen.com/'),
                   ('Indian · 4.9 stars',
                    'Curry Leaf',
                    '28 Main St, 802-613-3109. Google lists it at 4.9 stars from about 563 reviews.',
                    'http://www.curryleafvermont.com/'),
                   ('Cafe · 4.8 stars',
                    'Café Dodo’s',
                    '8 Putnam St, 802-223-1538. Google lists it at 4.8 stars from about 394 reviews.',
                    'https://www.cafedodos.com/'),
                   ('Italian · 4.6 stars',
                    'Sarducci’s Restaurant and Bar',
                    '3 Main St, 802-223-0229. Google lists it at 4.6 stars from about 1,830 reviews.',
                    'http://www.sarduccis.com/')]},
 'explore': {'title': 'The State House and a sugarworks.',
             'intro': 'Hours at the State House differ between sources, so check before you go. We did not verify other attractions.',
             'items': [('Vermont State House',
                        'The Friends of the State House list it open to the public Monday to Friday, 8 a.m. to 4 p.m., for self-guided visits; the '
                        'legislature says self-guided tours are available all year and guided tours for walk-ins are typically late July through '
                        'October. Visiting is free, with a $3 donation encouraged. Sources disagree about weekends, so confirm.',
                        'https://statehouse.vermont.gov/tours',
                        'State House tours'),
                       ('Morse Farm Maple Sugarworks',
                        'A maple sugarworks at 1168 County Rd, 802-223-2740, rated 4.8 stars from about 820 Google reviews. We did not verify its '
                        'hours or tours.',
                        'http://www.morsefarm.com/',
                        'Morse Farm'),
                       ('Barre and the granite quarries',
                        'Barre, a short distance away, is known for its granite; we did not verify any quarry tours or hours.',
                        'https://www.visitmontpelier.com/',
                        'Visit Montpelier')]},
 'events': {'url': 'https://www.visitmontpelier.com/',
            'button': 'See Montpelier events',
            'cards': [('Late winter', 'Sugaring season', 'Maple sugaring typically runs in late winter and early spring; check Morse Farm.'),
                      ('January to spring', 'Legislative session', 'The State House is busiest while the legislature meets.'),
                      ('Early fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Montpelier weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The State House and dinner',
                         [('Morning', 'Land at KMPV, fuel at Vermont Flying Service, pick up a car.'),
                          ('Afternoon', 'The State House, then a walk downtown.'),
                          ('Evening', 'Dinner at Curry Leaf or Wilaiwan’s Kitchen.')]),
                        ('SUNDAY',
                         'A sugarworks and home',
                         [('Morning', 'Breakfast at Café Dodo’s, then Morse Farm.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Cold-temperature airport', 'An altitude correction applies at or below −8°C.'),
          ('Unattended field', 'Conditions are not monitored when the airport is unattended.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A small capital · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
