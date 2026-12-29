"""Generate docs/frankfort-ky/index.html: Frankfort & the Bourbon Trail (KFFT).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from the airport’s own page.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'frankfort-ky',
 'name': 'Frankfort & the Bourbon Trail',
 'state': 'Kentucky',
 'number': 463,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KFFT',
 'nm': 397,
 'flight_time': '~2 hr 42 <small>min</small>',
 'style': 'Car needed',
 'place': 'Frankfort, Kentucky',
 'description': 'Kentucky’s small capital on the Kentucky River, with an old state capitol and a famous distillery, from a 5,506-ft runway one mile '
                'from town.',
 'lede': 'A small river capital and bourbon country.',
 'intro': 'Frankfort is Kentucky’s capital, a small river city with a historic downtown, an Old State Capitol and the Buffalo Trace Distillery, with '
          'more bourbon distilleries and horse country nearby. Capital City Airport (KFFT) is a non-towered field about a mile southwest of town '
          'with a 5,506-ft runway and a state-run FBO.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A 5,506-ft runway one mile from town, with a state-run FBO.',
            'intro': 'KFFT has no control tower; the CTAF and UNICOM are 122.8, with an ASOS on 119.275. Field elevation is about 813 ft. Runway '
                     '7/25 is 5,506 by 100 ft of asphalt with PAPI and REIL at both ends. AirNav lists 100LL and Jet A, major airframe service and '
                     'attendance Monday to Friday 0700 to 2000 and weekends 0900 to 1800. AirNav cautions about a helicopter facility a half mile '
                     'north of the runway 25 threshold and military helicopter traffic north of the runway, and notes deer and birds. The FAA data '
                     'was effective December 24, 2026.',
            'fbo': ['Capital City Airport FBO',
                    '90 Airport Rd; the airport lists 502-564-3714',
                    '502-564-3714',
                    'https://www.airnav.com/airport/KFFT'],
            'notes': ['AirNav cautions about a helicopter facility about a half mile north of the runway 25 threshold and military helicopter '
                      'traffic north of the runway; military helicopters use right base to runway 25.',
                      'Deer and birds are noted on and near the airport.',
                      'The airport lists after-hours service by call-out, with fees possible. Call about fuel prices, ramp fees and a courtesy car; '
                      'we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown is about a mile from the field. Ask the FBO about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Frankfort.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Home2 · 4.4 stars',
                     'Home2 Suites by Hilton Frankfort',
                     '105 Allen Way, Frankfort, 502-234-2450. Google lists it at 4.4 stars from about 599 reviews.',
                     None),
                    ('Fairfield · 4.3 stars',
                     'Fairfield by Marriott Inn & Suites Frankfort',
                     '40 Chenault Rd, Frankfort, 502-695-8881. Google lists it at 4.3 stars from about 580 reviews.',
                     None),
                    ('Castle · 4.5 stars',
                     'The Kentucky Castle',
                     '230 Pisgah Pike, Versailles, 859-256-0322. A drive from Frankfort; Google lists it at 4.5 stars from about 2,590 reviews.',
                     'https://www.thekentuckycastle.com/'),
                    ('Inn · 4.5 stars',
                     'The Woodford Inn',
                     '140 Park St, Versailles, 859-214-0450. A drive from Frankfort; Google lists it at 4.5 stars from about 294 reviews.',
                     'http://thewoodfordinn.com/')]},
 'eat': {'title': 'Local favorites and a food hub.',
         'intro': 'These have the best Google ratings among Frankfort restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Hot chicken · 4.8 stars',
                    'Dave’s Hot Chicken',
                    '2500 Vandalay Dr, Frankfort, 502-900-4008. Google lists it at 4.8 stars from about 181 reviews.',
                    None),
                   ('Pizza pub · 4.8 stars',
                    'Locals Food Hub & Pizza Pub',
                    '863 Wilkinson Blvd, Frankfort, 502-682-7332. Google lists it at 4.8 stars from about 1,160 reviews.',
                    'http://localsfoodhub.com/'),
                   ('Latin · 4.8 stars',
                    'Mami Monchita’s',
                    '610 Ridgeview Dr, Frankfort, 502-699-2380. Google lists it at 4.8 stars from about 850 reviews.',
                    'http://mamimonchitas.com/'),
                   ('Bistro · 4.7 stars',
                    'Limewater',
                    '900 Wilkinson Blvd, Frankfort, 502-234-2346. Google lists it at 4.7 stars from about 287 reviews.',
                    'http://limewaterbistro.com/')]},
 'explore': {'title': 'Bourbon, a capitol and a river town.',
             'intro': 'We did not verify tour reservations, hours or age rules, so check before you go.',
             'items': [('Buffalo Trace Distillery',
                        'A major bourbon distillery with tours; check the website for reservations and tasting rules.',
                        'https://www.buffalotracedistillery.com/',
                        'Buffalo Trace'),
                       ('Kentucky Old State Capitol',
                        'A historic capitol building in town; check hours.',
                        'https://history.ky.gov/',
                        'Kentucky Historical Society'),
                       ('Downtown Frankfort and the river',
                        'Walk the historic downtown beside the Kentucky River; we did not verify individual hours.',
                        'https://www.visitfrankfort.com/',
                        'Visit Frankfort')]},
 'events': {'url': 'https://www.visitfrankfort.com/',
            'button': 'See Visit Frankfort',
            'cards': [('Spring', 'Mild and green', 'Spring is mild; horse country is at its best.'),
                      ('Fall', 'Color and bourbon season', 'Fall is a popular bourbon-touring season.'),
                      ('Summer', 'Hot and humid', 'Summer is hot; afternoon storms are common.')]},
 'itinerary': {'intro': 'A sample Frankfort weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Bourbon and downtown',
                         [('Morning', 'Land at KFFT, fuel up, pick up a car.'),
                          ('Afternoon', 'A distillery tour.'),
                          ('Evening', 'Dinner at Limewater.')]),
                        ('SUNDAY', 'The old capitol and home', [('Morning', 'The Old State Capitol.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Helicopters', 'Military helicopters use right base to runway 25.'),
          ('Wildlife', 'Deer and birds are noted on and near the airport.'),
          ('Drinking', 'If you tour distilleries, plan a driver and your flight time accordingly.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A small river capital and bourbon country · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
