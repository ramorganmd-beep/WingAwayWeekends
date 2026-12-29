"""Generate docs/rockford/index.html: Rockford & the Anderson Gardens (KRFD).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'rockford',
 'name': 'Rockford & the Anderson Gardens',
 'state': 'Illinois',
 'number': 454,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KRFD',
 'nm': 701,
 'flight_time': '~4 hr 46 <small>min</small>',
 'style': 'Car needed',
 'place': 'Rockford, Illinois',
 'description': 'A Rock River city with Japanese gardens and a riverfront, reached through a large cargo and airline field with 10,002- and 8,200-ft '
                'runways and Emery Air as the FBO.',
 'lede': 'A river city with a famous Japanese garden.',
 'intro': 'Rockford is a Rock River city in northern Illinois, known for the Anderson Japanese Gardens, its museums and a growing downtown. Chicago '
          'Rockford International (KRFD) is a large towered field, busy with cargo, with a 10,002-ft runway and Emery Air as the full-service FBO.',
 'pills': ['Outdoors', 'Dining', 'History'],
 'flight': {'title': 'A big towered field with two long runways and a full-service FBO.',
            'intro': 'KRFD has a control tower; the ATIS is 127.6. Field elevation is 742 ft. Runway 7/25 is 10,002 by 150 ft and 1/19 is 8,200 by '
                     '150 ft, both grooved asphalt and concrete. AirNav lists 100LL, Jet A and Jet A-1+, major airframe service and continuous '
                     'attendance. AirNav says customs service requires 2 hours advance notice during business hours Monday to Friday 0830 to 1700. '
                     'The FAA data was effective December 24, 2026.',
            'fbo': ['Emery Air', 'One Airport Circle, per airport directories', '815-968-8287', 'https://www.airnav.com/airport/KRFD/EMERY'],
            'notes': ['Cargo jets operate on the field, so expect jet traffic and wake turbulence; fly a stabilized approach and follow the tower.',
                      'Birds and deer are noted on and near the airport.',
                      'Directories also list a few older FBO names; Emery Air is the current full-service FBO per AirNav. Call to confirm fuel, ramp '
                      'fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The city is south of the field a short drive away. Ask Emery Air about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Rockford.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Riverfront · 4.5 stars',
                     'Embassy Suites by Hilton Rockford Riverfront',
                     '416 S Main St, 815-668-7878. Google lists it at 4.5 stars from about 1,300 reviews.',
                     None),
                    ('Home2 · 4.6 stars',
                     'Home2 Suites by Hilton Loves Park Rockford',
                     '4150 N Bell School Rd, 815-580-0044. Google lists it at 4.6 stars from about 446 reviews.',
                     None),
                    ('Hilton Garden · 4.3 stars',
                     'Hilton Garden Inn Rockford',
                     '7675 Walton St, 815-229-3322. Google lists it at 4.3 stars from about 1,225 reviews.',
                     None),
                    ('Fairfield · 4.3 stars',
                     'Fairfield by Marriott Inn & Suites Rockford',
                     '7651 Walton St, 815-398-7400. Google lists it at 4.3 stars from about 679 reviews.',
                     None)]},
 'eat': {'title': 'Scandinavian, tavern and new-American.',
         'intro': 'These have the best Google ratings among Rockford restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Scandinavian · 4.8 stars',
                    'The Norwegian',
                    '1402 N Main St, 815-329-6191. Google lists it at 4.8 stars from about 1,450 reviews.',
                    'http://www.thenorwegian.com/'),
                   ('Restaurant · 4.7 stars',
                    'Abreo',
                    '515 E State St, 815-968-9463. Google lists it at 4.7 stars from about 562 reviews.',
                    'https://www.abreorockford.com/'),
                   ('Tavern · 4.6 stars',
                    'Tavern on Clark',
                    '755 Clark Dr, 815-708-7088. Google lists it at 4.6 stars from about 2,870 reviews.',
                    'https://www.tavernonclarkrockford.com/'),
                   ('Restaurant · 4.6 stars',
                    'Disco Chicken',
                    '212 E State St, 815-605-4212. Google lists it at 4.6 stars from about 592 reviews.',
                    'https://www.discochicken815.com/')]},
 'explore': {'title': 'A Japanese garden and local museums.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Anderson Japanese Gardens',
                        'A large Japanese garden in Rockford; check hours and the season.',
                        'https://andersongardens.org/',
                        'Anderson Japanese Gardens'),
                       ('Midway Village Museum', 'A local-history museum and village; check hours.', 'https://midwayvillage.com/', 'Midway Village'),
                       ('Burpee Museum of Natural History',
                        'A natural-history museum known for dinosaur fossils; check hours.',
                        'https://www.burpee.org/',
                        'Burpee Museum')]},
 'events': {'url': 'https://www.gorockford.com/',
            'button': 'See Rockford',
            'cards': [('Spring', 'Garden season', 'The gardens open for the season in spring; confirm dates.'),
                      ('Summer', 'Warm and green', 'Summer is the main season for the riverfront.'),
                      ('Winter', 'Cold and snow', 'Winter is cold; check forecasts.')]},
 'itinerary': {'intro': 'A sample Rockford weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The gardens',
                         [('Morning', 'Land at KRFD, fuel up, get into town.'),
                          ('Afternoon', 'Anderson Japanese Gardens.'),
                          ('Evening', 'Dinner at The Norwegian.')]),
                        ('SUNDAY', 'A museum and home', [('Morning', 'Burpee Museum.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered cargo field', 'Expect heavy jets and wake turbulence; follow the tower.'),
          ('Customs', 'Customs needs 2 hours notice during business hours.'),
          ('Wildlife', 'Birds and deer are noted on and near the field.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river city with a famous Japanese garden · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
