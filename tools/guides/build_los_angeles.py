"""Generate docs/los-angeles/index.html: Los Angeles: Hollywood, Downtown & the Valley (KVNY). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'los-angeles',
 'name': 'Los Angeles: Hollywood, Downtown & the Valley',
 'state': 'California',
 'number': 520,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KVNY',
 'nm': 1958,
 'flight_time': '~13 hr 19 <small>min</small>',
 'style': 'Car needed',
 'place': 'Los Angeles, California',
 'description': 'Hollywood, Griffith Observatory, Downtown museums and Universal Studios from Van Nuys Airport (KVNY), one of the busiest general '
                'aviation airports in the country.',
 'lede': 'A big-city weekend of museums, studios and the Hollywood hills.',
 'intro': 'Van Nuys (KVNY) is in the San Fernando Valley, north of the Hollywood hills. It has an 8,001-ft runway, a tower and several large FBOs, '
          'and it is a short drive over the hills to Hollywood and Griffith Observatory. Santa Monica and Long Beach have their own guides; Burbank '
          '(KBUR) is an alternative on the other side of the Valley. This is a long flight from Myrtle Beach: the time shown is a great-circle '
          'estimate at 147 knots, about 1,958 nm.',
 'pills': ['Museums', 'Family', 'Dining'],
 'flight': {'title': 'A big towered field with an 8,001-foot runway.',
            'intro': 'KVNY has two runways, 16R/34L at 8,001 x 150 ft and 16L/34R at 4,013 x 75 ft, at about 802 ft elevation. Van Nuys Tower is '
                     '119.3 and Ground 121.7, both listed 0600-2245, with ATIS 127.55. AirNav lists several FBOs: Signature Aviation (West) '
                     '818-464-9500, Signature (East) 818-989-2300, Jet Aviation 818-988-8385, and Clay Lacy Aviation 818-989-2900. AirNav remarks '
                     'list a noise ordinance. The airport\'s own noise page describes a partial curfew: Stage 2 aircraft may not depart between 2200 and 0700 '
                     '(Stage 3 jets until 2300), with no restrictions on landings or helicopters, and touch-and-go operations are prohibited '
                     'between 2100 and 0700. A voluntary Quieter Nights Program asks jet operators to avoid flights 2300-0700. We did not verify '
                     'fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['Signature Aviation (West)',
                    '818-464-9500',
                    'Other FBOs: Jet Aviation, Clay Lacy, Signature (East)',
                    'https://www.airnav.com/airport/KVNY'],
            'notes': ['Noise rules: the airport lists a partial curfew (Stage 2 departures 2200-0700, Stage 3 until 2300), no touch-and-gos 2100-0700, and '
                      'a voluntary jet Quieter Nights program 2300-0700. Jets are asked to prefer Runway 16R and not to do repetitive operations. '
                      'The airport\'s noise office is 818-442-6506; check before you plan a night departure.',
                      'Tower hours are listed 0600-2245.',
                      'The area is busy Class B airspace shared with Burbank and LAX: brief the arrival and the SoCal Approach frequencies.'],
            'around_title': 'You will want a car or rideshare.',
            'around': 'AirNav lists Van Nuys 3 miles northwest of the community of Van Nuys. Hollywood, Universal City and Burbank are short drives, '
                      'though traffic is heavy. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Hollywood and the Valley.',
          'intro': 'Hollywood is the more central base; Burbank and North Hollywood are closer to Universal and to Van Nuys. Ratings and addresses '
                   'are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'The Prospect Hollywood',
                     '1850 N Cherokee Ave, Hollywood. Google lists it at 4.8 stars from about 325 reviews. 310-299-5222.',
                     'http://www.theprospecthollywood.com/'),
                    ('Hotel · 4.6 stars',
                     'Lexen Hotel - North Hollywood Universal Studios',
                     '5268 Tujunga Ave, North Hollywood. Google lists it at 4.6 stars from about 1,772 reviews. 818-821-3680.',
                     'http://www.lexennoho.com/'),
                    ('Hotel · 4.6 stars',
                     'The Tangerine - a Burbank Hotel',
                     '3901 W Riverside Dr, Burbank. Google lists it at 4.6 stars from about 666 reviews. 818-843-1121.',
                     'https://thetangerine.com/'),
                    ('Historic hotel · 4.4 stars',
                     'The Hollywood Roosevelt',
                     '7000 Hollywood Blvd, Hollywood. Google lists it at 4.4 stars from about 6,026 reviews. 323-785-7000.',
                     'https://www.thehollywoodroosevelt.com/')]},
 'eat': {'title': 'Tasting menus, a classic grill and the Valley.',
         'intro': 'Restaurants with the best Google ratings in Hollywood and Studio City. These have the best Google ratings among restaurants with '
                  'a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Fine dining · 4.7 stars',
                    'Providence',
                    '5955 Melrose Ave. Google lists it at 4.7 stars from about 1,175 reviews. 323-460-4170.',
                    'https://providencela.com/'),
                   ('Classic grill · 4.6 stars',
                    'Musso & Frank Grill',
                    '6667 Hollywood Blvd. Google lists it at 4.6 stars from about 4,017 reviews. 323-467-7788.',
                    'http://www.mussoandfrank.com/'),
                   ('Italian · 4.6 stars',
                    'Chi Spacca',
                    '6610 Melrose Ave. Google lists it at 4.6 stars from about 552 reviews. 323-297-1133.',
                    'http://www.chispacca.com/'),
                   ('American · 4.6 stars',
                    'Granville',
                    '12345 Ventura Blvd, Studio City. Google lists it at 4.6 stars from about 1,941 reviews. 818-506-7050.',
                    'https://www.granville.com/')]},
 'explore': {'title': 'An observatory, a studio, a bowl and the museums.',
             'intro': 'We did not verify hours, tickets or reservations, so check before you go.',
             'items': [('Griffith Observatory',
                        '2800 E Observatory Rd; Google lists it at 4.7 stars from about 21,575 reviews. Free admission was not verified: check the '
                        'site.',
                        'https://griffithobservatory.org/',
                        'Griffith Observatory'),
                       ('The Broad',
                        '221 S Grand Ave, Downtown; Google lists it at 4.7 stars from about 18,590 reviews.',
                        'https://www.thebroad.org/',
                        'The Broad'),
                       ('Hollywood Bowl',
                        '2301 Highland Ave; Google lists it at 4.7 stars from about 18,664 reviews. Check the concert calendar.',
                        'https://www.hollywoodbowl.com/',
                        'Hollywood Bowl'),
                       ('Universal Studios Hollywood',
                        '100 Universal City Plaza; Google lists it at 4.6 stars from about 177,517 reviews. Tickets and crowds vary; buy ahead.',
                        'https://www.universalstudioshollywood.com/',
                        'Universal Studios Hollywood')]},
 'events': {'url': 'https://www.hollywoodbowl.com/',
            'button': 'See the Hollywood Bowl calendar',
            'cards': [('Summer', 'Concerts', 'The Hollywood Bowl season runs in summer; check the calendar.'),
                      ('Winter', 'Clear days', 'Winter can bring clear views from Griffith Observatory.'),
                      ('Year round', 'Museums', 'The museums downtown are an indoor option any time.')]},
 'itinerary': {'intro': 'A sample Los Angeles weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Hollywood',
                         [('Morning', 'Fly in to KVNY and drive to Hollywood.'),
                          ('Afternoon', 'Griffith Observatory and the Hollywood hills.'),
                          ('Evening', 'Dinner on Melrose.')]),
                        ('SUNDAY',
                         'Downtown',
                         [('Morning', 'The Broad and Grand Avenue.'), ('Afternoon', 'Head back to Van Nuys before you fly home.')])]},
 'know': [('Airport', 'KVNY is a large GA field in the San Fernando Valley.'),
          ('Noise rules', 'Partial curfew on departures 2200-0700 and no touch-and-gos 2100-0700; landings are not restricted.'),
          ('Car', 'Car or rideshare needed; traffic is heavy.'),
          ('Other guides', 'See the Santa Monica and Long Beach guides, and Anaheim & Disneyland.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Hollywood, museums and the Valley · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
