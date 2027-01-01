"""Generate docs/clear-lake-kemah/index.html: Clear Lake, NASA & Kemah (KEFD). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'clear-lake-kemah',
 'name': 'Clear Lake, NASA & Kemah',
 'state': 'Texas',
 'number': 516,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KEFD',
 'nm': 864,
 'flight_time': '~5 hr 53 <small>min</small>',
 'style': 'Car needed',
 'place': 'Clear Lake, Texas',
 'description': 'NASA, Clear Lake and Kemah from Ellington (KEFD): Space Center Houston, the Kemah Boardwalk, Armand Bayou and the San Jacinto '
                'Battleground.',
 'lede': 'Space Center Houston and the Kemah Boardwalk, southeast of the city.',
 'intro': 'Ellington Airport (KEFD) is listed by AirNav 15 miles southeast of Houston, near Clear Lake, NASA and Kemah. It has a 9,001-ft runway and '
          'a tower, and AirNav lists Air National Guard frequencies, so expect some military traffic. It is a good fit for Space Center Houston, the '
          'Kemah Boardwalk and Armand Bayou. For the Museum District and downtown use Sugar Land (KSGR, main Houston guide); for Galveston see our '
          'Galveston guide.',
 'pills': ['Family', 'History', 'Dining'],
 'flight': {'title': 'A big towered field shared with the military.',
            'intro': 'KEFD has three runways: 17R/35L at 9,001 x 150 ft, 4/22 at 8,001 x 150 ft and 17L/35R at 4,609 x 75 ft, at about 33 ft '
                     'elevation. Ellington Tower is 126.05 and Ground 121.6, with ATIS 135.575 and UNICOM 122.95. AirNav lists noise-sensitive areas '
                     'south and east of the field and a remark requiring prior permission for unscheduled air carrier operations. Signature Aviation '
                     'is the listed FBO, and an On the Fly self-fueling station is listed. We did not verify fuel prices, fees, crew cars or hours: '
                     'call ahead.',
            'fbo': ['Signature Aviation',
                    '281-484-6551 · UNICOM 122.95',
                    'Also listed: On the Fly Self-Fueling Station 713-847-4234',
                    'https://www.airnav.com/airport/KEFD'],
            'notes': ['Read the noise-sensitive areas note before you launch: AirNav lists areas south and east of the field.',
                      'The field sits under the Houston Class B: brief the airspace.',
                      'For the Museum District and downtown use KSGR (main Houston guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 15 miles southeast of Houston. Space Center Houston and Kemah are short drives; we did not verify '
                      'courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Clear Lake.',
          'intro': 'Most of these are in Webster and Seabrook, near NASA. Ratings and addresses are from Google listings in December 2026; confirm '
                   'rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Staybridge Suites Houston-NASA/Clear Lake',
                     '501 W Texas Ave, Webster. Google lists it at 4.7 stars from about 941 reviews. 281-338-0900.',
                     'https://www.ihg.com/staybridge/hotels/us/en/webster/wstsb/hoteldetail'),
                    ('Hotel · 4.6 stars',
                     'stayAPT Suites Houston-NASA/Clear Lake',
                     '1566 Live Oak St, Webster. Google lists it at 4.6 stars from about 219 reviews. 281-971-1145.',
                     'https://www.stayapt.com/hotels/stayapt-suites-houston-nasa-clear-lake/'),
                    ('Hotel · 4.5 stars',
                     'Quality Inn & Suites Seabrook-NASA-Kemah',
                     '2720 E NASA Pkwy, Seabrook. Google lists it at 4.5 stars from about 1,084 reviews. 281-694-4004.',
                     'https://www.choicehotels.com/texas/seabrook/quality-inn-hotels/txe29'),
                    ('Waterfront · 4.4 stars',
                     'Boardwalk Inn',
                     '8 Kemah Water Front, Kemah. Google lists it at 4.4 stars from about 1,109 reviews. 281-334-9880.',
                     'https://www.kemahboardwalkinn.com/')]},
 'eat': {'title': 'Seafood on the water and local favorites.',
         'intro': 'Clear Lake and Kemah restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Rosewater Clear Lake',
                    '1606 Clear Lake City Blvd. Google lists it at 4.8 stars from about 756 reviews. 713-922-6589.',
                    'https://www.rosewaterclearlake.com/'),
                   ('Brazilian · 4.7 stars',
                    'Avenida Brazil',
                    '201 W Bay Area Blvd, Webster. Google lists it at 4.7 stars from about 2,337 reviews. 281-557-9999.',
                    'http://www.avebrazil.com/'),
                   ('Restaurant · 4.7 stars',
                    'Frenchies',
                    '1041 E NASA Pkwy. Google lists it at 4.7 stars from about 2,030 reviews. 281-486-7144.',
                    'https://frenchiesrestaurants.shop/'),
                   ('Seafood · 4.6 stars',
                    "Joe Lee's Seafood Kitchen",
                    '1108 Marina Bay Dr, Kemah. Google lists it at 4.6 stars from about 1,626 reviews. 281-535-0148.',
                    'https://www.joelees.com/')]},
 'explore': {'title': 'Space, a boardwalk and a battlefield.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Space Center Houston',
                        "1601 E NASA Pkwy, NASA's visitor center; Google lists it at 4.6 stars from about 55,472 reviews.",
                        'https://www.spacecenter.org/',
                        'Space Center Houston'),
                       ('Kemah Boardwalk',
                        '215 Kipp Ave, a waterfront with rides, restaurants and shops; Google lists it at 4.5 stars from about 40,806 reviews.',
                        'http://www.kemahboardwalk.com/',
                        'Kemah Boardwalk'),
                       ('Armand Bayou Nature Center',
                        '8500 Bay Area Blvd, Pasadena; Google lists it at 4.7 stars from about 1,515 reviews. Check the hours.',
                        'http://www.abnc.org/',
                        'Armand Bayou Nature Center'),
                       ('San Jacinto Battleground State Historic Site',
                        '3523 Independence Pkwy, La Porte, the site of the 1836 battle; Google lists it at 4.7 stars from about 6,354 reviews.',
                        'https://thc.texas.gov/historic-sites/san-jacinto-battleground',
                        'San Jacinto Battleground')]},
 'events': {'url': 'https://www.spacecenter.org/',
            'button': 'See Space Center Houston',
            'cards': [('Year round', 'Space Center Houston', 'An indoor attraction that works in any weather.'),
                      ('Spring and fall', 'Kemah and the bayou', 'The most comfortable seasons for the boardwalk and Armand Bayou.'),
                      ('Summer', 'Heat and humidity', 'Go early and plan indoor stops in the afternoon.')]},
 'itinerary': {'intro': 'A sample Clear Lake weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'NASA',
                         [('Morning', 'Fly in to KEFD and take a car to Space Center Houston.'),
                          ('Afternoon', 'Explore the center.'),
                          ('Evening', 'Dinner at Rosewater or Avenida Brazil.')]),
                        ('SUNDAY',
                         'Kemah',
                         [('Morning', 'Armand Bayou Nature Center or San Jacinto Battleground.'),
                          ('Afternoon', 'Lunch at the Kemah Boardwalk before you fly home.')])]},
 'know': [('Airport', 'KEFD is listed 15 miles southeast of Houston.'),
          ('Noise', 'Check the noise-sensitive areas note.'),
          ('Car', 'Car needed.'),
          ('Other guide', 'For the Museum District see the main Houston guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · NASA and the Kemah Boardwalk · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
