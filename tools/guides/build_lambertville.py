"""Generate docs/lambertville/index.html: Lambertville & the Delaware River (KTTN).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories; flea market days from several listings.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'lambertville',
 'name': 'Lambertville & the Delaware River',
 'state': 'New Jersey',
 'number': 422,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KTTN',
 'nm': 442,
 'flight_time': '~3 hr 1 <small>min</small>',
 'style': 'Car needed',
 'place': 'Lambertville, New Jersey',
 'description': 'A Delaware River antiques town with a weekend flea market, canal towpath and a bridge to New Hope, from a towered airport with two '
                'FBOs and 24-hour fuel.',
 'lede': 'Antiques, a canal towpath and the bridge to New Hope.',
 'intro': 'Lambertville is a small riverside town in western New Jersey, known for antiques, restaurants and an old canal towpath, with New Hope, '
          'Pennsylvania just across the bridge. Trenton-Mercer (KTTN) is a towered airport with a 6,006-ft runway, an approach lighting system on '
          'runway 6 and two FBOs, FlightServ and Signature, about a dozen miles from town.',
 'pills': ['Shopping', 'Dining', 'Stays'],
 'flight': {'title': 'A towered field with 24-hour fuel and two FBOs.',
            'intro': 'KTTN has a control tower; the CTAF is 120.7 when the tower is closed, the ATIS is 126.775 and UNICOM is 122.95. Field '
                     'elevation is about 213 ft. Runway 6/24 is 6,006 by 150 ft of grooved asphalt with a MALSR on runway 6, and runway 16/34 is '
                     '4,800 by 150 ft. AirNav lists 100LL and Jet A with fuel available around the clock, major airframe service and attendance '
                     'continuous. The FAA data was effective December 24, 2026.',
            'fbo': ['FlightServ and Signature Aviation',
                    'Two FBOs on the field: FlightServ at 1000 Jack Stephan Way and Signature at 18 W Piper Ave, per airport directories',
                    '609-583-4705 (FlightServ) · 609-771-9500 (Signature)',
                    'https://www.airnav.com/airport/KTTN'],
            'notes': ['AirNav lists engineered material arresting systems at the ends of runways 16, 24 and 34.',
                      'Fuel prices vary widely between sources and listings; call before you buy.',
                      'Call the FBOs about ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Lambertville is a drive from the field. Ask either FBO about a courtesy car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Lambertville.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.9 stars',
                     'Chimney Hill Estate Inn',
                     '207 Goat Hill Rd, Lambertville, 609-397-1516. Google lists it at 4.9 stars from about 516 reviews.',
                     'https://chimneyhillestate.com/'),
                    ('Inn · 4.8 stars',
                     'Woolverton Inn',
                     '6 Woolverton Rd, Stockton, 609-397-0802. Google lists it at 4.8 stars from about 470 reviews.',
                     'https://www.woolvertoninn.com/'),
                    ('New Hope, PA · 4.8 stars',
                     'Porches on the Towpath',
                     '20 Fishers Alley, New Hope, 215-862-3277. Across the river in Pennsylvania. Google lists it at 4.8 stars from about 265 '
                     'reviews.',
                     'https://www.porchesonthetowpath.org/'),
                    ('New Hope, PA · 4.8 stars',
                     '1870 Wedgwood Inn Bed & Breakfast',
                     '111 W Bridge St, New Hope, 215-862-2570. Across the river in Pennsylvania. Google lists it at 4.8 stars from about 266 '
                     'reviews.',
                     None)]},
 'eat': {'title': 'Small-town dining along Union Street.',
         'intro': 'These have the best Google ratings among Lambertville restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'de floret',
                    '18 S Main St, 609-397-7400. Google lists it at 4.8 stars from about 214 reviews.',
                    'https://www.defloret.com/'),
                   ('Restaurant · 4.7 stars',
                    'T54 Restaurant & Bar',
                    '54 N Franklin St, 609-460-4212. Google lists it at 4.7 stars from about 408 reviews.',
                    'http://taverna54.com/'),
                   ('Italian · 4.6 stars',
                    'Broadmoor Osteria Italiana',
                    '8 N Union St, 609-397-1400. Google lists it at 4.6 stars from about 247 reviews.',
                    'https://www.broadmoorrestaurant.com/'),
                   ('Cafe · 4.5 stars',
                    'Under the Moon Cafe',
                    '23 N Union St, 609-397-1710. Google lists it at 4.5 stars from about 1,080 reviews.',
                    'https://underthemooncafe.com/lambertville')]},
 'explore': {'title': 'A flea market and a river town.',
             'intro': 'We did not verify hours at the shops or restaurants, so check before you go.',
             'items': [('Golden Nugget Antique Flea Market',
                        'At 1850 River Road, open Wednesdays, Saturdays and Sundays year-round per several listings, with outdoor shops opening '
                        'around 6 a.m. and indoor shops around 8 a.m., closing about 4 p.m. Check its site before you go.',
                        'https://www.gnflea.com/',
                        'Golden Nugget'),
                       ('Downtown Lambertville',
                        'Union Street and Bridge Street have antiques shops, galleries and restaurants; we did not verify individual hours.',
                        'https://www.lambertville-chamber.com/',
                        'Lambertville'),
                       ('New Hope, PA',
                        'A footbridge across the Delaware connects Lambertville to New Hope, with more shops and restaurants; we did not verify '
                        'attractions there.',
                        'https://www.newhopepa.org/',
                        'New Hope')]},
 'events': {'url': 'https://www.gnflea.com/',
            'button': 'See the flea market',
            'cards': [('Year-round', 'Weekend flea market', 'Wednesdays, Saturdays and Sundays, per listings; confirm.'),
                      ('Fall', 'Foliage and shows', 'Fall is the busy season; book rooms early.'),
                      ('Winter', 'Quiet season', 'Fewer shops keep full hours; check ahead.')]},
 'itinerary': {'intro': 'A sample Lambertville weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Antiques and dinner',
                         [('Morning', 'Land at KTTN, fuel up, pick up a car.'),
                          ('Afternoon', 'The Golden Nugget flea market, then downtown Lambertville.'),
                          ('Evening', 'Dinner at de floret or T54.')]),
                        ('SUNDAY',
                         'Across the bridge and home',
                         [('Morning', 'Walk over the bridge to New Hope.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 126.775; when the tower is closed, use CTAF 120.7.'),
          ('Arresting systems', 'Runways 16, 24 and 34 have arresting systems at the ends.'),
          ('Weekend market', 'The flea market runs Wednesday, Saturday and Sunday.'),
          ('Car needed', 'Town is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Antiques, a canal towpath and the bridge to New Hope · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
