"""Generate docs/sarasota-siesta-key/index.html: Sarasota & Siesta Key: Ringling, St. Armands & the Beaches (KSRQ). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'sarasota-siesta-key',
 'name': 'Sarasota & Siesta Key: Ringling, St. Armands & the Beaches',
 'state': 'Florida',
 'number': 545,
 'reviewed': None,
 'researched': 'January 2, 2027',
 'airport': 'KSRQ',
 'nm': 421,
 'flight_time': '~2 hr 52 <small>min</small>',
 'style': 'Car needed',
 'place': 'Sarasota, Florida',
 'description': 'The Ringling Museum, St. Armands Circle, Selby Gardens and Siesta Key Beach from Sarasota Bradenton International Airport (KSRQ), a '
                'towered field about 3 miles north of downtown Sarasota.',
 'lede': "Art, gardens and one of Florida's best-known beaches.",
 'intro': 'Sarasota Bradenton International Airport (KSRQ) is a towered field with a 9,500-foot runway and three FBOs, about 3 miles north of the '
          'central business district of Sarasota per AirNav. Venice Municipal (KVNC) is a quieter alternative to the south. The time shown is a '
          'great-circle estimate at 147 knots, about 421 nm.',
 'pills': ['Art', 'Beaches', 'Gardens'],
 'flight': {'title': 'A towered field with a long runway.',
            'intro': 'KSRQ has runways 14/32 (9,500 x 150 ft) and 4/22 (5,006 x 150 ft) at about 30 ft elevation. Sarasota Tower is 120.1 and Ground '
                     'is 121.9, both listed 0600-midnight, with ATIS 124.375. Three FBOs are listed: Sheltair (941-274-5100), Atlantic Aviation '
                     'South (941-358-9600) and Ascension FBO (941-355-2902). The airport sits under Tampa Class B airspace; Tampa Approach '
                     'frequencies are on AirNav. We did not verify fees, crew cars or hours: call ahead.',
            'fbo': ['Sheltair', 'Listed on AirNav', '941-274-5100', 'https://www.airnav.com/airport/KSRQ'],
            'fbos': [['Sheltair', 'Listed on AirNav', '941-274-5100', 'https://www.airnav.com/airport/KSRQ'],
                     ['Atlantic Aviation South', 'Listed on AirNav', '941-358-9600', 'https://www.airnav.com/airport/KSRQ'],
                     ['Ascension FBO', 'Listed on AirNav', '941-355-2902', 'https://www.airnav.com/airport/KSRQ']],
            'notes': ['Tower and ground are listed 0600-midnight: confirm hours for a late arrival.',
                      'AirNav lists three FBOs; compare ramp fees and services when you call.',
                      'Runway 14/32 is 9,500 ft, so performance is rarely an issue.',
                      'The airport sits under Tampa Class B airspace; brief the arrival.'],
            'around_title': 'Car or rideshare.',
            'around': 'Downtown Sarasota and St. Armands Circle are a short drive from the airport, and Siesta Key is a bit farther south and west. '
                      'We did not verify courtesy cars or rental desks, so ask your FBO.'},
 'stay': {'title': 'Where to stay near the beaches and downtown.',
          'intro': 'Siesta Key for the beach, St. Armands for the shops, downtown Sarasota for the arts. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 5.0 stars',
                     'The Inn on Siesta Key',
                     '515 Beach Rd, Sarasota. Google lists it at 5.0 stars from about 422 reviews. 941-899-3001.',
                     'http://www.innonsiestakey.com/'),
                    ('St. Armands · 4.8 stars',
                     'Cirque St. Armands Beachside',
                     '233 Benjamin Franklin Dr, Sarasota. Google lists it at 4.8 stars from about 523 reviews. 941-388-5555.',
                     'https://www.opalcollection.com/cirque-st-armands'),
                    ('Siesta Key · 4.8 stars',
                     'Sea Spray Resort',
                     '574 Canal Rd, Siesta Key. Google lists it at 4.8 stars from about 252 reviews. 941-504-3927.',
                     'http://www.theseasprayresort.com/'),
                    ('Downtown · 4.8 stars',
                     'Burns Square Hotel',
                     '531 S Pineapple Ave, Sarasota. Google lists it at 4.8 stars from about 136 reviews. 941-888-4884.',
                     'https://burnssquare.com/')]},
 'eat': {'title': 'Downtown Sarasota and St. Armands dining.',
         'intro': 'Restaurants with the best Google ratings around downtown, St. Armands and the islands. These have the best Google ratings among '
                  'restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Downtown · 5.0 stars',
                    'Le Mans Kitchen',
                    '707 S Washington Blvd, Sarasota. Google lists it at 5.0 stars from about 1,024 reviews. 941-366-3673.',
                    'https://lemanskitchen.com/'),
                   ('St. Armands · 4.9 stars',
                    'Nonno Umberto',
                    '22 S Boulevard of the Presidents, Sarasota. Google lists it at 4.9 stars from about 914 reviews. 941-556-9353.',
                    'http://nonnoumbertorestaurant.com/'),
                   ('Downtown · 4.8 stars',
                    'Beso',
                    '30 S Lemon Ave, Sarasota. Google lists it at 4.8 stars from about 943 reviews. 941-279-2999.',
                    'http://www.besosrq.com/'),
                   ('South Sarasota · 4.8 stars',
                    "Libby's American Restaurant",
                    '1917 S Osprey Ave, Sarasota. Google lists it at 4.8 stars from about 6,031 reviews. 941-236-5826.',
                    'https://www.eatatlibbys.com/')]},
 'explore': {'title': 'A circus-king mansion, gardens and a beach.',
             'intro': 'We did not verify hours, tickets or seasonal schedules, so check before you go.',
             'items': [('The John and Mable Ringling Museum of Art',
                        '5401 Bay Shore Rd; Google lists it at 4.8 stars from about 10,137 reviews.',
                        'https://www.ringling.org/museum-art',
                        'Ringling Museum'),
                       ('Marie Selby Botanical Gardens',
                        '1534 Mound St; Google lists it at 4.7 stars from about 6,641 reviews.',
                        'https://www.selby.org/',
                        'Selby Gardens'),
                       ('Siesta Beach',
                        '948 Beach Rd, Siesta Key; Google lists it at 4.8 stars from about 28,060 reviews.',
                        'https://www.scgov.net/Home/Components/FacilityDirectory/FacilityDirectory/521/',
                        'Siesta Beach'),
                       ('Mote Marine Laboratory & Aquarium',
                        '1600 Ken Thompson Pkwy; Google lists it at 4.7 stars from about 9,927 reviews.',
                        'https://mote.org/',
                        'Mote Aquarium')]},
 'events': {'url': 'https://www.visitsarasota.com/',
            'button': 'See Sarasota events',
            'cards': [('Winter and spring', 'Comfortable', 'Dry, mild weather is the popular season on the Gulf Coast (not verified).'),
                      ('Summer', 'Hot and humid', 'Afternoon thunderstorms are common; plan flights for the morning (not verified).'),
                      ('Hurricane season', 'June to November', 'Check the forecast and keep the weekend flexible.')]},
 'itinerary': {'intro': 'A sample Sarasota weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Art and gardens',
                         [('Morning', 'Fly in to KSRQ and head to the Ringling Museum.'),
                          ('Afternoon', 'Selby Gardens downtown, then lunch.'),
                          ('Evening', 'St. Armands Circle and dinner.')]),
                        ('SUNDAY',
                         'The beach',
                         [('Morning', 'Siesta Beach.'), ('Afternoon', 'Mote Aquarium, then back to KSRQ before you fly home.')])]},
 'know': [('Airport', 'KSRQ is towered (listed 0600-midnight) with a 9,500-ft runway and three FBOs.'),
          ('Car', 'Car or rideshare.'),
          ('Other guides', 'See Tampa, St. Petersburg, Clearwater Beach & Tarpon Springs and Naples.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Art, gardens and Siesta Key · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
