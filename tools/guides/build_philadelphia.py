"""Generate docs/philadelphia/index.html: Philadelphia: Independence Hall, Art Museum & Reading Terminal (KPNE). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'philadelphia',
 'name': 'Philadelphia: Independence Hall, Art Museum & Reading Terminal',
 'state': 'Pennsylvania',
 'number': 541,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KPNE',
 'nm': 428,
 'flight_time': '~2 hr 55 <small>min</small>',
 'style': 'Car needed',
 'place': 'Philadelphia, Pennsylvania',
 'description': 'Independence Hall, the Philadelphia Museum of Art, Reading Terminal Market and Eastern State Penitentiary from Northeast '
                'Philadelphia Airport (KPNE), a towered field about 12 miles from Center City.',
 'lede': 'Revolutionary history, big museums and cheesesteak country.',
 'intro': 'Northeast Philadelphia Airport (KPNE) is a towered field with a 7,000-foot runway and one FBO, about 12 miles from Center City in a '
          'straight line. It is a far easier arrival than Philadelphia International, and the city is a drive or rideshare away. The time shown is a '
          'great-circle estimate at 147 knots, about 428 nm.',
 'pills': ['History', 'Museums', 'Dining'],
 'flight': {'title': 'A towered field with a 7,000-foot runway.',
            'intro': 'KPNE has runways 6/24 (7,000 x 100 ft) and 15/33 (4,999 x 150 ft) at about 120 ft elevation. Northeast Philadelphia Tower is '
                     '126.9 and Ground 121.7, both listed 0600-2300, with ATIS 121.15 and Philadelphia Approach 123.8. Atlantic Aviation '
                     '(215-698-3100) is the listed FBO. AirNav lists a landing fee, notes that Runway 15 is noise sensitive (arrivals are asked to '
                     'fly at or above the glide path), limits touch-and-go operations for noise abatement, and lists CBP as 24-hour prior permission '
                     'required (215-594-4272 or 215-594-4141). It also lists deer and birds on and near the airport. We did not verify fees, crew '
                     'cars or hours: call ahead.',
            'fbo': ['Atlantic Aviation', 'Listed on AirNav', '215-698-3100', 'https://www.airnav.com/airport/KPNE'],
            'notes': ['Tower and ground are listed 0600-2300: confirm hours for a late arrival.',
                      'AirNav lists a landing fee and limits on touch-and-go operations for noise abatement.',
                      'Runway 15 is noise sensitive: arrivals are asked to fly at or above the glide path.',
                      'The airport sits under Philadelphia Class B airspace; brief the arrival.'],
            'around_title': 'Car or rideshare.',
            'around': 'AirNav lists the airport about 10 miles northeast of Philadelphia; by our straight-line estimate it is about 12 miles from '
                      'Center City. We did not verify courtesy cars, rental desks or transit connections, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Center City.',
          'intro': 'Old City for the historic sites, Rittenhouse and Center City for the museums and food. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.9 stars',
                     'The Dwight D Hotel',
                     '256 S 16th St, Philadelphia. Google lists it at 4.9 stars from about 149 reviews. 215-772-1901.',
                     'http://www.thedwightd.com/'),
                    ('Old City · 4.8 stars',
                     'Lokal Hotel Old City',
                     '139 N 3rd St, Philadelphia. Google lists it at 4.8 stars from about 182 reviews. 267-702-4345.',
                     'https://staylokal.com/hotels/old-city-boutique-hotel/'),
                    ('Center City · 4.8 stars',
                     'Guild House Hotel',
                     '1307 Locust St, Philadelphia. Google lists it at 4.8 stars from about 128 reviews. 855-484-5333.',
                     'https://guildhousehotel.com/'),
                    ('Historic · 4.7 stars',
                     'Morris House Hotel',
                     '225 S 8th St, Philadelphia. Google lists it at 4.7 stars from about 446 reviews. 215-922-2446.',
                     'https://morrishousehotel.com/')]},
 'eat': {'title': 'Italian, American and the Market.',
         'intro': 'Restaurants with the best Google ratings in Center City and Old City. These have the best Google ratings among restaurants with a '
                  'good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Washington Square · 4.8 stars',
                    "Talula's Garden",
                    '210 W Washington Square, Philadelphia. Google lists it at 4.8 stars from about 3,210 reviews. 215-592-7787.',
                    'http://www.talulasgarden.com/'),
                   ('Italian · 4.8 stars',
                    'Osteria Ama Philly',
                    '1905 Chestnut St, Philadelphia. Google lists it at 4.8 stars from about 3,684 reviews. 484-355-4133.',
                    'http://osteriaama-philly.com/'),
                   ('Italian · 4.7 stars',
                    "Grandma's Philly",
                    '1304 Walnut St, Philadelphia. Google lists it at 4.7 stars from about 4,240 reviews. 215-600-4840.',
                    'http://www.grandmasphilly.com/'),
                   ('Rittenhouse · 4.7 stars',
                    'Vernick Food & Drink',
                    '2031 Walnut St, Philadelphia. Google lists it at 4.7 stars from about 1,123 reviews. 267-639-6644.',
                    'https://www.vernickphilly.com/vernick-food-and-drink')]},
 'explore': {'title': 'Independence Hall, the Parkway and the Market.',
             'intro': 'We did not verify hours, tickets, timed-entry rules or tour schedules, so check before you go.',
             'items': [('Independence Hall',
                        '520 Chestnut St; Google lists it at 4.7 stars from about 8,478 reviews.',
                        'https://www.nps.gov/inde/planyourvisit/independencehall.htm',
                        'Independence Hall'),
                       ('Philadelphia Museum of Art',
                        '2600 Benjamin Franklin Pkwy; Google lists it at 4.8 stars from about 23,948 reviews.',
                        'https://www.philamuseum.org/',
                        'Philadelphia Museum of Art'),
                       ('Reading Terminal Market',
                        '1136 Arch St; Google lists it at 4.7 stars from about 46,762 reviews.',
                        'https://readingterminalmarket.org/',
                        'Reading Terminal Market'),
                       ('Eastern State Penitentiary',
                        '2027 Fairmount Ave; Google lists it at 4.7 stars from about 2,614 reviews.',
                        'https://www.easternstate.org/',
                        'Eastern State Penitentiary')]},
 'events': {'url': 'https://www.visitphilly.com/',
            'button': 'See Philadelphia events',
            'cards': [('Spring and fall', 'Comfortable', 'Good walking weather for the historic district (not verified).'),
                      ('Summer', 'Hot and humid', 'Book hotels early; afternoon storms are possible (not verified).'),
                      ('Year round', 'Museums', 'The Art Museum and the Barnes Foundation are indoor options in any season.')]},
 'itinerary': {'intro': 'A sample Philadelphia weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'History',
                         [('Morning', 'Fly in to KPNE and head to Independence Hall.'),
                          ('Afternoon', 'Reading Terminal Market for lunch, then Old City.'),
                          ('Evening', "Dinner at Talula's Garden or Osteria Ama.")]),
                        ('SUNDAY',
                         'Art',
                         [('Morning', 'The Philadelphia Museum of Art and the Parkway.'),
                          ('Afternoon', 'The Barnes Foundation or Eastern State Penitentiary, then back to KPNE before you fly home.')])]},
 'know': [('Airport', 'KPNE is towered (listed 0600-2300) with a 7,000-ft runway and a landing fee.'),
          ('Car', 'Car or rideshare; traffic is heavy.'),
          ('Other guides', 'See Valley Forge & the Main Line, Bucks County, Brandywine Valley and Lancaster.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Independence Hall, museums and food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
