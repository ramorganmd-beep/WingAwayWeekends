"""Generate docs/houston/index.html: Houston: Downtown & Museum District (KSGR). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'houston',
 'name': 'Houston: Downtown & Museum District',
 'state': 'Texas',
 'number': 515,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KSGR',
 'nm': 888,
 'flight_time': '~6 hr 2 <small>min</small>',
 'style': 'Car needed',
 'place': 'Houston, Texas',
 'description': 'Houston from Sugar Land Regional (KSGR): the Museum District, Hermann Park, Buffalo Bayou, Montrose restaurants and the Galleria, '
                'plus which airport to use for NASA and The Woodlands.',
 'lede': 'Fly into Sugar Land and skip the airline airports.',
 'intro': "Houston has two big airline airports, William P. Hobby (KHOU) and George Bush Intercontinental. We don't cover them; Hobby does have "
          'several FBOs, but the fields below are easier for a private pilot. Sugar Land Regional (KSGR) is about 17 miles southwest of Houston with '
          'an 8,000-ft runway and a tower, a good base for the Museum District, Montrose and the Galleria. For NASA, Clear Lake and Kemah use '
          'Ellington (KEFD); for The Woodlands and Conroe use Conroe-North Houston Regional (KCXO). Hooks (KDWH) on the north side is another '
          'option.',
 'pills': ['Museums', 'Parks', 'Dining'],
 'flight': {'title': 'A towered field with an 8,000-foot runway.',
            'intro': 'Sugar Land Regional (KSGR) has an 8,000 x 100 ft runway (17/35) at about 81 ft elevation. Sugar Land Tower is 118.65 and '
                     'Ground 121.4, both listed 0600-2200 on AirNav, with ATIS 118.125 and clearance delivery 119.25 (121.4 when the tower is '
                     'closed). AirNav lists a ramp fee for civil aircraft, waived with a fuel purchase, and a noise abatement procedure: read it '
                     'before you launch. The FBO listed is GlobalSelect. We did not verify fuel prices, crew cars or hours: call ahead.',
            'fbo': ['GlobalSelect', '281-275-2400 · UNICOM 122.95', 'Toll-free 866-435-9747', 'https://www.airnav.com/airport/KSGR'],
            'notes': ['Which airport? The Museum District, Hermann Park, Montrose, downtown and the Galleria: KSGR. NASA, Clear Lake and Kemah: KEFD '
                      '(Clear Lake, NASA & Kemah guide). The Woodlands and Conroe: KCXO (The Woodlands & Conroe guide). Galveston: see our Galveston '
                      'guide.',
                      'Houston Class B is close: brief the airspace and the tower procedures before you launch.',
                      'The tower is listed 0600-2200: confirm hours and the CTAF procedures for night arrivals.'],
            'around_title': 'Plan on a car or rideshare.',
            'around': 'AirNav lists the airport 17 miles southwest of Houston. The Museum District and Galleria are a drive up US-59; METRORail is '
                      'also an option for some trips, but we did not verify a station close to the airport. Ask the FBO about a courtesy car or a '
                      'rental.'},
 'stay': {'title': 'Where to stay in Houston.',
          'intro': 'The Galleria area is closest to Sugar Land; the Museum District and downtown are further in. Ratings and addresses are from '
                   'Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'The Post Oak Hotel at Uptown Houston',
                     '1600 W Loop S, near the Galleria. Google lists it at 4.7 stars from about 2,581 reviews. 844-386-1600.',
                     'https://www.thepostoakhotel.com/'),
                    ('Luxury · 4.6 stars',
                     'Four Seasons Hotel Houston',
                     '1300 Lamar St, Downtown. Google lists it at 4.6 stars from about 2,537 reviews. 713-650-1300.',
                     'https://www.fourseasons.com/houston/'),
                    ('Hotel · 4.6 stars',
                     'The Houstonian Hotel, Club & Spa',
                     '111 N Post Oak Ln. Google lists it at 4.6 stars from about 2,140 reviews. 713-680-2626.',
                     'https://www.houstonian.com/'),
                    ('Boutique · 4.5 stars',
                     'Hotel ZaZa Houston Museum District',
                     '5701 Main St, by Hermann Park. Google lists it at 4.5 stars from about 3,201 reviews. 713-526-1991.',
                     'https://www.hotelzaza.com/houston-museum-district')]},
 'eat': {'title': 'Midtown and Montrose favorites.',
         'intro': 'Midtown, Montrose and downtown restaurants with the best Google ratings. These have the best Google ratings among restaurants '
                  'with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Lost & Found',
                    '160 W Gray St. Google lists it at 4.8 stars from about 18,880 reviews. 832-649-3046.',
                    'https://www.lostandfoundmidtown.com/'),
                   ('Restaurant · 4.8 stars',
                    'Confessions',
                    '3200 Kirby Dr Unit 2A (second floor). Google lists it at 4.8 stars from about 10,164 reviews. 281-849-7985.',
                    'https://www.confessionstx.com/'),
                   ('Seafood · 4.8 stars',
                    'La Fisheria',
                    '213 Milam St. Google lists it at 4.8 stars from about 5,134 reviews. 713-802-1712.',
                    'http://www.lafisheriahtx.com/'),
                   ('Restaurant · 4.8 stars',
                    'Hudson House',
                    '1964 W Gray St. Google lists it at 4.8 stars from about 2,893 reviews. 832-648-3210.',
                    'https://www.hudsonhouse.com/')]},
 'explore': {'title': 'Museums, a big park and a bayou trail.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('The Museum of Fine Arts, Houston',
                        '1001 Bissonnet St; Google lists it at 4.8 stars from about 12,407 reviews.',
                        'https://www.mfah.org/',
                        'MFAH'),
                       ('Houston Museum of Natural Science',
                        '5555 Hermann Park Dr; Google lists it at 4.8 stars from about 31,699 reviews.',
                        'https://www.hmns.org/',
                        'Houston Museum of Natural Science'),
                       ('Hermann Park',
                        '6100 Hermann Park Dr, next to the museums and the zoo; Google lists it at 4.7 stars from about 30,603 reviews.',
                        'https://www.hermannpark.org/',
                        'Hermann Park'),
                       ('Buffalo Bayou Park',
                        '105 Sabine St, a long park with trails along the bayou; Google lists it at 4.7 stars from about 6,552 reviews.',
                        'https://buffalobayou.org/',
                        'Buffalo Bayou Park')]},
 'events': {'url': 'https://www.hmns.org/',
            'button': 'See the Museum of Natural Science',
            'cards': [('Spring and fall', 'Parks', 'The most comfortable seasons for Hermann Park and Buffalo Bayou.'),
                      ('Summer', 'Heat and humidity', 'Plan the museums for the afternoon.'),
                      ('Year round', 'Museums', 'The Museum District works in any weather.')]},
 'itinerary': {'intro': 'A sample Houston weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Museum District',
                         [('Morning', 'Fly in to KSGR and take a car or rideshare to the Museum District.'),
                          ('Afternoon', 'MFAH or the Museum of Natural Science, then Hermann Park.'),
                          ('Evening', 'Dinner in Montrose at Confessions or Hudson House.')]),
                        ('SUNDAY',
                         'Bayou and downtown',
                         [('Morning', 'Walk Buffalo Bayou Park.'), ('Afternoon', 'Lunch downtown at La Fisheria before you fly home.')])]},
 'know': [('Airport', 'KSGR is about 17 miles southwest of Houston.'),
          ('Airspace', 'Houston Class B: brief it.'),
          ('Car', 'Car or rideshare needed.'),
          ('Season', 'Spring and fall are the most comfortable.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Museums and the metro airports · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
