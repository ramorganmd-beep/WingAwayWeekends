"""Generate docs/north-platte/index.html: North Platte & Bailey Yard (KLBF).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Trego-Dugan phone from airport directories; Golden Spike Tower address and phone from Visit Nebraska as reported in search results (hours and prices conflict). Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: Golden Spike Tower hours and admission, Scout’s Rest Ranch hours, FBO hours, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'north-platte',
 'name': 'North Platte & Bailey Yard',
 'state': 'Nebraska',
 'number': 409,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KLBF',
 'nm': 1126,
 'flight_time': '~7 hr 40 <small>min</small>',
 'style': 'Car needed',
 'place': 'North Platte, Nebraska',
 'description': 'The world’s largest rail yard viewed from the Golden Spike Tower and Buffalo Bill’s ranch, from a non-towered airport with an ILS, '
                'an 8,001-ft runway and a Trego-Dugan FBO.',
 'lede': 'The biggest rail yard in the world and Buffalo Bill’s ranch.',
 'intro': 'North Platte, in west-central Nebraska, is over 1,100 nm from Myrtle Beach, a long two-leg trip. North Platte Regional (KLBF) is a '
          'non-towered field with an ILS and an 8,001-ft runway, and Trego-Dugan Aviation is on the field. The Golden Spike Tower overlooks Bailey '
          'Yard, the largest rail yard in the world, and Buffalo Bill’s Scout’s Rest Ranch is in town.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A non-towered field with an ILS and a long runway.',
            'intro': 'KLBF has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 118.425. Field elevation is about 2,777 ft. Runway '
                     '12/30 is 8,001 by 150 ft of grooved concrete with an ILS to runway 30, and runway 17/35 is 4,436 by 100 ft. AirNav lists 100LL '
                     'and Jet A, attendance 0600 to 2300, and major airframe and powerplant service. The FAA data was effective December 24, 2026.',
            'fbo': ['Trego-Dugan Aviation', 'Fuel and services, per airport directories', '308-532-5864', 'https://www.airnav.com/airport/KLBF'],
            'notes': ['AirNav says for after-hours emergencies to call the operations supervisor at 308-530-6948.',
                      'AirNav notes waterfowl on and near the airport and that heavier turbine aircraft on runway 12/30 must keep a 1,500-ft '
                      'pattern.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Bailey Yard and the ranch are each a drive from the field. Ask Trego-Dugan about a courtesy car, or plan on a rental car or a '
                      'ride share.'},
 'stay': {'title': 'Highly rated hotels along Halligan Drive and the interstate.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Local · 4.6 stars',
                     'Hospitality Inn',
                     '501 Halligan Dr, 308-532-6650. Google lists it at 4.6 stars from about 589 reviews.',
                     'https://northplattehospitality.com/'),
                    ('Choice · 4.5 stars',
                     'Comfort Inn & Suites North Platte',
                     '2809 Halligan Dr, 308-562-2736. Google lists it at 4.5 stars from about 737 reviews.',
                     None),
                    ('Best Western · 4.5 stars',
                     'Best Western Plus North Platte Inn & Suites',
                     '3201 S Jeffers St, 308-534-3120. Google lists it at 4.5 stars from about 1,860 reviews.',
                     None),
                    ('Hilton · 4.5 stars',
                     'Tru by Hilton North Platte',
                     '2400 Halligan Dr, 308-532-8700. Google lists it at 4.5 stars from about 1,250 reviews.',
                     None)]},
 'eat': {'title': 'Breweries, a chophouse and Italian.',
         'intro': 'These have the best Google ratings among North Platte restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Brewery · 4.8 stars',
                    'Peg Leg Brewing',
                    '2519 Halligan Dr, 308-252-1658. Google lists it at 4.8 stars from about 164 reviews.',
                    'http://www.peglegbrew.com/'),
                   ('Chophouse · 4.7 stars',
                    'North 40 Chophouse',
                    '520 N Jeffers St, 308-221-6688. Google lists it at 4.7 stars from about 574 reviews.',
                    'https://north40.bar/'),
                   ('Brewery · 4.7 stars',
                    'Pals Brewing Company',
                    '4520 S Buffalo Bill Ave, 308-221-6715. Google lists it at 4.7 stars from about 956 reviews.',
                    'http://www.palsbrewingcompany.com/'),
                   ('Italian · 4.5 stars',
                    'Luigi’s',
                    '502 S Jeffers St, 308-221-2961. Google lists it at 4.5 stars from about 1,270 reviews.',
                    'http://luigisnp.com/')]},
 'explore': {'title': 'Bailey Yard and Buffalo Bill’s ranch.',
             'intro': 'We could not confirm current hours or admission at either site, so check before you go.',
             'items': [('Golden Spike Tower and Visitor Center',
                        'At 1249 N. Homestead Rd, (308) 532-9920 per Visit Nebraska: a viewing tower over Bailey Yard, described as the largest rail '
                        'yard in the world. Listed hours and prices vary between sources, so check its site first.',
                        'https://goldenspiketower.com/',
                        'Golden Spike Tower'),
                       ('Buffalo Bill Ranch State Historical Park',
                        'Buffalo Bill’s Scout’s Rest Ranch is a Nebraska state historical park in town; we found no reliable current hours, so check '
                        'with the state parks.',
                        'https://outdoornebraska.gov/',
                        'Outdoor Nebraska'),
                       ('Downtown North Platte',
                        'Jeffers Street has North 40 Chophouse and Luigi’s; we did not verify other attractions.',
                        'https://www.visitnorthplatte.com/',
                        'Visit North Platte')]},
 'events': {'url': 'https://www.visitnorthplatte.com/',
            'button': 'See North Platte events',
            'cards': [('Year round', 'Trains', 'Bailey Yard runs around the clock; the Tower has set hours.'),
                      ('Summer', 'Buffalo Bill events', 'The area has Buffalo Bill-themed events; dates not verified.'),
                      ('Winter', 'Cold and wind', 'Check the forecast; plains winters are hard.')]},
 'itinerary': {'intro': 'A sample North Platte weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Trains and a chophouse',
                         [('Morning', 'Land at KLBF, fuel at Trego-Dugan, pick up a car.'),
                          ('Afternoon', 'The Golden Spike Tower over Bailey Yard.'),
                          ('Evening', 'Dinner at North 40 Chophouse.')]),
                        ('SUNDAY',
                         'The ranch and home',
                         [('Morning', 'Buffalo Bill’s Scout’s Rest Ranch if open.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Altitude', 'Field elevation is about 2,800 ft.'),
          ('Waterfowl', 'AirNav notes waterfowl near the airport.'),
          ('Check hours', 'Golden Spike Tower and ranch hours were not confirmed.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Trains and the Old West · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
