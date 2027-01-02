"""Generate docs/boca-raton/index.html: Boca Raton: Mizner Park, Red Reef & Morikami Gardens (KBCT). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'boca-raton',
 'name': 'Boca Raton: Mizner Park, Red Reef & Morikami Gardens',
 'state': 'Florida',
 'number': 537,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KBCT',
 'nm': 443,
 'flight_time': '~3 hr 1 <small>min</small>',
 'style': 'Car needed',
 'place': 'Boca Raton, Florida',
 'description': 'Mizner Park, Red Reef Park, Gumbo Limbo and the Morikami Japanese Gardens from Boca Raton Airport (KBCT), two miles northwest of '
                'town.',
 'lede': 'A beach town on the Gold Coast, with a single-runway airport.',
 'intro': 'Boca Raton Airport (KBCT) is a towered field two miles northwest of Boca Raton with one 6,276-foot runway and two FBOs. Downtown Mizner '
          'Park and the beach are a short drive, and Delray Beach and Fort Lauderdale are nearby. The time shown is a great-circle estimate at 147 '
          'knots, about 443 nm.',
 'pills': ['Beach', 'Gardens', 'Dining'],
 'flight': {'title': 'A single-runway towered field with a voluntary curfew.',
            'intro': 'KBCT has one runway, 5/23 (6,276 x 150 ft), at about 13 ft elevation. Boca Raton Tower is 118.425 and Ground 121.8, both '
                     'listed 0700-2300, with Palm Beach Approach 127.35. Atlantic Aviation (561-368-1110) and Signature Aviation (561-955-9556) are '
                     'the listed FBOs. AirNav lists voluntary noise abatement procedures at all times and a voluntary curfew from 2200 to 0700. We '
                     'did not verify fees, crew cars or hours: call ahead.',
            'fbos': [['Atlantic Aviation', 'Listed on AirNav', '561-368-1110', 'https://www.airnav.com/airport/KBCT'],
                     ['Signature Aviation', 'Listed on AirNav', '561-955-9556', 'https://www.airnav.com/airport/KBCT']],
            'notes': ['Tower and ground are listed 0700-2300: confirm hours for a late arrival.',
                      'AirNav lists a voluntary curfew from 2200 to 0700 and voluntary noise abatement procedures at all times.',
                      'Fort Lauderdale and Palm Beach are nearby alternates; see the other airports card below.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists Boca Raton Airport 2 miles northwest of the town. Downtown Mizner Park and the beach are a short drive or '
                      'rideshare. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Boca Raton.',
          'intro': 'A resort on the beach, an oceanfront club, and simpler hotels. Ratings and addresses are from Google listings in December 2026; '
                   'confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Beach Club at The Boca Raton',
                     '900 S Ocean Blvd, Boca Raton. Google lists it at 4.6 stars from about 1,664 reviews. 561-288-9944.',
                     'https://www.thebocaraton.com/suites-rooms/beach-club/'),
                    ('Resort · 4.4 stars',
                     'The Boca Raton',
                     '501 E Camino Real, Boca Raton. Google lists it at 4.4 stars from about 2,252 reviews.',
                     'https://www.thebocaraton.com/'),
                    ('Delray Beach area · 4.4 stars',
                     'Delray Sands Resort',
                     '2809 S Ocean Blvd, Highland Beach. Google lists it at 4.4 stars from about 1,519 reviews. 561-278-6241.',
                     'https://www.opalcollection.com/delray-sands'),
                    ('Boca Raton · 4.4 stars',
                     'Hampton Inn Boca Raton',
                     '1455 Yamato Rd, Boca Raton. Google lists it at 4.4 stars from about 880 reviews. 561-988-0200.',
                     'https://www.hilton.com/en/hotels/bctflhx-hampton-boca-raton/')]},
 'eat': {'title': 'Italian and ceviche in downtown Boca.',
         'intro': 'Restaurants with the best Google ratings in Boca Raton. These have the best Google ratings among restaurants with a good number '
                  'of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Downtown · 4.9 stars',
                    'Le Sorelle Restaurant Downtown',
                    '507 SE Mizner Blvd, Boca Raton. Google lists it at 4.9 stars from about 4,739 reviews. 561-430-5110.',
                    'https://lesorelle-restaurant.com/'),
                   ('Peruvian · 4.9 stars',
                    'CVI.CHE 105 Boca Raton',
                    '6000 Glades Rd, Boca Raton. Google lists it at 4.9 stars from about 9,785 reviews. 561-221-0940.',
                    'https://www.ceviche105.com/'),
                   ('Italian · 4.9 stars',
                    'Mercato Italiano Boca Raton',
                    '501 SE Mizner Blvd, Boca Raton. Google lists it at 4.9 stars from about 211 reviews. 561-849-8081.',
                    'http://mercatoitalianobocaraton.com/'),
                   ('Grille · 4.8 stars',
                    'TwentyTwenty Grille',
                    '141 Via Naranjas, Royal Palm Place, Boca Raton. Google lists it at 4.8 stars from about 691 reviews. 561-990-7969.',
                    'https://twentytwentygrille.com/')]},
 'explore': {'title': 'A plaza, a nature center and a Japanese garden.',
             'intro': 'We did not verify hours, tickets or seasonal schedules, so check before you go.',
             'items': [('Mizner Park',
                        '327 E Plaza Real; an open-air shopping and dining plaza; Google lists it at 4.6 stars from about 5,763 reviews.',
                        'https://www.miznerpark.com/en.html',
                        'Mizner Park'),
                       ('Red Reef Park',
                        '1400 N Ocean Blvd; a city beach park; Google lists it at 4.7 stars from about 3,178 reviews.',
                        'https://www.myboca.us/746/Red-Reef-Park',
                        'Red Reef Park'),
                       ('Gumbo Limbo Nature Center',
                        '1801 N Ocean Blvd; Google lists it at 4.8 stars from about 1,991 reviews.',
                        'https://www.myboca.us/2485/Gumbo-Limbo-Nature-Center',
                        'Gumbo Limbo'),
                       ('Morikami Museum & Japanese Gardens',
                        '4000 Morikami Park Rd, Delray Beach; Google lists it at 4.8 stars from about 10,549 reviews.',
                        'http://www.morikami.org/',
                        'Morikami')]},
 'events': {'url': 'https://www.visitflorida.com/',
            'button': 'See Florida events',
            'cards': [('Winter', 'Peak season', 'Winter is the dry, busy season; book hotels early (not verified).'),
                      ('Summer', 'Hot and humid', 'Expect afternoon storms; plan flights for the morning (not verified).'),
                      ('Year round', 'Gardens', 'Morikami and Gumbo Limbo are good in any season.')]},
 'itinerary': {'intro': 'A sample Boca Raton weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The beach and Mizner Park',
                         [('Morning', 'Fly in to KBCT and head to Red Reef Park.'),
                          ('Afternoon', 'Gumbo Limbo Nature Center.'),
                          ('Evening', 'Dinner at Mizner Park.')]),
                        ('SUNDAY',
                         'Gardens',
                         [('Morning', 'Morikami Museum & Japanese Gardens in Delray Beach.'),
                          ('Afternoon', 'Back to Boca Raton before you fly home.')])]},
 'know': [('Airport', 'KBCT is towered (listed 0700-2300) with a voluntary 2200-0700 curfew.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Fort Lauderdale and Palm Beach.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Mizner Park, the beach and Morikami · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
