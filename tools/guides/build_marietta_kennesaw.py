"""Generate docs/marietta-kennesaw/index.html: Marietta & Kennesaw Mountain (KRYY). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'marietta-kennesaw',
 'name': 'Marietta & Kennesaw Mountain',
 'state': 'Georgia',
 'number': 510,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KRYY',
 'nm': 283,
 'flight_time': '~1 hr 56 <small>min</small>',
 'style': 'Car needed',
 'place': 'Marietta, Georgia',
 'description': 'Marietta and Kennesaw from Cobb County-McCollum Field (KRYY): Civil War history at Kennesaw Mountain, Marietta Square and the '
                'Battery Atlanta.',
 'lede': 'Civil War history and a historic square northwest of Atlanta.',
 'intro': 'Cobb County–McCollum Field (KRYY) is about 21 miles northwest of Atlanta, which puts it close to Marietta, Kennesaw Mountain National '
          'Battlefield Park and the Southern Museum of Civil War and Locomotive History. It has a 6,295-ft runway and a tower. The Battery Atlanta '
          'and Truist Park are in Cumberland, a short drive south.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A towered field with a 6,295-foot runway.',
            'intro': 'KRYY has a 6,295 x 100 ft runway at about 1,040 ft elevation, with ATIS 128.125, CTAF 125.9 and UNICOM 122.7. AirNav lists a '
                     'landing fee for transient aircraft over 6,000 lb and for all transient aircraft between 2100 and 0600 local. FBOs listed: '
                     'Ascension FBO and Aero Atlanta Flight Center. We did not verify fuel prices, crew cars or hours: call ahead.',
            'fbo': ['Ascension FBO', '770-422-4300', 'Also listed: Aero Atlanta Flight Center 770-422-2376', 'https://www.airnav.com/airport/KRYY'],
            'notes': ['Landing fee: see AirNav and confirm with the airport.',
                      'Brief the Atlanta Class B and the nearby airspace.',
                      'For Buckhead and Midtown use KPDK (main Atlanta guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport about 21 miles northwest of Atlanta. Marietta Square and Kennesaw Mountain are close by car; we did '
                      'not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Marietta.',
          'intro': 'The Omni is at the Battery near Truist Park; the others are in Marietta. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Omni Hotel at the Battery Atlanta',
                     '2625 Circle 75 Pkwy SE. Google lists it at 4.6 stars from about 2,079 reviews. 678-567-7327.',
                     'https://www.omnihotels.com/hotels/atlanta-battery'),
                    ('Hotel · 4.5 stars',
                     'Drury Inn & Suites Atlanta Marietta',
                     '1170 Powers Ferry Pl. Google lists it at 4.5 stars from about 1,931 reviews. 770-612-0900.',
                     'https://www.druryhotels.com/locations/atlanta-ga/drury-inn-and-suites-atlanta-marietta'),
                    ('Hotel · 4.3 stars',
                     'Hampton Inn & Suites Atlanta/Marietta',
                     '2136 Kingston Ct. Google lists it at 4.3 stars from about 813 reviews. 678-460-1160.',
                     'https://www.hilton.com/en/hotels/atltthx-hampton-suites-atlanta-marietta/'),
                    ('Hotel · 4.1 stars',
                     'Hilton Atlanta/Marietta Hotel & Conference Center',
                     '500 Powder Springs St. Google lists it at 4.1 stars from about 2,178 reviews. 770-427-2500.',
                     'https://www.hilton.com/en/hotels/atlmahf-hilton-atlanta-marietta-hotel-and-conference-center/')]},
 'eat': {'title': 'Restaurants on and around Marietta Square.',
         'intro': 'These have the best Google ratings among Marietta restaurants with a good number of reviews. These have the best Google ratings '
                  'among restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Kiosco Marietta Square',
                    '48 Powder Springs St. Google lists it at 4.9 stars from about 885 reviews. 770-485-5683.',
                    'https://kioscomariettasquare.com/'),
                   ('Restaurant · 4.9 stars',
                    'Antika',
                    '34 Powder Springs St. Google lists it at 4.9 stars from about 168 reviews. 678-496-0752.',
                    'https://www.antikamarietta.com/'),
                   ('Restaurant · 4.7 stars',
                    'Spring Restaurant',
                    '36 Mill St. Google lists it at 4.7 stars from about 602 reviews. 678-540-2777.',
                    'http://springmarietta.com/'),
                   ('Restaurant · 4.6 stars',
                    'Marietta Proper',
                    '9 W Park Square. Google lists it at 4.6 stars from about 963 reviews. 678-744-2882.',
                    'https://www.mariettaproper.com/')]},
 'explore': {'title': 'A battlefield, a locomotive museum and a town square.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Kennesaw Mountain National Battlefield Park',
                        '900 Kennesaw Mountain Dr; Google lists it at 4.8 stars from about 7,090 reviews. A National Park Service site with trails '
                        'and a summit.',
                        'https://www.nps.gov/kemo/',
                        'Kennesaw Mountain park'),
                       ('Southern Museum of Civil War and Locomotive History',
                        '2829 Cherokee St NW, Kennesaw; Google lists it at 4.7 stars from about 1,094 reviews.',
                        'http://www.southernmuseum.org/',
                        'Southern Museum'),
                       ('Marietta Square',
                        'A historic town square with shops and restaurants; Google lists it at 4.7 stars from about 6,846 reviews.',
                        'http://www.mariettaga.gov/',
                        'Marietta'),
                       ('Marietta History Center',
                        '1 Depot St; Google lists it at 4.8 stars from about 172 reviews. Check hours.',
                        'http://www.mariettahistory.org/',
                        'Marietta History Center')]},
 'events': {'url': 'https://www.nps.gov/kemo/',
            'button': 'See Kennesaw Mountain',
            'cards': [('Spring and fall', 'Hiking', 'The best seasons for the mountain trails.'),
                      ('Summer', 'Heat', 'Go early for the summit.'),
                      ('Year round', 'Museums', 'The Southern Museum and the History Center work in any weather.')]},
 'itinerary': {'intro': 'A sample Marietta weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'History',
                         [('Morning', 'Fly in to KRYY and take a car to Kennesaw.'),
                          ('Afternoon', 'Southern Museum and Marietta Square.'),
                          ('Evening', 'Dinner on the square at Kiosco or Antika.')]),
                        ('SUNDAY', 'The mountain', [('Morning', 'Kennesaw Mountain trails.'), ('Afternoon', 'Back to KRYY and fly home.')])]},
 'know': [('Airport', 'KRYY is about 21 miles northwest of Atlanta.'),
          ('Car', 'Car needed.'),
          ('Landing fee', 'Listed for some transient aircraft: confirm.'),
          ('Other guide', 'For Buckhead and Midtown see the main Atlanta guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Civil War history and Marietta Square · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
