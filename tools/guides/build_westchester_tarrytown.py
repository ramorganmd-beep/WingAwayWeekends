"""Generate docs/westchester-tarrytown/index.html: Westchester & Tarrytown: Mansions, Sleepy Hollow & the Hudson (KHPN). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'westchester-tarrytown',
 'name': 'Westchester & Tarrytown: Mansions, Sleepy Hollow & the Hudson',
 'state': 'New York / New Jersey',
 'number': 531,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KHPN',
 'nm': 508,
 'flight_time': '~3 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Westchester County, New York',
 'description': 'Lyndhurst, Sleepy Hollow, Rockefeller State Park Preserve and the Hudson from Westchester County Airport (KHPN) in White Plains.',
 'lede': 'Hudson River mansions and Sleepy Hollow, north of the city.',
 'intro': 'Westchester County Airport (KHPN) is a towered airport about 3 miles northeast of White Plains, with a 6,549-foot runway and several '
          'FBOs. It is the easy way to reach the Hudson River towns of Tarrytown and Sleepy Hollow, Lyndhurst and the Rockefeller preserve, and '
          'Manhattan is a train or car ride away. The time shown is a great-circle estimate at 147 knots, about 508 nm.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A towered airport with three FBOs.',
            'intro': 'KHPN has runways 16/34 (6,549 x 150 ft) and 11/29 (4,451 x 150 ft) at about 439 ft elevation. Westchester Tower is 118.575 and '
                     'Ground 121.825, both listed 0600-2300, with New York Approach. Signature Aviation (914-682-7770), Atlantic Aviation '
                     '(914-761-3000) and Million Air White Plains (914-946-0100) are listed FBOs. AirNav lists a landing fee and noise abatement '
                     'procedures (contact airport management at 914-995-4861). We did not verify fees, crew cars or hours: call ahead.',
            'fbos': [['Atlantic Aviation', 'Listed on AirNav', '914-761-3000', 'https://www.airnav.com/airport/KHPN'],
                     ['Million Air White Plains', 'Listed on AirNav', '914-946-0100', 'https://www.airnav.com/airport/KHPN'],
                     ['Signature Aviation (East)', 'Listed on AirNav', '914-682-7770', 'https://www.airnav.com/airport/KHPN']],
            'notes': ['Landing fee: AirNav says yes.',
                      'Tower hours are listed 0600-2300: confirm them for a late arrival.',
                      'The airport sits under New York Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 3 miles northeast of White Plains. Tarrytown and Sleepy Hollow are a drive west toward the Hudson, '
                      'and Metro-North serves both White Plains and Tarrytown (we did not verify schedules or how to reach a station from the '
                      'airport). We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Westchester.',
          'intro': 'White Plains has the most hotels, and Tarrytown is closer to the sights. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.5 stars',
                     'Cambria Hotel White Plains - Downtown',
                     '250 Main St, White Plains. Google lists it at 4.5 stars from about 742 reviews. 914-607-8874.',
                     'https://www.choicehotels.com/new-york/white-plains/cambria-hotels/ny547'),
                    ('Suites · 4.4 stars',
                     'SpringHill Suites by Marriott Tuckahoe Westchester County',
                     '109 Marbledale Rd, Tuckahoe. Google lists it at 4.4 stars from about 558 reviews. 914-984-9010.',
                     'https://www.marriott.com/en-us/hotels/lgash-springhill-suites-tuckahoe-westchester-county/overview/'),
                    ('Tarrytown · 4.2 stars',
                     'Westchester Marriott',
                     '670 White Plains Rd, Tarrytown. Google lists it at 4.2 stars from about 2,350 reviews. 914-631-2200.',
                     'https://www.marriott.com/en-us/hotels/nycwe-westchester-marriott/overview/'),
                    ('Downtown · 4.2 stars',
                     'Sonesta White Plains Downtown',
                     '66 Hale Ave, White Plains. Google lists it at 4.2 stars from about 2,600 reviews. 914-682-0050.',
                     'https://www.sonesta.com/sonesta-hotels-resorts/ny/white-plains/sonesta-white-plains-downtown')]},
 'eat': {'title': 'Dumplings, Tarrytown bistros and a riverside tavern.',
         'intro': 'Restaurants with the best Google ratings in White Plains and Tarrytown. These have the best Google ratings among restaurants with '
                  'a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Dumplings · 4.9 stars',
                    'Nan Xiang Soup Dumplings - White Plains',
                    '27 Mamaroneck Ave, White Plains. Google lists it at 4.9 stars from about 1,989 reviews. 914-252-6666.',
                    'https://nanxiangxiaolongbao.com/'),
                   ('Bistro · 4.8 stars',
                    'Bistro12',
                    '12 Main St, Tarrytown. Google lists it at 4.8 stars from about 351 reviews. 914-909-2770.',
                    'http://www.bistro12.net/'),
                   ('American · 4.7 stars',
                    'Red Horse by David Burke',
                    '221 Main St, White Plains. Google lists it at 4.7 stars from about 1,663 reviews. 914-467-5713.',
                    'http://www.redhorsebydb.com/restaurant-white-plains/'),
                   ('Tavern · 4.6 stars',
                    'Bridge View Tavern',
                    '226 Beekman Ave, Sleepy Hollow. Google lists it at 4.6 stars from about 2,613 reviews. 914-332-0078.',
                    'http://www.bridgeviewtavern.com/')]},
 'explore': {'title': 'A mansion, Sleepy Hollow and a big preserve.',
             'intro': 'We did not verify hours, tours or seasonal schedules, so check before you go.',
             'items': [('Lyndhurst Mansion & Gardens',
                        '635 S Broadway, Tarrytown; Google lists it at 4.7 stars from about 2,107 reviews.',
                        'https://www.lyndhurst.org/',
                        'Lyndhurst'),
                       ('Old Dutch Church of Sleepy Hollow',
                        '430 Broadway, Sleepy Hollow; Google lists it at 4.7 stars from about 444 reviews.',
                        'http://visitsleepyhollow.com/historic-sites/old-dutch-church/',
                        'Old Dutch Church'),
                       ('Rockefeller State Park Preserve',
                        '125 Phelps Way, Pleasantville; Google lists it at 4.8 stars from about 2,549 reviews.',
                        'https://parks.ny.gov/visit/state-parks/rockefeller-state-park-preserve',
                        'Rockefeller State Park Preserve'),
                       ('Tarrytown Music Hall',
                        '13 Main St, Tarrytown; Google lists it at 4.6 stars from about 1,183 reviews. Check the calendar for shows.',
                        'http://www.tarrytownmusichall.org/',
                        'Tarrytown Music Hall')]},
 'events': {'url': 'http://www.tarrytownmusichall.org/',
            'button': 'See Tarrytown Music Hall shows',
            'cards': [('October', 'Sleepy Hollow season', 'The Sleepy Hollow area is popular in the fall; events and crowds not verified.'),
                      ('Year round', 'Music Hall', 'Check the calendar for shows.'),
                      ('Spring and fall', 'Preserve trails', 'Comfortable months for walking; not verified.')]},
 'itinerary': {'intro': 'A sample Westchester weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Tarrytown',
                         [('Morning', 'Fly in to KHPN and tour Lyndhurst.'),
                          ('Afternoon', 'Sleepy Hollow and the Old Dutch Church.'),
                          ('Evening', 'Dinner at Bistro12 in Tarrytown.')]),
                        ('SUNDAY',
                         'The preserve',
                         [('Morning', 'Walk at Rockefeller State Park Preserve.'),
                          ('Afternoon', 'Lunch in White Plains, then back to KHPN before you fly home.')])]},
 'know': [('Airport', 'KHPN is towered (listed 0600-2300) with a 6,549-ft runway.'),
          ('Car', 'Car needed; Metro-North serves Tarrytown (not verified).'),
          ('Other guides', 'See New York City, Long Island and the Hudson Valley.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mansions and Sleepy Hollow · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
