"""Generate docs/helena/index.html: Helena & Last Chance Gulch (KHLN).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'helena',
 'name': 'Helena & Last Chance Gulch',
 'state': 'Montana',
 'number': 452,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KHLN',
 'nm': 1687,
 'flight_time': '~11 hr 29 <small>min</small>',
 'style': 'Car needed',
 'place': 'Helena, Montana',
 'description': 'Montana’s capital, a gold-rush city with a domed capitol and a pedestrian-friendly Last Chance Gulch, from a towered field with a '
                '9,000-ft runway.',
 'lede': 'A gold-rush capital with a domed capitol.',
 'intro': 'Helena is Montana’s capital, founded in a gold rush, with a historic downtown along Last Chance Gulch, a domed state capitol and mountain '
          'trails close to town. Helena Regional (KHLN) is a towered field about two miles northeast of town, with a 9,000-ft runway and Skyservice '
          'as the FBO.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered field with a 9,000-ft runway, two miles from town.',
            'intro': 'KHLN has a control tower; the ATIS and ASOS are 120.4 and the CTAF is 118.3 when the tower is closed. Field elevation is about '
                     '3,877 ft. Runway 9/27 is 9,000 by 150 ft of asphalt with a MALSR on runway 27 when the tower is closed; the other runways are '
                     '5/23 at 4,644 ft and 17/35 at 2,989 ft, plus a short turf strip. AirNav lists 100, 100LL and Jet A, major airframe service and '
                     'attendance from 0500 to 0100. Flight notification service (ADCUS) is available. The FAA data was effective December 24, 2026.',
            'fbo': ['Skyservice Helena',
                    '2430 Airport Rd, per airport directories',
                    '406-442-2190',
                    'https://www.airnav.com/airport/KHLN/SKYSERVICE'],
            'notes': ['AirNav notes a National Guard operation on the field; check NOTAMs.',
                      'Some older listings still show the Exec Air name; directories list the current FBO as Skyservice at 406-442-2190.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown is a short drive from the field. Ask Skyservice about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Helena.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Historic · 4.5 stars',
                     'Best Western Premier Helena Great Northern Hotel',
                     '835 Great Northern Blvd, 406-457-5500. Google lists it at 4.5 stars from about 1,070 reviews.',
                     None),
                    ('Home2 · 4.5 stars',
                     'Home2 Suites by Hilton Helena',
                     '3325 N Sanders St, 406-502-2222. Google lists it at 4.5 stars from about 566 reviews.',
                     None),
                    ('Residence Inn · 4.5 stars',
                     'Residence Inn by Marriott Helena',
                     '2500 E Custer Ave, 406-443-8010. Google lists it at 4.5 stars from about 552 reviews.',
                     None),
                    ('DoubleTree · 4.4 stars',
                     'DoubleTree by Hilton Helena Downtown',
                     '22 N Last Chance Gulch, 406-204-4164. Google lists it at 4.4 stars from about 412 reviews.',
                     None)]},
 'eat': {'title': 'Downtown on Last Chance Gulch.',
         'intro': 'These have the best Google ratings among Helena restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Kitchen · 4.7 stars',
                    'The Hopper Kitchen & Market',
                    '40 N Last Chance Gulch, 406-457-5544. Google lists it at 4.7 stars from about 371 reviews.',
                    'http://www.hopperhelena.com/'),
                   ('Italian · 4.7 stars',
                    'Lucca’s',
                    '56 N Last Chance Gulch, 406-457-8311. Google lists it at 4.7 stars from about 481 reviews.',
                    'https://www.luccasitalian.com/'),
                   ('Pizza · 4.6 stars',
                    'Bullman’s',
                    '1130 Helena Ave, 406-443-0004. Google lists it at 4.6 stars from about 1,060 reviews.',
                    'http://www.bullmanspizza.com/'),
                   ('Restaurant · 4.5 stars',
                    'On Broadway',
                    '106 E Broadway St, 406-443-1929. Google lists it at 4.5 stars from about 1,100 reviews.',
                    'http://www.onbroadwayinhelena.com/')]},
 'explore': {'title': 'A capitol, a historic gulch and mountain trails.',
             'intro': 'We did not verify hours or tour schedules, so check before you go.',
             'items': [('Montana State Capitol', 'The domed capitol; check the state site for tour times.', 'https://mt.gov/', 'State of Montana'),
                       ('Last Chance Gulch',
                        'The historic main street follows the old gold-rush gulch; we did not verify individual hours.',
                        'https://www.visithelena.com/',
                        'Visit Helena'),
                       ('Mount Helena and trails',
                        'Trails climb from the edge of town; check conditions.',
                        'https://www.visithelena.com/',
                        'Visit Helena')]},
 'events': {'url': 'https://www.visithelena.com/',
            'button': 'See Visit Helena',
            'cards': [('Summer', 'Trails and the lake', 'Summer is the main outdoor season.'),
                      ('Fall', 'Cool and clear', 'Fall is quiet and bright.'),
                      ('Winter', 'Cold and snow', 'Winter is cold with snow; check forecasts.')]},
 'itinerary': {'intro': 'A sample Helena weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The gulch and the capitol',
                         [('Morning', 'Land at KHLN, fuel up, get downtown.'),
                          ('Afternoon', 'The state capitol and Last Chance Gulch.'),
                          ('Evening', 'Dinner at Lucca’s.')]),
                        ('SUNDAY', 'A trail and home', [('Morning', 'A short hike on Mount Helena.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'Use CTAF 118.3 when the tower is closed.'),
          ('Winter', 'Cold weather and snow; check forecasts.'),
          ('Mountains', 'Terrain surrounds the valley; plan routes accordingly.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A gold-rush capital with a domed capitol · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
