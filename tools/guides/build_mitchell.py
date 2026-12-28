"""Generate docs/mitchell/index.html: Mitchell & the Corn Palace (KMHE).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Wright Brothers Aviation FBO name from airport directories (no direct phone confirmed; the after-hours attendant number is from the AirNav attendance remark); Corn Palace hours and free admission from its official site as reported in search results; Prehistoric Indian Village admission from its site. Hotel and restaurant ratings come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, courtesy cars, restaurant hours, Dakota Discovery Museum hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'mitchell',
 'name': 'Mitchell & the Corn Palace',
 'state': 'South Dakota',
 'number': 412,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMHE',
 'nm': 1077,
 'flight_time': '~7 hr 19 <small>min</small>',
 'style': 'Car needed',
 'place': 'Mitchell, South Dakota',
 'description': 'The Corn Palace, a free roadside landmark decorated in corn and grain, and an archeological village site, from a non-towered '
                'airport with a 6,701-ft runway and 24-hour 100LL.',
 'lede': 'A palace decorated in corn.',
 'intro': 'Mitchell, in eastern South Dakota off Interstate 90, is about 1,077 nm from Myrtle Beach. Mitchell Municipal (KMHE) is a non-towered '
          'field with a 6,701-ft runway and 24-hour 100LL. The Corn Palace is a free downtown landmark, and a prehistoric Native American village '
          'site is just north of town.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A 6,701-ft runway with an approach lighting system.',
            'intro': 'KMHE has no control tower; the CTAF and UNICOM are 122.8, with an ASOS on 124.175. Field elevation is about 1,304 ft. Runway '
                     '13/31 is 6,701 by 100 ft of asphalt with an approach lighting system on runway 31, and runway 18/36 is 5,513 by 100 ft. AirNav '
                     'lists 100LL and Jet A, with 100LL available 24 hours a day, and major airframe service. The FAA data was effective December '
                     '24, 2026.',
            'fbo': ['Wright Brothers Aviation', 'Fuel and services; phone not confirmed', '605-996-1228', 'https://www.airnav.com/airport/KMHE'],
            'notes': ['AirNav lists the attendant 0800 to 1800, and to call 605-996-1228 for the attendant at other hours.',
                      'AirNav notes migratory birds and ultralight activity on and near the airport.',
                      'Call to confirm fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The Corn Palace is in town, a drive from the field. Ask about a courtesy car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Hotels along Highland Way and Spruce Street.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hilton · 4.6 stars',
                     'Hampton Inn Mitchell',
                     '1920 Highland Way, 605-995-1575. Google lists it at 4.6 stars from about 770 reviews.',
                     None),
                    ('IHG · 4.5 stars',
                     'Holiday Inn Express & Suites Mitchell',
                     '810 E Spruce St, 605-292-9292. Google lists it at 4.5 stars from about 638 reviews.',
                     None),
                    ('Choice · 4.3 stars',
                     'Comfort Inn & Suites Mitchell I-90',
                     '2020 Highland Way, 605-990-2400. Google lists it at 4.3 stars from about 661 reviews.',
                     None),
                    ('Local · 4.3 stars',
                     'Thunderbird Lodge',
                     '1601 S Burr St, 605-996-6645. Google lists it at 4.3 stars from about 1,070 reviews.',
                     'http://thunderbird-lodge.com/')]},
 'eat': {'title': 'Mexican, a bistro and more.',
         'intro': 'These have the best Google ratings among Mitchell restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Mexican · 4.7 stars',
                    'El Columpio',
                    '804 E Spruce St, 605-990-4014. Google lists it at 4.7 stars from about 1,160 reviews.',
                    None),
                   ('Bistro · 4.7 stars',
                    'Bread And Vine Bistro',
                    '312 N Main St, 605-990-2233. Google lists it at 4.7 stars from about 362 reviews.',
                    'http://breadandvinebistro.com/'),
                   ('Mexican · 4.6 stars',
                    'Corona Village',
                    '1101 S Burr St, 605-996-9391. Google lists it at 4.6 stars from about 1,060 reviews.',
                    'https://www.coronavillagesd.com/'),
                   ('Mexican · 4.6 stars',
                    'Los 3 Amigos',
                    '1522 W Havens Ave, 605-292-0208. Google lists it at 4.6 stars from about 545 reviews.',
                    'http://los3amigossd.com/')]},
 'explore': {'title': 'The Corn Palace and a prehistoric village.',
             'intro': 'Hours and prices are from the sites as reported in December 2026; confirm before you go.',
             'items': [('The Corn Palace',
                        'At 604 N. Main St. The official site says visiting is free, with standard hours of 8 a.m. to 5 p.m. Monday to Saturday and '
                        'longer daily hours from Memorial Day to Labor Day. The exterior is decorated in corn and grain murals; a $1 entry fee was '
                        'discussed by the city council, with no action reported.',
                        'https://www.cornpalace.com/',
                        'Corn Palace'),
                       ('Mitchell Prehistoric Indian Village',
                        'At 3200 Indian Village Rd. The official site lists adult admission at $8, with reduced winter hours and last admission 30 '
                        'minutes before closing; check its hours page before you go.',
                        'https://mitchellindianvillage.org/visit',
                        'Indian Village'),
                       ('Dakota Discovery Museum',
                        'On the Dakota Wesleyan campus at 1200 W. University Ave; listings disagree on hours, so call 605-996-2122 first.',
                        'https://www.dakotadiscovery.com/',
                        'Discovery Museum')]},
 'events': {'url': 'https://www.cornpalace.com/',
            'button': 'See Corn Palace events',
            'cards': [('Late summer', 'Corn Palace Festival', 'A festival is traditionally held around the Palace; confirm dates.'),
                      ('Summer', 'Longer hours', 'The Palace keeps extended hours Memorial Day to Labor Day.'),
                      ('Winter', 'Cold and wind', 'Check the forecast; prairie winters are hard.')]},
 'itinerary': {'intro': 'A sample Mitchell weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The Palace and dinner',
                         [('Morning', 'Land at KMHE, fuel up, pick up a car.'),
                          ('Afternoon', 'The Corn Palace, then the Dakota Discovery Museum if open.'),
                          ('Evening', 'Dinner at El Columpio.')]),
                        ('SUNDAY',
                         'The village and home',
                         [('Morning', 'The Mitchell Prehistoric Indian Village, if open.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Fuel', '100LL is listed 24 hours; confirm Jet A.'),
          ('Birds and ultralights', 'AirNav notes both near the airport.'),
          ('Car needed', 'Town is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A roadside landmark · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
