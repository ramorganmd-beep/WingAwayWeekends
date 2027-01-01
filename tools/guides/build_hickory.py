"""Generate docs/hickory/index.html: Hickory, North Carolina: Aviation Museum, Art & Lake Hickory (KHKY). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hickory',
 'name': 'Hickory, North Carolina: Aviation Museum, Art & Lake Hickory',
 'state': 'North Carolina',
 'number': 528,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KHKY',
 'nm': 173,
 'flight_time': '~1 hr 11 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hickory, North Carolina',
 'description': 'The Hickory Aviation Museum, the Hickory Museum of Art, Lake Hickory and downtown dining from Hickory Regional Airport (KHKY), a '
                'towered field with a 6,401-foot runway.',
 'lede': 'An aviation museum, an art museum and a lake in the Catawba Valley.',
 'intro': 'Hickory Regional Airport (KHKY) is about 3 miles west of Hickory in the North Carolina foothills, a short hop inland from Myrtle Beach. '
          'It has a tower, an ILS and a 6,401-foot runway, and the city-run FBO sells fuel. The town has a Hickory Aviation Museum, an art museum '
          'and science center downtown, a lake and a furniture district. The time shown is a great-circle estimate at 147 knots, about 173 nm.',
 'pills': ['Aviation museums', 'Museums', 'Dining'],
 'flight': {'title': 'A towered field with an ILS.',
            'intro': 'KHKY has one runway, 6/24, at 6,401 x 150 ft and about 1,190 ft elevation. Hickory Tower is 128.15 and Ground 121.7, both '
                     'listed 0700-2100, and the ASOS is 118.325. When the tower is closed it is a CTAF field on 128.15; AirNav says clearance '
                     'delivery then comes from Atlanta Center on 124.25. The City of Hickory runs the FBO (828-327-0147, 130.15) and lists fuel, '
                     'ground handling, a passenger terminal and lounge and flight training. AirNav lists 100LL and Jet A prices updated in December '
                     '2026. We did not verify fees, crew cars or hours: call ahead.',
            'fbo': ['City of Hickory (airport FBO)', '828-327-0147 · 130.15', 'Listed on AirNav', 'https://www.airnav.com/airport/KHKY'],
            'notes': ['Tower hours are listed 0700-2100: confirm them for an early or late arrival.',
                      'AirNav lists the airport closed to unscheduled air carrier operations with more than 30 passenger seats except with 24-hour '
                      'PPR; that does not apply to light GA.'],
            'around_title': 'Plan on a car.',
            'around': 'AirNav lists the airport 3 miles west of Hickory. Downtown, the museums and the lake are short drives. We did not verify '
                      'courtesy cars, rental desks or taxi service, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Hickory.',
          'intro': 'Hickory has chain hotels near the highway and a country-club resort nearby in Conover. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Hampton Inn Hickory',
                     '1956 13th Ave Dr SE, Hickory. Google lists it at 4.6 stars from about 1,024 reviews. 828-624-2000.',
                     'https://www.hilton.com/en/hotels/hkynchx-hampton-hickory/'),
                    ('Resort · 4.6 stars',
                     'Rock Barn Country Club and Spa',
                     '3805 Club House Dr NE, Conover. Google lists it at 4.6 stars from about 968 reviews. 828-459-1125.',
                     'http://www.rockbarn.com/'),
                    ('Hotel · 4.4 stars',
                     'Courtyard by Marriott Hickory',
                     '1946 13th Ave Dr SE, Hickory. Google lists it at 4.4 stars from about 623 reviews. 828-267-2100.',
                     'https://www.marriott.com/en-us/hotels/hkycy-courtyard-hickory/overview/'),
                    ('Hotel · 4.4 stars',
                     'Holiday Inn Express Hickory-Hickory Mart',
                     '2250 US Hwy 70 SE, Hickory. Google lists it at 4.4 stars from about 503 reviews. 828-328-2081.',
                     None)]},
 'eat': {'title': 'Sandwiches, coffee and local favorites.',
         'intro': 'Hickory restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Korean · 4.8 stars',
                    'Baek Kitchen',
                    '310 US Hwy 70 SW, Hickory. Google lists it at 4.8 stars from about 362 reviews. 828-569-1105.',
                    'https://www.instagram.com/baekkitchen69/'),
                   ('Sandwiches · 4.7 stars',
                    'Hatch Sandwich Bar',
                    '268 1st Ave NW, Hickory. Google lists it at 4.7 stars from about 1,032 reviews. 828-322-1196.',
                    'http://hatchsandwichbar.com/'),
                   ('Coffee and lunch · 4.7 stars',
                    'Taste Full Beans',
                    '29 2nd St NW, Hickory. Google lists it at 4.7 stars from about 1,814 reviews. 828-325-0108.',
                    'http://www.tastefullbeans.com/'),
                   ('Dinner · 4.6 stars',
                    'FOURK',
                    '1410 4th St Dr NW, Hickory. Google lists it at 4.6 stars from about 1,109 reviews. 828-855-3437.',
                    'https://fourkrestaurant.com/')]},
 'explore': {'title': 'Aircraft, art and a lakeside park.',
             'intro': 'We did not verify hours, admission or whether the aviation museum has restored aircraft on display, so check before you go.',
             'items': [('Hickory Aviation Museum',
                        '821 21st St NW, Hickory; Google lists it at 4.8 stars from about 797 reviews. 828-323-1963. Ask the museum or the FBO how '
                        'to get there from the airport.',
                        'http://www.hickoryaviationmuseum.org/',
                        'Hickory Aviation Museum'),
                       ('Hickory Museum of Art',
                        '243 3rd Ave NE, Hickory; Google lists it at 4.7 stars from about 365 reviews. The Catawba Science Center is listed at the '
                        'same address.',
                        'http://www.hickoryart.org/',
                        'Hickory Museum of Art'),
                       ('Glenn C. Hilton, Jr. Memorial Park',
                        '2000 6th St NW, Hickory; Google lists it at 4.6 stars from about 1,383 reviews.',
                        'https://www.hickorync.gov/glenn-hilton-park',
                        'Hilton Park'),
                       ('Riverbend Park',
                        '6700 NC-16, Conover, on Lake Hickory; Google lists it at 4.7 stars from about 851 reviews.',
                        'https://www.catawbacountync.gov/county-services/parks/riverbend-park/',
                        'Riverbend Park')]},
 'events': {'url': 'https://www.hickorync.gov/',
            'button': 'See the City of Hickory',
            'cards': [('Year round', 'Museums', 'The aviation and art museums are indoor options in any season.'),
                      ('Spring and fall', 'Parks and the lake', 'Comfortable months for Riverbend Park and Hilton Park; not verified.'),
                      ('Check the calendar', 'Local events', 'See the city and museum sites for dates.')]},
 'itinerary': {'intro': 'A sample Hickory weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Aviation and downtown',
                         [('Morning', 'Fly in to KHKY and visit the Hickory Aviation Museum.'),
                          ('Afternoon', 'The Hickory Museum of Art downtown.'),
                          ('Evening', 'Dinner at FOURK or downtown.')]),
                        ('SUNDAY',
                         'The lake',
                         [('Morning', 'Coffee at Taste Full Beans.'),
                          ('Afternoon', 'Riverbend Park on Lake Hickory, then back to KHKY before you fly home.')])]},
 'know': [('Airport', 'KHKY is towered (listed 0700-2100) with a 6,401-ft runway and an ILS.'),
          ('Car', 'Car needed.'),
          ('Museum', 'Hours and admission not verified: call 828-323-1963.'),
          ('Other guides', 'See our Asheville guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · An aviation museum, an art museum and a lake · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
