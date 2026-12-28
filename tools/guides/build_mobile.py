"""Generate docs/mobile/index.html: Mobile & the Battleship (KBFM).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Signature phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'mobile',
 'name': 'Mobile & the Battleship',
 'state': 'Alabama',
 'number': 432,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KBFM',
 'nm': 499,
 'flight_time': '~3 hr 24 <small>min</small>',
 'style': 'Car needed',
 'place': 'Mobile, Alabama',
 'description': 'The birthplace of Mardi Gras in America, a battleship memorial park on the bay and a strong downtown dining scene, from a towered '
                'airport with a 9,618-ft runway.',
 'lede': 'Mardi Gras roots, a battleship and Gulf Coast food.',
 'intro': 'Mobile is Alabama’s Gulf Coast city, known for the oldest Mardi Gras celebration in the country, a historic downtown and the USS Alabama '
          'Battleship Memorial Park across the bay. Mobile Downtown (KBFM) is a towered airport with a 9,618-ft runway, an approach lighting system '
          'on runway 32 and Signature Aviation on the field, a short drive from downtown.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered field with a 9,618-ft runway and Signature Aviation.',
            'intro': 'KBFM has a control tower; the CTAF is 118.8 when it is closed, the ATIS is 135.575 and UNICOM is 122.95. Field elevation is '
                     'about 26 ft. Runway 14/32 is 9,618 by 150 ft with a MALSR on runway 32, and runway 18/36 is 7,800 by 150 ft. AirNav lists '
                     '100LL and Jet A, major airframe service and attendance 0700 to 2300. The FAA data was effective December 24, 2026.',
            'fbo': ['Signature Aviation', '2495 Michigan Ave., per airport directories', '251-433-2800', 'https://www.airnav.com/airport/KBFM'],
            'notes': ['AirNav notes that field conditions are not maintained when the tower is closed; for a clearance when the tower is closed, '
                      'call Mobile Approach at 251-662-6236.',
                      'The 251-431-6762 number in some listings is the weather line, not the FBO.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Mobile is a short drive from the field. Ask Signature about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Mobile.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hampton · 4.4 stars',
                     'Hampton Inn & Suites Mobile Airport University Area',
                     '525 Providence Park Dr E, 251-776-5866. Google lists it at 4.4 stars from about 782 reviews.',
                     None),
                    ('Holiday Inn Express · 4.3 stars',
                     'Holiday Inn Express & Suites Mobile - University Area',
                     '109 Long St, 251-241-9979. Google lists it at 4.3 stars from about 462 reviews.',
                     None),
                    ('Tru · 4.2 stars',
                     'Tru by Hilton Mobile',
                     '1492 Satchel Paige Dr, 251-385-5660. Google lists it at 4.2 stars from about 918 reviews.',
                     None),
                    ('Marriott · 4.0 stars',
                     'Mobile Marriott',
                     '3101 Airport Blvd, 251-476-6400. Google lists it at 4.0 stars from about 1,440 reviews.',
                     None)]},
 'eat': {'title': 'Southern food downtown on Dauphin Street.',
         'intro': 'These have the best Google ratings among Mobile restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Southern · 4.7 stars',
                    'The Noble South',
                    '203 Dauphin St, 251-690-6824. Google lists it at 4.7 stars from about 1,030 reviews.',
                    'https://thenoblesouthrestaurant.com/'),
                   ('Seafood · 4.7 stars',
                    'The Juicy Crab Mobile',
                    '3250 Airport Blvd, 251-300-8397. Google lists it at 4.7 stars from about 2,280 reviews.',
                    'https://www.thejuicycrab.com/'),
                   ('Fine dining · 4.6 stars',
                    'Dauphin’s',
                    '107 St Francis St, 251-444-0200. Google lists it at 4.6 stars from about 2,490 reviews.',
                    'http://www.godauphins.com/'),
                   ('Eclectic · 4.6 stars',
                    'Squid Ink Eclectic Eats and Drinks',
                    '102 Dauphin St, 251-405-0031. Google lists it at 4.6 stars from about 1,990 reviews.',
                    'http://www.squidinkeats.com/')]},
 'explore': {'title': 'A battleship and Mardi Gras history.',
             'intro': 'We did not verify hours or admission for any of these, so check before you go.',
             'items': [('USS Alabama Battleship Memorial Park',
                        'A WWII battleship and a submarine on Mobile Bay; check its site for hours and admission.',
                        'https://www.ussalabama.com/',
                        'USS Alabama'),
                       ('Downtown Mobile',
                        'Dauphin Street and the surrounding blocks have the restaurants, bars and historic buildings; we did not verify individual '
                        'hours.',
                        'https://www.mobile.org/',
                        'Visit Mobile'),
                       ('Mardi Gras in Mobile',
                        'The city’s Mardi Gras tradition is the oldest in the country; there is a museum devoted to it, but we did not verify its '
                        'hours.',
                        'https://www.mobile.org/',
                        'Visit Mobile')]},
 'events': {'url': 'https://www.mobile.org/',
            'button': 'See Mobile events',
            'cards': [('Late winter', 'Mardi Gras', 'Parades run in the weeks before Lent; hotels fill, so book early.'),
                      ('Fall', 'Mild weather', 'Fall is comfortable on the Gulf Coast.'),
                      ('Summer', 'Heat and storms', 'Summer is hot and storm-prone; check weather.')]},
 'itinerary': {'intro': 'A sample Mobile weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'A battleship and downtown',
                         [('Morning', 'Land at KBFM, fuel up, pick up a car.'),
                          ('Afternoon', 'The USS Alabama.'),
                          ('Evening', 'Dinner at The Noble South.')]),
                        ('SUNDAY',
                         'Downtown and home',
                         [('Morning', 'Walk Dauphin Street and the historic district.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 135.575; when the tower is closed, use CTAF 118.8.'),
          ('Tower closed', 'Field conditions are not maintained when the tower is closed.'),
          ('Mardi Gras', 'Hotels fill in the weeks before Lent.'),
          ('Car needed', 'Downtown and the park are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mardi Gras roots, a battleship and Gulf Coast food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
