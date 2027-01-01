"""Generate docs/the-woodlands-conroe/index.html: The Woodlands & Conroe (KCXO). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'the-woodlands-conroe',
 'name': 'The Woodlands & Conroe',
 'state': 'Texas',
 'number': 517,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KCXO',
 'nm': 862,
 'flight_time': '~5 hr 52 <small>min</small>',
 'style': 'Car needed',
 'place': 'Conroe, Texas',
 'description': 'The Woodlands and Conroe from Conroe-North Houston Regional (KCXO): the Waterway, Market Street, Lake Conroe and the Sam Houston '
                'National Forest.',
 'lede': 'The Waterway, Market Street and piney woods north of Houston.',
 'intro': 'Conroe-North Houston Regional Airport (KCXO) is listed 37 miles north of Houston, close to Conroe and The Woodlands. It has a 7,501-ft '
          'runway and a tower, and is a good fit for the Woodlands Waterway, Market Street and Lake Conroe. For the Museum District and downtown use '
          'Sugar Land (KSGR, main Houston guide).',
 'pills': ['Outdoors', 'Dining', 'Family'],
 'flight': {'title': 'A towered field with a 7,501-foot runway.',
            'intro': 'KCXO has a 7,501 x 150 ft runway (14/32) and a 5,000 x 100 ft runway (1/19) at about 245 ft elevation. Conroe Tower and Ground '
                     'are listed 0600-2100 on AirNav (tower 124.125, ground 120.45), with ATIS 118.325; clearance delivery is on 120.45 and 119.55 '
                     "when the tower is closed. AirNav's remarks list the airport as a customs user-fee airport. FBOs listed: General Aviation Jet "
                     'Services and Galaxy FBO. We did not verify fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['General Aviation Jet Services', '936-760-1717', 'Also listed: Galaxy FBO 936-494-4252', 'https://www.airnav.com/airport/KCXO'],
            'notes': ['Confirm the customs arrangements with the FBO if you are arriving from abroad.',
                      'The tower is listed 0600-2100: confirm hours and the CTAF procedures.',
                      'For the Museum District and downtown use KSGR (main Houston guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 37 miles north of Houston. Conroe is close; The Woodlands is a drive south on I-45. We did not '
                      'verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Conroe and The Woodlands.',
          'intro': 'The Conroe hotels are closest to the airport; the Waterway is in The Woodlands. Ratings and addresses are from Google listings '
                   'in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Hyatt Regency Conroe',
                     '1001 Grand Central Pkwy, Conroe. Google lists it at 4.7 stars from about 447 reviews. 936-444-4454.',
                     'https://www.hyatt.com/hyatt-regency/en-US/iahrc-hyatt-regency-conroe'),
                    ('Hotel · 4.7 stars',
                     'Homewood Suites by Hilton Conroe',
                     '3000 Interstate 45 N, Conroe. Google lists it at 4.7 stars from about 692 reviews. 936-703-6000.',
                     'https://www.hilton.com/en/hotels/cxohwhw-homewood-suites-conroe/'),
                    ('Hotel · 4.5 stars',
                     'Embassy Suites by Hilton The Woodlands at Hughes Landing',
                     '1855 Hughes Landing Blvd, The Woodlands. Google lists it at 4.5 stars from about 1,975 reviews. 281-298-2900.',
                     'https://www.hilton.com/en/hotels/iahtwes-embassy-suites-the-woodlands-at-hughes-landing/'),
                    ('Hotel · 4.5 stars',
                     'The Woodlands Waterway Marriott Hotel & Convention Center',
                     '1601 Lake Robbins Dr, The Woodlands. Google lists it at 4.5 stars from about 3,583 reviews. 281-367-9797.',
                     'https://www.marriott.com/en-us/hotels/houmw-the-woodlands-waterway-marriott-hotel-and-convention-center/overview/')]},
 'eat': {'title': 'Conroe cafes and Woodlands dining.',
         'intro': 'Conroe and The Woodlands restaurants with the best Google ratings. These have the best Google ratings among restaurants with a '
                  'good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'LOCAL Public Eatery - The Woodlands',
                    '9595 Six Pines Dr Ste 200, The Woodlands. Google lists it at 4.9 stars from about 3,299 reviews. 346-536-5639.',
                    'https://localpubliceatery.com/'),
                   ('Cafe · 4.8 stars',
                    'Paulette café',
                    '406 N Thompson St, Conroe. Google lists it at 4.8 stars from about 748 reviews. 936-529-6598.',
                    'http://paulette.cafe/'),
                   ('Seafood and steak · 4.7 stars',
                    "Truluck's",
                    '1900 Hughes Landing Blvd Suite 600, The Woodlands. Google lists it at 4.7 stars from about 1,784 reviews. 281-465-7000.',
                    'https://trulucks.com/locations/houston-woodlands-texas'),
                   ('Cafe · 4.7 stars',
                    'Honor Cafe',
                    '103 N Thompson St, Conroe. Google lists it at 4.7 stars from about 1,827 reviews. 936-286-8081.',
                    'https://www.honorcafe.us/')]},
 'explore': {'title': 'A waterway, a pavilion and a national forest.',
             'intro': 'We did not verify hours, tickets or event dates, so check before you go.',
             'items': [('The Woodlands Waterway',
                        '21 Waterway Ave, a landscaped waterfront downtown; Google lists it at 4.9 stars from about 472 reviews.',
                        'https://www.visitthewoodlands.com/things-to-do/outdoors-and-recreation/the-waterway',
                        'The Woodlands Waterway'),
                       ('Market Street',
                        '9595 Six Pines Dr, an outdoor shopping and dining district; Google lists it at 4.6 stars from about 5,848 reviews.',
                        'https://shopatmarketstreet.com/',
                        'Market Street'),
                       ('The Cynthia Woods Mitchell Pavilion',
                        '2005 Lake Robbins Dr, an outdoor concert venue; Google lists it at 4.6 stars from about 12,550 reviews. Check the show '
                        'calendar.',
                        'https://www.woodlandscenter.org/',
                        'Mitchell Pavilion'),
                       ('Sam Houston National Forest',
                        '394 FM 1375 West, New Waverly; Google lists it at 4.6 stars from about 4,746 reviews. A U.S. Forest Service site with '
                        'trails and camping.',
                        'https://www.fs.usda.gov/detail/texas/about-forest/districts/?cid=fswdev3_008443',
                        'Sam Houston National Forest')]},
 'events': {'url': 'https://www.woodlandscenter.org/',
            'button': 'See the Pavilion calendar',
            'cards': [('Spring and fall', 'Waterway and forest trails', 'The most comfortable seasons for outdoor stops.'),
                      ('Summer', 'Heat and humidity', 'Plan indoor stops in the afternoon.'),
                      ('Year round', 'Shopping and dining', 'Market Street and the Waterway have plenty of indoor options.')]},
 'itinerary': {'intro': 'A sample Woodlands weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The Woodlands',
                         [('Morning', 'Fly in to KCXO and take a car to Market Street.'),
                          ('Afternoon', 'Walk the Waterway.'),
                          ('Evening', "Dinner at LOCAL Public Eatery or Truluck's.")]),
                        ('SUNDAY',
                         'Conroe and the forest',
                         [('Morning', 'Breakfast at Paulette in Conroe.'), ('Afternoon', 'Sam Houston National Forest before you fly home.')])]},
 'know': [('Airport', 'KCXO is listed 37 miles north of Houston.'),
          ('Car', 'Car needed.'),
          ('Customs', 'AirNav lists a customs user-fee airport: confirm.'),
          ('Other guide', 'For the Museum District see the main Houston guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The Waterway and the forest · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
