"""Generate docs/denver/index.html: Denver: Art Museum, Larimer Square & the Botanic Gardens (KAPA). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'denver',
 'name': 'Denver: Art Museum, Larimer Square & the Botanic Gardens',
 'state': 'Colorado',
 'number': 538,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KAPA',
 'nm': 1293,
 'flight_time': '~8 hr 48 <small>min</small>',
 'style': 'Car needed',
 'place': 'Denver, Colorado',
 'description': 'The Denver Art Museum, Larimer Square, the Botanic Gardens and Coors Field from Centennial Airport (KAPA), a busy towered field '
                'south of the city.',
 'lede': 'A mile-high city with museums, food and the Rockies on the horizon.',
 'intro': 'Centennial Airport (KAPA) is a major towered general aviation field with a 10,001-foot runway and four full-service FBOs, about 15 miles '
          'southeast of Denver by AirNav. Downtown Denver is a drive or rideshare away. At about 1,293 nm from Myrtle Beach, most piston airplanes '
          'will want a fuel stop. The time shown is a great-circle estimate at 147 knots.',
 'pills': ['Museums', 'Dining', 'Outdoors'],
 'flight': {'title': 'A big towered field with customs on site.',
            'intro': 'KAPA has runways 17L/35R (10,001 x 100 ft), 17R/35L (7,001 x 75 ft) and 10/28 (4,800 x 75 ft) at about 5,885 ft elevation, so '
                     'check density altitude. Centennial Tower is 118.9 and Ground 121.8, with ATIS 120.3 and Denver Approach 132.75. jetCenters of '
                     'Colorado (303-790-4321) and Modern Aviation (303-649-9538) both list customs on site; Signature Aviation North (303-790-2575) '
                     'and South (303-799-8388) are also listed. AirNav lists noise abatement procedures: avoid noise-sensitive areas 1 nm north and '
                     'west and 1 nm southeast of the airport (noise office 303-790-0598). We did not verify fees, crew cars or hours: call ahead.',
            'fbos': [['jetCenters of Colorado', 'Listed on AirNav', '303-790-4321', 'https://www.airnav.com/airport/KAPA'],
                     ['Modern Aviation', 'Listed on AirNav', '303-649-9538', 'https://www.airnav.com/airport/KAPA'],
                     ['Signature Aviation North', 'Listed on AirNav', '303-790-2575', 'https://www.airnav.com/airport/KAPA'],
                     ['Signature Aviation South', 'Listed on AirNav', '303-799-8388', 'https://www.airnav.com/airport/KAPA']],
            'notes': ['Field elevation is about 5,885 ft: plan for high density altitude in summer.',
                      'Noise: AirNav lists procedures to avoid sensitive areas 1 nm north and west and 1 nm southeast of the airport.',
                      'The airport sits under Denver Class B airspace; brief the arrival.'],
            'around_title': 'Car or rideshare.',
            'around': 'AirNav lists Centennial about 15 miles southeast of Denver, and jetCenters says it is 12 miles from downtown. We did not '
                      'verify courtesy cars, rental desks or how to reach a train, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Denver.',
          'intro': 'Downtown and LoDo put you near the museums and the ballpark. Ratings and addresses are from Google listings in December 2026; '
                   'confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Kasa Union Station Denver',
                     '1750 Little Raven St, Denver. Google lists it at 4.7 stars from about 682 reviews. 720-513-0690.',
                     'https://www.kasa.com/properties/kasa-union-station-denver'),
                    ('Downtown · 4.6 stars',
                     'Four Seasons Hotel Denver',
                     '1111 14th St, Denver. Google lists it at 4.6 stars from about 2,358 reviews. 303-389-3000.',
                     'https://www.fourseasons.com/denver/'),
                    ('LoDo · 4.6 stars',
                     'Limelight Denver',
                     '1600 Wewatta St, Denver. Google lists it at 4.6 stars from about 1,233 reviews. 303-323-0024.',
                     'https://www.limelighthotels.com/denver'),
                    ('Historic · 4.5 stars',
                     'The Oxford Hotel',
                     '1600 17th St, Denver. Google lists it at 4.5 stars from about 1,647 reviews. 303-628-5400.',
                     'http://www.theoxfordhotel.com/')]},
 'eat': {'title': 'Mexican, Italian and Cherry Creek seafood.',
         'intro': 'Restaurants with the best Google ratings in Denver. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('LoHi · 4.8 stars',
                    'Alma Fonda Fina',
                    '2556 15th St, Denver. Google lists it at 4.8 stars from about 1,229 reviews. 303-455-9463.',
                    'https://www.almalohidenver.com/'),
                   ('Downtown · 4.7 stars',
                    'Corinne Denver',
                    '1455 California St, Denver. Google lists it at 4.7 stars from about 6,453 reviews. 720-996-1555.',
                    'https://www.corinnedenver.com/'),
                   ('Cherry Creek · 4.7 stars',
                    'Salt Water Social',
                    '201 Columbine St, Denver. Google lists it at 4.7 stars from about 5,016 reviews. 720-678-9523.',
                    'https://saltwatersocial.com/'),
                   ('Italian · 4.7 stars',
                    'Barolo Grill',
                    '3030 E 6th Ave, Denver. Google lists it at 4.7 stars from about 1,184 reviews. 303-393-1040.',
                    'https://www.barologrilldenver.com/')]},
 'explore': {'title': 'Art, gardens and aircraft.',
             'intro': 'We did not verify hours, tickets or timed-entry rules, so check before you go.',
             'items': [('Denver Art Museum',
                        '100 W 14th Ave Pkwy; Google lists it at 4.7 stars from about 16,621 reviews.',
                        'https://www.denverartmuseum.org/en',
                        'Denver Art Museum'),
                       ('Denver Botanic Gardens',
                        '1007 York St; Google lists it at 4.8 stars from about 19,061 reviews.',
                        'https://www.botanicgardens.org/',
                        'Denver Botanic Gardens'),
                       ('Wings Over the Rockies Air & Space Museum',
                        '7711 E Academy Blvd; Google lists it at 4.7 stars from about 6,472 reviews.',
                        'https://wingsmuseum.org/',
                        'Wings Over the Rockies'),
                       ('Larimer Square',
                        'A historic block of shops and restaurants; Google lists it at 4.5 stars from about 10,169 reviews.',
                        'http://larimersquare.com/',
                        'Larimer Square')]},
 'events': {'url': 'https://www.denver.org/',
            'button': 'See Denver events',
            'cards': [('Summer', 'Warm days', 'Afternoon thunderstorms are common in the mountains; plan flights for the morning (not verified).'),
                      ('Fall', 'Clear and mild', 'Good touring weather (not verified).'),
                      ('Winter', 'Cold', 'Snow is possible; check forecasts and de-icing (not verified).')]},
 'itinerary': {'intro': 'A sample Denver weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Downtown',
                         [('Morning', 'Fly in to KAPA and head to the Denver Art Museum.'),
                          ('Afternoon', 'Larimer Square and LoDo.'),
                          ('Evening', 'Dinner at Corinne or Alma Fonda Fina.')]),
                        ('SUNDAY',
                         'Gardens and aircraft',
                         [('Morning', 'Denver Botanic Gardens.'),
                          ('Afternoon', 'Wings Over the Rockies, then back to Centennial before you fly home.')])]},
 'know': [('Airport', 'KAPA is a busy towered field with customs on site and a 10,001-ft runway.'),
          ('Altitude', 'Field elevation is about 5,885 ft: check density altitude.'),
          ('Other guides', 'See Boulder, Golden & Red Rocks, Colorado Springs and Estes Park.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Museums, gardens and food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
