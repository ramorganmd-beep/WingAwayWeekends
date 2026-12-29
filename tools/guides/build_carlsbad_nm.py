"""Generate docs/carlsbad-nm/index.html: Carlsbad & the Caverns (KCNM).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from AirNav and the city.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'carlsbad-nm',
 'name': 'Carlsbad & the Caverns',
 'state': 'New Mexico',
 'number': 446,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KCNM',
 'nm': 1275,
 'flight_time': '~8 hr 40 <small>min</small>',
 'style': 'Car needed',
 'place': 'Carlsbad, New Mexico',
 'description': 'The gateway to Carlsbad Caverns National Park, from a field with a 7,854-ft approach-lit runway and an FBO that sells fuel around '
                'the clock by call-out.',
 'lede': 'The gateway to a huge cave and its bat flights.',
 'intro': 'Carlsbad sits in the Pecos Valley of southeastern New Mexico and is the nearest town to Carlsbad Caverns National Park and Guadalupe '
          'Mountains. Cavern City Air Terminal (KCNM) is a non-towered field with four runways, the longest 7,854 ft with an approach lighting '
          'system, and Chandler Aviation as the FBO.',
 'pills': ['Outdoors', 'Scenic views', 'Dining'],
 'flight': {'title': 'A 7,854-ft approach-lit runway and an FBO with after-hours fuel by phone.',
            'intro': 'KCNM has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 118.375. Field elevation is about 3,295 ft. Runway '
                     '3/21 is 7,854 by 150 ft of asphalt with a MALSR on runway 3; the others are 14R/32L at 5,837 ft, 8/26 at 5,334 ft and 14L/32R '
                     'at 4,616 ft. AirNav lists 100LL and Jet A-1+, with fuel after hours and on weekends by calling 575-887-1500. Attendance is '
                     'Monday to Friday 0600 to 2000 and weekends 0700 to 1700. The FAA data was effective December 24, 2026.',
            'fbo': ['Chandler Aviation', '1505 A Terminal Dr, per airport directories', '575-887-1500', 'https://www.airnav.com/airport/KCNM'],
            'notes': ['AirNav notes oil derricks near the airport and says the surface is not maintained when unattended during certain overnight '
                      'hours; check the listing.',
                      'Directories list a different phone for a Chandler listing; 575-887-1500 is the number AirNav and the city list.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Town and the caverns are a drive from the field. We did not confirm a courtesy car, so plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Carlsbad.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Candlewood · 4.7 stars',
                     'Candlewood Suites Carlsbad South',
                     '3711 San Jose Blvd, 575-941-3711. Google lists it at 4.7 stars from about 238 reviews.',
                     None),
                    ('Inn · 4.6 stars',
                     'Karbani Inn',
                     'Carlsbad, 575-200-0284. Google lists it at 4.6 stars from about 537 reviews.',
                     'https://karbaniinn.com/'),
                    ('Hyatt House · 4.5 stars',
                     'Hyatt House Carlsbad',
                     '4019 National Parks Hwy, 575-689-6700. Google lists it at 4.5 stars from about 319 reviews.',
                     None),
                    ('Comfort Suites · 4.4 stars',
                     'Comfort Suites Carlsbad',
                     '2600 W Pierce St, 575-725-2134. Google lists it at 4.4 stars from about 704 reviews.',
                     None)]},
 'eat': {'title': 'Italian, Mexican and a brewery.',
         'intro': 'These have the best Google ratings among Carlsbad restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Italian · 4.6 stars',
                    'Joe’s Italian Carlsbad',
                    '2212 W Lea St, 575-706-8454. Google lists it at 4.6 stars from about 395 reviews.',
                    'https://joescarlsbad.com/'),
                   ('Mexican · 4.5 stars',
                    'El Charro',
                    '1302 S Canal St, 575-361-4724. Google lists it at 4.5 stars from about 1,635 reviews.',
                    None),
                   ('Hotel restaurant · 4.5 stars',
                    'The Trinity Hotel & Restaurant',
                    '201 S Canal St, 575-234-9891. Google lists it at 4.5 stars from about 1,296 reviews.',
                    'http://www.thetrinityhotel.com/'),
                   ('Brewery · 4.4 stars',
                    'Guadalupe Mountain Brewing Co',
                    '3324 National Parks Hwy, 575-887-8747. Google lists it at 4.4 stars from about 963 reviews.',
                    None)]},
 'explore': {'title': 'A giant cave and a desert park.',
             'intro': 'We did not verify hours, tour reservations or the bat-flight season, so check before you go.',
             'items': [('Carlsbad Caverns National Park',
                        'A large cave system south of town; check the National Park Service site for hours, tickets and tour reservations.',
                        'https://www.nps.gov/cave/',
                        'NPS'),
                       ('Bat flight',
                        'Seasonal evening flights of bats leaving the cave are a park draw; check the schedule and season.',
                        'https://www.nps.gov/cave/',
                        'NPS'),
                       ('Guadalupe Mountains',
                        'The park and mountains south of the caverns offer desert hiking; check conditions.',
                        'https://www.nps.gov/gumo/',
                        'NPS')]},
 'events': {'url': 'https://www.nps.gov/cave/',
            'button': 'See the park',
            'cards': [('Summer', 'Bat flights', 'Evening bat flights run in the warm season; confirm the schedule.'),
                      ('Winter', 'Mild cave visits', 'The cave stays cool year-round; the surface is mild in winter.'),
                      ('Summer', 'Heat', 'Surface temperatures are hot; fly early.')]},
 'itinerary': {'intro': 'A sample Carlsbad weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The caverns',
                         [('Morning', 'Land at KCNM, fuel up, pick up a car.'),
                          ('Afternoon', 'Carlsbad Caverns.'),
                          ('Evening', 'Dinner at The Trinity.')]),
                        ('SUNDAY', 'The desert and home', [('Morning', 'A short hike in the park.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Density altitude', 'The field sits near 3,300 ft; summer afternoons add density altitude.'),
          ('Oil derricks', 'Oil derricks are near the airport.'),
          ('Car needed', 'The park is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The gateway to a huge cave and its bat flights · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
