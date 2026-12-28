"""Generate docs/hanover/index.html: Hanover & Dartmouth (KLEB).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Granite Air Center phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hanover',
 'name': 'Hanover & Dartmouth',
 'state': 'New Hampshire',
 'number': 426,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KLEB',
 'nm': 673,
 'flight_time': '~4 hr 35 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hanover, New Hampshire',
 'description': 'An Ivy League college town on the Connecticut River with an art museum, a Shaker museum nearby and Upper Valley inns, from a '
                'towered airport with a 5,496-ft runway.',
 'lede': 'A college green and the Upper Valley.',
 'intro': 'Hanover is the home of Dartmouth College, on the Connecticut River at the Vermont line. Lebanon Municipal (KLEB) is a towered airport '
          'with a 5,496-ft runway and Granite Air Center, about a dozen minutes by car from the Dartmouth green. The Hood Museum of Art, the college '
          'green and the Upper Valley’s inns and restaurants make an easy weekend.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered field with two long runways and Granite Air Center.',
            'intro': 'KLEB has a control tower; the CTAF is 125.95 when it is closed, the ATIS is 118.65 and UNICOM is 122.95. Field elevation is '
                     'about 606 ft. Runway 7/25 is 5,496 by 100 ft of grooved asphalt and runway 18/36 is 5,400 by 100 ft. AirNav lists 100LL and '
                     'Jet A, major airframe service and attendance 0600 to 2200. The FAA data was effective December 24, 2026.',
            'fbo': ['Granite Air Center',
                    'The FBO on the field; the same number is listed for after-hours fuel',
                    '603-298-6555',
                    'https://www.airnav.com/airport/KLEB'],
            'notes': ['AirNav notes trees east of the airport that are obstruction-lit, occasional wildlife on and near the airport and hang-glider '
                      'operations near Mount Ascutney in Vermont.',
                      'Fuel prices vary widely between listings; call before you buy.',
                      'Call the FBO about ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Hanover is a short drive from the field. Ask Granite Air Center about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Hanover.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.8 stars',
                     'Align Inn Vermont',
                     '5817 Woodstock Rd, Quechee, VT, 802-295-7600. Across the river in Vermont. Google lists it at 4.8 stars from about 451 '
                     'reviews.',
                     'https://www.aligninnvermont.com/'),
                    ('Dartmouth · 4.6 stars',
                     'Hanover Inn Dartmouth',
                     '2 E Wheelock St, Hanover, 603-643-4300. Google lists it at 4.6 stars from about 509 reviews.',
                     'https://www.hanoverinn.com/'),
                    ('Residence Inn · 4.4 stars',
                     'Residence Inn by Marriott Hanover Lebanon',
                     '32 Centerra Pkwy, Lebanon, 603-643-4511. Google lists it at 4.4 stars from about 409 reviews.',
                     None),
                    ('Hotel · 4.3 stars',
                     'Six South St Hotel',
                     '6 South St, Hanover, 603-643-0600. Google lists it at 4.3 stars from about 280 reviews.',
                     'http://www.sixsouth.com/')]},
 'eat': {'title': 'A cafe, a bakery and a steakhouse.',
         'intro': 'These have the best Google ratings among Hanover restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Cuban · 4.8 stars',
                    'Little Havana',
                    '15 Lebanon St, 838-383-1000. Google lists it at 4.8 stars from about 161 reviews.',
                    'https://littlehavanauv.com/'),
                   ('Cafe · 4.7 stars',
                    'Base Camp Cafe',
                    '3 Lebanon St, 603-643-2007. Google lists it at 4.7 stars from about 495 reviews.',
                    'http://basecampcafenewhampshire.com/'),
                   ('Bakery · 4.6 stars',
                    'Lou’s Restaurant & Bakery',
                    '30 S Main St, 603-643-3321. Google lists it at 4.6 stars from about 1,500 reviews.',
                    'https://lousrestaurant.com/'),
                   ('Steakhouse · 4.5 stars',
                    'Jesse’s Steakhouse',
                    '7 Blue Sky Dr, 603-643-4111. Google lists it at 4.5 stars from about 2,040 reviews.',
                    'http://www.jesses.com/')]},
 'explore': {'title': 'Art and an old Shaker village.',
             'intro': 'We did not verify hours at any of these, so check before you go.',
             'items': [('Hood Museum of Art',
                        'Dartmouth’s art museum, on campus; we did not verify its current hours.',
                        'https://hoodmuseum.dartmouth.edu/',
                        'Hood Museum'),
                       ('The Dartmouth green',
                        'The campus green is the center of Hanover; stroll it and the streets around it.',
                        'https://www.dartmouth.edu/',
                        'Dartmouth'),
                       ('Enfield Shaker Museum',
                        'A Shaker village museum a short drive away in Enfield; we did not verify hours.',
                        'https://www.shakermuseum.org/',
                        'Enfield Shaker Museum')]},
 'events': {'url': 'https://www.dartmouth.edu/',
            'button': 'See Dartmouth',
            'cards': [('Winter', 'Snow', 'Winter brings snow and ski days; check NOTAMs.'),
                      ('Spring', 'Commencement', 'Dartmouth’s spring events fill rooms; book early.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Hanover weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Campus and dinner',
                         [('Morning', 'Land at KLEB, fuel up, pick up a car.'),
                          ('Afternoon', 'The Hood Museum and the green.'),
                          ('Evening', 'Dinner at Lou’s or Jesse’s Steakhouse.')]),
                        ('SUNDAY',
                         'Shakers and home',
                         [('Morning', 'Breakfast at Base Camp Cafe.'), ('Afternoon', 'The Enfield Shaker Museum, then fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 118.65; when the tower is closed, use CTAF 125.95.'),
          ('Terrain', 'Obstruction-lit trees stand east of the airport.'),
          ('Hang gliders', 'Hang-glider operations are near Mount Ascutney in Vermont.'),
          ('Car needed', 'Hanover is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A college green and the Upper Valley · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
