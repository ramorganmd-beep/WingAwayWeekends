"""Generate docs/salem-north-shore/index.html: Salem, Gloucester & Cape Ann: Museums, Harbors & Rockport (KBVY). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'salem-north-shore',
 'name': 'Salem, Gloucester & Cape Ann: Museums, Harbors & Rockport',
 'state': 'Massachusetts',
 'number': 533,
 'reviewed': 'January 2, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KBVY',
 'nm': 654,
 'flight_time': '~4 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Salem, Massachusetts',
 'description': "The Peabody Essex Museum, Salem's waterfront, Gloucester and Rockport from Beverly Regional Airport (KBVY), a towered field on the "
                'North Shore.',
 'lede': 'Salem, Gloucester and Rockport, on the North Shore.',
 'intro': 'Beverly Regional Airport (KBVY) is a towered field about 3 miles northwest of Beverly, with a 5,001-foot runway, and Salem is a short '
          'drive away. From there it is a car ride to Gloucester, Rockport and Cape Ann. The time shown is a great-circle estimate at 147 knots, '
          'about 654 nm.',
 'pills': ['History', 'Waterfront', 'Museums'],
 'flight': {'title': 'A towered field with a seasonal tower.',
            'intro': 'KBVY has runways 16/34 (5,001 x 100 ft) and 9/27 (4,755 x 100 ft) at about 107 ft elevation. Beverly Tower is 125.2 and Ground '
                     '121.6, listed 0700-2100 from mid-May to October and 0700-2000 in winter, with ATIS 119.2 and Boston Approach. FlightLevel '
                     'Aviation (978-774-2070) is the listed FBO. AirNav calls it a noise-sensitive airport: all aircraft exceeding 75 dB are asked '
                     'by voluntary compliance not to land or depart between 2300 and 0700, and there are noise-sensitive areas off the ends of '
                     'Runways 27 and 34. Call the airport manager at 978-921-6072 for the procedures. We did not verify fees, crew cars or hours: '
                     'call ahead.',
            'fbo': ['FlightLevel Aviation', 'Listed on AirNav', '978-774-2070', 'https://www.airnav.com/airport/KBVY'],
            'notes': ['Tower hours are seasonal (listed 0700-2100 mid-May to October, 0700-2000 in winter): confirm them.',
                      'Noise: AirNav lists a voluntary 2300-0700 restriction for aircraft over 75 dB and noise-sensitive areas off the ends of '
                      'Runways 27 and 34.',
                      'The airport sits under Boston Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 3 miles northwest of Beverly. Salem is a short drive; Gloucester and Rockport are longer drives up '
                      'Cape Ann, and summer traffic can be heavy. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay on the North Shore.',
          'intro': 'Salem for history, Rockport for the harbor. Ratings and addresses are from Google listings in December 2026; confirm rates and '
                   'availability.',
          'cards': [('Our pick · 4.9 stars',
                     'The Merchant',
                     '148 Washington St, Salem. Google lists it at 4.9 stars from about 451 reviews. 978-745-8100.',
                     'https://www.themerchantsalem.com/'),
                    ('Rockport · 4.8 stars',
                     'The Cove at Rockport Hotel',
                     '1 King St, Rockport. Google lists it at 4.8 stars from about 564 reviews. 978-203-2840.',
                     'https://www.coveatrockport.com/'),
                    ('Salem · 4.8 stars',
                     'The Coach House',
                     '284 Lafayette St, Salem. Google lists it at 4.8 stars from about 370 reviews. 978-219-6788.',
                     'http://www.coachhousesalem.com/'),
                    ('Salem · 4.7 stars',
                     'The Salem Inn',
                     '7 Summer St, Salem. Google lists it at 4.7 stars from about 1,470 reviews. 978-741-0680.',
                     'http://www.saleminn.com/')]},
 'eat': {'title': 'Seafood in Salem and Gloucester.',
         'intro': 'Restaurants with the best Google ratings in Salem and Gloucester. These have the best Google ratings among restaurants with a '
                  'good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Salem · 4.8 stars',
                    'Settler',
                    '2 Lynde St, Salem. Google lists it at 4.8 stars from about 422 reviews. 978-744-2094.',
                    'https://www.settlersalem.com/'),
                   ('Seafood · 4.7 stars',
                    "Turner's Seafood at Lyceum Hall",
                    '43 Church St, Salem. Google lists it at 4.7 stars from about 5,315 reviews. 978-745-7665.',
                    'https://www.turners-seafood.com/'),
                   ('Gloucester · 4.7 stars',
                    'The Lobster of Gloucester',
                    '115 E Main St, Gloucester. Google lists it at 4.7 stars from about 646 reviews. 351-217-1198.',
                    'https://www.thelobsterofgloucester.com/'),
                   ('Gloucester · 4.6 stars',
                    'Seaport Grille',
                    '6 Rowe Sq, Gloucester. Google lists it at 4.6 stars from about 3,094 reviews. 978-282-9799.',
                    'https://seaportgrillegloucester.com/')]},
 'explore': {'title': 'A museum, a maritime park, a castle and a fishing shack.',
             'intro': 'We did not verify hours, tickets or seasonal schedules, so check before you go.',
             'items': [('Peabody Essex Museum',
                        '161 Essex St, Salem; Google lists it at 4.7 stars from about 4,616 reviews.',
                        'https://www.pem.org/',
                        'Peabody Essex Museum'),
                       ('Salem Maritime National Historical Park',
                        '160 Derby St, Salem; Google lists it at 4.6 stars from about 1,811 reviews.',
                        'http://www.nps.gov/sama/',
                        'Salem Maritime'),
                       ('Hammond Castle Museum',
                        '80 Hesperus Ave, Gloucester; Google lists it at 4.6 stars from about 3,199 reviews.',
                        'http://www.hammondcastle.org/',
                        'Hammond Castle'),
                       ('Motif #1, Rockport',
                        'A famous red fishing shack on Bradley Wharf in Rockport; Google lists it at 4.7 stars from about 711 reviews.',
                        'https://www.google.com/maps/search/?api=1&query=Motif%20%231%20Rockport%20MA',
                        'Rockport')]},
 'events': {'url': 'https://www.salem.org/',
            'button': 'See Salem events',
            'cards': [('October', 'Salem is busy', 'Salem draws large crowds in October; book lodging and plan for traffic (not verified).'),
                      ('Summer', 'Cape Ann', 'Rockport and Gloucester are popular in summer; expect traffic.'),
                      ('Year round', 'PEM', 'The Peabody Essex Museum is an indoor option in any season.')]},
 'itinerary': {'intro': 'A sample North Shore weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Salem',
                         [('Morning', 'Fly in to KBVY and drive to Salem for the Peabody Essex Museum.'),
                          ('Afternoon', 'Salem Maritime National Historical Park.'),
                          ('Evening', "Dinner at Settler or Turner's Seafood.")]),
                        ('SUNDAY',
                         'Cape Ann',
                         [('Morning', 'Drive to Gloucester for Hammond Castle.'),
                          ('Afternoon', 'Rockport, then back to Beverly before you fly home.')])]},
 'know': [('Airport', 'KBVY is towered with seasonal tower hours and voluntary night noise rules.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Boston, Plymouth and Portsmouth.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Salem, Gloucester and Rockport · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
