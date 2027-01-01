"""Generate docs/phoenix-west-valley/index.html: Glendale, Goodyear & the West Valley (KGYR). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'phoenix-west-valley',
 'name': 'Glendale, Goodyear & the West Valley',
 'state': 'Arizona',
 'number': 525,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KGYR',
 'nm': 1666,
 'flight_time': '~11 hr 20 <small>min</small>',
 'style': 'Car needed',
 'place': 'Goodyear, Arizona',
 'description': 'Historic Downtown Glendale, State Farm Stadium, the Wigwam resort and the Wildlife World Zoo from Phoenix Goodyear Airport (KGYR).',
 'lede': 'Stadiums, a zoo and a historic ranch on the west side of the Valley.',
 'intro': 'Phoenix Goodyear Airport (KGYR) is a towered field about a mile southwest of Goodyear, with an 8,500-ft runway. It is a good base for '
          'Glendale, the stadium district, Litchfield Park and the Wildlife World Zoo. For Phoenix, Scottsdale and the East Valley, see the other '
          'guides. This is a long flight from Myrtle Beach: the time shown is a great-circle estimate at 147 knots, about 1,666 nm.',
 'pills': ['Family', 'Sports', 'Dining'],
 'flight': {'title': 'A single long runway and a tower.',
            'intro': 'KGYR has one runway, 3/21, at 8,500 x 150 ft and about 969 ft elevation. Goodyear Tower is 120.1 and Ground 121.7, both listed '
                     '0600-2100, with ATIS 118.35. Lux Air Jet Centers (623-932-1200) is the listed FBO; AirNav says line service is open 24 hours, '
                     'with front desk coverage 6 AM to 8 PM. AirNav remarks list noise-abatement procedures, asking pattern traffic to stay close to '
                     'the airport and south of I-10. We did not verify fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['Lux Air Jet Centers', '623-932-1200 · UNICOM 122.95', 'Also 623-932-4550', 'https://www.airnav.com/airport/KGYR'],
            'notes': ['Tower hours are listed 0600-2100.',
                      'Noise abatement: AirNav asks traffic to keep the pattern close to the airport and south of I-10.',
                      'The field is near Luke Air Force Base airspace (Luke Approach is listed): brief the airspace.'],
            'around_title': 'You will want a car or rideshare.',
            'around': 'AirNav lists the airport 1 mile southwest of Goodyear. Litchfield Park and Glendale are short drives. We did not verify '
                      'courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in the West Valley.',
          'intro': "Glendale's stadium district has the best-rated hotels; Litchfield Park has a historic resort. Ratings and addresses are from "
                   'Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Renaissance Phoenix Glendale Hotel & Conference Center',
                     '9495 W Entertainment Blvd, Glendale. Google lists it at 4.7 stars from about 6,881 reviews. 623-937-3700.',
                     'https://www.marriott.com/en-us/hotels/phxgr-renaissance-phoenix-glendale-hotel-and-conference-center/overview/'),
                    ('Hotel · 4.6 stars',
                     'Home2 Suites by Hilton Phoenix Glendale-Westgate',
                     '6620 N 95th Ave, Glendale. Google lists it at 4.6 stars from about 820 reviews. 623-877-4600.',
                     'https://www.hilton.com/en/hotels/phxgwht-home2-suites-phoenix-glendale-westgate/'),
                    ('Hotel · 4.5 stars',
                     'Hampton Inn & Suites Phoenix-Goodyear',
                     '2000 N Litchfield Rd, Goodyear. Google lists it at 4.5 stars from about 926 reviews. 623-536-1313.',
                     'https://www.hilton.com/en/hotels/phxgyhx-hampton-suites-phoenix-goodyear/'),
                    ('Resort · 4.5 stars',
                     'The Wigwam',
                     '300 E Wigwam Blvd, Litchfield Park. Google lists it at 4.5 stars from about 5,020 reviews. 844-239-1641.',
                     'https://www.wigwamarizona.com/')]},
 'eat': {'title': 'Mexican, sushi and Italian in Glendale.',
         'intro': 'Restaurants with the best Google ratings in Glendale and Peoria. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Cafe and bakery · 4.9 stars',
                    'Blue Corn Cafe & Bakery',
                    '7015 N 58th Ave, Glendale. Google lists it at 4.9 stars from about 1,057 reviews.',
                    'https://www.bluecorncafebakery.com/'),
                   ('Sushi · 4.9 stars',
                    'Yellowtail Sushi and Sake',
                    '20250 N 59th Ave Ste B101, Glendale. Google lists it at 4.9 stars from about 553 reviews. 602-497-9112.',
                    'https://www.yellowtailsushiaz.com/'),
                   ('Mexican · 4.8 stars',
                    'Cultura Mexicana',
                    '5713 W Glendale Ave, Glendale. Google lists it at 4.8 stars from about 1,395 reviews. 602-806-1227.',
                    'https://culturamexicanaglendale.com/'),
                   ('Italian · 4.8 stars',
                    'The Sicilian Butcher',
                    '9780 W Northern Ave Ste 1100, Peoria. Google lists it at 4.8 stars from about 7,849 reviews. 623-471-5771.',
                    'https://locations.thesicilianbutcher.com/az/peoria/peoria/')]},
 'explore': {'title': 'A zoo, a ranch park, an old town and a stadium.',
             'intro': 'We did not verify hours, tickets or event dates, so check before you go.',
             'items': [('Wildlife World Zoo, Aquarium & Safari Park',
                        '16501 W Northern Ave, Litchfield Park; Google lists it at 4.5 stars from about 12,668 reviews.',
                        'https://www.wildlifeworld.com/',
                        'Wildlife World Zoo'),
                       ('Sahuaro Ranch Park',
                        '9802 59th Ave, Glendale; Google lists it at 4.7 stars from about 4,436 reviews.',
                        'http://www.glendaleaz.com/parksandrecreation/sahuaroranchpark.cfm',
                        'Sahuaro Ranch Park'),
                       ('Historic Downtown Glendale',
                        '5799-5727 W Glendale Ave; Google lists it at 4.6 stars from about 290 reviews.',
                        'http://visitdowntownglendale.com/',
                        'Historic Downtown Glendale'),
                       ('State Farm Stadium',
                        '1 Cardinals Dr, Glendale; Google lists it at 4.6 stars from about 17,166 reviews. Check the event calendar.',
                        'https://www.statefarmstadium.com/',
                        'State Farm Stadium')]},
 'events': {'url': 'https://www.statefarmstadium.com/',
            'button': 'See the State Farm Stadium calendar',
            'cards': [('Winter and spring', 'Best weather', 'The most comfortable months for outdoor stops; check the event calendar.'),
                      ('Summer', 'Very hot', "Plan early mornings and the zoo's shaded or indoor areas."),
                      ('Fall', 'Football season', 'Stadium events can fill hotels; book early.')]},
 'itinerary': {'intro': 'A sample West Valley weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Glendale',
                         [('Morning', 'Fly in to KGYR and drive to Historic Downtown Glendale.'),
                          ('Afternoon', 'Sahuaro Ranch Park.'),
                          ('Evening', 'Dinner at Cultura Mexicana or Yellowtail.')]),
                        ('SUNDAY',
                         'Zoo and resort',
                         [('Morning', 'Wildlife World Zoo.'), ('Afternoon', 'Lunch in Litchfield Park before you fly home.')])]},
 'know': [('Airport', 'KGYR is 1 mile southwest of Goodyear.'),
          ('Tower', 'Listed 0600-2100.'),
          ('Car', 'Car or rideshare needed.'),
          ('Other guides', 'See Phoenix, Scottsdale and Tempe/Mesa/Chandler.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Stadiums, a zoo and an old town · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
