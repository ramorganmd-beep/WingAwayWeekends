"""Generate docs/montgomery/index.html: Montgomery & the Civil Rights Trail (KMGM).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Montgomery Aviation phone from airport directories (the lease was reported expiring in an October 2024 RFI).
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'montgomery',
 'name': 'Montgomery & the Civil Rights Trail',
 'state': 'Alabama',
 'number': 433,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMGM',
 'nm': 385,
 'flight_time': '~2 hr 37 <small>min</small>',
 'style': 'Car needed',
 'place': 'Montgomery, Alabama',
 'description': 'A capital city central to the civil rights movement, with memorials, museums and historic sites, from a towered airport with a '
                '9,020-ft runway and a 24-hour FBO.',
 'lede': 'A capital city and the civil rights story.',
 'intro': 'Montgomery is Alabama’s capital and a central place in the civil rights movement, with the Legacy Museum, the National Memorial for Peace '
          'and Justice, the Rosa Parks Museum and the state Capitol. Montgomery Regional (KMGM) is a towered airport shared with the Alabama Air '
          'National Guard, with a 9,020-ft runway and a general aviation FBO.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered field with a 9,020-ft runway and a 24-hour FBO.',
            'intro': 'KMGM has a control tower; the CTAF is 119.7 when it is closed, the ATIS is 120.675 and UNICOM is 122.95. Field elevation is '
                     'about 221 ft. Runway 10/28 is 9,020 by 150 ft of grooved asphalt with a MALSR on both ends, and runway 3/21 is 4,011 by 150 '
                     'ft. AirNav lists 100LL and Jet A, major airframe service and continuous attendance. The FAA data was effective December 24, '
                     '2026.',
            'fbo': ['Montgomery Aviation',
                    '4525 Selma Hwy, per airport directories; the airport has said the FBO lease was expiring, so confirm the operator',
                    '334-288-7334',
                    'https://www.airnav.com/airport/KMGM'],
            'notes': ['AirNav lists arresting gear at both runway ends and notes that air carrier and large military aircraft should not taxi on '
                      'runway 3/21.',
                      'The Alabama Air National Guard operates from the field.',
                      'Call before you land to confirm the current FBO and its hours, fuel prices, ramp fees and courtesy cars.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Montgomery is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Montgomery.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Home2 · 4.6 stars',
                     'Home2 Suites by Hilton Montgomery Downtown',
                     '155 Columbus St, 334-801-9600. Google lists it at 4.6 stars from about 228 reviews.',
                     None),
                    ('Renaissance · 4.5 stars',
                     'Renaissance Montgomery Hotel & Spa at the Convention Center',
                     '201 Tallapoosa St, 334-481-5000. Google lists it at 4.5 stars from about 3,960 reviews.',
                     None),
                    ('Drury · 4.5 stars',
                     'Drury Inn & Suites Montgomery',
                     '1124 Eastern Blvd, 334-273-1101. Google lists it at 4.5 stars from about 1,990 reviews.',
                     'https://www.druryhotels.com/'),
                    ('Spark · 4.5 stars',
                     'Spark by Hilton Montgomery EastChase',
                     '10150 Chantilly Pkwy, 334-356-5400. Google lists it at 4.5 stars from about 310 reviews.',
                     None)]},
 'eat': {'title': 'Southern cooking, Mediterranean and a bistro.',
         'intro': 'These have the best Google ratings among Montgomery restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Bistro · 4.7 stars',
                    'Double Down Bistro',
                    '3416 Atlanta Hwy, 334-239-7709. Google lists it at 4.7 stars from about 528 reviews.',
                    'https://doubledownbistro.com/'),
                   ('Middle Eastern · 4.7 stars',
                    'Jerusalem Restaurant',
                    '1055 Adams Ave, 334-593-1758. Google lists it at 4.7 stars from about 384 reviews.',
                    None),
                   ('Restaurant · 4.6 stars',
                    'Central Restaurant',
                    '129 Coosa St, 334-517-1155. Google lists it at 4.6 stars from about 1,340 reviews.',
                    'https://www.central129coosa.com/'),
                   ('Southern · 4.4 stars',
                    'Mrs B’s Home Cooking',
                    '415 Air Base Blvd, 334-676-2225. Google lists it at 4.4 stars from about 1,170 reviews.',
                    None)]},
 'explore': {'title': 'Memorials and museums.',
             'intro': 'Hours and ticketing differ by site, so check before you go.',
             'items': [('Legacy Museum and National Memorial for Peace and Justice',
                        'Two sites run by the Equal Justice Initiative that address slavery, lynching and racial justice; check the EJI site for '
                        'hours and tickets.',
                        'https://museumandmemorial.eji.org/',
                        'Equal Justice Initiative'),
                       ('Rosa Parks Museum',
                        'A museum at Troy University Montgomery on the site of Rosa Parks’s 1955 arrest; check its hours.',
                        'https://www.troy.edu/rosaparks',
                        'Rosa Parks Museum'),
                       ('Alabama State Capitol',
                        'The state Capitol stands at the top of Dexter Avenue; check the visitor schedule.',
                        'https://www.alabama.travel/',
                        'Alabama Tourism')]},
 'events': {'url': 'https://www.visitingmontgomery.com/',
            'button': 'See Montgomery events',
            'cards': [('Year-round', 'Museum visits', 'Sites are open year-round; check hours and book tickets ahead.'),
                      ('Spring', 'Mild weather', 'Spring is a pleasant time for walking tours.'),
                      ('Summer', 'Heat', 'Summer is hot; plan indoor stops.')]},
 'itinerary': {'intro': 'A sample Montgomery weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Memory and justice',
                         [('Morning', 'Land at KMGM, fuel up, pick up a car.'),
                          ('Afternoon', 'The Legacy Museum and the National Memorial.'),
                          ('Evening', 'Dinner at Central Restaurant.')]),
                        ('SUNDAY',
                         'Dexter Avenue and home',
                         [('Morning', 'The Rosa Parks Museum and the Capitol.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 120.675; when the tower is closed, use CTAF 119.7.'),
          ('Guard base', 'The Alabama Air National Guard operates from the field.'),
          ('FBO change', 'The FBO lease was reported expiring; confirm the operator.'),
          ('Car needed', 'The sites are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A capital city and the civil rights story · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
