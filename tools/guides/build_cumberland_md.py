"""Generate docs/cumberland-md/index.html: Cumberland & the Scenic Railroad (KCBE).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); airport authority phone from directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'cumberland-md',
 'name': 'Cumberland & the Scenic Railroad',
 'state': 'Maryland',
 'number': 438,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KCBE',
 'nm': 356,
 'flight_time': '~2 hr 25 <small>min</small>',
 'style': 'Car needed',
 'place': 'Cumberland, Maryland',
 'description': 'A mountain railroad town at the end of the Great Allegheny Passage and the C&O Canal towpath, from a small non-towered field with '
                'full-service fuel.',
 'lede': 'A railroad town at the end of two long trails.',
 'intro': 'Cumberland is a Western Maryland mountain town known for the Western Maryland Scenic Railroad, a restored downtown and as the meeting '
          'point of the C&O Canal towpath and the Great Allegheny Passage. Greater Cumberland Regional (KCBE) is a non-towered field run by the '
          'Potomac Highlands Airport Authority, with a 3,929-ft runway and full-service 100LL and Jet A.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A small field with a 3,929-ft runway and full-service fuel.',
            'intro': 'KCBE has no control tower; the CTAF and UNICOM are 122.8, with an AWOS-3P on 128.625. Field elevation is about 758 ft. Runway '
                     '5/23 is 3,929 by 60 ft of asphalt with a REIL on runway 23, and runway 11/29 is 3,000 by 150 ft. AirNav lists 100LL and Jet A, '
                     'no airframe service and attendance from 0800 to 2000. The FAA data was effective December 24, 2026.',
            'fbo': ['Potomac Highlands Airport Authority',
                    'The airport authority and FBO main line is listed at 304-738-0002',
                    '304-738-0002',
                    'https://www.airnav.com/airport/KCBE'],
            'notes': ['AirNav says night operations and any landings on runway 11 are not recommended because of high terrain.',
                      'Glider operations west of the airport use runway 11 for departures and runway 29 for arrivals.',
                      'Deer and birds are on and near the airport. Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Cumberland is a drive from the field. We did not confirm a courtesy car, so plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Cumberland.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hampton · 4.7 stars',
                     'Hampton Inn Cumberland',
                     '109 Welton Dr, 301-729-4028. Google lists it at 4.7 stars from about 698 reviews.',
                     None),
                    ('Comfort Inn · 4.6 stars',
                     'Comfort Inn & Suites LaVale - Cumberland',
                     '1216 National Hwy, La Vale, 301-729-6400. Google lists it at 4.6 stars from about 749 reviews.',
                     None),
                    ('Fairfield · 4.5 stars',
                     'Fairfield by Marriott Inn & Suites Cumberland',
                     '21 Wineow St, 301-722-0340. Google lists it at 4.5 stars from about 782 reviews.',
                     None),
                    ('Historic hotel · 4.4 stars',
                     'Gunter Hotel',
                     '11 W Main St, Frostburg, 240-657-0500. Google lists it at 4.4 stars from about 305 reviews.',
                     'https://hotelgunter.com/')]},
 'eat': {'title': 'Italian, a pub and a grill downtown.',
         'intro': 'These have the best Google ratings among Cumberland restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Italian · 4.7 stars',
                    'Ristorante Ottaviani',
                    '25 N Centre St, 301-722-0052. Google lists it at 4.7 stars from about 831 reviews.',
                    'http://ottavianis.com/'),
                   ('Pub · 4.6 stars',
                    'Patrick’s Pub',
                    '7 Willison Pl, 301-722-1007. Google lists it at 4.6 stars from about 1,150 reviews.',
                    'https://www.patspub.net/'),
                   ('Restaurant · 4.6 stars',
                    'Centre Street Collective',
                    '36 N Centre St, 240-410-8563. Google lists it at 4.6 stars from about 169 reviews.',
                    'https://www.centrestreetcollective.com/'),
                   ('Grill · 4.5 stars',
                    'Baltimore Street Grill',
                    '82 Baltimore St, 301-724-1711. Google lists it at 4.5 stars from about 509 reviews.',
                    'https://www.baltimorestreetgrill.com/')]},
 'explore': {'title': 'Rails and trails.',
             'intro': 'We did not verify schedules or hours, so check before you go.',
             'items': [('Western Maryland Scenic Railroad',
                        'A scenic train excursion from Cumberland; check the schedule and book ahead.',
                        'https://wmsr.com/',
                        'Western Maryland Scenic Railroad'),
                       ('C&O Canal and the Great Allegheny Passage',
                        'Cumberland is where the two long-distance trails meet; we did not verify trail conditions.',
                        'https://www.nps.gov/choh/',
                        'C&O Canal NHP'),
                       ('Historic downtown',
                        'The Baltimore Street pedestrian mall and Centre Street have the shops and restaurants; we did not verify individual hours.',
                        'https://www.visitalleganymd.com/',
                        'Visit Allegany')]},
 'events': {'url': 'https://wmsr.com/',
            'button': 'See the train',
            'cards': [('Fall', 'Foliage', 'Fall color on the train and trails is the busy season.'),
                      ('Winter', 'Holiday trains', 'Seasonal trains may run; confirm.'),
                      ('Summer', 'Trail season', 'Trails are at their best.')]},
 'itinerary': {'intro': 'A sample Cumberland weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The train',
                         [('Morning', 'Land at KCBE, fuel up, pick up a car.'),
                          ('Afternoon', 'Ride the scenic railroad.'),
                          ('Evening', 'Dinner at Ottaviani’s.')]),
                        ('SUNDAY', 'The trail and home', [('Morning', 'Walk the towpath or the Passage.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Mountain terrain', 'Runway 11 is not recommended at night or for any landings.'),
          ('Gliders', 'Glider operations are west of the airport.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A railroad town at the end of two long trails · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
