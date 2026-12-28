"""Generate docs/kearney/index.html: Kearney & the Platte River Cranes (KEAR).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Kearney Flight Services phone from airport directories; Archway hours and admission as reported across sources that disagree. Crane migration timing is general knowledge, stated softly. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: crane-viewing sites and their hours, Fort Kearny details, FBO hours, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'kearney',
 'name': 'Kearney & the Platte River Cranes',
 'state': 'Nebraska',
 'number': 409,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KEAR',
 'nm': 1046,
 'flight_time': '~7 hr 10 <small>min</small>',
 'style': 'Car needed',
 'place': 'Kearney, Nebraska',
 'description': 'The Great Platte River Road Archway and, in late winter, the sandhill crane migration on the Platte River, from a non-towered '
                'airport with a 7,094-ft runway and a Kearney Flight Services FBO.',
 'lede': 'The Platte River, a pioneer-road archway and sandhill cranes.',
 'intro': 'Kearney sits on the Platte River in central Nebraska, over 1,000 nm from Myrtle Beach, an overnight-leg trip for a Cirrus. Kearney '
          'Regional (KEAR) is a non-towered field with a 7,094-ft runway and Kearney Flight Services on the field. The Great Platte River Road '
          'Archway spans Interstate 80, and each late winter sandhill cranes gather along the Platte, one of the best-known wildlife gatherings in '
          'the country.',
 'pills': ['Outdoors', 'History', 'Dining'],
 'flight': {'title': 'A non-towered field with a long runway and an FBO.',
            'intro': 'KEAR has no control tower; the CTAF and UNICOM are 123.0, with an AWOS-3PT on 123.875. Field elevation is about 2,132 ft. '
                     'Runway 18/36 is 7,094 by 100 ft of concrete with an approach lighting system on runway 36, and runway 13/31 is 4,498 by 75 ft. '
                     'AirNav lists 100LL and Jet A, attendance 0600 to 2000, and major airframe and powerplant service. The FAA data was effective '
                     'December 24, 2026.',
            'fbo': ['Kearney Flight Services',
                    'Fuel and services at 4985 Airport Road, per airport directories',
                    '308-234-4072',
                    'https://www.airnav.com/airport/KEAR'],
            'notes': ['AirNav notes that call-out fees apply for after-hours fuel.',
                      'AirNav’s remarks tell pilots to be alert when taxiing on the apron because of several closed areas.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them. Prices vary a lot between '
                      'listings.'],
            'around_title': 'You will want a car.',
            'around': 'The Archway, downtown and the river are each a drive from the field. Ask the FBO about a courtesy car, or plan on a rental '
                      'car or a ride share.'},
 'stay': {'title': 'Highly rated chain hotels near the interstate.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability. In crane season, rooms fill '
                   'early.',
          'cards': [('Hilton · 4.7 stars',
                     'Hampton Inn Kearney',
                     '507 Talmadge St, 308-234-3400. Google lists it at 4.7 stars from about 1,070 reviews.',
                     None),
                    ('Marriott · 4.7 stars',
                     'Fairfield by Marriott Inn & Suites Kearney',
                     '510 W Talmadge Rd, 308-236-4200. Google lists it at 4.7 stars from about 717 reviews.',
                     None),
                    ('Wyndham · 4.6 stars',
                     'La Quinta Inn & Suites by Wyndham Kearney',
                     '108 3rd Ave, 308-237-4400. Google lists it at 4.6 stars from about 902 reviews.',
                     None),
                    ('Choice · 4.6 stars',
                     'Comfort Inn Kearney I-80',
                     '118 3rd Ave, 308-251-2722. Google lists it at 4.6 stars from about 632 reviews.',
                     None)]},
 'eat': {'title': 'A lakeside grill, ramen and a sports bar.',
         'intro': 'These have the best Google ratings among Kearney restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Lakeside · 4.5 stars',
                    'Cunningham’s Journal On The Lake',
                    '610 Talmadge St, Suite A, 308-237-5122. Google lists it at 4.5 stars from about 2,130 reviews.',
                    'http://www.cunninghams-journal.com/'),
                   ('Ramen · 4.8 stars',
                    'My Tokyo Ramen & Grill',
                    '705 2nd Ave E, 308-321-9313. Google lists it at 4.8 stars from about 253 reviews.',
                    'https://www.mytokyoramengrill.com/'),
                   ('Sports bar · 4.6 stars',
                    'The Crafty Dog Sports Bar',
                    '1325 2nd Ave, Suite A, 308-455-4060. Google lists it at 4.6 stars from about 605 reviews.',
                    'https://www.thecraftydogkearney.com/'),
                   ('Live music · 4.6 stars',
                    'Gillies',
                    '1822 Central Ave, 308-236-9393. Google lists it at 4.6 stars from about 437 reviews.',
                    None)]},
 'explore': {'title': 'The Archway and the Platte River cranes.',
             'intro': 'Archway hours and prices conflict across sources, so confirm before you go. We did not verify crane-viewing sites.',
             'items': [('Great Platte River Road Archway',
                        'At 3060 E 1st St, Kearney, a museum spanning Interstate 80 about the pioneer trails. Sources disagree on hours and '
                        'admission: one lists Monday to Saturday 9 to 5 and Sunday noon to 5, another says winter hours from early November to the '
                        'end of February are Friday to Sunday only, and listed adult admission ranges from $12 to $15. The city names archway.org as '
                        'the official hours source.',
                        'https://www.archway.org/',
                        'Archway'),
                       ('Sandhill cranes on the Platte',
                        'Huge flocks of sandhill cranes stop along the Platte River near Kearney during spring migration, typically in late winter '
                        'and early spring; check the viewing sites and their reservation rules well ahead, and plan lodging early. We did not verify '
                        'specific sites or dates.',
                        'https://visitkearney.org/',
                        'Visit Kearney'),
                       ('Downtown Kearney',
                        'The Toasted Goat and The Other Side share a block downtown; we did not verify other attractions.',
                        'https://visitkearney.org/',
                        'Visit Kearney')]},
 'events': {'url': 'https://visitkearney.org/',
            'button': 'See Kearney events',
            'cards': [('Late winter to early spring', 'Sandhill cranes', 'Peak viewing is typically around March; book lodging early.'),
                      ('Winter', 'Archway hours', 'Winter hours may be shorter; confirm first.'),
                      ('Summer', 'Heat and storms', 'Prairie storms are common.')]},
 'itinerary': {'intro': 'A sample Kearney weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The Archway and dinner',
                         [('Morning', 'Land at KEAR, fuel at Kearney Flight Services, pick up a car.'),
                          ('Afternoon', 'The Great Platte River Road Archway.'),
                          ('Evening', 'Dinner at Cunningham’s Journal On The Lake.')]),
                        ('SUNDAY',
                         'The river and home',
                         [('Morning', 'In crane season, a dawn or dusk viewing at the river, booked ahead; otherwise brunch downtown.'),
                          ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('After-hours fuel', 'Call-out fees apply.'),
          ('Crane season', 'Lodging and viewing spots fill early.'),
          ('Car needed', 'The Archway and river sites are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Cranes and pioneer history · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
