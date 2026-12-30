"""Generate docs/lincoln-ri/index.html: Lincoln, Pawtucket & Slater Mill (KSFZ).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, attraction hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'lincoln-ri',
 'name': 'Lincoln, Pawtucket & Slater Mill',
 'state': 'Rhode Island',
 'number': 497,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KSFZ',
 'nm': 607,
 'flight_time': '~4 hr 8 <small>min</small>',
 'style': 'Car needed',
 'place': 'Lincoln, Rhode Island',
 'description': 'The birthplace of American industry: Slater Mill in Pawtucket, the Blackstone River Valley and Lincoln Woods, with a very good '
                'restaurant scene, from a 5,000-ft runway just north of Providence.',
 'lede': 'Mill history just north of Providence.',
 'intro': 'North Central State Airport (KSFZ), in Smithfield, is a 5,000-ft, non-towered airport a short drive from the Blackstone River Valley. '
          'Slater Mill in Pawtucket is widely called the birthplace of the American Industrial Revolution, and the river valley is a national '
          'historical park. Lincoln Woods State Park has trails and a pond, and the restaurants of Lincoln and Pawtucket are well reviewed. '
          'Providence is close if you want more.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A 5,000-ft runway with a full FBO.',
            'intro': 'KSFZ is at 440 ft with no control tower; CTAF/UNICOM is 123.075 and AWOS-3PT is 120.775. Runway 5/23 is 5,000 x 100 ft, '
                     'asphalt, with MALS on runway 5, and runway 15/33 is 3,211 x 75 ft. Fuel is 100LL, Jet A and Jet A+. FlightLevel Rhode Island, '
                     '401-333-8503, is the FBO, and AirNav lists attendance 0700 to 1700. Providence approach is 123.675. We did not verify fuel '
                     'prices or fees.',
            'fbo': ['FlightLevel Rhode Island', 'The FBO on the field, per AirNav', '401-333-8503', 'https://www.airnav.com/airport/KSFZ'],
            'notes': ['Attended 0700 to 1700 per AirNav; call ahead for after-hours fuel.',
                      'No tower; use CTAF 123.075 and watch for Providence traffic.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or rental desk; ask the FBO, and plan on a rental car or a ride. Lincoln and Pawtucket are a '
                      'short drive.'},
 'stay': {'title': 'Where to stay near Lincoln.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.4 stars',
                     'Residence Inn by Marriott Providence Lincoln',
                     'Google lists it at 4.4 stars from about 236 reviews. 401-305-6950.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.3 stars',
                     'Courtyard by Marriott Providence Lincoln',
                     'Google lists it at 4.3 stars from about 638 reviews. 401-333-3400.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.3 stars',
                     'Hampton Inn Pawtucket',
                     'Google lists it at 4.3 stars from about 1,087 reviews. 401-723-6700.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.1 stars',
                     'Hilton Garden Inn Providence Waterfront',
                     'Google lists it at 4.1 stars from about 1,093 reviews. 401-272-5577.',
                     'https://www.hilton.com/')]},
 'eat': {'title': 'Brunch, Italian and Latin kitchens in Pawtucket and Lincoln.',
         'intro': 'These have the best Google ratings among Lincoln restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Hangry Kitchen',
                    'In Pawtucket. Google lists it at 4.9 stars from about 169 reviews. 401-424-5812.',
                    'https://hangry-kitchen.com/'),
                   ('Restaurant · 4.8 stars',
                    'J’s Brothers Restaurant',
                    'In Pawtucket. Google lists it at 4.8 stars from about 455 reviews. 401-229-3555.',
                    'https://jsbrothersri.com/'),
                   ('Italian · 4.7 stars',
                    'Francesca’s on Pawtucket',
                    'Google lists it at 4.7 stars from about 677 reviews. 401-724-9900.',
                    'https://www.francescasonpawtucket.com/'),
                   ('Italian · 4.5 stars',
                    'Trattoria Romana',
                    'In Lincoln. Google lists it at 4.5 stars from about 1,660 reviews. 401-333-6700.',
                    'http://trattoria-romana.com/')]},
 'explore': {'title': 'A mill museum, a river valley and a state park.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Slater Mill Historic Site',
                        'A museum of early textile mills in Pawtucket, part of Blackstone River Valley National Historical Park; check the hours.',
                        'https://slatermill.org/',
                        'Slater Mill'),
                       ('Blackstone River Valley National Historical Park',
                        'A national park of mill villages, canals and river; check the National Park Service for sites.',
                        'https://www.nps.gov/blrv/',
                        'National Park Service'),
                       ('Lincoln Woods State Park',
                        'Trails, a pond and a swimming beach in season.',
                        'https://www.google.com/maps/search/?api=1&query=Lincoln%20Woods%20State%20Park',
                        'Map'),
                       ('Providence', 'The state capital is close; see our Providence guide.', '/providence/', 'Providence guide')]},
 'events': {'url': 'https://www.rhodeisland.com/',
            'button': 'See Rhode Island tourism',
            'cards': [('Fall', 'Foliage', 'Fall colours are strongest in October.'),
                      ('Summer', 'Park season', 'The park beach is open in summer; check the dates.'),
                      ('Winter', 'Quiet season', 'Some museums have reduced hours.')]},
 'itinerary': {'intro': 'A sample Lincoln weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Slater Mill',
                         [('Morning', 'Fly in and pick up a car.'),
                          ('Afternoon', 'Slater Mill Historic Site and the river.'),
                          ('Evening', 'Dinner in Pawtucket.')]),
                        ('SUNDAY',
                         'The woods and home',
                         [('Morning', 'Lincoln Woods State Park.'), ('Afternoon', 'Return, fuel up and fly home.')])]},
 'know': [('Car', 'You need a car.'), ('No tower', 'Use CTAF.'), ('Hours', 'Airport attended 0700 to 1700.'), ('Providence', 'Close by for more.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mill history just north of Providence · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
