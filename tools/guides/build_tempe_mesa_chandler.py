"""Generate docs/tempe-mesa-chandler/index.html: Tempe, Mesa & Chandler (KFFZ). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'tempe-mesa-chandler',
 'name': 'Tempe, Mesa & Chandler',
 'state': 'Arizona',
 'number': 524,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KFFZ',
 'nm': 1634,
 'flight_time': '~11 hr 7 <small>min</small>',
 'style': 'Car needed',
 'place': 'Mesa, Arizona',
 'description': 'Falcon Field, the Arizona Commemorative Air Force Museum, the Superstition Mountains and the East Valley towns from Falcon Field '
                'Airport (KFFZ) in Mesa.',
 'lede': 'Warbirds, desert parks and the East Valley.',
 'intro': 'Falcon Field (KFFZ) is a towered field about 5 miles northeast of Mesa, and the Arizona Commemorative Air Force Museum sits on the '
          'airport. It is a good base for Tempe, Mesa and Chandler and for the desert parks to the east. For longer runways, AirNav lists Mesa '
          'Gateway (KIWA) and Chandler (KCHD) as other options. This is a long flight from Myrtle Beach: the time shown is a great-circle estimate '
          'at 147 knots, about 1,634 nm.',
 'pills': ['Aviation museums', 'Outdoors', 'Family'],
 'flight': {'title': 'A towered field with a museum on the ramp.',
            'intro': 'KFFZ has runway 4R/22L at 5,100 x 100 ft and 4L/22R at 3,799 x 75 ft, at about 1,394 ft elevation. Falcon Tower is 124.6 and '
                     'Ground 121.3, listed 0530-2100 from May 15 to August 15 and 0600-2100 the rest of the year, with ATIS 118.25. Cunningham '
                     'Aviation (602-488-3878) is the listed FBO and advertises 24/7 service. AirNav remarks list noise-abatement procedures with '
                     'quiet hours 0500-1230Z (about 2200-0530 local time in Arizona, which does not observe daylight saving time), with runways 4L '
                     'and 4R preferred and touch-and-go operations not allowed in those hours. We did not verify fuel prices, fees, crew cars or '
                     'hours: call ahead.',
            'fbo': ['Cunningham Aviation', '602-488-3878', 'Listed on AirNav as 24/7', 'https://www.airnav.com/airport/KFFZ'],
            'notes': ['Noise abatement: AirNav lists quiet hours 0500-1230Z with preferred runways 4L/4R and no touch-and-gos then.',
                      'Tower hours change with the season (0530 opening from May 15 to August 15).',
                      'Other fields: Chandler (KCHD) has a tower listed 0600-2100; Mesa Gateway (KIWA) has runways over 9,000 ft and AirNav lists a '
                      'landing fee.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 5 miles northeast of Mesa. Tempe, Chandler and Apache Junction are drives of various lengths. We did '
                      'not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in the East Valley.',
          'intro': 'Chandler and Tempe have many well-rated chain hotels. Ratings and addresses are from Google listings in December 2026; confirm '
                   'rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Drury Inn & Suites Phoenix Chandler Fashion Center',
                     '1205 S Price Rd, Chandler. Google lists it at 4.7 stars from about 1,348 reviews. 480-899-8100.',
                     'https://www.druryhotels.com/locations/phoenix-az/drury-inn-and-suites-phoenix-chandler-fashion-center'),
                    ('Hotel · 4.6 stars',
                     'Drury Plaza Hotel Phoenix Tempe',
                     '1780 W Ranch Rd, Tempe. Google lists it at 4.6 stars from about 1,766 reviews. 480-940-3700.',
                     'https://www.druryhotels.com/locations/phoenix-az/drury-inn-and-suites-phoenix-tempe'),
                    ('Hotel · 4.7 stars',
                     'Home2 Suites by Hilton Mesa Longbow',
                     '5643 E Longbow Pkwy, Mesa. Google lists it at 4.7 stars from about 403 reviews. 480-545-6615.',
                     'https://www.hilton.com/en/hotels/phxmeht-home2-suites-mesa-longbow/'),
                    ('Downtown Tempe · 4.4 stars',
                     'Tempe Mission Palms, a Destination by Hyatt Hotel',
                     '60 E 5th St, Tempe. Google lists it at 4.4 stars from about 2,246 reviews. 480-894-1400.',
                     'https://www.hyatt.com/destination-by-hyatt/en-US/phxdt-tempe-mission-palms')]},
 'eat': {'title': 'Mediterranean, Mexican and a Tempe classic.',
         'intro': 'Restaurants with the best Google ratings in Tempe, Chandler and Mesa. These have the best Google ratings among restaurants with a '
                  'good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Mediterranean · 4.8 stars',
                    'Spitz - ASU',
                    '681 E Apache Blvd #107, Tempe. Google lists it at 4.8 stars from about 2,891 reviews. 480-590-0197.',
                    'https://spitz-restaurant.com/mediterranean-food-tempe-asu-bar-restaurant/'),
                   ('Mexican · 4.8 stars',
                    'Miel de Agave Chandler',
                    '325 S Arizona Ave, Chandler. Google lists it at 4.8 stars from about 4,641 reviews. 480-600-2342.',
                    'https://lamieldeagave.com/chandler'),
                   ('Tempe classic · 4.7 stars',
                    'The Chuckbox',
                    '202 E University Dr, Tempe. Google lists it at 4.7 stars from about 6,009 reviews. 480-968-4712.',
                    'http://thechuckbox.com/'),
                   ('Restaurant · 4.8 stars',
                    'Goat and Ram',
                    '150 W Main St, Mesa. Google lists it at 4.8 stars from about 355 reviews. 602-718-2900.',
                    'http://goatandram.com/')]},
 'explore': {'title': 'A warbird museum, a natural history museum and desert parks.',
             'intro': 'We did not verify hours, tickets or reservations, so check before you go.',
             'items': [('Arizona Commemorative Air Force Museum',
                        '2017 N Greenfield Rd, Mesa, on Falcon Field; Google lists it at 4.8 stars from about 1,226 reviews.',
                        'https://www.azcaf.org/',
                        'Arizona Commemorative Air Force Museum'),
                       ('Arizona Museum of Natural History',
                        '53 N Macdonald, Mesa; Google lists it at 4.7 stars from about 5,402 reviews.',
                        'https://www.azmnh.org/',
                        'Arizona Museum of Natural History'),
                       ('Usery Mountain Regional Park',
                        '3939 N Usery Pass Rd, Mesa; Google lists it at 4.8 stars from about 4,004 reviews.',
                        'http://www.maricopacountyparks.net/park-locator/usery-mountain-regional-park/',
                        'Usery Mountain Regional Park'),
                       ('Superstition Mountain - Lost Dutchman Museum',
                        '4087 E Apache Trail, Apache Junction; Google lists it at 4.7 stars from about 2,829 reviews.',
                        'https://smldm.org/',
                        'Superstition Mountain Museum')]},
 'events': {'url': 'https://www.azcaf.org/',
            'button': 'See the Arizona CAF Museum',
            'cards': [('Winter and spring', 'Best weather', 'The desert parks are most comfortable in winter and spring.'),
                      ('Summer', 'Very hot', 'Plan indoor stops like the museums.'),
                      ('Year round', 'Aviation museum', 'The museum at Falcon Field is an indoor option any time; check its hours.')]},
 'itinerary': {'intro': 'A sample East Valley weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Mesa',
                         [('Morning', 'Fly in to KFFZ and walk to the Arizona CAF Museum.'),
                          ('Afternoon', 'Arizona Museum of Natural History downtown.'),
                          ('Evening', 'Dinner on Main Street at Goat and Ram.')]),
                        ('SUNDAY',
                         'Desert and Tempe',
                         [('Morning', 'Usery Mountain Regional Park.'), ('Afternoon', 'Lunch at Spitz in Tempe before you fly home.')])]},
 'know': [('Airport', 'KFFZ is 5 miles northeast of Mesa, with a museum on the field.'),
          ('Noise', 'Quiet hours listed 0500-1230Z.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Phoenix, Scottsdale and the West Valley.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Warbirds and desert parks · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
