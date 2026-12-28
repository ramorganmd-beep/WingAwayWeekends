"""Generate docs/sussex-nj/index.html: Sussex County & High Point (KFWN).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from FAA owner records and directories; High Point details from NJ state sources. The airfield has no confirmed staffed FBO.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'sussex-nj',
 'name': 'Sussex County & High Point',
 'state': 'New Jersey',
 'number': 421,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KFWN',
 'nm': 496,
 'flight_time': '~3 hr 22 <small>min</small>',
 'style': 'Car needed',
 'place': 'Sussex, New Jersey',
 'description': 'Hill country in New Jersey’s northwest corner with the state’s highest point and farm country, from a small '
                'non-towered airport with self-serve fuel.',
 'lede': 'Hill country and the high point of New Jersey.',
 'intro': 'Sussex is the quiet northwest corner of New Jersey, with farms, ridgelines and High Point State Park, the highest point in the state. '
          'Sussex Airport (KFWN) is a non-towered field with a 3,506-ft runway and self-serve fuel. This is a small airfield, so the weekend is '
          'built around the country around it.',
 'pills': ['Outdoors', 'Scenic views', 'Dining'],
 'flight': {'title': 'A small field with a 3,506-ft runway and self-serve fuel.',
            'intro': 'KFWN has no control tower; the CTAF and UNICOM are 122.7, with an ASOS on 118.525. Field elevation is about 422 ft. The only '
                     'runway is 3/21, 3,506 by 75 ft of asphalt. AirNav lists 100LL and Jet A with self-service, attendance 0830 to 1700 and no '
                     'airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Sussex Aviation, LLC',
                    'The FAA lists this owner; contact details vary by source',
                    '973-702-1640',
                    'https://www.airnav.com/airport/KFWN'],
            'notes': ['AirNav notes a parachute drop zone on the southwest side of the runway, a non-standard taxiway width, aircraft operations on '
                      'blacktop only, and no touch-and-go or pattern work allowed.',
                      'AirNav also notes deer and birds on and near the airport.',
                      'Sources list several different phone numbers for the field; we could not confirm which is current, so call ahead for services '
                      'and fuel.'],
            'around_title': 'You will want a car.',
            'around': 'The attractions are a drive from the field, and we did not confirm a courtesy car or rental at the airport. Plan on a ride '
                      'share or arranging a car in advance.'},
 'stay': {'title': 'Where to stay near Sussex.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Lodge · 5.0 stars',
                     'Fox & Bear Lodge',
                     '967 McAfee Glenwood Rd, Glenwood, 201-632-3748. Google lists it at 5.0 stars from about 256 reviews.',
                     'https://www.foxandbearlodge.com/'),
                    ('Motel · 4.6 stars',
                     'High Point Mountain Motel',
                     '1328 NJ-23, Wantage, 973-234-8171. Google lists it at 4.6 stars from about 157 reviews.',
                     'http://www.highpoint-mountainmotel.com/'),
                    ('Holiday Inn Express · 4.5 stars',
                     'Holiday Inn Express & Suites Newton Sparta',
                     '8 N Park Dr, Newton, 973-940-8888. Google lists it at 4.5 stars from about 671 reviews.',
                     None),
                    ('Motel · 4.4 stars',
                     'Sussex Motel',
                     '187 NJ-23, Wantage, 973-875-7700. Google lists it at 4.4 stars from about 322 reviews.',
                     'http://www.sussexmotel23.com/')]},
 'eat': {'title': 'Farm-style dining and a quarry grill.',
         'intro': 'These have the best Google ratings among Sussex restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.7 stars',
                    'The Farmer’s Daughter',
                    '161 Spring St, Newton, 973-383-0440. Google lists it at 4.7 stars from about 482 reviews.',
                    'https://www.thefarmersdaughternj.com/'),
                   ('Cafe · 4.7 stars',
                    'Up the Creek Cafe',
                    '1214 NJ-23 Bldg B, Wantage, 973-702-1400. Google lists it at 4.7 stars from about 230 reviews.',
                    'http://upthecreeknj.com/'),
                   ('Indian · 4.6 stars',
                    'Indian Spice Route 23',
                    '455 NJ-23, Sussex, 973-298-0252. Google lists it at 4.6 stars from about 260 reviews.',
                    'https://indianspiceroute23.com/'),
                   ('Grill · 4.6 stars',
                    'The Quarry Grill',
                    '107 NJ-23, Franklin, 973-287-7475. Google lists it at 4.6 stars from about 523 reviews.',
                    'https://www.thequarrygrill.com/')]},
 'explore': {'title': 'High Point and the farms.',
             'intro': 'The monument is seasonal, so check before you go. We did not verify other hours.',
             'items': [('High Point State Park',
                        'The park holds the highest point in New Jersey, topped by a monument. One state source lists monument interior hours of '
                        '8:30 a.m. to 3:30 p.m., but another says the interior is open weekends and holidays from Memorial Day weekend to Columbus '
                        'Day; check before you go.',
                        'https://getoutsidenj.com/places/high-point-state-park',
                        'High Point State Park'),
                       ('Space Farms Zoo & Museum',
                        'A long-running zoo and museum at 218 Route 519 in Sussex; we did not find current season hours, so check first.',
                        'https://www.nj.gov/',
                        'New Jersey'),
                       ('Farms and country roads',
                        'The surrounding farmland is the draw; we did not verify farm stands or wineries.',
                        'https://www.nj.gov/',
                        'New Jersey')]},
 'events': {'url': 'https://getoutsidenj.com/places/high-point-state-park',
            'button': 'See High Point',
            'cards': [('Summer', 'Monument season', 'The monument interior is open on weekends and holidays in the warm months, per one source.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.'),
                      ('Winter', 'Cold and snow', 'Plan for snow and ice; check NOTAMs.')]},
 'itinerary': {'intro': 'A sample Sussex weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'High Point',
                         [('Morning', 'Land at KFWN and arrange a car.'),
                          ('Afternoon', 'High Point State Park and the monument, in season.'),
                          ('Evening', 'Dinner at The Farmer’s Daughter.')]),
                        ('SUNDAY',
                         'Space Farms and home',
                         [('Morning', 'Breakfast at Up the Creek Cafe.'), ('Afternoon', 'Space Farms if open, then fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.7; check NOTAMs.'),
          ('Parachute drop zone', 'A drop zone is on the southwest side of the runway.'),
          ('Pattern work', 'No touch-and-go or pattern work is allowed.'),
          ('Car needed', 'Attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Hill country and the high point of New Jersey · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
