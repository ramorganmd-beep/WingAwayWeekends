"""Generate docs/windsor-locks/index.html: Windsor Locks & the New England Air Museum (KBDL).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026; FBO listings with phones); museum phone and hours from a visitor listing and the museum address on the FBO contact page.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'windsor-locks',
 'name': 'Windsor Locks & the New England Air Museum',
 'state': 'Connecticut',
 'number': 425,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KBDL',
 'nm': 577,
 'flight_time': '~3 hr 56 <small>min</small>',
 'style': 'Car needed',
 'place': 'Windsor Locks, Connecticut',
 'description': 'One of the largest aviation museums in the Northeast, on the field at Bradley International, with two FBOs and hotels beside the '
                'airport.',
 'lede': 'A big aviation museum on the field.',
 'intro': 'Windsor Locks is the town beside Bradley International (KBDL), the Hartford region’s main airport. The New England Air Museum is on the '
          'airport property, and both Atlantic Aviation and Signature Aviation serve general aviation. This is a large towered airport, so expect '
          'more ground traffic than a small field, with hotels close by.',
 'pills': ['Aviation museums', 'History', 'Stays'],
 'flight': {'title': 'A large towered airport with two FBOs.',
            'intro': 'KBDL has a control tower, and the ATIS is 118.15 with UNICOM on 122.95. Field elevation is about 173 ft. AirNav lists 100LL '
                     'and Jet A, major airframe service and continuous attendance. The FAA data was effective December 24, 2026.',
            'fbo': ['Atlantic Aviation and Signature Aviation',
                    'Two FBOs on the field',
                    '860-627-3300 (Atlantic) · 860-623-4955 (Signature)',
                    'https://www.airnav.com/airport/KBDL'],
            'notes': ['AirNav notes birds frequently on or near the airport and an Air National Guard presence on the field.',
                      'Fuel prices on AirNav were posted on December 28, 2026 for Atlantic; call to confirm.',
                      'Call the FBOs about ramp fees, hours and courtesy cars; we did not verify them. Other airports nearby, per AirNav: Hartford-Brainard (KHFD, towered, 4,417 ft, 100LL and Jet A) and Oxford (KOXC, towered, 5,801 ft). Which is easiest depends on where you are staying.'],
            'around_title': 'You will want a car.',
            'around': 'The museum is on the airport side, and the hotels and restaurants in Windsor Locks are a short drive. Ask the FBO about '
                      'transportation.'},
 'stay': {'title': 'Where to stay near Windsor Locks.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hyatt · 4.4 stars',
                     'Hyatt House Hartford North/Windsor',
                     '200 Corporate Dr, Windsor, 860-298-8000. Google lists it at 4.4 stars from about 937 reviews.',
                     None),
                    ('Hampton · 4.3 stars',
                     'Hampton Inn Hartford/Airport',
                     '2168 Poquonock Ave, Windsor, 860-683-1118. Google lists it at 4.3 stars from about 695 reviews.',
                     None),
                    ('Airport · 4.2 stars',
                     'SpringHill Suites Hartford Airport/Windsor Locks',
                     '225 Ella Grasso Turnpike, 860-758-7000. Google lists it at 4.2 stars from about 817 reviews.',
                     None),
                    ('Airport · 4.2 stars',
                     'Sheraton Hartford Hotel at Bradley Airport',
                     'Terminal A, 860-627-5311. Google lists it at 4.2 stars from about 1,310 reviews.',
                     None)]},
 'eat': {'title': 'Thai, a marketplace and a mill on the river.',
         'intro': 'These have the best Google ratings among Windsor Locks restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Thai · 4.7 stars',
                    'White Lotus Thai Restaurant & Pho',
                    '73 Old County Rd, 860-580-5285. Google lists it at 4.7 stars from about 207 reviews.',
                    'https://whitelotusthaict.com/'),
                   ('Marketplace · 4.6 stars',
                    'Doro Marketplace',
                    '2 National Dr, 860-370-5003. Google lists it at 4.6 stars from about 737 reviews.',
                    'https://www.doromkpl.com/'),
                   ('Grill · 4.5 stars',
                    'Tunxis Grill & Pizzeria',
                    '3 Tunxis St, Windsor, 860-688-6429. Google lists it at 4.5 stars from about 2,135 reviews.',
                    'http://www.tunxisgrill.com/'),
                   ('Riverside · 4.5 stars',
                    'The Mill on the River',
                    '989 Ellington Rd, South Windsor, 860-289-7929. Google lists it at 4.5 stars from about 2,990 reviews.',
                    'https://www.themillontheriver.com/')]},
 'explore': {'title': 'One big museum.',
             'intro': 'Hours come from a visitor listing and may be out of date, so check before you go.',
             'items': [('New England Air Museum',
                        'At 36 Perimeter Rd, 860-623-3305. A visitor listing says it is open Tuesday to Sunday for most of the year and daily in '
                        'summer, 9 a.m. to 4 p.m., with last admission at 3:30; it is closed on several holidays. Check its site for current hours '
                        'and admission.',
                        'https://neam.org/',
                        'New England Air Museum'),
                       ('Windsor and the river',
                        'Old Windsor has older buildings and a riverside park; we did not verify attractions.',
                        'https://portal.ct.gov/',
                        'Connecticut'),
                       ('Hartford', 'Hartford is a short drive south; see our Hartford guide.', '/hartford/', 'Hartford guide')]},
 'events': {'url': 'https://neam.org/',
            'button': 'See the museum',
            'cards': [('Year-round', 'Museum events', 'Check the museum for events and exhibits.'),
                      ('Summer', 'Daily hours', 'The museum is open daily in summer, per one listing.'),
                      ('Winter', 'Reduced hours', 'Hours are shorter in winter; check ahead.')]},
 'itinerary': {'intro': 'A sample Windsor Locks weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Aircraft all day',
                         [('Morning', 'Land at KBDL, fuel up, get a ride to the hotel.'),
                          ('Afternoon', 'The New England Air Museum.'),
                          ('Evening', 'Dinner at The Mill on the River.')]),
                        ('SUNDAY',
                         'Thai lunch and home',
                         [('Morning', 'Breakfast at the hotel, then a second look at the hangars.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Large towered airport', 'Expect airline traffic; use ATIS 118.15.'),
          ('Birds', 'Birds frequently on or near the airport.'),
          ('Military presence', 'An Air National Guard presence is on the field.'),
          ('Ground transport', 'Plan how you will reach the museum and hotels.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A big aviation museum on the field · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
