"""Generate docs/pawhuska/index.html: Pawhuska & the Pioneer Woman (H76).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); fuel status conflicts across sources.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'pawhuska',
 'name': 'Pawhuska & the Pioneer Woman',
 'state': 'Oklahoma',
 'number': 444,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'H76',
 'nm': 872,
 'flight_time': '~5 hr 56 <small>min</small>',
 'style': 'Car needed',
 'place': 'Pawhuska, Oklahoma',
 'description': 'A small Osage County town on the edge of the tallgrass prairie, known for a famous mercantile and cowboy-town Main Street, from a '
                'small city-owned airstrip.',
 'lede': 'A cowboy-town Main Street on the prairie.',
 'intro': 'Pawhuska is the county seat of Osage County, on the edge of the Tallgrass Prairie Preserve, with a Main Street of shops and restaurants '
          'anchored by the Pioneer Woman Mercantile. Pawhuska Municipal (H76) is a small, unattended city-owned field with a 3,200-ft runway. '
          'Listings disagree about fuel, so call ahead and consider a larger airport nearby, such as Bartlesville, if you need to be sure.',
 'pills': ['Dining', 'Shopping', 'Stays'],
 'flight': {'title': 'A small unattended airstrip with a 3,200-ft runway.',
            'intro': 'Pawhuska Municipal has no control tower and is unattended; the CTAF is 122.9. Field elevation is about 1,000 ft. Runway 17/35 '
                     'is 3,200 by 60 ft of asphalt, lit with pilot-controlled medium-intensity lights. AirNav lists 100LL and Jet A+, but other '
                     'sources say there is no fuel; we did not verify it. There are no published instrument procedures. The FAA data was effective '
                     'December 24, 2026.',
            'fbo': ['No staffed FBO',
                    'AirNav lists local transportation contacts in the airport remarks; check the listing for phone numbers',
                    '',
                    'https://www.airnav.com/airport/H76'],
            'notes': ['The runway is short and narrow; check your performance numbers, density altitude and surface conditions.',
                      'Fuel listings conflict. Plan to arrive with enough fuel to reach an airport with confirmed service, such as Bartlesville '
                      '(KBVO).',
                      'The field is unattended. For a clearance, contact Kansas City Center at 913-254-8508.'],
            'around_title': 'You will want a car.',
            'around': 'Town is a short drive from the field. AirNav’s remarks list local contacts for transportation; we did not verify them, so '
                      'plan on arranging a ride ahead of time.'},
 'stay': {'title': 'Where to stay near Pawhuska.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 5.0 stars',
                     'The Mabelle',
                     '1800 Leahy Ave, 918-907-0805. Google lists it at 5.0 stars from about 200 reviews.',
                     'http://www.mabelleinn.com/'),
                    ('Boarding house · 4.8 stars',
                     'The Pioneer Woman Boarding House',
                     '540 Kihekah Ave, 918-528-7705. Google lists it at 4.8 stars from about 234 reviews.',
                     'http://www.pwboardinghouse.com/'),
                    ('Hotel · 4.6 stars',
                     'Frontier Hotel',
                     '101 W Main St, 539-212-6046. Google lists it at 4.6 stars from about 247 reviews.',
                     'https://www.frontierhotelpawhuska.com/'),
                    ('Casino hotel · 4.0 stars',
                     'Osage Casino Hotel - Pawhuska',
                     '1421 John Dahl Ave, 877-246-8777. Google lists it at 4.0 stars from about 759 reviews.',
                     'http://www.osagecasinos.com/')]},
 'eat': {'title': 'Barbecue, a country kitchen and the famous mercantile.',
         'intro': 'These have the best Google ratings among Pawhuska restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('BBQ · 4.8 stars',
                    'Trigger’s BBQ',
                    '414 Kihekah Ave, 918-287-2922. Google lists it at 4.8 stars from about 181 reviews.',
                    'http://triggersbbq.com/'),
                   ('Country kitchen · 4.6 stars',
                    'The Dirty Laundry Saloon - Country Kitchen and Bar',
                    '112 E 6th St, 918-883-1211. Google lists it at 4.6 stars from about 187 reviews.',
                    'https://dirtylaundrysaloon.com/'),
                   ('Mercantile · 4.5 stars',
                    'The Pioneer Woman Mercantile',
                    '532 Kihekah Ave, 918-528-7705. Google lists it at 4.5 stars from about 7,130 reviews.',
                    'https://www.themercantile.com/'),
                   ('Pizza · 4.4 stars',
                    'P-Town Pizza',
                    '515 Kihekah Ave, 918-287-2314. Google lists it at 4.4 stars from about 769 reviews.',
                    'http://www.p-townpizza.com/')]},
 'explore': {'title': 'Main Street and the prairie.',
             'intro': 'We did not verify hours, so check before you go; expect crowds on weekends.',
             'items': [('The Pioneer Woman Mercantile',
                        'A restaurant, bakery and store on Main Street; expect waits on weekends.',
                        'https://www.themercantile.com/',
                        'The Mercantile'),
                       ('Pawhuska Main Street',
                        'A walkable street of shops and restaurants; we did not verify individual hours.',
                        'https://pawhuskaok.com/',
                        'Pawhuska'),
                       ('Tallgrass Prairie Preserve',
                        'A large preserve north of town with prairie drives; check access and conditions.',
                        'https://www.nature.org/en-us/get-involved/how-to-help/places-we-protect/tallgrass-prairie-preserve/',
                        'The Nature Conservancy')]},
 'events': {'url': 'https://pawhuskaok.com/',
            'button': 'See Pawhuska',
            'cards': [('Spring', 'Prairie green-up', 'The prairie is at its best in spring and early summer.'),
                      ('Fall', 'Foliage and mild weather', 'Fall is a comfortable time to visit.'),
                      ('Summer', 'Heat', 'Summer is hot; plan indoor stops.')]},
 'itinerary': {'intro': 'A sample Pawhuska weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Main Street',
                         [('Morning', 'Land at H76, arrange a ride, walk Main Street.'),
                          ('Afternoon', 'The Mercantile.'),
                          ('Evening', 'Dinner at Trigger’s BBQ.')]),
                        ('SUNDAY',
                         'The prairie and home',
                         [('Morning', 'A drive through the Tallgrass Prairie Preserve.'), ('Afternoon', 'Fly home.')])]},
 'know': [('Unattended field', 'No staffed FBO; plan your own fuel and transportation.'),
          ('Short runway', 'The runway is 3,200 by 60 ft; check performance.'),
          ('Fuel', 'Listings conflict; do not count on fuel here.'),
          ('Ride needed', 'Arrange transportation ahead of time.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A cowboy-town Main Street on the prairie · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
