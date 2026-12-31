"""Generate docs/mountain-empire/index.html: Mountain Empire & the Appalachian Trail (KMKJ). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'mountain-empire',
 'name': 'Mountain Empire & the Appalachian Trail',
 'state': 'Virginia',
 'number': 501,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': 'KMKJ',
 'nm': 227,
 'flight_time': '~1 hr 33 <small>min</small>',
 'style': 'Car needed',
 'place': 'Marion and Wytheville, Virginia',
 'description': 'Hiking in southwest Virginia: the Appalachian Trail, Mount Rogers and the wild ponies of Grayson Highlands, from a 5,252-ft airport '
                'beside I-81.',
 'lede': 'Trail days in southwest Virginia, from a small airport by the interstate.',
 'intro': 'Mountain Empire Airport (KMKJ) sits beside I-81 in the mountains of southwest Virginia, close to the Appalachian Trail. Marion is about '
          'seven miles from the trail and is a popular stop for hikers, and the high country around Mount Rogers, Virginia’s highest peak at 5,729 '
          'ft, and Grayson Highlands State Park, known for its wild ponies, is a drive away. Hungry Mother State Park, one of Virginia’s first, is '
          'near Marion. The hotels we list are in Wytheville; Marion has good restaurants. Plan on a car.',
 'pills': ['Hiking', 'Outdoors', 'Scenic views'],
 'flight': {'title': 'A 5,252-ft runway at 2,558 ft.',
            'intro': 'KMKJ has no tower; CTAF/UNICOM is 122.7 and AWOS-3 is 123.875 (276-686-6420). Runway 8/26 is 5,252 x 75 ft, asphalt, in '
                     'excellent condition, with medium-intensity lights. Fuel is 100LL and Jet A+, with hangars and tiedowns and major airframe and '
                     'powerplant service. The Smyth Wythe Airport Commission runs the field. AirNav lists attendance Monday to Saturday 0800 to 1800 '
                     'and closed Sunday, call 276-685-9314. Atlanta Center provides approach and departure service on 127.85. AirNav lists fuel at '
                     'about $6.50 for 100LL and $6.55 for Jet A in December 2026; we did not verify it.',
            'fbo': ['Smyth Wythe Airport Commission', 'The airport operator, per AirNav', '276-685-9314', 'https://www.airnav.com/airport/KMKJ'],
            'notes': ['Closed Sundays per AirNav: arrive Monday to Saturday for fuel and help.',
                      'The field is at 2,558 ft; in summer check density altitude for the 5,252-ft runway.',
                      'Call about fuel prices, tiedowns and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or rental desk; ask the airport office. The trailheads, Marion and Wytheville are each a '
                      'drive from the field, so plan on a rental car or a ride arranged ahead.'},
 'stay': {'title': 'Where to stay in Wytheville.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'The Bolling Wilson Hotel',
                     '170 E Main St, Wytheville. Google lists it at 4.6 stars from about 710 reviews. 276-223-2333.',
                     'https://bollingwilsonhotel.com/'),
                    ('Hotel · 4.5 stars',
                     'Holiday Inn Express & Suites Wytheville',
                     '165 Malin Dr. Google lists it at 4.5 stars from about 1,052 reviews. 276-335-2222.',
                     'https://www.ihg.com/'),
                    ('Hotel · 4.5 stars',
                     'Quality Inn Wytheville',
                     '1900 E Main St. Google lists it at 4.5 stars from about 298 reviews. 276-200-5424.',
                     'https://www.choicehotels.com/'),
                    ('Hotel · 4.4 stars',
                     'Sleep Inn Wytheville I-77 and I-81',
                     '135 Nye Cir. Google lists it at 4.4 stars from about 1,030 reviews. 276-227-2025.',
                     'https://www.choicehotels.com/')]},
 'eat': {'title': 'Trail-town food in Marion and Wytheville.',
         'intro': 'These have the best Google ratings among restaurants with a good number of reviews (December 2026). We did not verify hours, so '
                  'check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Hungry Mother Grill & Grocery',
                    'In Marion. Google lists it at 4.9 stars from about 130 reviews. 276-378-0358.',
                    None),
                   ('Restaurant · 4.8 stars',
                    'Sur 81',
                    'In Marion. Google lists it at 4.8 stars from about 745 reviews. 276-781-1681.',
                    'https://sur-81.site/'),
                   ('Restaurant · 4.8 stars',
                    'Curry Station',
                    'In Max Meadows. Google lists it at 4.8 stars from about 307 reviews. 276-764-2050.',
                    None),
                   ('Dinner theatre · 4.6 stars',
                    'Red Stag Dinner Theatre',
                    'In Wytheville. Google lists it at 4.6 stars from about 1,155 reviews. 276-223-0891.',
                    'http://www.redstagdinnertheatre.com/')]},
 'explore': {'title': 'The trail, the ponies and the high country.',
             'intro': 'We did not verify hours, seasons or parking rules, so check before you go.',
             'items': [('The Appalachian Trail in Virginia',
                        'Virginia has about 544 miles of the trail, and Marion is a popular stop for thru-hikers. Plan day hikes from the trailheads '
                        'near Marion.',
                        'https://appalachiantrail.org/explore/explore-by-state/virginia',
                        'Appalachian Trail Conservancy'),
                       ('Grayson Highlands State Park',
                        'High, open country near Mount Rogers, known for its wild ponies. Overnight backpacking parking needs a reservation, per the '
                        'Appalachian Trail Conservancy; check the park.',
                        'https://www.google.com/maps/search/?api=1&query=Grayson%20Highlands%20State%20Park',
                        'Map'),
                       ('Hungry Mother State Park',
                        'One of Virginia’s first state parks, built by the Civilian Conservation Corps in 1933, with a lake and trails near Marion.',
                        'https://www.google.com/maps/search/?api=1&query=Hungry%20Mother%20State%20Park',
                        'Map'),
                       ('Big Walker Lookout',
                        'A scenic overlook and shop near Wytheville; Google lists it at 4.6 stars from about 1,541 reviews.',
                        'https://www.scenicbeauty-va.com/',
                        'Big Walker Lookout')]},
 'events': {'url': 'https://www.virginia.org/AppalachianTrail/',
            'button': 'See Virginia on the Appalachian Trail',
            'cards': [('Spring', 'Hiking season', 'Trail towns fill with thru-hikers in spring; book rooms early.'),
                      ('Fall', 'Color', 'Fall colour in the high country is the busy season.'),
                      ('Winter', 'Cold at altitude', 'Roads and trails up high can be icy; check conditions.')]},
 'itinerary': {'intro': 'A sample trail weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'A day on the trail',
                         [('Morning', 'Fly in and pick up a car; drive to a trailhead for a day hike.'),
                          ('Afternoon', 'Grayson Highlands and its ponies, or a loop near Marion.'),
                          ('Evening', 'Dinner at Sur 81 in Marion.')]),
                        ('SUNDAY',
                         'A lake and home',
                         [('Morning', 'Hungry Mother State Park, or breakfast in Wytheville.'),
                          ('Afternoon', 'Return, fuel up and fly home. The airport is closed Sundays, so plan fuel for Saturday.')])]},
 'know': [('Car', 'You need a car.'),
          ('No tower', 'Use CTAF 122.7.'),
          ('Hours', 'Airport attended Monday to Saturday 0800 to 1800; closed Sunday.'),
          ('Altitude', 'Field at 2,558 ft: check density altitude in summer.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Hiking the Appalachian Trail country · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
