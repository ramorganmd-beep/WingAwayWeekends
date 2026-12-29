"""Generate docs/great-falls/index.html: Great Falls & the Missouri River (KGTF).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories and the CBP fact sheet.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'great-falls',
 'name': 'Great Falls & the Missouri River',
 'state': 'Montana',
 'number': 453,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KGTF',
 'nm': 1678,
 'flight_time': '~11 hr 25 <small>min</small>',
 'style': 'Car needed',
 'place': 'Great Falls, Montana',
 'description': 'A Missouri River city with Lewis and Clark history, a cowboy-artist museum and a big spring, from a towered field with a 10,502-ft '
                'runway and two FBOs.',
 'lede': 'A river city with Lewis and Clark history.',
 'intro': 'Great Falls sits on the Missouri River, where Lewis and Clark portaged around a series of falls. The city has a Lewis and Clark '
          'interpretive center, the C.M. Russell Museum, Giant Springs and a revived downtown. Great Falls International (KGTF) is a towered field '
          'about three miles southwest of town, with a 10,502-ft runway and two FBOs, Holman Aviation and Great Falls Jet Center.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A towered field with a 10,502-ft runway and two FBOs.',
            'intro': 'KGTF has a control tower; the ATIS is 126.6 and the ASOS is on the same frequency. Field elevation is 3,680 ft. Runway 3/21 is '
                     '10,502 by 150 ft and 17/35 is 6,030 by 150 ft, both grooved asphalt. AirNav lists 100LL and Jet A, major airframe service and '
                     'continuous attendance. The Air National Guard operates on the field with limited hours. The FAA data was effective December '
                     '24, 2026.',
            'fbo': ['Great Falls Jet Center',
                    'One of two FBOs on the field; directories list 406-727-0663',
                    '406-727-0663',
                    'https://www.airnav.com/airport/KGTF/GREAT_FALLS_JET_CENTER'],
            'notes': ['Holman Aviation is the other FBO; directories list 406-453-7613 at 1940 Airport Court.',
                      'AirNav notes military operations on the field; check NOTAMs and expect the tower to sequence traffic with Guard aircraft.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Town is a short drive from the field. Ask either FBO about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Great Falls.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Boutique · 4.8 stars',
                     'The Gibson Hotel Great Falls',
                     '621 Central Ave, 406-604-0430. Google lists it at 4.8 stars from about 259 reviews.',
                     None),
                    ('Downtown · 4.6 stars',
                     'Hotel Arvon',
                     '118 1st Ave S, 406-952-1101. Google lists it at 4.6 stars from about 406 reviews.',
                     'https://www.hotelarvon.com/'),
                    ('SpringHill · 4.5 stars',
                     'SpringHill Suites by Marriott Great Falls',
                     '421 3rd St NW, 406-952-4444. Google lists it at 4.5 stars from about 617 reviews.',
                     None),
                    ('Crystal Inn · 4.5 stars',
                     'Crystal Inn Hotel & Suites Great Falls',
                     '3701 31st St SW, 406-727-7788. Google lists it at 4.5 stars from about 794 reviews.',
                     'http://www.crystalinngreatfalls.com/')]},
 'eat': {'title': 'A diner, a brewpub and Mexican food downtown.',
         'intro': 'These have the best Google ratings among Great Falls restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Diner · 4.7 stars',
                    'Roadhouse Diner',
                    '613 15th St N, 406-788-8839. Google lists it at 4.7 stars from about 2,140 reviews.',
                    'http://www.roadhousegf.com/'),
                   ('Mexican · 4.6 stars',
                    'Xochitl Cocina & Tequila',
                    '300 1st Ave S, 406-315-1187. Google lists it at 4.6 stars from about 425 reviews.',
                    'https://xochitlgreatfalls.com/'),
                   ('Brewery · 4.6 stars',
                    'Mighty Mo Brewing Co',
                    '412 Central Ave, 406-952-0342. Google lists it at 4.6 stars from about 801 reviews.',
                    'https://mightymobrewpub.com/'),
                   ('Bar and eatery · 4.5 stars',
                    'The Station District Bar and Eatery',
                    '119 River Dr, 406-315-1704. Google lists it at 4.5 stars from about 319 reviews.',
                    'https://www.thestationdistrict.com/')]},
 'explore': {'title': 'Lewis and Clark, a cowboy artist and a big spring.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Lewis and Clark National Historic Trail Interpretive Center',
                        'A river-bluff center on the expedition and the portage around the falls; check hours.',
                        'https://www.fs.usda.gov/',
                        'USDA Forest Service'),
                       ('C.M. Russell Museum', 'A museum of the cowboy artist’s work; check hours.', 'https://cmrussell.org/', 'C.M. Russell Museum'),
                       ('Giant Springs',
                        'A large spring and a state park beside the Missouri; check conditions.',
                        'https://stateparks.mt.gov/',
                        'Montana State Parks')]},
 'events': {'url': 'https://www.visitgreatfallsmontana.org/',
            'button': 'See Great Falls',
            'cards': [('Summer', 'River and trails', 'Summer is the main season for the river and parks.'),
                      ('Fall', 'Cool and quiet', 'Fall is cool and bright.'),
                      ('Winter', 'Cold and wind', 'Winter is cold; check forecasts and icing.')]},
 'itinerary': {'intro': 'A sample Great Falls weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'History and art',
                         [('Morning', 'Land at KGTF, fuel up, get into town.'),
                          ('Afternoon', 'The C.M. Russell Museum and the interpretive center.'),
                          ('Evening', 'Dinner at Mighty Mo.')]),
                        ('SUNDAY', 'The spring and home', [('Morning', 'Giant Springs.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'Expect sequencing with Air National Guard traffic.'),
          ('Winter', 'Cold weather and icing; check forecasts.'),
          ('Wind', 'Montana wind is common; check gusts.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river city with Lewis and Clark history · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
