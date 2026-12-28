"""Generate docs/charleston-wv/index.html: Charleston & the Gold Dome (KCRW).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Capital Jet Center phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'charleston-wv',
 'name': 'Charleston & the Gold Dome',
 'state': 'West Virginia',
 'number': 435,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KCRW',
 'nm': 310,
 'flight_time': '~2 hr 7 <small>min</small>',
 'style': 'Car needed',
 'place': 'Charleston, West Virginia',
 'description': 'West Virginia’s capital, with a gold-domed Capitol, a year-round market and a state forest, from a towered airport on a hilltop '
                'with a 6,715-ft runway.',
 'lede': 'A capital city with a gold dome and a market.',
 'intro': 'Charleston is West Virginia’s capital, on the Kanawha River, with a gold-domed State Capitol, the Capitol Market and Kanawha State Forest '
          'nearby. Yeager Airport (KCRW) is a towered airport on a ridge above the city, with a 6,715-ft runway and an arresting system at the end '
          'of runway 23. Capital Jet Center is the FBO.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered airport with a 6,715-ft runway and an arresting system at runway 23.',
            'intro': 'KCRW has a control tower; the ATIS is 127.6 and UNICOM is 122.95. Field elevation is about 947 ft. Runway 5/23 is 6,715 by 150 '
                     'ft of grooved asphalt with an engineered material arresting system at the end of runway 23. AirNav lists 100LL and Jet A, '
                     'major airframe service and continuous attendance. The FAA data was effective December 24, 2026.',
            'fbo': ['Capital Jet Center', 'The FBO on the field; sources list 304-346-9977', '304-346-9977', 'https://www.airnav.com/airport/KCRW'],
            'notes': ['AirNav notes deer and birds on and near the airport.',
                      'One listing says the FBO keeps weekday office hours by appointment while others say it operates around the clock; call ahead.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Charleston is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Charleston.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hampton · 4.5 stars',
                     'Hampton Inn Charleston-Southridge',
                     '1 Preferred Pl, 304-746-4646. Google lists it at 4.5 stars from about 1,120 reviews.',
                     None),
                    ('Sleep Inn · 4.5 stars',
                     'Sleep Inn Charleston North',
                     '2772 Pennsylvania Ave, 304-205-9959. Google lists it at 4.5 stars from about 826 reviews.',
                     None),
                    ('Fairfield · 4.5 stars',
                     'Fairfield by Marriott Inn & Suites Charleston',
                     '402 2nd Ave, 304-744-4444. Google lists it at 4.5 stars from about 554 reviews.',
                     None),
                    ('Sonesta · 4.2 stars',
                     'Sonesta ES Suites Charleston',
                     '200 Hotel Cir, 304-345-4200. Google lists it at 4.2 stars from about 672 reviews.',
                     None)]},
 'eat': {'title': 'A bridge-road dining room, a brewery and pizza downtown.',
         'intro': 'These have the best Google ratings among Charleston restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    '1010 Bridge Restaurant & Catering',
                    '1010 Bridge Rd, 681-265-0599. Google lists it at 4.8 stars from about 577 reviews.',
                    'http://www.1010bridge.com/'),
                   ('Brewery · 4.7 stars',
                    'Fife Street Brewing',
                    '180 Summers St, 304-346-3433. Google lists it at 4.7 stars from about 337 reviews.',
                    'https://fifestreetbrewing.com/'),
                   ('Restaurant · 4.7 stars',
                    'Phat Daddy’s on Da Tracks',
                    '1634 6th Ave, 304-982-5020. Google lists it at 4.7 stars from about 508 reviews.',
                    'http://www.phatdaddysonthetracks.com/'),
                   ('Pizza · 4.6 stars',
                    'Pies & Pints',
                    '222 Capitol St, 304-342-7437. Google lists it at 4.6 stars from about 3,090 reviews.',
                    'https://www.piesandpints.net/')]},
 'explore': {'title': 'A Capitol, a market and a forest.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('West Virginia State Capitol',
                        'The gold-domed Capitol sits on the Kanawha River; check the visitor schedule for tours.',
                        'https://www.wvculture.org/',
                        'WV Culture'),
                       ('Capitol Market',
                        'A year-round market near downtown; we did not verify vendor hours.',
                        'https://www.visitcharlestonwv.com/',
                        'Visit Charleston'),
                       ('Kanawha State Forest',
                        'A state forest a short drive south of the city with trails; check conditions.',
                        'https://wvstateparks.com/',
                        'WV State Parks')]},
 'events': {'url': 'https://www.visitcharlestonwv.com/',
            'button': 'See Charleston',
            'cards': [('Fall', 'Foliage', 'Fall color is the busy season.'),
                      ('Summer', 'Green hills', 'Trails and the river are at their best.'),
                      ('Winter', 'Snow', 'Plan for snow and ice; check NOTAMs.')]},
 'itinerary': {'intro': 'A sample Charleston weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The Capitol and the market',
                         [('Morning', 'Land at KCRW, fuel up, pick up a car.'),
                          ('Afternoon', 'The Capitol and Capitol Market.'),
                          ('Evening', 'Dinner at 1010 Bridge or Fife Street Brewing.')]),
                        ('SUNDAY', 'The forest and home', [('Morning', 'A walk in Kanawha State Forest.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 127.6.'),
          ('Arresting system', 'Runway 23 has an arresting system at its end.'),
          ('Hilltop field', 'The airport sits about 947 ft up on a ridge; terrain is rising nearby.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A capital city with a gold dome and a market · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
