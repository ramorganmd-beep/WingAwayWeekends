"""Generate docs/frederick/index.html: Frederick & Carroll Creek (KFDK).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Signature phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'frederick',
 'name': 'Frederick & Carroll Creek',
 'state': 'Maryland',
 'number': 437,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KFDK',
 'nm': 353,
 'flight_time': '~2 hr 24 <small>min</small>',
 'style': 'Car needed',
 'place': 'Frederick, Maryland',
 'description': 'A historic downtown of brick streets, a creek-side park and a strong restaurant scene, from a towered airport with a 5,819-ft '
                'runway and 24-hour self-serve 100LL.',
 'lede': 'A brick downtown and a creek-side park.',
 'intro': 'Frederick is a historic city in central Maryland, with a walkable downtown, Carroll Creek Linear Park and a Civil War history that '
          'includes a nearby national battlefield. Frederick Municipal (KFDK) is a towered airport with a 5,819-ft runway, an approach lighting '
          'system on runway 23 and Signature as the FBO, a short drive from downtown.',
 'pills': ['History', 'Dining', 'Shopping'],
 'flight': {'title': 'A towered field with a 5,819-ft runway and 24-hour self-serve 100LL.',
            'intro': 'KFDK has a control tower; the CTAF is 132.4 when it is closed, the ATIS is 124.875 and UNICOM is 122.95. Field elevation is '
                     'about 309 ft. Runway 5/23 is 5,819 by 100 ft of grooved asphalt with an ODALS on runway 23, and runway 12/30 is 3,599 by 75 '
                     'ft. AirNav lists 100LL and Jet A, 100LL self-serve around the clock with a credit card, major airframe service and attendance '
                     'from 0700 to 2100. The FAA data was effective December 24, 2026.',
            'fbo': ['Signature Aviation', '330 Aviation Way, per airport directories', '301-662-8156', 'https://www.airnav.com/airport/KFDK'],
            'notes': ['AirNav notes a 15-ft depression 400 ft long parallel to the approach end of runway 23.',
                      'When the tower is closed, call Potomac Approach for a clearance.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them. The FBO is unattended on Christmas Day.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Frederick is a short drive from the field. Ask Signature about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Frederick.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Residence Inn · 4.5 stars',
                     'Residence Inn by Marriott Frederick',
                     '5230 Westview Dr, 301-360-0010. Google lists it at 4.5 stars from about 435 reviews.',
                     None),
                    ('TownePlace · 4.4 stars',
                     'TownePlace Suites by Marriott Frederick',
                     '5050 Westview Dr, 301-624-0050. Google lists it at 4.4 stars from about 527 reviews.',
                     None),
                    ('Home2 · 4.3 stars',
                     'Home2 Suites by Hilton Frederick',
                     '4850 Buckeystown Pike, 301-695-0001. Google lists it at 4.3 stars from about 595 reviews.',
                     None),
                    ('Homewood · 4.3 stars',
                     'Homewood Suites by Hilton Frederick',
                     '4950 Westview Dr, 301-663-9600. Google lists it at 4.3 stars from about 673 reviews.',
                     None)]},
 'eat': {'title': 'Wood-fired pizza, a gastropub and soul food.',
         'intro': 'These have the best Google ratings among Frederick restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Pizza · 4.8 stars',
                    'Cugino Forno',
                    '1705 N Market St, 240-575-9903. Google lists it at 4.8 stars from about 2,250 reviews.',
                    'http://www.cuginoforno.com/'),
                   ('Gastropub · 4.7 stars',
                    'White Rabbit Gastropub',
                    '18 Market Space, 240-651-1952. Google lists it at 4.7 stars from about 3,000 reviews.',
                    'http://www.whiterabbitgastropub.com/'),
                   ('Restaurant · 4.7 stars',
                    'Dutch’s Daughter',
                    '581 Himes Ave, 301-668-9500. Google lists it at 4.7 stars from about 4,790 reviews.',
                    'http://www.dutchsdaughter.com/'),
                   ('Soul food · 4.7 stars',
                    'Lima Soul Restaurant',
                    '14 E Patrick St, 301-339-3623. Google lists it at 4.7 stars from about 293 reviews.',
                    'https://limasoulrestaurant.com/')]},
 'explore': {'title': 'Downtown, a creek-side park and a battlefield.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Downtown Frederick',
                        'Brick-lined streets with shops, restaurants and historic buildings; we did not verify individual hours.',
                        'https://www.visitfrederick.org/',
                        'Visit Frederick'),
                       ('Carroll Creek Linear Park',
                        'A park and promenade along a creek through downtown; we did not verify events.',
                        'https://www.visitfrederick.org/',
                        'Visit Frederick'),
                       ('Monocacy National Battlefield',
                        'A National Park Service Civil War battlefield near the city; check hours and what is open.',
                        'https://www.nps.gov/mono/',
                        'NPS')]},
 'events': {'url': 'https://www.visitfrederick.org/',
            'button': 'See Frederick',
            'cards': [('Fall', 'Foliage', 'Fall color is the busy season.'),
                      ('Spring', 'Mild weather', 'Spring is pleasant for walking downtown.'),
                      ('Winter', 'Holiday season', 'Downtown decorates for the holidays; confirm events.')]},
 'itinerary': {'intro': 'A sample Frederick weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Downtown',
                         [('Morning', 'Land at KFDK, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk downtown and Carroll Creek.'),
                          ('Evening', 'Dinner at White Rabbit or Lima Soul.')]),
                        ('SUNDAY',
                         'The battlefield and home',
                         [('Morning', 'Monocacy National Battlefield.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 124.875; when the tower is closed, call Potomac Approach for a clearance.'),
          ('Washington airspace', 'Frederick is near the Washington special flight rules area; review the NOTAMs.'),
          ('Approach depression', 'There is a 15-ft depression parallel to the approach end of runway 23.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A brick downtown and a creek-side park · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
