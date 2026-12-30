"""Generate docs/georgetown-de/index.html: Georgetown, Milton & Delaware’s Inland Sussex (KGED).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, tour hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'georgetown-de',
 'name': 'Georgetown, Milton & Delaware’s Inland Sussex',
 'state': 'Delaware',
 'number': 488,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KGED',
 'nm': 394,
 'flight_time': '~2 hr 41 <small>min</small>',
 'style': 'Car needed',
 'place': 'Georgetown, Delaware',
 'description': 'Delaware’s quieter side: a walkable Milton Main Street, the Dogfish Head tree house, the Broadkill River and Prime Hook wildlife '
                'refuge, from a 5,500-ft runway with a diner on the airport.',
 'lede': 'Small-town Delaware with a diner on the field.',
 'intro': 'Georgetown is the seat of Sussex County, and the airport is two miles south-east of town. Milton, a short drive away, has a walkable Main '
          'Street, a brewery and the Broadkill River, and Prime Hook National Wildlife Refuge is nearby. Delaware Coastal (KGED) has a 5,500-ft '
          'runway and a restaurant, Arena’s at the Airport, on the field.',
 'pills': ['Outdoors', 'History', 'Dining'],
 'flight': {'title': 'A 5,500-ft runway with a deli and bar on the field.',
            'intro': 'KGED is at 53 ft with no control tower. Runway 4/22 is 5,500 x 150 ft, grooved asphalt, with a MALS on runway 4, and runway '
                     '10/28 is 3,109 x 75 ft. Fuel is 100LL and Jet A. Skyline Aviation, 302-855-2355, handles management and fuel. AirNav lists the '
                     'airport as attended 0800 to 1800, unattended Thanksgiving and Christmas Day. We did not verify fuel prices or fees.',
            'fbo': ['Skyline Aviation', 'Airport management and fuel, per AirNav', '302-855-2355', 'https://www.airnav.com/airport/KGED'],
            'notes': ['Attended 0800 to 1800 per AirNav; call ahead for after-hours fuel.',
                      'No tower; use CTAF.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or taxi; ask Skyline Aviation, and plan on a rental car or a ride. Milton is a short drive.'},
 'stay': {'title': 'Where to stay near Georgetown.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 5.0 stars',
                     'Mansion Farm Inn',
                     'A farm inn in Milton. Google lists it at 5.0 stars from about 192 reviews. 302-664-2540.',
                     'https://www.mansionfarminn.com/'),
                    ('Hotel · 4.6 stars',
                     'Hyatt House Lewes / Rehoboth Beach',
                     'Google lists it at 4.6 stars from about 334 reviews. 302-783-1000.',
                     'https://www.hyatt.com/'),
                    ('Suites · 4.5 stars',
                     'Home2 Suites by Hilton Lewes Rehoboth Beach',
                     'Google lists it at 4.5 stars from about 677 reviews. 302-200-7373.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.3 stars',
                     'Microtel Inn & Suites by Wyndham Georgetown',
                     'Google lists it at 4.3 stars from about 473 reviews. 302-396-9719.',
                     'https://www.wyndhamhotels.com/')]},
 'eat': {'title': 'A deli on the airport, a backyard patio and a diner.',
         'intro': 'These have the best Google ratings among Georgetown restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.5 stars',
                    'The Backyard',
                    'In Milton. Google lists it at 4.5 stars from about 970 reviews. 302-684-3440.',
                    'http://backyardmilton.com/'),
                   ('Italian · 4.5 stars',
                    'Bella Capri Restaurant & Grill',
                    'Google lists it at 4.5 stars from about 640 reviews. 302-855-0300.',
                    'https://bellacapride.com/'),
                   ('On the field · 4.4 stars',
                    'Arena’s at the Airport',
                    'A deli and bar at the airport. Google lists it at 4.4 stars from about 619 reviews. 302-856-3297.',
                    'http://www.arenasdeliandbar.com/'),
                   ('Diner · 4.4 stars', 'Harvest Diner', 'Google lists it at 4.4 stars from about 1,477 reviews. 302-856-3899.', None)]},
 'explore': {'title': 'A river town, a brewery and a wildlife refuge.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Milton Main Street',
                        'A walkable street of shops and cafés along the Broadkill River.',
                        'https://www.google.com/maps/search/?api=1&query=Union%20Street%20Milton%20Delaware',
                        'Map'),
                       ('Dogfish Head tree house',
                        'A sculpture tree house at the Milton brewery; check tours and hours.',
                        'https://www.google.com/maps/search/?api=1&query=Dogfish%20Head%20Brewery%20Milton%20Delaware',
                        'Map'),
                       ('Prime Hook National Wildlife Refuge',
                        'Marsh trails and bird watching; check refuge hours.',
                        'https://www.fws.gov/refuge/prime-hook',
                        'U.S. Fish & Wildlife'),
                       ('Rehoboth and Lewes',
                        'The beaches and shops are a drive away; see our Rehoboth Beach and Lewes guide.',
                        '/rehoboth-lewes/',
                        'Rehoboth guide')]},
 'events': {'url': 'https://www.visitdelaware.com/',
            'button': 'See Visit Delaware',
            'cards': [('Summer', 'Beach season', 'Roads and beaches are busy in summer.'),
                      ('Fall', 'Cooler weather', 'Fall is quiet and mild for the refuge and river.'),
                      ('Winter', 'Quiet season', 'Some places run reduced hours.')]},
 'itinerary': {'intro': 'A sample Georgetown weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Milton',
                         [('Morning', 'Fly in, breakfast at Arena’s, pick up a car.'),
                          ('Afternoon', 'Milton Main Street and the Dogfish Head tree house.'),
                          ('Evening', 'Dinner at The Backyard.')]),
                        ('SUNDAY',
                         'The refuge and home',
                         [('Morning', 'Prime Hook National Wildlife Refuge.'), ('Afternoon', 'Return, fuel up and fly home.')])]},
 'know': [('Car', 'A rental car or ride helps.'),
          ('Hours', 'Airport attended 0800 to 1800.'),
          ('No tower', 'Use CTAF.'),
          ('Beach', 'Rehoboth and Lewes are a drive away.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Small-town Delaware with a diner on the field · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
