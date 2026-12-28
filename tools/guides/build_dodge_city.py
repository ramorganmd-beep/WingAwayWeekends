"""Generate docs/dodge-city/index.html: Dodge City & Boot Hill (KDDC).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Crotts Aircraft Service phone from airport directories; Boot Hill Museum off-season hours as reported on its own contact page (admission conflicts). Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: Boot Hill admission, FBO hours and prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'dodge-city',
 'name': 'Dodge City & Boot Hill',
 'state': 'Kansas',
 'number': 406,
 'reviewed': 'December 28, 2026',
 'researched': 'December 28, 2026',
 'airport': 'KDDC',
 'nm': 1052,
 'flight_time': '~7 hr 10 <small>min</small>',
 'style': 'Car needed',
 'place': 'Dodge City, Kansas',
 'description': 'The Old West on the Santa Fe Trail: Boot Hill Museum, a brewery and Wyatt Earp Boulevard, from a non-towered airport with an ILS '
                'and a Crotts Aircraft Service FBO.',
 'lede': 'Cowboys, Boot Hill and a Santa Fe Trail town.',
 'intro': 'Dodge City is the Old West on the high plains of southwest Kansas, over 1,050 nm from Myrtle Beach, a two-leg trip for a Cirrus. Dodge '
          'City Regional (KDDC) is a non-towered field with an ILS and a 6,899-ft runway, and Crotts Aircraft Service is on the field. Boot Hill '
          'Museum recreates the town’s cattle-drive past.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A non-towered field with an ILS and a Crotts FBO.',
            'intro': 'KDDC has no control tower; the CTAF and UNICOM are 122.7, with an ASOS on 118.525. Field elevation is about 2,596 ft. Runway '
                     '14/32 is 6,899 by 100 ft of asphalt with an ILS to runway 14, and runway 2/20 is 4,650 by 75 ft. AirNav lists 100LL and Jet A, '
                     'attendance 0600 to 2200, and major airframe and powerplant service. The FAA data was effective December 24, 2026.',
            'fbo': ['Crotts Aircraft Service', 'Fuel and services, per airport directories', '620-227-3553', 'https://www.airnav.com/airport/KDDC'],
            'notes': ['AirNav says after-hours fueling is available by prior arrangement, possibly with a call-out fee.',
                      'AirNav’s remarks note that the runway 2 and 20 ends are not visible from the opposite ends.',
                      'For clearance, AirNav says to call Kansas City Center at 913-254-8508.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown and Boot Hill are a short drive from the field. Ask Crotts about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Highly rated hotels along Wyatt Earp Boulevard.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Best Western · 4.6 stars',
                     'Best Western North Edge Inn',
                     '404 W Frontview St, 620-371-6441. Google lists it at 4.6 stars from about 617 reviews.',
                     None),
                    ('Hilton · 4.4 stars',
                     'Hampton Inn & Suites Dodge City',
                     '4002 W Comanche St, 620-225-0000. Google lists it at 4.4 stars from about 905 reviews.',
                     None),
                    ('IHG · 4.4 stars',
                     'Holiday Inn Express & Suites Dodge City',
                     '201 4th Ave, 620-225-1000. Google lists it at 4.4 stars from about 580 reviews.',
                     None),
                    ('Best Western · 4.4 stars',
                     'Best Western Plus Country Inn & Suites',
                     '506 N 14th Ave, 620-225-7378. Google lists it at 4.4 stars from about 814 reviews.',
                     None)]},
 'eat': {'title': 'A brewery, Mexican food and a golf-course steakhouse.',
         'intro': 'These have the best Google ratings among Dodge City restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Brewery · 4.6 stars',
                    'Dodge City Brewing',
                    '701 3rd Ave, 620-371-3999. Google lists it at 4.6 stars from about 935 reviews.',
                    None),
                   ('Mexican · 4.5 stars',
                    'El Rodeo Bar & Grill',
                    '102 W Wyatt Earp Blvd, 620-801-5205. Google lists it at 4.5 stars from about 668 reviews.',
                    'https://elrodeobarandgrill.com/'),
                   ('Steakhouse · 4.4 stars',
                    'Prime On The Nine',
                    '1800 Matt Down Ln, 620-227-2736. Google lists it at 4.4 stars from about 749 reviews.',
                    'http://primeonthenine.com/'),
                   ('Grill · 4.5 stars',
                    'Rattlesnake Grill Co.',
                    '100 W Frontview St, 620-371-5012. Google lists it at 4.5 stars from about 266 reviews.',
                    None)]},
 'explore': {'title': 'Boot Hill Museum and the cattle-drive town.',
             'intro': 'Boot Hill’s hours are from its own site; admission conflicts across sources, so call before you go.',
             'items': [('Boot Hill Museum',
                        'The museum’s contact page lists off-season hours of Monday to Saturday 9 a.m. to 5 p.m. and Sunday 1 to 5, closed New '
                        'Year’s Day, Thanksgiving and Christmas; hours and activities change seasonally, and some attractions close in winter. Phone '
                        '620-227-8188. We could not confirm current admission, so check before you go.',
                        'https://boothill.org/visit',
                        'Boot Hill Museum'),
                       ('Downtown Dodge City',
                        'Wyatt Earp Boulevard and the downtown have the restaurants above; we did not verify other attractions.',
                        'https://www.visitdodgecity.org/',
                        'Visit Dodge City')]},
 'events': {'url': 'https://www.visitdodgecity.org/',
            'button': 'See Dodge City events',
            'cards': [('Summer', 'Full season', 'Boot Hill’s live shows and reenactments run in the summer season.'),
                      ('Winter', 'Off-season hours', 'Some attractions are closed in winter.'),
                      ('Late July', 'Dodge City Days', 'A long-running local festival; confirm dates.')]},
 'itinerary': {'intro': 'A sample Dodge City weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The Old West',
                         [('Morning', 'Land at KDDC, fuel at Crotts, pick up a car.'),
                          ('Afternoon', 'Boot Hill Museum.'),
                          ('Evening', 'Dinner at Dodge City Brewing.')]),
                        ('SUNDAY',
                         'Downtown and home',
                         [('Morning', 'Brunch downtown, then a walk on Wyatt Earp Boulevard.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.7; check NOTAMs.'),
          ('Altitude', 'Field elevation is about 2,600 ft.'),
          ('Winter hours', 'Boot Hill runs off-season hours and some attractions close.'),
          ('Car needed', 'Boot Hill and the hotels are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Old West history · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
