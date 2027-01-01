"""Generate docs/phoenix/index.html: Phoenix: Downtown, the Biltmore & Camelback (KDVT). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'phoenix',
 'name': 'Phoenix: Downtown, the Biltmore & Camelback',
 'state': 'Arizona',
 'number': 523,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KDVT',
 'nm': 1649,
 'flight_time': '~11 hr 13 <small>min</small>',
 'style': 'Car needed',
 'place': 'Phoenix, Arizona',
 'description': 'The Desert Botanical Garden, the Musical Instrument Museum, Heard Museum and Camelback Mountain from Deer Valley Airport (KDVT), on '
                'the north side of Phoenix.',
 'lede': 'Desert gardens, museums and a resort stay in the Valley of the Sun.',
 'intro': 'Deer Valley (KDVT) is a busy towered field about 15 miles north of Phoenix, with an 8,196-ft runway and a long-established FBO. It is a '
          'short drive from the Musical Instrument Museum and within a drive of Camelback Mountain, the Desert Botanical Garden and downtown. '
          'Scottsdale, Mesa and Goodyear have their own guides. This is a long flight from Myrtle Beach: the time shown is a great-circle estimate '
          'at 147 knots, about 1,649 nm. Summer afternoons here are very hot, so check density altitude and plan for early departures; that is '
          'general advice, not a forecast.',
 'pills': ['Museums', 'Outdoors', 'Dining'],
 'flight': {'title': 'A towered field with an 8,196-foot runway.',
            'intro': 'KDVT has two runways, 7R/25L at 8,196 x 100 ft and 7L/25R at 4,500 x 75 ft, at about 1,478 ft elevation. Deer Valley Tower is '
                     '118.4 and Ground 121.8, both listed 0600 to midnight, with ATIS 126.5. Cutter Aviation (623-581-1444, toll-free 800-792-0952) '
                     'is the listed FBO and describes itself as full service. We did not verify fuel prices, fees, crew cars or hours: call ahead. '
                     'If you would rather fly into the big airport, AirNav lists Cutter at Phoenix Sky Harbor (KPHX) at 602-273-1237, with a landing '
                     'fee and an overnight parking fee, and that field sits under busy Class B airspace.',
            'fbo': ['Cutter Aviation', '623-581-1444 · UNICOM 122.95', 'Toll-free 800-792-0952', 'https://www.airnav.com/airport/KDVT'],
            'notes': ['Tower hours are listed 0600 to midnight: confirm them for a late arrival.',
                      'Summer heat: check density altitude before an afternoon departure (general advice).',
                      'Brief the Phoenix Class B airspace and the published arrivals.'],
            'around_title': 'You will want a car or rideshare.',
            'around': 'AirNav lists the airport 15 miles north of Phoenix. The Musical Instrument Museum is a short drive; the downtown museums and '
                      'Camelback Mountain are farther. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Phoenix.',
          'intro': 'Central Phoenix and Camelback have the best-rated resorts; downtown is closer to the museums. Ratings and addresses are from '
                   'Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Arizona Biltmore, LXR Hotels & Resorts',
                     '2400 E Missouri Ave, Phoenix. Google lists it at 4.6 stars from about 5,674 reviews. 602-955-6600.',
                     'https://www.hilton.com/en/hotels/phxbmol-arizona-biltmore/'),
                    ('Resort · 4.7 stars',
                     'Royal Palms Resort and Spa',
                     '5200 E Camelback Rd, Phoenix. Google lists it at 4.7 stars from about 1,616 reviews. 602-283-1234.',
                     'https://www.hyatt.com/unbound-collection/en-US/phxub-royal-palms-resort-and-spa'),
                    ('Downtown · 4.4 stars',
                     'Kimpton Hotel Palomar Phoenix',
                     '2 E Jefferson St, Phoenix. Google lists it at 4.4 stars from about 2,103 reviews. 602-253-6633.',
                     'https://www.hotelpalomar-phoenix.com/'),
                    ('Downtown · 4.4 stars',
                     'Hyatt Regency Phoenix',
                     '122 N 2nd St, Phoenix. Google lists it at 4.4 stars from about 4,636 reviews. 602-252-1234.',
                     'https://www.hyatt.com/hyatt-regency/en-US/phxrp-hyatt-regency-phoenix')]},
 'eat': {'title': 'Bistros, Mexican and a steakhouse downtown.',
         'intro': 'Downtown Phoenix restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Bistro · 4.9 stars',
                    'Humble Bistro',
                    '222 E Jefferson St Suite 110. Google lists it at 4.9 stars from about 780 reviews. 480-500-9966.',
                    'https://www.humblebistro.com/'),
                   ('Mexican · 4.8 stars',
                    'Miel De Agave',
                    '705 N 1st St #110. Google lists it at 4.8 stars from about 10,792 reviews. 480-690-2872.',
                    'https://lamieldeagave.com/phoenix'),
                   ('Mexican · 4.8 stars',
                    'Centrico',
                    '101 N 1st Ave. Google lists it at 4.8 stars from about 1,293 reviews. 602-254-8226.',
                    'http://centricophx.com/'),
                   ('Restaurant · 4.7 stars',
                    'Rough Rider',
                    '1001 N Central Ave. Google lists it at 4.7 stars from about 1,023 reviews. 602-675-0439.',
                    'http://www.roughrideraz.com/')]},
 'explore': {'title': 'Gardens, instruments, a museum and a desert butte.',
             'intro': 'We did not verify hours, tickets or reservations, so check before you go.',
             'items': [('Desert Botanical Garden',
                        '1201 N Galvin Pkwy; Google lists it at 4.8 stars from about 23,850 reviews.',
                        'https://dbg.org/',
                        'Desert Botanical Garden'),
                       ('Musical Instrument Museum',
                        '4725 E Mayo Blvd; Google lists it at 4.9 stars from about 10,533 reviews.',
                        'https://mim.org/',
                        'Musical Instrument Museum'),
                       ('Heard Museum',
                        '2301 N Central Ave; Google lists it at 4.7 stars from about 5,759 reviews.',
                        'https://heard.org/',
                        'Heard Museum'),
                       ('Hole in the Rock, Papago Park',
                        '625 N Galvin Pkwy; Google lists it at 4.7 stars from about 7,614 reviews.',
                        'https://www.phoenix.gov/parks/trails/locations/papago-park',
                        'Papago Park')]},
 'events': {'url': 'https://dbg.org/',
            'button': 'See the Desert Botanical Garden',
            'cards': [('Winter and spring',
                       'Best weather',
                       'Winter and spring are the comfortable months for hiking and gardens; check what is blooming.'),
                      ('Summer', 'Very hot', 'Plan early mornings and indoor stops like the museums.'),
                      ('Fall', 'Cooling off', 'Temperatures ease in fall; not verified.')]},
 'itinerary': {'intro': 'A sample Phoenix weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Gardens and museums',
                         [('Morning', 'Fly in to KDVT and head to the Musical Instrument Museum.'),
                          ('Afternoon', 'The Desert Botanical Garden and Papago Park.'),
                          ('Evening', 'Dinner downtown at Miel De Agave.')]),
                        ('SUNDAY',
                         'Central Phoenix',
                         [('Morning', 'The Heard Museum.'),
                          ('Afternoon', 'Camelback Mountain views, then back to Deer Valley before you fly home.')])]},
 'know': [('Airport', 'KDVT is 15 miles north of Phoenix.'),
          ('Tower', 'Listed 0600 to midnight.'),
          ('Car', 'Car or rideshare needed.'),
          ('Other guides', 'See Scottsdale, Tempe/Mesa/Chandler and the West Valley.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Gardens, museums and a resort stay · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
