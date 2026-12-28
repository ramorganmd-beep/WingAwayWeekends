"""Generate docs/port-clinton/index.html: Port Clinton & the Lake Erie Shore (KPCW).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); airport phone from directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'port-clinton',
 'name': 'Port Clinton & the Lake Erie Shore',
 'state': 'Ohio',
 'number': 439,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KPCW',
 'nm': 506,
 'flight_time': '~3 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Port Clinton, Ohio',
 'description': 'A Lake Erie harbor town with an aviation museum on the airport, ferries to the islands and seafood on the water, from a 5,646-ft '
                'field with customs on request.',
 'lede': 'A Lake Erie harbor town and an airport diner.',
 'intro': 'Port Clinton is a Lake Erie harbor town on Ohio’s north coast, with ferries to the Lake Erie islands, seafood restaurants and the Liberty '
          'Aviation Museum on the airport, where the Tin Goose Diner serves meals. Erie-Ottawa International (KPCW) is a non-towered field with a '
          '5,646-ft runway and customs available on request.',
 'pills': ['Aviation museums', 'Dining', 'Beach'],
 'flight': {'title': 'A 5,646-ft runway, an aviation museum on the field and customs on request.',
            'intro': 'KPCW has no control tower; the CTAF and UNICOM are 122.8, with an AWOS-3 on 118.775. Field elevation is about 590 ft. Runway '
                     '9/27 is 5,646 by 100 ft of grooved asphalt with PAPIs, and runway 18/36 is 4,002 by 75 ft. AirNav lists 100LL and Jet A+, '
                     'major airframe service and attendance from 0700 to 1800. Taxiway A is closed to aircraft with a wingspan over 49 ft. The FAA '
                     'data was effective December 24, 2026.',
            'fbo': ['Erie-Ottawa International Airport',
                    'The airport authority; the airport phone is listed at 419-734-6297',
                    '419-734-6297',
                    'https://www.airnav.com/airport/KPCW'],
            'notes': ['AirNav says customs is available 24 hours, seven days a week, with a request at least two hours before arrival; the local '
                      'office is listed at 419-732-4446.',
                      'For a clearance, contact Cleveland Approach at 216-352-2323.',
                      'Occasional deer, birds and other wildlife are on and near the airport. Call about fuel prices and ramp fees; we did not '
                      'verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Port Clinton is a short drive from the field. We did not confirm a courtesy car, so plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Port Clinton.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Motel · 4.3 stars',
                     'White Caps Motel and RV Park',
                     '2186 W Lakeshore Dr, 419-734-3816. Google lists it at 4.3 stars from about 220 reviews.',
                     'http://thewhitecapsmotel.com/'),
                    ('Fairfield · 4.2 stars',
                     'Fairfield by Marriott Inn & Suites Port Clinton Waterfront',
                     '1811 E Perry St, 419-732-0007. Google lists it at 4.2 stars from about 512 reviews.',
                     None),
                    ('Holiday Inn Express · 4.2 stars',
                     'Holiday Inn Express & Suites Port Clinton-Catawba Island',
                     '50 NE Catawba Rd, 419-732-7322. Google lists it at 4.2 stars from about 755 reviews.',
                     None),
                    ('Historic hotel · 4.1 stars',
                     'The Island House Hotel',
                     '102 Madison St, 419-734-0100. Google lists it at 4.1 stars from about 393 reviews.',
                     'http://www.islandhousehotel.net/')]},
 'eat': {'title': 'Lake views, seafood and a diner in a museum.',
         'intro': 'These have the best Google ratings among Port Clinton restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Bistro · 4.8 stars',
                    'Bistro 163',
                    '1848 E Perry St #10, 419-734-9887. Google lists it at 4.8 stars from about 208 reviews.',
                    'http://www.bistro163.org/'),
                   ('Lakefront · 4.7 stars',
                    'Red’s Lakehouse',
                    '9268 E Bayshore Rd, Marblehead, 419-702-7047. Google lists it at 4.7 stars from about 1,080 reviews.',
                    'https://www.redslakehouse.com/'),
                   ('Seafood · 4.6 stars',
                    'Jolly Rogers Seafood House',
                    '1715 E Perry St, 419-732-3382. Google lists it at 4.6 stars from about 5,810 reviews.',
                    None),
                   ('Diner · 4.6 stars',
                    'Tin Goose Diner',
                    'Inside the Liberty Aviation Museum, 419-732-0236. Google lists it at 4.6 stars from about 1,470 reviews.',
                    'http://www.tingoosediner.com/')]},
 'explore': {'title': 'A museum, a lighthouse and the islands.',
             'intro': 'We did not verify hours or ferry schedules, so check before you go.',
             'items': [('Liberty Aviation Museum',
                        'An aviation museum on the airport; check its hours and what is on display.',
                        'https://libertyaviationmuseum.org/',
                        'Liberty Aviation Museum'),
                       ('Lake Erie islands',
                        'Ferries and flights reach the islands from the Port Clinton area; we did not verify schedules.',
                        'https://shoresandislands.com/',
                        'Shores & Islands Ohio'),
                       ('Marblehead Lighthouse',
                        'A historic lighthouse on the peninsula east of town; we did not verify its hours.',
                        'https://shoresandislands.com/',
                        'Shores & Islands Ohio')]},
 'events': {'url': 'https://shoresandislands.com/',
            'button': 'See Shores & Islands',
            'cards': [('Summer', 'Island season', 'Ferries and restaurants are busiest from late spring to early fall.'),
                      ('Fall', 'Quieter shore', 'Many seasonal places reduce hours.'),
                      ('Winter', 'Off season', 'Many seasonal places close.')]},
 'itinerary': {'intro': 'A sample Port Clinton weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The museum and the harbor',
                         [('Morning', 'Land at KPCW, tour the Liberty Aviation Museum, lunch at the Tin Goose Diner.'),
                          ('Afternoon', 'Walk the harbor.'),
                          ('Evening', 'Dinner at Red’s Lakehouse.')]),
                        ('SUNDAY', 'The lake and home', [('Morning', 'Marblehead Lighthouse.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Customs', 'Customs is available on request; ask at least two hours before you arrive.'),
          ('Taxiway A', 'Taxiway A is closed to aircraft with a wingspan over 49 ft.'),
          ('Car needed', 'Town is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A Lake Erie harbor town and an airport diner · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
