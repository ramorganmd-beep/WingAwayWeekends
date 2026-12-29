"""Generate docs/carson-city/index.html: Carson City & Lake Tahoe (KCXP).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from AirNav.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'carson-city',
 'name': 'Carson City & Lake Tahoe',
 'state': 'Nevada',
 'number': 459,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KCXP',
 'nm': 1982,
 'flight_time': '~13 hr 29 <small>min</small>',
 'style': 'Car needed',
 'place': 'Carson City, Nevada',
 'description': 'Nevada’s small capital, with a railroad museum and a historic main street, a short drive from Lake Tahoe and Virginia City, from a '
                '6,101-ft runway.',
 'lede': 'A small capital near Lake Tahoe.',
 'intro': 'Carson City is Nevada’s capital, a small city at the foot of the Sierra with a historic downtown, the Nevada State Railroad Museum and '
          'Basque dining, and Lake Tahoe and Virginia City within a drive. Carson Airport (KCXP) is a non-towered field about three miles northeast '
          'of town with a 6,101-ft runway and two FBOs listed by directories.',
 'pills': ['History', 'Scenic views', 'Dining'],
 'flight': {'title': 'A 6,101-ft runway with fuel and a short drive to Tahoe.',
            'intro': 'KCXP has no control tower; the CTAF and UNICOM are 123.0, with an AWOS-3PT on 119.925. Field elevation is about 4,704 ft. '
                     'Runway 9/27 is 6,101 by 75 ft of grooved asphalt with PAPI and REIL at both ends; runway 27 is preferred in calm wind. AirNav '
                     'lists 100LL and Jet A, major airframe service and attendance from 0600 to 2000, and notes a cold temperature airport and noise '
                     'abatement procedures, including a turn to heading 085 after takeoff on runway 9 and holding it until crossing Highway 50. The '
                     'FAA data was effective December 24, 2026.',
            'fbo': ['Stellar Aviation of Carson City',
                    '2640 College Pkwy, per AirNav',
                    '775-877-5099',
                    'https://www.airnav.com/airport/KCXP/STELLAR'],
            'notes': ['AirNav also lists Mountain West Aviation, 775-883-1500, as an operator on the field; directories conflict on the FBO lineup.',
                      'Density altitude matters at 4,700 ft, and Sierra winds can be strong; read the noise-abatement remarks before departure.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown is a short drive from the field. Plan on a rental car or a ride share; Lake Tahoe is a drive over the mountain.'},
 'stay': {'title': 'Where to stay near Carson City.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Suites · 4.5 stars',
                     'Staybridge Suites Carson City - Tahoe Area',
                     '972 Retail Ct, 775-350-7339. Google lists it at 4.5 stars from about 292 reviews.',
                     None),
                    ('Hampton · 4.4 stars',
                     'Hampton Inn & Suites Carson City',
                     '10 Hospitality Way, 775-885-8800. Google lists it at 4.4 stars from about 799 reviews.',
                     None),
                    ('Courtyard · 4.1 stars',
                     'Courtyard by Marriott Carson City',
                     '3870 S Carson St, 775-887-9900. Google lists it at 4.1 stars from about 731 reviews.',
                     None),
                    ('Super 8 · 4.1 stars',
                     'Super 8 by Wyndham Carson City/Lake Tahoe',
                     '2829 S Carson St, 775-430-5149. Google lists it at 4.1 stars from about 816 reviews.',
                     None)]},
 'eat': {'title': 'Basque dining and old-fashioned diners.',
         'intro': 'These have the best Google ratings among Carson City restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Basque · 4.7 stars',
                    'Villa Basque Café',
                    '730 Basque Way, 775-884-4451. Google lists it at 4.7 stars from about 1,090 reviews.',
                    'http://villabasquecafe.com/'),
                   ('Vietnamese · 4.7 stars',
                    'Nam Vietnamese Kitchen',
                    '1442 E William St, 775-297-3092. Google lists it at 4.7 stars from about 163 reviews.',
                    'http://www.namcarson.com/'),
                   ('Diner · 4.5 stars',
                    'The Cracker Box Diner',
                    '402 E William St, 775-882-4556. Google lists it at 4.5 stars from about 1,560 reviews.',
                    'http://thecrackerboxdiner.com/'),
                   ('Steakhouse · 4.5 stars',
                    'Duke’s Steakhouse',
                    '3800 S Carson St, 775-886-1664. Google lists it at 4.5 stars from about 462 reviews.',
                    'https://casinofandango.com/')]},
 'explore': {'title': 'Trains, a mint-era capital and a lake.',
             'intro': 'We did not verify hours or seasonal operations, so check before you go.',
             'items': [('Nevada State Railroad Museum',
                        'A railroad museum with historic locomotives and excursion trains on some days; check the schedule.',
                        'https://dcnr.nv.gov/',
                        'Nevada State Parks'),
                       ('Nevada State Capitol and downtown',
                        'A historic capitol and Carson Street with shops and restaurants; we did not verify hours.',
                        'https://visitcarsoncity.com/',
                        'Visit Carson City'),
                       ('Lake Tahoe',
                        'The lake is a drive over the mountain from town; check road conditions in winter.',
                        'https://visitcarsoncity.com/',
                        'Visit Carson City')]},
 'events': {'url': 'https://visitcarsoncity.com/',
            'button': 'See Carson City',
            'cards': [('Summer', 'Lake season', 'Summer is the main season for Tahoe.'),
                      ('Fall', 'Mild and clear', 'Fall brings color and fewer crowds.'),
                      ('Winter', 'Snow in the Sierra', 'Mountain roads can be icy; check conditions.')]},
 'itinerary': {'intro': 'A sample Carson City weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Trains and downtown',
                         [('Morning', 'Land at KCXP, fuel up, pick up a car.'),
                          ('Afternoon', 'The railroad museum and Carson Street.'),
                          ('Evening', 'Dinner at Villa Basque Café.')]),
                        ('SUNDAY', 'Lake Tahoe and home', [('Morning', 'A drive to Lake Tahoe.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Noise abatement', 'Read AirNav remarks on runway 9 and 27 departures.'),
          ('Density altitude', 'The field sits near 4,700 ft.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A small capital near Lake Tahoe · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
