"""Generate docs/madison-in/index.html: Madison & Clifty Falls (KIMS).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'madison-in',
 'name': 'Madison & Clifty Falls',
 'state': 'Indiana',
 'number': 440,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KIMS',
 'nm': 439,
 'flight_time': '~2 hr 59 <small>min</small>',
 'style': 'Car needed',
 'place': 'Madison, Indiana',
 'description': 'A large historic river town on the Ohio, with a walkable downtown and a state park with waterfalls, from a 5,000-ft field with an '
                'approach lighting system.',
 'lede': 'A river town and a state park with falls.',
 'intro': 'Madison is a historic Ohio River town in southern Indiana, with one of the largest historic districts in the state and a walkable Main '
          'Street. Clifty Falls State Park is just west of town. Madison Regional (KIMS) is a non-towered field with a 5,000-ft runway, an approach '
          'lighting system on runway 3 and self-serve 100LL.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A 5,000-ft runway with an approach lighting system and self-serve 100LL.',
            'intro': 'KIMS has no control tower; the CTAF and UNICOM are 123.0, with an AWOS-3PT on 119.175. Field elevation is about 819 ft. Runway '
                     '3/21 is 5,000 by 75 ft of grooved asphalt with a MALSF on runway 3. AirNav lists 100LL and Jet A, with 100LL self-serve, major '
                     'airframe service and attendance from 0800 to 1800 from March to October and 0800 to 1700 from November to February. The FAA '
                     'data was effective December 24, 2026.',
            'fbo': ['City of Madison Aviation',
                    'The FBO on the field; sources list 812-273-1914',
                    '812-273-1914',
                    'https://www.airnav.com/airport/KIMS'],
            'notes': ['For a clearance, contact Louisville Approach at 502-375-7499.',
                      'The field is unattended on Thanksgiving, Christmas and New Year’s.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Madison is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Madison.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hotel · 5.0 stars',
                     'The Chandler Hotel',
                     '111 E 2nd St. Google lists it at 5.0 stars from about 642 reviews.',
                     'http://www.thechandlerhotel.com/'),
                    ('B&B · 5.0 stars',
                     'Iron Gate Inn Bed & Breakfast',
                     '708 E Main St, 812-273-8959. Google lists it at 5.0 stars from about 167 reviews.',
                     'http://irongateinn.com/'),
                    ('Fairfield · 4.8 stars',
                     'Fairfield by Marriott Inn & Suites Madison Historic Eagle Cotton Mill',
                     '108 St Michaels Ave, 812-274-5900. Google lists it at 4.8 stars from about 407 reviews.',
                     None),
                    ('Riverboat Inn · 4.5 stars',
                     'Riverboat Inn & Suites',
                     '906 E 1st St, 812-265-2361. Google lists it at 4.5 stars from about 596 reviews.',
                     'https://www.riverboatinnandsuites.com/')]},
 'eat': {'title': 'Pizza, coffee, a taproom and a classic burger shop.',
         'intro': 'These have the best Google ratings among Madison restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Pizza · 4.7 stars',
                    'The Red Pepperoni',
                    '842 W Main St, 812-274-0111. Google lists it at 4.7 stars from about 2,100 reviews.',
                    'https://www.theredpepperoni.com/'),
                   ('Coffee · 4.7 stars',
                    'The Red Roaster Coffee & Eatery',
                    '100 W Main St, 812-274-0762. Google lists it at 4.7 stars from about 706 reviews.',
                    'https://www.redroastercoffee.com/'),
                   ('Taproom · 4.6 stars',
                    'Off Broadway Taproom',
                    '218 E Main St, 812-274-0216. Google lists it at 4.6 stars from about 1,545 reviews.',
                    'http://www.offbroadwaytaproom.com/'),
                   ('Sandwiches · 4.6 stars',
                    'Hinkle’s Sandwich Shop',
                    '204 W Main St, 812-265-3919. Google lists it at 4.6 stars from about 2,070 reviews.',
                    'http://www.hinkleburger.com/')]},
 'explore': {'title': 'Main Street and a state park.',
             'intro': 'We did not verify hours or trail conditions, so check before you go.',
             'items': [('Madison Historic District',
                        'A large historic district with a walkable Main Street; we did not verify individual hours.',
                        'https://www.visitmadison.org/',
                        'Visit Madison'),
                       ('Clifty Falls State Park',
                        'A state park just west of town with waterfalls and trails; check conditions and hours.',
                        'https://www.in.gov/dnr/state-parks/parks-lakes/clifty-falls-state-park/',
                        'Indiana DNR'),
                       ('The Ohio River waterfront',
                        'The riverfront is close to downtown; we did not verify activities.',
                        'https://www.visitmadison.org/',
                        'Visit Madison')]},
 'events': {'url': 'https://www.visitmadison.org/',
            'button': 'See Madison',
            'cards': [('Spring', 'Waterfalls', 'The falls run strongest after rain and snowmelt; check conditions.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season.'),
                      ('Winter', 'Quiet season', 'Many seasonal places keep reduced hours.')]},
 'itinerary': {'intro': 'A sample Madison weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Main Street',
                         [('Morning', 'Land at KIMS, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk Main Street and the riverfront.'),
                          ('Evening', 'Dinner at Red on Main or the Off Broadway Taproom.')]),
                        ('SUNDAY', 'The falls and home', [('Morning', 'Clifty Falls State Park.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Clearance', 'Contact Louisville Approach for an IFR clearance.'),
          ('Holidays', 'The field is unattended on Thanksgiving, Christmas and New Year’s.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river town and a state park with falls · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
