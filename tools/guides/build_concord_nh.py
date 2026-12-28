"""Generate docs/concord-nh/index.html: Concord & the State House (KCON).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Concord Aviation Services phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'concord-nh',
 'name': 'Concord & the State House',
 'state': 'New Hampshire',
 'number': 428,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KCON',
 'nm': 669,
 'flight_time': '~4 hr 33 <small>min</small>',
 'style': 'Car needed',
 'place': 'Concord, New Hampshire',
 'description': 'A small capital with a historic State House, a space discovery center and a Shaker village nearby, from an airport with an approach '
                'lighting system and 24-hour self-serve 100LL.',
 'lede': 'A small capital and a space center.',
 'intro': 'Concord is New Hampshire’s capital, a compact city on the Merrimack River with the State House, the McAuliffe-Shepard Discovery Center '
          'and a good set of restaurants along Main Street. Concord Municipal (KCON) is a non-towered airport with a 6,005-ft runway, an approach '
          'lighting system on runway 35 and Concord Aviation Services on the field.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A 6,005-ft runway, an approach lighting system and 24-hour 100LL.',
            'intro': 'KCON has no control tower; the CTAF and UNICOM are 122.7, with an ASOS on 132.325. Field elevation is about 342 ft. Runway '
                     '17/35 is 6,005 by 100 ft of asphalt with a MALSR on runway 35, and runway 12/30 is 3,200 by 75 ft. AirNav lists 100LL and Jet '
                     'A, attendance 0700 to 1700 except Thanksgiving, Christmas and New Year’s Day, self-serve 100LL available 24 hours with a '
                     'credit card, and Jet A after hours by calling 603-228-2267. The FAA data was effective December 24, 2026.',
            'fbo': ['Concord Aviation Services',
                    'The FBO on the field; the after-hours line is 603-228-2267',
                    '603-229-1760',
                    'https://www.airnav.com/airport/KCON'],
            'notes': ['AirNav notes wildlife on and near the airport, and that operations on the National Guard taxiway and ramp are prohibited '
                      'without prior coordination.',
                      'For a clearance, AirNav lists Boston Approach at 603-594-5552.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Concord is a short drive from the field. Ask Concord Aviation Services about a courtesy car, or plan on a rental car '
                      'or a ride share.'},
 'stay': {'title': 'Where to stay near Concord.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Farm inn · 4.9 stars',
                     'Miles Smith Farm',
                     '55 Whitehouse Rd, Loudon, 603-892-6863. Google lists it at 4.9 stars from about 175 reviews.',
                     'https://www.milessmithfarm.com/'),
                    ('Downtown · 4.6 stars',
                     'The Hotel Concord',
                     '11 S Main St, 603-504-3500. Google lists it at 4.6 stars from about 497 reviews.',
                     'http://www.hotelconcordnh.com/'),
                    ('Historic · 4.4 stars',
                     'The Centennial Hotel',
                     '96 Pleasant St, 603-227-9000. Google lists it at 4.4 stars from about 573 reviews.',
                     'https://www.thecentennialhotel.com/'),
                    ('Tru · 4.4 stars',
                     'Tru by Hilton Concord',
                     '406 S Main St, 603-931-1878. Google lists it at 4.4 stars from about 474 reviews.',
                     None)]},
 'eat': {'title': 'Locally sourced dining and a steak sandwich.',
         'intro': 'These have the best Google ratings among Concord restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Kitchen · 4.7 stars',
                    'Revival Kitchen and Bar',
                    '11 Depot St, 603-715-5723. Google lists it at 4.7 stars from about 723 reviews.',
                    'https://www.revivalkitchennh.com/'),
                   ('Italian · 4.6 stars',
                    'Evviva Trattoria',
                    '16 Merchants Way, 603-369-4849. Google lists it at 4.6 stars from about 327 reviews.',
                    'https://www.evvivatrattoria.com/'),
                   ('Sandwiches · 4.6 stars',
                    'Beefside',
                    '106 Manchester St, 603-228-0208. Google lists it at 4.6 stars from about 2,130 reviews.',
                    'http://beefsidenh.com/'),
                   ('Pub · 4.5 stars',
                    'Red Blazer Restaurant & Pub',
                    '72 Manchester St, 603-224-4101. Google lists it at 4.5 stars from about 3,080 reviews.',
                    'http://www.theredblazer.com/')]},
 'explore': {'title': 'The State House and a planetarium.',
             'intro': 'We did not verify hours or tour schedules, so check before you go.',
             'items': [('New Hampshire State House',
                        'The seat of state government on Main Street; check the visitor schedule for self-guided and guided visits.',
                        'https://www.gencourt.state.nh.us/',
                        'NH General Court'),
                       ('McAuliffe-Shepard Discovery Center',
                        'A science and space center with a planetarium honoring Christa McAuliffe and Alan Shepard; check its hours and show times.',
                        'https://starhop.com/',
                        'Discovery Center'),
                       ('Canterbury Shaker Village',
                        'A Shaker village museum a short drive north; hours are seasonal, so check first.',
                        'https://www.shakers.org/',
                        'Canterbury Shaker Village')]},
 'events': {'url': 'https://www.visitnh.gov/',
            'button': 'See New Hampshire events',
            'cards': [('Winter', 'Quiet season', 'Check hours before visiting.'),
                      ('Spring', 'Legislative session', 'The State House is busy while the legislature meets.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Concord weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The capital',
                         [('Morning', 'Land at KCON, fuel up, pick up a car.'),
                          ('Afternoon', 'The State House and downtown, then the Discovery Center.'),
                          ('Evening', 'Dinner at Revival Kitchen and Bar.')]),
                        ('SUNDAY',
                         'A Shaker village and home',
                         [('Morning', 'Breakfast on Main Street.'), ('Afternoon', 'Canterbury Shaker Village if open, then fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.7; check NOTAMs.'),
          ('24-hour 100LL', 'Self-serve 100LL with a credit card, per AirNav.'),
          ('Guard ramp', 'Operations on the National Guard ramp need prior coordination.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A small capital and a space center · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
