"""Generate docs/keene/index.html: Keene & the Monadnock Region (KEEN).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Monadnock Aviation phone from AirNav and the city.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'keene',
 'name': 'Keene & the Monadnock Region',
 'state': 'New Hampshire',
 'number': 427,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KEEN',
 'nm': 636,
 'flight_time': '~4 hr 19 <small>min</small>',
 'style': 'Car needed',
 'place': 'Keene, New Hampshire',
 'description': 'A classic New England town with a wide Main Street and Mount Monadnock close by, from an airport with an approach lighting system '
                'and 24-hour fuel.',
 'lede': 'A wide Main Street under Monadnock.',
 'intro': 'Keene is a southwestern New Hampshire town known for a very wide Main Street and Central Square. Mount Monadnock and the surrounding '
          'hills are a short drive away. Keene Dillant-Hopkins (KEEN) is a non-towered airport with a 6,201-ft runway, an approach lighting system '
          'on runway 2 and Monadnock Aviation on the field.',
 'pills': ['Dining', 'Outdoors', 'Stays'],
 'flight': {'title': 'A 6,201-ft runway, an approach lighting system and 24-hour 100LL.',
            'intro': 'KEEN has no control tower; the CTAF and UNICOM are 123.0, with an AWOS-3PT on 119.025. Field elevation is about 488 ft. Runway '
                     '2/20 is 6,201 by 100 ft of asphalt with a MALSR on runway 2, and runway 14/32 is 4,001 by 75 ft. AirNav lists 100LL and Jet A, '
                     'attendance Monday to Friday 0700 to 1900 and weekends 0700 to 1700, 100LL available 24 hours with a credit card and Jet A '
                     'after hours by calling 603-357-7600. The FAA data was effective December 24, 2026.',
            'fbo': ['Monadnock Aviation',
                    'The FBO on the field; the city says it operates around the clock',
                    '603-357-7600',
                    'https://www.airnav.com/airport/KEEN'],
            'notes': ['AirNav notes wildlife on and near the airport, noise abatement for helicopters over residential areas, and that this is a '
                      'cold-temperature airport.',
                      'For a clearance, AirNav lists Boston Center at 603-879-6859.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Keene is a short drive from the field. Ask Monadnock Aviation about a courtesy car, or plan on a rental car or a '
                      'ride share.'},
 'stay': {'title': 'Where to stay near Keene.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Courtyard · 4.2 stars',
                     'Courtyard by Marriott Keene Downtown',
                     '75 Railroad St, 603-354-7900. Google lists it at 4.2 stars from about 603 reviews.',
                     None),
                    ('Fairfield · 4.2 stars',
                     'Fairfield by Marriott Inn & Suites Keene Downtown',
                     '30 Main St, 603-357-7070. Google lists it at 4.2 stars from about 420 reviews.',
                     None),
                    ('Best Western · 4.1 stars',
                     'Best Western Plus Keene Hotel',
                     '401 Winchester St, 603-357-3038. Google lists it at 4.1 stars from about 1,170 reviews.',
                     None),
                    ('Inn · 4.0 stars',
                     'Monadnock Inn',
                     '379 Main St, Jaffrey, 603-532-7800. Google lists it at 4.0 stars from about 166 reviews.',
                     'https://monadnockinn.com/')]},
 'eat': {'title': 'Thai, Italian and a brewery.',
         'intro': 'These have the best Google ratings among Keene restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars', 'Sole’s', '8 Winter St, 716-551-0983. Google lists it at 4.8 stars from about 224 reviews.', None),
                   ('Thai · 4.7 stars', 'Thai Garden', '118 Main St, 603-357-4567. Google lists it at 4.7 stars from about 942 reviews.', None),
                   ('Restaurant · 4.6 stars',
                    'Stage Restaurant',
                    '30 Central Square, 603-357-8389. Google lists it at 4.6 stars from about 1,390 reviews.',
                    'http://www.thestagerestaurant.com/'),
                   ('Italian · 4.6 stars',
                    'Papagallo’s Restaurant',
                    '9 Monadnock Hwy, Swanzey, 603-352-9400. Google lists it at 4.6 stars from about 1,880 reviews.',
                    'https://www.papagallos.com/')]},
 'explore': {'title': 'Main Street and a mountain.',
             'intro': 'We did not verify hours or conditions, so check before you go.',
             'items': [('Central Square and Main Street',
                        'The town’s wide Main Street and Central Square have shops, restaurants and a large common; we did not verify individual '
                        'hours.',
                        'https://keenenh.gov/',
                        'City of Keene'),
                       ('Mount Monadnock',
                        'A popular hiking mountain a short drive south in Jaffrey; check trail and weather conditions, especially in winter.',
                        'https://www.nhstateparks.org/',
                        'NH State Parks'),
                       ('Local museums',
                        'Keene has a children’s museum and local history museum; we did not verify them.',
                        'https://keenenh.gov/',
                        'City of Keene')]},
 'events': {'url': 'https://keenenh.gov/',
            'button': 'See Keene',
            'cards': [('Spring','Mud season','Spring thaw can make trails muddy; check conditions.'),
                      ('Winter', 'Snow', 'Plan for snow and ice; check NOTAMs.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Keene weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Main Street and dinner',
                         [('Morning', 'Land at KEEN, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk Main Street and Central Square.'),
                          ('Evening', 'Dinner at Stage Restaurant or Papagallo’s.')]),
                        ('SUNDAY',
                         'A hike and home',
                         [('Morning', 'Breakfast at Thai Garden or a coffee downtown.'),
                          ('Afternoon', 'A short walk near Monadnock if conditions allow, then fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('24-hour 100LL', 'Self-serve 100LL with a credit card, per AirNav.'),
          ('Cold temperature', 'Altitude corrections may apply in cold weather.'),
          ('Car needed', 'Town and the mountain are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A wide Main Street under Monadnock · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
