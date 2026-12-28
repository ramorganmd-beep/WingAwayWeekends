"""Generate docs/danbury/index.html: Danbury & the Railway Museum (KDXR).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'danbury',
 'name': 'Danbury & the Railway Museum',
 'state': 'Connecticut',
 'number': 424,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KDXR',
 'nm': 529,
 'flight_time': '~3 hr 36 <small>min</small>',
 'style': 'Car needed',
 'place': 'Danbury, Connecticut',
 'description': 'A railway museum in a restored station, a military museum and Candlewood Lake country, from a towered airport with two FBOs.',
 'lede': 'Trains, a military museum and a lake.',
 'intro': 'Danbury is a western Connecticut city near Candlewood Lake, with the Danbury Railway Museum in the old station yard and the Military '
          'Museum of Southern New England. Danbury Municipal (KDXR) is a towered airport with a 4,421-ft runway and several FBOs, a short drive from '
          'the city.',
 'pills': ['History', 'Lake', 'Dining'],
 'flight': {'title': 'A towered field with a 4,421-ft runway and several FBOs.',
            'intro': 'KDXR has a control tower; the CTAF is 119.4, the ATIS is 127.75 and UNICOM is 122.95. Field elevation is about 457 ft. Runway '
                     '8/26 is 4,421 by 150 ft of grooved asphalt and runway 17/35 is 3,135 by 100 ft. AirNav lists 100LL and Jet A, major airframe '
                     'service and attendance 0700 to dusk. The FAA data was effective December 24, 2026.',
            'fbo': ['Business Aircraft Center, Westconn Aviation and Reliant Air',
                    'Several FBOs are listed; sources disagree on which sells which brand',
                    '203-748-7000 (Business Aircraft Center) · 203-826-7893 (Westconn)',
                    'https://www.airnav.com/airport/KDXR'],
            'notes': ['AirNav notes that aircraft on runway 35 are not visible from the tower on base leg until about a half mile on final, because '
                      'of terrain.',
                      'Birds and deer are on and near the airport, and field conditions are not monitored from 1630 to 0730 on weekdays and '
                      'weekends.',
                      'Call the FBOs about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Danbury is a short drive from the field. Ask an FBO about a courtesy car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Danbury.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hampton · 4.4 stars',
                     'Hampton Inn Danbury',
                     '81 Newtown Rd, 203-748-6677. Google lists it at 4.4 stars from about 891 reviews.',
                     None),
                    ('Boutique · 4.4 stars',
                     'Hotel Zero Degrees Danbury',
                     '15 Milestone Rd, 203-730-9200. Google lists it at 4.4 stars from about 885 reviews.',
                     'http://www.hotelzerodegrees.com/'),
                    ('Courtyard · 4.3 stars',
                     'Courtyard by Marriott Danbury',
                     '3 Eagle Rd, 203-730-2228. Google lists it at 4.3 stars from about 564 reviews.',
                     None),
                    ('Comfort · 4.3 stars',
                     'Comfort Inn & Suites Danbury-Bethel',
                     '80 Newtown Rd, 475-290-1927. Google lists it at 4.3 stars from about 226 reviews.',
                     None)]},
 'eat': {'title': 'Mexican, a bakery cafe and a grill.',
         'intro': 'These have the best Google ratings among Danbury restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.6 stars',
                    'Craft Kitchen + Bar',
                    '93 Mill Plain Rd, 475-237-4242. Google lists it at 4.6 stars from about 471 reviews.',
                    'http://craftdanbury.com/'),
                   ('Mexican · 4.6 stars',
                    'Puerto Vallarta Danbury',
                    '98 Newtown Rd, 203-826-3977. Google lists it at 4.6 stars from about 3,540 reviews.',
                    'http://puertovallartausa.com/'),
                   ('Bakery cafe · 4.6 stars',
                    'Mothership on Main',
                    '331 Main St, 203-456-6627. Google lists it at 4.6 stars from about 1,020 reviews.',
                    'http://mothershipbakeryandcafe.com/'),
                   ('Grill · 4.5 stars',
                    'Barbarie’s Black Angus Grill',
                    '5 Eagle Rd, 203-826-7406. Google lists it at 4.5 stars from about 2,190 reviews.',
                    'https://blackangusdanbury.com/')]},
 'explore': {'title': 'Two museums.',
             'intro': 'Hours conflict between sources, so check before you go.',
             'items': [('Danbury Railway Museum',
                        'At 120 White St, 203-778-8337. Its own site lists regular hours of Saturdays and Sundays, 10 a.m. to 4 p.m., while a local '
                        'directory lists other hours; confirm.',
                        'https://danburyrail.org/',
                        'Danbury Railway Museum'),
                       ('Military Museum of Southern New England',
                        'At 125 Park Ave near I-84 Exit 3. Listings differ on days and hours; confirm before you go.',
                        'https://www.adventuresaroundputnam.com/day-trips-outside-putnam/military-museum-of-southern-new-england/',
                        'Day-trip guide'),
                       ('Candlewood Lake',
                        'The state’s largest lake is a few miles north; we did not verify winter activities.',
                        'https://portal.ct.gov/',
                        'Connecticut')]},
 'events': {'url': 'https://danburyrail.org/',
            'button': 'See the railway museum',
            'cards': [('Weekends', 'Railway museum', 'Regular hours are weekends, per its site; confirm.'),
                      ('Summer', 'Lake season', 'Candlewood Lake is busiest in summer.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Danbury weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Rails and a grill',
                         [('Morning', 'Land at KDXR, fuel up, pick up a car.'),
                          ('Afternoon', 'The Danbury Railway Museum.'),
                          ('Evening', 'Dinner at Craft Kitchen + Bar.')]),
                        ('SUNDAY',
                         'A bakery breakfast and home',
                         [('Morning', 'Mothership on Main, then the Military Museum.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 127.75; when the tower is closed, use CTAF 119.4.'),
          ('Runway 35', 'The tower cannot see aircraft on base leg to runway 35.'),
          ('Unmonitored conditions', 'Field conditions are unmonitored overnight.'),
          ('Car needed', 'Attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Trains, a military museum and a lake · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
