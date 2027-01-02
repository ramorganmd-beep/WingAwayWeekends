"""Generate docs/coral-gables-coconut-grove/index.html: Coral Gables, Coconut Grove & Key Biscayne: Gardens, Villas & Everglades (KTMB). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'coral-gables-coconut-grove',
 'name': 'Coral Gables, Coconut Grove & Key Biscayne: Gardens, Villas & Everglades',
 'state': 'Florida',
 'number': 536,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KTMB',
 'nm': 489,
 'flight_time': '~3 hr 20 <small>min</small>',
 'style': 'Car needed',
 'place': 'Coral Gables, Florida',
 'description': 'The Biltmore and Venetian Pool, Fairchild Tropical Botanic Garden, Vizcaya and Cape Florida from Miami Executive Airport (KTMB), 13 '
                'miles southwest of Miami.',
 'lede': 'Gardens, a historic villa and the Everglades, south of the city.',
 'intro': 'Miami Executive (KTMB) is a towered field with three runways and four FBOs, about 13 miles southwest of Miami by AirNav. It sits on the '
          'south side, so Coral Gables, Coconut Grove, Fairchild Tropical Botanic Garden and the edge of the Everglades are the natural weekend. The '
          'time shown is a great-circle estimate at 147 knots, about 489 nm.',
 'pills': ['Gardens', 'History', 'Outdoors'],
 'flight': {'title': 'A towered field with a busy training schedule.',
            'intro': 'KTMB has runways 9R/27L (6,000 x 150 ft), 9L/27R (5,003 x 150 ft) and 13/31 (4,001 x 150 ft) at about 10 ft elevation. Miami '
                     'Executive Tower is 118.9 and Ground 121.7, both listed 0700-2300, with ATIS 124.0 and Miami Approach 125.5. AirNav lists '
                     'Reliance Aviation Miami (305-233-0310, hours 6am-9pm), International Flight Center (305-238-8122), Air Sal International '
                     'Flight Center North (305-251-1982) and Signature Aviation (305-871-3105). AirNav lists a noise-sensitive airport with flight '
                     'training limited at certain hours and a noise abatement procedure (no turns below 1,000 feet; call 305-869-1700). We did not '
                     'verify fees, crew cars or hours: call ahead.',
            'fbos': [['Reliance Aviation Miami', 'Listed on AirNav', '305-233-0310', 'https://www.airnav.com/airport/KTMB'],
                     ['Signature Aviation', 'Listed on AirNav', '305-871-3105', 'https://www.airnav.com/airport/KTMB'],
                     ['International Flight Center', 'Listed on AirNav', '305-238-8122', 'https://www.airnav.com/airport/KTMB'],
                     ['Air Sal International Flight Center North', 'Listed on AirNav', '305-251-1982', 'https://www.airnav.com/airport/KTMB']],
            'notes': ['Tower and ground are listed 0700-2300: confirm hours for a late arrival.',
                      'Noise: AirNav lists a noise abatement procedure (no turns below 1,000 feet) and limits on flight training.',
                      'The airport sits under Miami Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists Miami Executive 13 miles southwest of Miami. Coral Gables and Coconut Grove are a drive or rideshare away, and '
                      'traffic can be heavy. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in the Gables and the Grove.',
          'intro': 'A historic resort, a boutique hotel in Coconut Grove and a modern hotel in the Gables. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Loews Coral Gables Hotel',
                     '2950 Coconut Grove Dr, Coral Gables. Google lists it at 4.6 stars from about 825 reviews. 786-772-7600.',
                     'https://www.loewshotels.com/coral-gables'),
                    ('Coconut Grove · 4.6 stars',
                     'Mayfair House Hotel & Garden',
                     '3000 Florida Ave, Coconut Grove. Google lists it at 4.6 stars from about 2,075 reviews. 305-441-0000.',
                     'https://www.mayfairhousemiami.com/'),
                    ('Coconut Grove · 4.6 stars',
                     'Mr. C Miami Coconut Grove',
                     '2988 McFarlane Rd, Coconut Grove. Google lists it at 4.6 stars from about 629 reviews. 305-800-6672.',
                     'https://www.mrchotels.com/hotels/coconut-grove'),
                    ('Historic · 4.5 stars',
                     'Biltmore Hotel Miami Coral Gables',
                     '1200 Anastasia Ave, Coral Gables. Google lists it at 4.5 stars from about 2,863 reviews. 855-969-3080.',
                     'https://www.biltmorehotel.com/')]},
 'eat': {'title': 'Miracle Mile and Coconut Grove.',
         'intro': 'Restaurants with the best Google ratings in Coral Gables and Coconut Grove. These have the best Google ratings among restaurants '
                  'with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Coral Gables · 4.9 stars',
                    'Bulla Gastrobar',
                    '2500 Ponce de Leon Blvd, Coral Gables. Google lists it at 4.9 stars from about 16,141 reviews. 786-810-6215.',
                    'https://bullagastrobar.com/locations/coral-gables/'),
                   ('Coral Gables · 4.9 stars',
                    'CVI.CHE 105',
                    '111 Palermo Ave, Coral Gables. Google lists it at 4.9 stars from about 7,996 reviews. 786-527-3939.',
                    'https://www.ceviche105.com/'),
                   ('Coconut Grove · 4.9 stars',
                    'Bayshore Club Bar & Grill',
                    '3391 Pan American Dr, Miami. Google lists it at 4.9 stars from about 11,311 reviews. 305-209-1200.',
                    'https://www.bayshoreclubmiami.com/'),
                   ('Coconut Grove · 4.9 stars',
                    'Da Angelino',
                    '3015 Grand Ave, Coconut Grove. Google lists it at 4.9 stars from about 1,227 reviews. 786-981-5001.',
                    'https://www.daangelino.com/')]},
 'explore': {'title': 'A villa, a botanic garden and the Everglades.',
             'intro': 'We did not verify hours, tickets or tour schedules, so check before you go.',
             'items': [('Fairchild Tropical Botanic Garden',
                        '10901 Old Cutler Rd; Google lists it at 4.8 stars from about 5,313 reviews.',
                        'https://fairchildgarden.org/',
                        'Fairchild Garden'),
                       ('Vizcaya Museum & Gardens',
                        '3251 S Miami Ave; Google lists it at 4.7 stars from about 16,700 reviews.',
                        'https://vizcaya.org/',
                        'Vizcaya'),
                       ('Bill Baggs Cape Florida State Park',
                        '1200 Crandon Blvd, Key Biscayne; Google lists it at 4.7 stars from about 13,134 reviews.',
                        'https://www.floridastateparks.org/parks-and-trails/bill-baggs-cape-florida-state-park',
                        'Bill Baggs Cape Florida'),
                       ('Everglades National Park',
                        'The Ernest F. Coe Visitor Center is near Homestead; Google lists the park at 4.6 stars from about 13,608 reviews.',
                        'https://www.nps.gov/ever/index.htm',
                        'Everglades National Park')]},
 'events': {'url': 'https://www.miamiandbeaches.com/',
            'button': 'See Miami events',
            'cards': [('Winter', 'Peak season', 'Winter is the dry, busy season for the gardens and the Everglades (not verified).'),
                      ('Summer', 'Hot and humid', 'Expect afternoon storms; go early (not verified).'),
                      ('Year round', 'Gardens', 'Fairchild and Vizcaya are good in any season.')]},
 'itinerary': {'intro': 'A sample Coral Gables and Coconut Grove weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The Gables',
                         [('Morning', 'Fly in to KTMB and head to Fairchild Tropical Botanic Garden.'),
                          ('Afternoon', 'Miracle Mile and the Biltmore in Coral Gables.'),
                          ('Evening', 'Dinner in Coconut Grove.')]),
                        ('SUNDAY',
                         'Key Biscayne and the Bay',
                         [('Morning', 'Vizcaya.'), ('Afternoon', 'Bill Baggs Cape Florida, then back to KTMB before you fly home.')])]},
 'know': [('Airport', 'KTMB is towered (listed 0700-2300) with voluntary noise abatement.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Miami & South Beach, Fort Lauderdale and the Keys.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Gardens, villas and the Everglades · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
