"""Generate docs/rutland/index.html: Rutland & Killington (KRUT).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Modern Aviation phone from airport directories and AirNav's attendance remark. The Vermont Marble Museum appears to have closed in 2024, so it is not recommended. Killington is a nearby ski resort; we did not verify its operating dates. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, courtesy cars, Paramount Theatre schedule, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'rutland',
 'name': 'Rutland & Killington',
 'state': 'Vermont',
 'number': 416,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KRUT',
 'nm': 654,
 'flight_time': '~4 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Rutland, Vermont',
 'description': 'The gateway to Killington skiing and central Vermont, with a downtown theatre and well-reviewed local restaurants, from an airport '
                'with an approach-lit runway and a Modern Aviation FBO.',
 'lede': 'The gateway to Killington and central Vermont.',
 'intro': 'Rutland is Vermont’s second-largest city and the gateway to the Killington ski resort, a short drive east. Rutland Southern Vermont '
          'Regional (KRUT) is a non-towered field with a 5,304-ft runway, an approach lighting system on runway 19 and Modern Aviation on the field. '
          'Downtown has an historic theatre and well-reviewed local restaurants.',
 'pills': ['Stays', 'Outdoors', 'Dining'],
 'flight': {'title': 'A 5,304-ft runway with an approach lighting system and Modern Aviation.',
            'intro': 'KRUT has no control tower; the CTAF and UNICOM are 122.8, with an AWOS-3PT on 118.375. Field elevation is about 787 ft. Runway '
                     '1/19 is 5,304 by 100 ft of grooved asphalt with a MALSR on runway 19, and runway 13/31 is 3,169 by 75 ft. AirNav lists 100LL '
                     'and Jet A, attendance 0700 to 1930, and major airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Modern Aviation',
                    '1004 Airport Road, North Clarendon, per airport directories',
                    '802-773-3348',
                    'https://www.airnav.com/airport/KRUT'],
            'notes': ['AirNav lists the same number for after-hours service. It also lists Type I and Type IV deicing.',
                      'AirNav notes an engineered material arresting system at the departure end of runway 19, a noise-sensitive area southeast of '
                      'the field and birds on and near the airport.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Rutland and Killington are each a drive from the field. Ask Modern Aviation about a courtesy car, or plan on a '
                      'rental car or a ride share. In snow season, check road conditions before heading up the mountain.'},
 'stay': {'title': 'Inns in Rutland and in Killington.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability. Several of the best-rated '
                   'places are in West Rutland or at Killington, each a drive from town.',
          'cards': [('Inn · 4.8 stars',
                     'The Paw House Inn & Dog Friendly Cottages',
                     '1376 Clarendon Ave, West Rutland, 802-558-2661. Google lists it at 4.8 stars from about 293 reviews.',
                     'https://www.pawhouseinn.com/'),
                    ('Killington · 4.8 stars',
                     'Après Inn Killington',
                     '1784 Killington Rd, Killington, 802-422-3305. Google lists it at 4.8 stars from about 159 reviews.',
                     'http://www.apresinnkillington.com/'),
                    ('Killington · 4.6 stars',
                     'Inn at Long Trail',
                     '709 US-4, Killington, 802-775-7181. Google lists it at 4.6 stars from about 361 reviews.',
                     'http://www.innatlongtrail.com/'),
                    ('Best Western · 4.5 stars',
                     'Best Western Inn & Suites Rutland-Killington',
                     '5 Best Western Pl, Rutland, 802-773-3200. Google lists it at 4.5 stars from about 744 reviews.',
                     None)]},
 'eat': {'title': 'A sandwich shop, a grille and local restaurants.',
         'intro': 'These have the best Google ratings among Rutland restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Sandwiches · 4.9 stars',
                    'The Sandwich Shoppe',
                    '56½ Merchants Row, 802-773-2580. Google lists it at 4.9 stars from about 460 reviews.',
                    None),
                   ('Grille · 4.8 stars',
                    'West St. Grille',
                    '121 West St, 802-747-4848. Google lists it at 4.8 stars from about 201 reviews.',
                    'http://www.weststgrille.com/'),
                   ('Local · 4.6 stars',
                    'Roots the Restaurant',
                    '55 Washington St, 802-747-7414. Google lists it at 4.6 stars from about 762 reviews.',
                    'http://rootsrutland.com/'),
                   ('Japanese · 4.6 stars',
                    'Tokyo House',
                    '106 West St, 802-786-8080. Google lists it at 4.6 stars from about 569 reviews.',
                    'http://www.tokyohousevermont.com/')]},
 'explore': {'title': 'Killington and downtown Rutland.',
             'intro': 'We did not verify operating dates or hours for these, so check before you go. The Vermont Marble Museum in nearby Proctor '
                      'appears to have closed permanently in 2024, so we do not recommend it.',
             'items': [('Killington',
                        'Killington Resort is a short drive from Rutland and is the area’s main winter draw; we did not verify its current season or '
                        'lift status.',
                        'https://www.killington.com/',
                        'Killington'),
                       ('Paramount Theatre',
                        'Downtown Rutland’s historic theatre hosts shows; we did not verify its schedule.',
                        'https://www.paramountvt.org/',
                        'Paramount Theatre'),
                       ('Downtown Rutland',
                        'Merchants Row and West Street have the sandwich shop and grille; we did not verify other attractions.',
                        'https://www.rutlandvermont.com/',
                        'Rutland Region')]},
 'events': {'url': 'https://www.rutlandvermont.com/',
            'button': 'See Rutland events',
            'cards': [('Winter', 'Ski season', 'Killington skiing depends on snow; confirm dates.'),
                      ('Early fall', 'Foliage', 'Fall color is the busy season; book rooms early.'),
                      ('Late summer', 'Vermont State Fair', 'Held in Rutland in late summer; confirm dates.')]},
 'itinerary': {'intro': 'A sample Rutland weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Killington or downtown',
                         [('Morning', 'Land at KRUT, fuel at Modern Aviation, pick up a car.'),
                          ('Afternoon', 'Killington in ski season, or downtown Rutland.'),
                          ('Evening', 'Dinner at West St. Grille.')]),
                        ('SUNDAY',
                         'A sandwich and home',
                         [('Morning', 'Breakfast or lunch at The Sandwich Shoppe.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Arresting system', 'An EMAS is at the departure end of runway 19.'),
          ('Winter', 'Deicing is listed; check road conditions to Killington.'),
          ('Car needed', 'Killington and downtown are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Gateway to Killington · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
