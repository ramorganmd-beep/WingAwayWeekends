"""Generate docs/miami/index.html: Miami & South Beach: Art Deco, Wynwood & Little Havana (KOPF). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'miami',
 'name': 'Miami & South Beach: Art Deco, Wynwood & Little Havana',
 'state': 'Florida',
 'number': 535,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KOPF',
 'nm': 472,
 'flight_time': '~3 hr 13 <small>min</small>',
 'style': 'Car needed',
 'place': 'Miami, Florida',
 'description': 'South Beach, Wynwood, Little Havana and Brickell from Opa-locka Executive Airport (KOPF), a towered field 10 miles north of Miami '
                'with an 8,002-foot runway.',
 'lede': 'Art Deco, street art and Cuban food, from a big field north of the city.',
 'intro': 'Opa-locka Executive (KOPF) is a busy towered field with three runways (the longest is 8,002 feet) and three FBOs, about 10 miles north of '
          'Miami by AirNav. South Beach, Wynwood and Little Havana are a short drive or rideshare from the airport, and the city is best with a car. '
          'The time shown is a great-circle estimate at 147 knots, about 472 nm.',
 'pills': ['Beach', 'Art', 'Dining'],
 'flight': {'title': 'A towered field with three runways and three FBOs.',
            'intro': 'KOPF has runways 9L/27R (8,002 x 150 ft), 12/30 (6,800 x 150 ft) and 9R/27L (4,309 x 100 ft) at about 8 ft elevation. '
                     'Opa-locka Tower is 134.675 and Ground 120.025, both listed 0700-2300, with ATIS 125.9 and Miami Approach 128.6. Atlantic '
                     'Aviation (305-455-2295), the JHSF Private Aviation Terminal (305-677-3696) and Signature Aviation (305-687-8410) are the '
                     'listed FBOs. AirNav lists a noise-sensitive airport, with Runway 9L/27R closed daily from 0400 to 1200Z except with 60 minutes '
                     'prior permission (305-869-1660). We did not verify fees, crew cars or hours: call ahead.',
            'fbos': [['Atlantic Aviation', 'Listed on AirNav', '305-455-2295', 'https://www.airnav.com/airport/KOPF'],
                     ['JHSF Private Aviation Terminal', 'Listed on AirNav', '305-677-3696', 'https://www.airnav.com/airport/KOPF'],
                     ['Signature Aviation', 'Listed on AirNav', '305-687-8410', 'https://www.airnav.com/airport/KOPF']],
            'notes': ['Tower and ground are listed 0700-2300: confirm hours for a late arrival.',
                      'Runway 9L/27R is closed daily 0400-1200Z except with 60 minutes prior permission, and AirNav lists the airport as noise '
                      'sensitive.',
                      'The airport sits under Miami Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists Opa-locka 10 miles north of Miami. South Beach, Wynwood and Little Havana are a drive or rideshare away, and '
                      'traffic can be heavy. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Miami.',
          'intro': 'South Beach for the beach and Art Deco, Brickell for the downtown skyline. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 5.0 stars',
                     'The Clifton',
                     '1343 Collins Ave, Miami Beach. Google lists it at 5.0 stars from about 428 reviews. 786-371-9222.',
                     'https://www.cliftonmiamibeach.com/'),
                    ('South Beach · 4.7 stars',
                     'The Savoy Hotel & Beach Club',
                     '425 Ocean Dr, Miami Beach. Google lists it at 4.7 stars from about 2,260 reviews. 305-532-0200.',
                     'https://www.savoy-miami.com/'),
                    ('South Beach · 4.6 stars',
                     'The Betsy Hotel',
                     '1440 Ocean Dr, Miami Beach. Google lists it at 4.6 stars from about 2,432 reviews. 866-792-3879.',
                     'https://www.thebetsyhotel.com/'),
                    ('Brickell · 4.7 stars',
                     'Four Seasons Hotel Miami',
                     '1435 Brickell Ave, Miami. Google lists it at 4.7 stars from about 2,869 reviews. 305-358-3535.',
                     'https://www.fourseasons.com/miami/')]},
 'eat': {'title': 'Cuban, Italian and Wynwood.',
         'intro': 'Restaurants with the best Google ratings in South Beach, Wynwood and Little Havana. These have the best Google ratings among '
                  'restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Little Havana · 4.9 stars',
                    "Sala'o Cuban Restaurant & Bar",
                    '1642 SW 8th St, Miami. Google lists it at 4.9 stars from about 15,717 reviews. 305-642-8989.',
                    'https://salaorestaurant.com/'),
                   ('South Beach · 4.9 stars',
                    'Osteria Positano',
                    '1200 Collins Ave, Miami Beach. Google lists it at 4.9 stars from about 11,952 reviews. 786-278-3401.',
                    'https://osteriapositano.com/'),
                   ('Wynwood · 4.9 stars',
                    'Manta Wynwood',
                    '102 NW 25th St, Miami. Google lists it at 4.9 stars from about 9,546 reviews. 786-932-4678.',
                    'https://mantaflorida.com/'),
                   ('Wynwood · 4.9 stars',
                    'Ossobuco Miami',
                    '62 NW 27th St, Miami. Google lists it at 4.9 stars from about 6,077 reviews. 786-833-9971.',
                    'https://ossobuco.miami/')]},
 'explore': {'title': 'Street art, a villa and the beach walk.',
             'intro': 'We did not verify hours, tickets or timed-entry rules, so check before you go.',
             'items': [('Wynwood Walls',
                        '2516 NW 2nd Ave; Google lists it at 4.7 stars from about 50,178 reviews.',
                        'https://thewynwoodwalls.com/',
                        'Wynwood Walls'),
                       ('Vizcaya Museum & Gardens',
                        '3251 S Miami Ave; Google lists it at 4.7 stars from about 16,700 reviews.',
                        'https://vizcaya.org/',
                        'Vizcaya'),
                       ('Lincoln Road',
                        'A pedestrian shopping street in South Beach; Google lists it at 4.6 stars from about 3,517 reviews.',
                        'https://lincolnroad.com/',
                        'Lincoln Road'),
                       ('Pérez Art Museum Miami',
                        '1103 Biscayne Blvd; Google lists it at 4.5 stars from about 8,101 reviews.',
                        'https://www.pamm.org/en/',
                        'Pérez Art Museum')]},
 'events': {'url': 'https://www.miamiandbeaches.com/',
            'button': 'See Miami events',
            'cards': [('Winter', 'Peak season', 'Winter is busy and warm; book hotels early (not verified).'),
                      ('Summer', 'Hot and humid', 'Expect afternoon storms; plan flights for the morning (not verified).'),
                      ('Year round', 'Art and food', 'Wynwood and Little Havana are good in any season.')]},
 'itinerary': {'intro': 'A sample Miami weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Art and Cuban food',
                         [('Morning', 'Fly in to KOPF and head to Wynwood Walls.'),
                          ('Afternoon', 'Little Havana on SW 8th Street.'),
                          ('Evening', "Dinner at Sala'o or in Wynwood.")]),
                        ('SUNDAY',
                         'South Beach',
                         [('Morning', 'Breakfast and a walk along Lincoln Road.'),
                          ('Afternoon', 'The beach or Vizcaya, then back to Opa-locka before you fly home.')])]},
 'know': [('Airport', 'KOPF is towered (listed 0700-2300); Runway 9L/27R is closed overnight except by permission.'),
          ('Car', 'Car or rideshare; traffic is heavy.'),
          ('Other guides', 'See Coral Gables & Coconut Grove, Fort Lauderdale, Palm Beach and the Keys.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Art Deco, Wynwood and Little Havana · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
