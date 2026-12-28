"""Generate docs/cedar-rapids/index.html: Cedar Rapids & Czech Village (KCID).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the National Czech & Slovak Museum & Library site footer as reported in search results; Signature phone from airport directories. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: museum admission, Brucemore tours, FBO services, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'cedar-rapids',
 'name': 'Cedar Rapids & Czech Village',
 'state': 'Iowa',
 'number': 403,
 'reviewed': 'December 28, 2026',
 'researched': 'December 28, 2026',
 'airport': 'KCID',
 'nm': 780,
 'flight_time': '~5 hr 20 <small>min</small>',
 'style': 'Car needed',
 'place': 'Cedar Rapids, Iowa',
 'description': 'The National Czech & Slovak Museum, a downtown restaurant scene and a Class C airport with an 8,600-ft runway and a Signature FBO, '
                'in eastern Iowa.',
 'lede': 'Czech heritage, downtown dinners and a big airport.',
 'intro': 'Cedar Rapids is Iowa’s second city, about 780 nm from Myrtle Beach. The Eastern Iowa Airport (KCID) is a towered Class C airport with an '
          '8,600-ft runway, an ILS and a Signature FBO. The National Czech & Slovak Museum & Library anchors the city’s Czech heritage, and downtown '
          'has several of the best-rated restaurants we found in Iowa.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered Class C with a Signature FBO.',
            'intro': 'KCID has a control tower: tower 118.7 and ground 121.6, both listed 0500 to 2330, with ATIS 124.15 and Cedar Rapids Approach '
                     '119.7. Field elevation is about 854 ft. Runway 9/27 is 8,600 by 150 ft of grooved concrete and runway 13/31 is 6,200 by 150 '
                     'ft. AirNav lists 100LL and Jet A, with 100LL self-serve west of the general aviation apron, and attendance 0500 to 2330. The '
                     'FAA data was effective December 24, 2026.',
            'fbo': ['Signature Flight Support', 'Full-service FBO, per airport directories', '319-366-1925', 'https://www.airnav.com/airport/KCID'],
            'notes': ['When the tower is closed, AirNav says to announce intentions on the CTAF five minutes before runway use, especially during '
                      'snow and ice removal; fuel service after hours is 319-366-1925.',
                      'AirNav’s remarks note birds on and near the airport.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown and Czech Village are each a drive from the airport. Ask Signature about a courtesy car, or plan on a rental car or '
                      'a ride share.'},
 'stay': {'title': 'Airport-area and downtown hotels.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('IHG · 4.6 stars',
                     'avid hotel Cedar Rapids South - Airport Area',
                     '645 America Dr SW, 319-826-3283. Google lists it at 4.6 stars from about 386 reviews.',
                     None),
                    ('Hilton · 4.5 stars',
                     'Hilton Garden Inn Cedar Rapids',
                     '4640 N River Blvd NE, 319-378-7404. Google lists it at 4.5 stars from about 358 reviews.',
                     None),
                    ('Hilton · 4.2 stars',
                     'Hampton Inn & Suites Cedar Rapids - North',
                     '1130 Park Pl NE, 319-832-1130. Google lists it at 4.2 stars from about 689 reviews.',
                     None),
                    ('Convention hotel · 4.1 stars',
                     'Radisson Hotel Cedar Rapids',
                     '1200 Collins Rd NE, 319-497-1615. Google lists it at 4.1 stars from about 1,660 reviews.',
                     None)]},
 'eat': {'title': 'Downtown restaurants and a brewery.',
         'intro': 'These have the best Google ratings among Cedar Rapids restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Downtown · 4.8 stars',
                    'Cobble Hill',
                    '219 2nd St SE, 319-366-3177. Google lists it at 4.8 stars from about 868 reviews.',
                    'http://www.cobblehillrestaurant.com/'),
                   ('Eatery · 4.8 stars',
                    'Citywalk Eatery',
                    '102 2nd St SE, 319-200-3574. Google lists it at 4.8 stars from about 793 reviews.',
                    'https://citywalkeatery.com/'),
                   ('Tavern · 4.7 stars',
                    'The Map Room',
                    '416 3rd St SE, 319-362-0417. Google lists it at 4.7 stars from about 1,500 reviews.',
                    'http://www.maproomcr.com/'),
                   ('Brewery · 4.6 stars',
                    'Big Grove Brewery & Taproom',
                    '170 1st St SW, 319-200-8674. Google lists it at 4.6 stars from about 806 reviews.',
                    'https://biggrove.com/')]},
 'explore': {'title': 'Czech heritage and the arts.',
             'intro': 'Hours are from each site as reported in December 2026; check before you go.',
             'items': [('National Czech & Slovak Museum & Library',
                        'At 1400 Inspiration Place SW, 319-362-8500. The museum’s site lists museum hours of 9:30 a.m. to 4 p.m. Monday to Saturday '
                        'and noon to 4 on Sunday, and the library Tuesday to Saturday 9:30 to 4, with appointments recommended for research. We did '
                        'not verify current admission, so check the site.',
                        'https://ncsml.org/',
                        'NCSML'),
                       ('Brucemore',
                        'A historic mansion and estate in the city; we did not verify its tour schedule, so check its site before you plan around '
                        'it.',
                        'https://www.brucemore.org/',
                        'Brucemore'),
                       ('Downtown and NewBo',
                        'The restaurants above are in the downtown and Czech Village area along the Cedar River.',
                        'https://www.corridorcvb.org/',
                        'Corridor visitors bureau')]},
 'events': {'url': 'https://www.corridorcvb.org/',
            'button': 'See Cedar Rapids events',
            'cards': [('Year round', 'The museum', 'Open most days; check holidays.'),
                      ('Summer', 'Festivals', 'The area has Czech and arts festivals; dates not verified.'),
                      ('Winter', 'Snow', 'Check the forecast; Iowa winters are hard.')]},
 'itinerary': {'intro': 'A sample Cedar Rapids weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Czech heritage and dinner',
                         [('Morning', 'Land at KCID, fuel at Signature, pick up a car.'),
                          ('Afternoon', 'The National Czech & Slovak Museum.'),
                          ('Evening', 'Dinner at Cobble Hill.')]),
                        ('SUNDAY',
                         'The riverfront and home',
                         [('Morning', 'Brunch downtown, then a walk by the Cedar River.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered Class C', 'Tower hours are listed 0500 to 2330; check NOTAMs.'),
          ('Birds', 'AirNav notes birds on and near the airport.'),
          ('Museum hours', 'The museum is closed to visitors mornings on Sunday; it opens at noon.'),
          ('Car needed', 'Downtown is a drive from the airport.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
