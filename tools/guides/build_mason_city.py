"""Generate docs/mason-city/index.html: Mason City & Frank Lloyd Wright (KMCW).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Stockman House site (tour schedule, admission) as reported in search results; FBO name from AirNav, phones disagree across directories. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, fuel prices, Park Inn tour details, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'mason-city',
 'name': 'Mason City & Frank Lloyd Wright',
 'state': 'Iowa',
 'number': 402,
 'reviewed': 'December 28, 2026',
 'researched': 'December 28, 2026',
 'airport': 'KMCW',
 'nm': 882,
 'flight_time': '~6 hr 00 <small>min</small>',
 'style': 'Car needed',
 'place': 'Mason City, Iowa',
 'description': 'Frank Lloyd Wright’s Stockman House, a hotel he designed and Clear Lake’s shore, from a non-towered airport with an ILS and a '
                '6,501-ft runway in north Iowa.',
 'lede': 'Frank Lloyd Wright, small-town Iowa and Clear Lake.',
 'intro': 'Mason City sits in north-central Iowa, a long 880 nm from Myrtle Beach, a full day of flying in a Cirrus. Mason City Municipal (KMCW) is '
          'a non-towered field with an ILS and a 6,501-ft runway. The town has an unusual cluster of Frank Lloyd Wright buildings, including the '
          'Stockman House and the Historic Park Inn Hotel, and Clear Lake is a short drive west.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A non-towered field with an ILS.',
            'intro': 'KMCW has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 120.3. Field elevation is about 1,200 ft. Runway '
                     '18/36 is 6,501 by 150 ft of grooved asphalt with an ILS, and runway 12/30 is 5,502 by 150 ft; runway 30 is the calm-wind '
                     'runway. AirNav lists 100LL and Jet A with major airframe and powerplant service. The FAA data was effective December 24, 2026.',
            'fbo': ['North Iowa Air Service',
                    'Fuel and services, per AirNav; directories disagree on the phone number',
                    '641-424-9366',
                    'https://www.airnav.com/airport/KMCW'],
            'notes': ['AirNav says attendance is 0700 to 1700, and for service or fuel after hours to call 641-430-9898 for prior permission.',
                      'AirNav’s remarks note bird activity on and near the airport and that, because of runway and taxiway elevation differences, '
                      'pilots may lose sight of aircraft on opposing runway ends; all arrivals and departures use the CTAF. There is a landing fee '
                      'for commercial aircraft.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The Wright sites are downtown and Clear Lake is farther west. Ask the FBO about a courtesy car, or plan on a rental car or a '
                      'ride share.'},
 'stay': {'title': 'A Wright-designed hotel and highly rated chains.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Historic · 4.7 stars',
                     'The Historic Park Inn Hotel',
                     '15 W State St, 641-422-0015. Google lists it at 4.7 stars from about 604 reviews.',
                     'https://www.historicparkinn.com/'),
                    ('IHG · 4.5 stars',
                     'Holiday Inn Express & Suites Mason City',
                     '3041 4th St SW, 641-424-1200. Google lists it at 4.5 stars from about 559 reviews.',
                     None),
                    ('Clear Lake · 4.4 stars',
                     'AmericInn by Wyndham Clear Lake',
                     '1406 N 25th St, Clear Lake, 641-357-8954. Google lists it at 4.4 stars from about 577 reviews.',
                     None),
                    ('Hilton · 4.3 stars',
                     'Hampton Inn & Suites Mason City',
                     '2111 4th St SW, 641-435-7500. Google lists it at 4.3 stars from about 599 reviews.',
                     None)]},
 'eat': {'title': 'Steakhouse, pasta and a riverside grill.',
         'intro': 'These have the best Google ratings among Mason City restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Steakhouse · 4.7 stars',
                    'Northwestern Steakhouse',
                    '304 16th St NW, 641-423-5075. Google lists it at 4.7 stars from about 1,140 reviews.',
                    'http://www.northwesternsteakhouse.com/'),
                   ('Bar and grill · 4.7 stars',
                    'The Blue Heron Bar & Grill',
                    '1401 N Federal Ave, 641-201-8561. Google lists it at 4.7 stars from about 979 reviews.',
                    None),
                   ('Italian · 4.6 stars',
                    'Pasta Bella',
                    '416 Indianhead Dr, 641-201-1891. Google lists it at 4.6 stars from about 2,100 reviews.',
                    'http://www.pastabellamasoncity.com/'),
                   ('Japanese · 4.8 stars',
                    'Ippin Ramen & Sushi & Izakaya',
                    '2960 4th St SW, 641-450-5400. Google lists it at 4.8 stars from about 240 reviews.',
                    'https://www.ippinramenmasoncity.com/')]},
 'explore': {'title': 'Wright’s houses and a Wright hotel.',
             'intro': 'Tour details are from the Stockman House site as reported in December 2026; check before you go.',
             'items': [('Stockman House and the Architectural Interpretive Center',
                        'The site lists May to October tours Monday at 10 and 11, Wednesday at 1 and 2, Thursday to Saturday at 10, 11, 1 and 2, and '
                        'Sunday at 1 and 2, closed Tuesday. From November to April tours are Saturdays only at 10 and 11. Tours start at the '
                        'Interpretive Center, 520 1st St NE. Admission is listed at $15 per person and $5 for ages 6 to 17, tours are not suited to '
                        'children under six, and reservations are needed 24 hours ahead.',
                        'https://www.stockmanhouse.org/visit/',
                        'Stockman House'),
                       ('The Historic Park Inn Hotel',
                        'A hotel designed by Frank Lloyd Wright, now open to guests. We did not verify tour times, so ask the hotel.',
                        'https://www.historicparkinn.com/',
                        'Historic Park Inn'),
                       ('Rock Crest-Rock Glen',
                        'A historic district of Prairie School houses; the visitors bureau lists a Frank Lloyd Wright architectural tour.',
                        'https://www.visitmasoncityiowa.com/quick_posts/16672/',
                        'Visit Mason City'),
                       ('Clear Lake',
                        'A lakeside resort town to the west, with the AmericInn and Lakeside Inn above; we did not verify its attractions.',
                        'https://www.visitmasoncityiowa.com/',
                        'Visit Mason City')]},
 'events': {'url': 'https://www.visitmasoncityiowa.com/',
            'button': 'See Mason City events',
            'cards': [('May to October', 'Full tour season', 'The Stockman House runs tours most days.'),
                      ('November to April', 'Saturdays only', 'Winter tours are Saturdays at 10 and 11.'),
                      ('Winter', 'Cold and snow', 'Check the forecast; north Iowa winters are hard.')]},
 'itinerary': {'intro': 'A sample Mason City weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Wright on the prairie',
                         [('Morning', 'Land at KMCW, fuel up, and take a 10 a.m. Stockman House tour.'),
                          ('Afternoon', 'The Park Inn Hotel and Rock Crest.'),
                          ('Evening', 'Dinner at Northwestern Steakhouse.')]),
                        ('SUNDAY',
                         'The lake and home',
                         [('Morning', 'Breakfast, then a drive to Clear Lake.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Reserve tours', 'The Stockman House asks for 24 hours’ notice.'),
          ('Winter', 'Tours drop to Saturdays from November to April.'),
          ('Car needed', 'Downtown and Clear Lake are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and architecture · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
