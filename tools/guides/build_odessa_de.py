"""Generate docs/odessa-de/index.html: Odessa & Middletown (KEVY).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Summit Aviation phone from airport directories (listings differ).
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'odessa-de',
 'name': 'Odessa & Middletown',
 'state': 'Delaware',
 'number': 430,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KEVY',
 'nm': 383,
 'flight_time': '~2 hr 36 <small>min</small>',
 'style': 'Car needed',
 'place': 'Odessa, Delaware',
 'description': 'A historic canal-era village with restored houses, near Chesapeake City, from a field with 24-hour self-serve 100LL and a '
                'full-service FBO.',
 'lede': 'A historic village on the canal.',
 'intro': 'Odessa is a small, well-preserved Delaware village, once a grain port, now a short drive from the town of Middletown. Summit Airport '
          '(KEVY) is a non-towered field with a 4,488-ft runway, 24-hour self-serve 100LL and Summit Aviation on the field. Chesapeake City, '
          'Maryland, across the canal, has inns and restaurants.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A 4,488-ft runway, 24-hour self-serve 100LL and a full-service FBO.',
            'intro': 'KEVY has no control tower; the CTAF and UNICOM are 122.725, with an AWOS-3 on 132.325. Field elevation is about 70 ft. Runway '
                     '17/35 is 4,488 by 65 ft of asphalt with PAPIs, and runway 11/29 is a 3,601-ft turf strip, closed to night operations. AirNav '
                     'lists 100LL and Jet A, 100LL self-serve around the clock, major airframe service and attendance Monday to Friday 0600 to 1800 '
                     'and Saturday 0700 to 1730. The FAA data was effective December 24, 2026.',
            'fbo': ['Summit Aviation',
                    'The FBO on the field; the phone is listed as 302-449-1052, with 302-449-1040 for scheduling',
                    '302-449-1052',
                    'https://www.airnav.com/airport/KEVY'],
            'notes': ['AirNav notes extensive medium and heavy helicopter training at all hours on and near the airport; when CH-47s are operating, '
                      'request advisories on UNICOM.',
                      'Summit’s own listings give different phone numbers; call ahead to confirm which to use.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Odessa and Middletown are a short drive from the field. We did not confirm a courtesy car, so plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Odessa.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('B&B · 5.0 stars',
                     'Miller-Dunham House Bed & Breakfast',
                     '207 High St, Odessa, 302-378-0459. Google lists it at 5.0 stars from about 151 reviews.',
                     'https://www.miller-dunham.com/'),
                    ('Chesapeake City, MD · 4.6 stars',
                     'Inn at the Canal',
                     '104 Bohemia Ave, Chesapeake City, 410-885-5995. Google lists it at 4.6 stars from about 259 reviews.',
                     'http://www.innatthecanal.com/'),
                    ('Chesapeake City, MD · 4.6 stars',
                     'Ship Watch Inn',
                     '401 1st St, Chesapeake City, 410-885-5300. Google lists it at 4.6 stars from about 164 reviews.',
                     'http://www.shipwatchinn.com/'),
                    ('Holiday Inn Express · 4.5 stars',
                     'Holiday Inn Express & Suites Middletown',
                     '315 Auto Park Dr, 302-696-2272. Google lists it at 4.5 stars from about 409 reviews.',
                     None)]},
 'eat': {'title': 'Greek, a diner and a brewery.',
         'intro': 'These have the best Google ratings among Odessa restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Greek · 4.8 stars',
                    'Pithari',
                    '1 W Main St, Middletown, 302-570-7600. Google lists it at 4.8 stars from about 746 reviews.',
                    'http://www.pitharimc.com/'),
                   ('Restaurant · 4.7 stars',
                    'Derby’s Bar & Restaurant',
                    '840 Kohl Ave, Middletown, 302-378-7070. Google lists it at 4.7 stars from about 423 reviews.',
                    'https://www.derbysrestaurantbar.com/'),
                   ('Golf bar · 4.7 stars',
                    'Birdie’s Links and Drinks',
                    '320 Auto Park Dr, Middletown, 302-520-4653. Google lists it at 4.7 stars from about 774 reviews.',
                    'http://www.birdieslinks.com/'),
                   ('Brewery · 4.5 stars',
                    'Crooked Hammock Brewery',
                    '316 Auto Park Dr, Middletown, 302-601-7837. Google lists it at 4.5 stars from about 2,300 reviews.',
                    'https://www.crookedhammockbrewery.com/')]},
 'explore': {'title': 'A village of old houses.',
             'intro': 'We did not verify tour schedules, so check before you go.',
             'items': [('Historic Odessa',
                        'The village keeps several restored 18th-century buildings; tours are seasonal, so check the Historic Odessa Foundation’s '
                        'schedule.',
                        'https://www.historicodessa.org/',
                        'Historic Odessa'),
                       ('Chesapeake City, Maryland',
                        'A canal town across the Chesapeake and Delaware Canal with inns and restaurants; we did not verify attractions.',
                        'https://www.chesapeakecity.com/',
                        'Chesapeake City'),
                       ('Middletown',
                        'Middletown’s Main Street has the nearest restaurants; we did not verify other attractions.',
                        'https://www.visitdelaware.com/',
                        'Visit Delaware')]},
 'events': {'url': 'https://www.historicodessa.org/',
            'button': 'See Historic Odessa',
            'cards': [('Spring to fall', 'Tour season', 'Historic tours run in the warmer months; confirm.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.'),
                      ('Winter', 'Quiet season', 'Many sites keep reduced hours.')]},
 'itinerary': {'intro': 'A sample Odessa weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'A historic village',
                         [('Morning', 'Land at KEVY, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk Odessa and tour the old houses if open.'),
                          ('Evening', 'Dinner at Pithari in Middletown.')]),
                        ('SUNDAY',
                         'The canal and home',
                         [('Morning', 'Breakfast at the B&B, then Chesapeake City.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.725; check NOTAMs.'),
          ('Helicopter training', 'Heavy helicopter training goes on at all hours; request advisories.'),
          ('Turf runway', 'Runway 11/29 is turf and closed at night.'),
          ('Car needed', 'Odessa and Middletown are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A historic village on the canal · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
