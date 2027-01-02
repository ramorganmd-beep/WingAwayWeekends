"""Generate docs/golden-red-rocks/index.html: Golden & Red Rocks: Amphitheatre, Railroad Museum & Buffalo Bill (KBJC). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'golden-red-rocks',
 'name': 'Golden & Red Rocks: Amphitheatre, Railroad Museum & Buffalo Bill',
 'state': 'Colorado',
 'number': 540,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KBJC',
 'nm': 1308,
 'flight_time': '~8 hr 54 <small>min</small>',
 'style': 'Car needed',
 'place': 'Golden, Colorado',
 'description': 'Red Rocks Park and Amphitheatre, Golden, Morrison and Dinosaur Ridge from Rocky Mountain Metropolitan Airport (KBJC), a towered '
                'field with a 9,000-foot runway.',
 'lede': 'Red Rocks, a brewery town and dinosaur tracks, west of Denver.',
 'intro': 'Rocky Mountain Metropolitan (KBJC) is a towered field with a 9,000-foot runway and two FBOs, about 9 miles northwest of Denver by AirNav. '
          'Golden, Red Rocks and Morrison are a drive to the southwest. At about 1,308 nm from Myrtle Beach, most piston airplanes will want a fuel '
          'stop. The time shown is a great-circle estimate at 147 knots.',
 'pills': ['Outdoors', 'History', 'Music'],
 'flight': {'title': 'A towered field with a long runway.',
            'intro': 'KBJC has runways 12L/30R (9,000 x 100 ft), 12R/30L (7,002 x 75 ft) and 3/21 (3,600 x 75 ft) at about 5,673 ft elevation. Metro '
                     'Tower is 118.6 and Ground 121.7, both listed 0600-2200, with ATIS 126.25 and Denver Approach 125.125. Signature Aviation '
                     '(303-466-2336) and Sheltair (303-590-9654) are the listed FBOs. AirNav lists noise abatement procedures in effect '
                     '(303-271-4850) and a request to avoid an area because of nesting eagles. We did not verify fees, crew cars or hours: call '
                     'ahead.',
            'fbos': [['Signature Aviation', 'Listed on AirNav', '303-466-2336', 'https://www.airnav.com/airport/KBJC'],
                     ['Sheltair', 'Listed on AirNav', '303-590-9654', 'https://www.airnav.com/airport/KBJC']],
            'notes': ['Tower and ground are listed 0600-2200: confirm hours for a late arrival.',
                      'Field elevation is about 5,673 ft: plan for high density altitude in summer.',
                      'AirNav lists noise abatement procedures and a request to avoid an area because of nesting eagles.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists Rocky Mountain Metro 9 miles northwest of Denver. Golden and Red Rocks are a drive to the southwest, and traffic '
                      'can be heavy. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Golden.',
          'intro': 'Golden, with a couple of nearby alternatives. Ratings and addresses are from Google listings in December 2026; confirm rates and '
                   'availability.',
          'cards': [('Our pick · 4.8 stars',
                     'The Dove Inn',
                     '711 14th St, Golden. Google lists it at 4.8 stars from about 383 reviews. 720-295-0451.',
                     'https://www.doveinn.com/'),
                    ('Golden · 4.7 stars',
                     'The Eddy Taproom & Hotel',
                     '1640 8th St, Golden. Google lists it at 4.7 stars from about 1,007 reviews. 720-442-8150.',
                     'https://www.theeddygolden.com/'),
                    ('Wheat Ridge · 4.7 stars',
                     'Hampton Inn & Suites Wheat Ridge Denver West',
                     '4025 Clear Creek Dr, Wheat Ridge. Google lists it at 4.7 stars from about 116 reviews. 720-828-2727.',
                     'https://www.hilton.com/en/hotels/denwrhx-hampton-suites-wheat-ridge-denver-west/'),
                    ('Denver · 4.7 stars',
                     'The Lumber Baron Inn & Gardens',
                     '2555 W 37th Ave, Denver. Google lists it at 4.7 stars from about 313 reviews. 303-477-8205.',
                     'https://lumberbaron.com/')]},
 'eat': {'title': 'Golden, Morrison and pizza.',
         'intro': 'Restaurants with the best Google ratings in Golden and Morrison. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Golden · 4.8 stars',
                    'Aladdin Mediterranean Grill',
                    '17101 S Golden Rd, Golden. Google lists it at 4.8 stars from about 1,019 reviews. 720-381-0871.',
                    'https://www.restaurantaladdin.com/'),
                   ('Golden · 4.8 stars',
                    'Barrels & Bottles Brewery',
                    '1055 Orchard St, Golden. Google lists it at 4.8 stars from about 554 reviews. 303-353-9832.',
                    'http://www.barrelsbottles.com/'),
                   ('Morrison · 4.7 stars',
                    'Hungry Goat Scratch Kitchen and Wine Bar',
                    '102 Market St, Morrison. Google lists it at 4.7 stars from about 1,092 reviews. 303-955-5288.',
                    'http://goatontherocks.com/'),
                   ('Golden · 4.7 stars',
                    "Woody's Wood-Fired Pizza",
                    '1305 Washington Ave, Golden. Google lists it at 4.7 stars from about 7,864 reviews. 303-277-0443.',
                    'http://www.woodysgolden.com/home')]},
 'explore': {'title': 'Red Rocks, trains and dinosaur tracks.',
             'intro': 'We did not verify hours, tickets or concert schedules, so check before you go.',
             'items': [('Red Rocks Park and Amphitheatre',
                        '18300 W Alameda Pkwy, Morrison; Google lists it at 4.9 stars from about 66,523 reviews.',
                        'https://www.redrocksonline.com/',
                        'Red Rocks'),
                       ('Colorado Railroad Museum',
                        '17155 W 44th Ave, Golden; Google lists it at 4.6 stars from about 3,476 reviews.',
                        'https://www.coloradorailroadmuseum.org/',
                        'Colorado Railroad Museum'),
                       ('The Buffalo Bill Museum and Grave',
                        '987 1/2 Lookout Mountain Rd, Golden; Google lists it at 4.7 stars from about 3,142 reviews.',
                        'http://www.buffalobill.org/',
                        'Buffalo Bill Museum'),
                       ('Dinosaur Ridge',
                        '16831 W Alameda Pkwy, Morrison; Google lists the visitor center at 4.6 stars from about 2,980 reviews.',
                        'http://www.dinoridge.org/',
                        'Dinosaur Ridge')]},
 'events': {'url': 'https://www.redrocksonline.com/',
            'button': 'See Red Rocks events',
            'cards': [('Summer',
                       'Concert season',
                       'Red Rocks hosts concerts in warm months; check the schedule and book lodging early (not verified).'),
                      ('Summer', 'Storms', 'Afternoon thunderstorms are common; plan flights for the morning (not verified).'),
                      ('Year round', 'Museums', 'The railroad museum and the Buffalo Bill museum are options in any season.')]},
 'itinerary': {'intro': 'A sample Golden and Red Rocks weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Golden',
                         [('Morning', 'Fly in to KBJC and drive to Golden for the Colorado Railroad Museum.'),
                          ('Afternoon', 'The Buffalo Bill Museum on Lookout Mountain.'),
                          ('Evening', 'Dinner at Barrels & Bottles or Aladdin.')]),
                        ('SUNDAY',
                         'Red Rocks',
                         [('Morning', 'Red Rocks Park and Amphitheatre.'),
                          ('Afternoon', 'Dinosaur Ridge, then back to KBJC before you fly home.')])]},
 'know': [('Airport', 'KBJC is towered (listed 0600-2200) with a 9,000-ft runway.'),
          ('Altitude', 'Field elevation is about 5,673 ft: check density altitude.'),
          ('Other guides', 'See Denver and Boulder.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Red Rocks and Golden · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
