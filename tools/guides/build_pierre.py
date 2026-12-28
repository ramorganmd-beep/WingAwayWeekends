"""Generate docs/pierre/index.html: Pierre & the Missouri River (KPIR).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Mustang Aviation phone from airport directories; State Capitol hours and tour booking from the state's Capitol page. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, courtesy cars, restaurant hours, Cultural Heritage Center hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'pierre',
 'name': 'Pierre & the Missouri River',
 'state': 'South Dakota',
 'number': 411,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KPIR',
 'nm': 1180,
 'flight_time': '~8 hr 2 <small>min</small>',
 'style': 'Car needed',
 'place': 'Pierre, South Dakota',
 'description': 'South Dakota’s state capital on the Missouri River, with a historic Capitol, steakhouses and Fort Pierre across the water, from a '
                'non-towered airport with two 6,900-ft-class runways and a Mustang Aviation FBO.',
 'lede': 'The state capitol on the Missouri River.',
 'intro': 'Pierre is South Dakota’s capital, on the Missouri River in the middle of the state, about 1,180 nm from Myrtle Beach, a long two-leg '
          'trip. Pierre Regional (KPIR) is a non-towered field with two runways of nearly 7,000 feet and Mustang Aviation on the field. The State '
          'Capitol is the main sight, and the town has well-reviewed steakhouses.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'Two long runways and a Mustang Aviation FBO.',
            'intro': 'KPIR has no control tower; the CTAF is 122.7 and UNICOM 122.95, with an ASOS on 119.025. Field elevation is about 1,744 ft. '
                     'Runway 13/31 is 6,900 by 100 ft of grooved asphalt with an approach lighting system on runway 31, and runway 7/25 is 6,880 by '
                     '100 ft. AirNav lists 100LL and Jet A, attendance 0500 to 2400 Monday to Friday and 0500 to 2200 on weekends, and major '
                     'airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Mustang Aviation', 'Fuel and services, per airport directories', '605-224-9000', 'https://www.airnav.com/airport/KPIR'],
            'notes': ['AirNav notes birds on and near the airport and no line of sight between the ends of runway 7/25.',
                      'The airport office number is 605-773-7447.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The Capitol and downtown are a drive from the field. Ask Mustang Aviation about a courtesy car, or plan on a rental car or a '
                      'ride share.'},
 'stay': {'title': 'Hotels in Pierre and across the river in Fort Pierre.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability. The best-rated options are '
                   'mostly in Fort Pierre, a short drive across the river.',
          'cards': [('Fort Pierre · 4.4 stars',
                     'AmericInn by Wyndham Fort Pierre Conference Center',
                     '312 Island Dr, Fort Pierre, 605-223-2358. Google lists it at 4.4 stars from about 504 reviews.',
                     None),
                    ('Pierre · 4.2 stars',
                     'Clubhouse Hotel & Suites',
                     '808 W Sioux Ave, 605-494-2582. Google lists it at 4.2 stars from about 569 reviews.',
                     'http://pierre.clubhouseinn.com/'),
                    ('Fort Pierre · 4.2 stars',
                     'My Place Hotel Fort Pierre',
                     '209 Hustan Ave, Fort Pierre, 605-494-2090. Google lists it at 4.2 stars from about 195 reviews.',
                     None),
                    ('Fort Pierre · 4.1 stars',
                     'Holiday Inn Express & Suites Pierre-Fort Pierre',
                     '110 Stanley Rd, Fort Pierre, 605-223-9045. Google lists it at 4.1 stars from about 431 reviews.',
                     None)]},
 'eat': {'title': 'Steakhouses, a bistro and barbecue.',
         'intro': 'These have the best Google ratings among Pierre restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Steakhouse · 4.7 stars',
                    'Cattleman’s Club Steakhouse',
                    '29608 SD-34, 605-224-9774. Google lists it at 4.7 stars from about 990 reviews.',
                    'http://www.cattlemansclub.com/'),
                   ('Bistro · 4.7 stars',
                    'Branding Iron Bistro',
                    '420 W Sioux Ave, Unit 4, 605-494-3333. Google lists it at 4.7 stars from about 410 reviews.',
                    'http://brandingironbistro.com/'),
                   ('Steakhouse · 4.5 stars',
                    'Mad Mary’s Steakhouse & Saloon',
                    '110 E Dakota Ave, 605-224-6469. Google lists it at 4.5 stars from about 635 reviews.',
                    'https://madmaryssteakhouse.com/'),
                   ('Barbecue · 4.5 stars',
                    'Richie Z’s Brickhouse BBQ & Grill',
                    '401 S Central Ave, 605-494-0414. Google lists it at 4.5 stars from about 733 reviews.',
                    'http://www.richiezsbbq.com/')]},
 'explore': {'title': 'The Capitol and the river.',
             'intro': 'We could not verify hours at other attractions, so check before you go.',
             'items': [('South Dakota State Capitol',
                        'At 500 E. Capitol Ave. The state’s Capitol page lists the building as open to the public 8 a.m. to 5 p.m., with longer '
                        'hours from the Wednesday before Thanksgiving through the end of the legislative session. Guided tours run daily but must be '
                        'booked at least 48 business hours ahead, at 605-773-3688, and self-guided booklets are available.',
                        'https://boa.sd.gov/capitol/capitol-tour-office.aspx',
                        'Capitol tours'),
                       ('The Missouri River',
                        'The river and its reservoir are the setting for the town; we did not verify specific parks, trails or boat access.',
                        'https://www.pierre.org/',
                        'Visit Pierre'),
                       ('Downtown Pierre',
                        'Dakota Avenue has Mad Mary’s and La Minestra; we did not verify other attractions.',
                        'https://www.pierre.org/',
                        'Visit Pierre')]},
 'events': {'url': 'https://www.pierre.org/',
            'button': 'See Pierre events',
            'cards': [('Winter', 'Legislative session', 'The Capitol keeps longer hours and hotels fill; confirm dates.'),
                      ('Summer', 'River season', 'Check local listings for river events.'),
                      ('Winter', 'Cold and wind', 'Check the forecast; prairie winters are hard.')]},
 'itinerary': {'intro': 'A sample Pierre weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The Capitol and a steak',
                         [('Morning', 'Land at KPIR, fuel at Mustang Aviation, pick up a car.'),
                          ('Afternoon', 'A guided tour of the State Capitol, booked in advance.'),
                          ('Evening', 'Dinner at Cattleman’s Club Steakhouse.')]),
                        ('SUNDAY',
                         'The river and home',
                         [('Morning', 'Breakfast, then a walk by the river.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.7; check NOTAMs.'),
          ('Birds', 'AirNav notes birds on and near the airport.'),
          ('Book the tour', 'Capitol tours need 48 business hours of notice.'),
          ('Car needed', 'The Capitol and restaurants are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Capitol and river · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
