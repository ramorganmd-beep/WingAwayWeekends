"""Generate docs/santa-monica-westside/index.html: Santa Monica, Venice & the Westside (KSMO). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'santa-monica-westside',
 'name': 'Santa Monica, Venice & the Westside',
 'state': 'California',
 'number': 521,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KSMO',
 'nm': 1958,
 'flight_time': '~13 hr 19 <small>min</small>',
 'style': 'Car needed',
 'place': 'Santa Monica, California',
 'description': 'The Santa Monica Pier, Third Street Promenade, Venice Canals and the Getty Center from Santa Monica Airport (KSMO), a short field '
                'close to the beach.',
 'lede': 'Piers, canals and the Getty on the Westside.',
 'intro': 'Santa Monica Airport (KSMO) is a 3,500-ft single-runway field about 3 miles east of Santa Monica, close to the beach, the pier and '
          'Venice. The runway is short and there is a night curfew, so read the notes below carefully. If the short runway is a problem for your '
          'aircraft, use Van Nuys (KVNY) or Long Beach (KLGB). This is a long flight from Myrtle Beach: the time shown is a great-circle estimate at '
          '147 knots, about 1,958 nm.',
 'pills': ['Beaches', 'Museums', 'Dining'],
 'flight': {'title': 'A short field with a curfew.',
            'intro': 'KSMO has one runway, 3/21, at 3,500 x 150 ft and about 170 ft elevation. Santa Monica Tower is 120.1 and Ground 121.9, both '
                     'listed 0700-2100, with ATIS 119.15. AirNav remarks list a curfew: no engine starts, APU or takeoffs (except permitted '
                     'lifeguard flights) 2300-0700 weekdays and 2300-0800 weekends. The departure end is about 1,000 ft from homes, and AirNav lists '
                     'a landing fee. Atlantic Aviation (310-396-6770) is the listed FBO. We did not verify fuel prices, the current fee schedule, '
                     'crew cars or hours: call ahead. We also did not verify any future plans for the airport.',
            'fbo': ['Atlantic Aviation', '310-396-6770', 'Listed on AirNav', 'https://www.airnav.com/airport/KSMO'],
            'notes': ['Curfew: AirNav lists no engine starts or takeoffs 2300-0700 weekdays and 2300-0800 weekends.',
                      'A 3,500-ft runway: check your takeoff and landing numbers, especially on a hot day.',
                      'AirNav lists a landing fee: ask the FBO for the current amount.'],
            'around_title': 'Walk, bike or rideshare.',
            'around': 'AirNav lists the airport 3 miles east of Santa Monica. The pier, the promenade and Venice are a short drive or rideshare. We '
                      'did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay on the Santa Monica coast.',
          'intro': 'Hotels near the beach are pricey; Downtown Santa Monica is the walkable base. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Regent Santa Monica Beach',
                     '1700 Ocean Ave, Santa Monica. Google lists it at 4.7 stars from about 217 reviews. 310-458-6700.',
                     'https://santamonica.regenthotels.com/'),
                    ('Beachfront · 4.6 stars',
                     'Hotel Casa del Mar',
                     '1910 Ocean Way, Santa Monica. Google lists it at 4.6 stars from about 1,724 reviews. 310-581-5533.',
                     'https://www.hotelcasadelmar.com/'),
                    ('Beachfront · 4.5 stars',
                     'Shutters on the Beach',
                     '1 Pico Blvd, Santa Monica. Google lists it at 4.5 stars from about 2,561 reviews. 310-458-0030.',
                     'https://www.shuttersonthebeach.com/'),
                    ('Venice · 4.7 stars',
                     'Gjelina Hotel Venice Beach',
                     '15 Rose Ave, Venice. Google lists it at 4.7 stars from about 161 reviews. 323-515-1215.',
                     'https://gjelinahotel.com/')]},
 'eat': {'title': 'Steak, Italian and brunch by the beach.',
         'intro': 'Restaurants with the best Google ratings in Santa Monica. These have the best Google ratings among restaurants with a good number '
                  'of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Steakhouse · 4.7 stars',
                    'BOA Steakhouse',
                    '101 Santa Monica Blvd. Google lists it at 4.7 stars from about 1,925 reviews. 310-899-4466.',
                    'https://www.boasteak.com/'),
                   ('Breakfast · 4.7 stars',
                    'Sweet Maple',
                    '1705 Ocean Ave. Google lists it at 4.7 stars from about 1,313 reviews. 424-268-4190.',
                    'https://www.sweetmaplesf.com/'),
                   ('Restaurant · 4.7 stars',
                    'The Curious Palate',
                    '395 Santa Monica Pl, 3rd Floor. Google lists it at 4.7 stars from about 885 reviews. 310-395-2901.',
                    'https://thecuriouspalate.com/'),
                   ('Italian · 4.6 stars',
                    'Fritto Misto',
                    '620 Santa Monica Blvd. Google lists it at 4.6 stars from about 2,004 reviews. 310-458-2829.',
                    'http://thefrittomisto.com/')]},
 'explore': {'title': 'A pier, a promenade, canals and two Getty museums.',
             'intro': 'We did not verify hours, tickets or reservations, so check before you go.',
             'items': [('Santa Monica Pier',
                        '200 Santa Monica Pier; Google lists it at 4.6 stars from about 137,315 reviews.',
                        'https://santamonicapier.org/',
                        'Santa Monica Pier'),
                       ('Getty Center',
                        '1200 Getty Center Dr; Google lists it at 4.8 stars from about 38,156 reviews. Free admission was not verified; parking is '
                        'charged (not verified).',
                        'https://www.getty.edu/',
                        'Getty Center'),
                       ('Getty Villa',
                        '17985 Pacific Coast Hwy, Pacific Palisades; Google lists it at 4.8 stars from about 12,211 reviews. Check whether timed '
                        'tickets are required.',
                        'https://www.getty.edu/visit/villa',
                        'Getty Villa'),
                       ('Venice Canal Historic District',
                        'Venice; Google lists it at 4.6 stars from about 13,271 reviews.',
                        'https://www.venicecanalsla.com/',
                        'Venice Canals')]},
 'events': {'url': 'https://santamonicapier.org/',
            'button': 'See the Santa Monica Pier',
            'cards': [('Summer', 'Beach season', 'The beach and pier are busiest in summer; book ahead.'),
                      ('Fall', 'Clear weather', 'Fall is often clear and less crowded; not verified.'),
                      ('Winter', 'Quieter', 'Winter is quieter; the Getty is an indoor option.')]},
 'itinerary': {'intro': 'A sample Westside weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Santa Monica',
                         [('Morning', 'Fly in to KSMO and head to the beach.'),
                          ('Afternoon', 'Santa Monica Pier and the Third Street Promenade.'),
                          ('Evening', 'Dinner at BOA Steakhouse.')]),
                        ('SUNDAY',
                         'Venice and the Getty',
                         [('Morning', 'The Venice Canals.'), ('Afternoon', 'The Getty Center before you fly home.')])]},
 'know': [('Airport', 'KSMO is a single 3,500-ft runway with a night curfew.'),
          ('Fee', 'AirNav lists a landing fee.'),
          ('Car', 'Rideshare works for most stops.'),
          ('Other guides', 'If the runway is too short see the Los Angeles or Long Beach guides.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Piers, canals and the Getty · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
