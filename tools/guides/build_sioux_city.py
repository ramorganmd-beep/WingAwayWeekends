"""Generate docs/sioux-city/index.html: Sioux City & the Lewis and Clark Trail (KSUX).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the Lewis & Clark Interpretive Center and Sioux City Public Museum sites as reported in search results (free admission, closures; hours conflict across sources); FBO name and phone from AirNav, which lists changing operators. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: Interpretive Center hours, Monument hours, FBO hours and services, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'sioux-city',
 'name': 'Sioux City & the Lewis and Clark Trail',
 'state': 'Iowa',
 'number': 404,
 'reviewed': 'December 28, 2026',
 'researched': 'December 28, 2026',
 'airport': 'KSUX',
 'nm': 975,
 'flight_time': '~6 hr 40 <small>min</small>',
 'style': 'Car needed',
 'place': 'Sioux City, Iowa',
 'description': 'Lewis and Clark history, a bluff-top monument and a downtown brewery scene on the Missouri River, from a towered airport with a '
                '9,002-ft runway in northwest Iowa.',
 'lede': 'The Missouri River, Lewis and Clark and a downtown brewery.',
 'intro': 'Sioux City sits where Iowa, Nebraska and South Dakota meet on the Missouri River, about 975 nm from Myrtle Beach, our farthest Iowa guide '
          'and an overnight-leg trip for most flights. Sioux Gateway (KSUX) is a towered airport shared with the Air National Guard, with a 9,002-ft '
          'runway. The Lewis & Clark Interpretive Center and the Sergeant Floyd Monument tell the story of the expedition’s passage here in 1804.',
 'pills': ['History', 'Dining', 'Scenic views'],
 'flight': {'title': 'A towered field shared with the Air National Guard.',
            'intro': 'KSUX has a control tower: tower 118.7 and ground 121.9, both listed 0600 to 2130, with ATIS 119.45 and Sioux City Approach '
                     '124.6. Field elevation is about 1,100 ft. Runway 13/31 is 9,002 by 150 ft of grooved concrete and runway 18/36 is 6,401 by 100 '
                     'ft of grooved asphalt. AirNav lists 100LL and Jet A, with after-hours fuel and support by prior request or call-in, and notes '
                     'a landing fee. The FAA data was effective December 24, 2026.',
            'fbo': ['Hawthorne Global Aviation Services',
                    'Fuel and ground handling; AirNav lists the FBO operator as having changed over time',
                    '712-258-6563',
                    'https://www.airnav.com/airport/KSUX'],
            'notes': ['AirNav’s remarks caution that migratory waterfowl can cause severe bird-watch conditions in spring and fall, and the civilian '
                      'tower does not broadcast the Air Force bird-watch condition; contact airfield management for bird status.',
                      'AirNav says military operations run Tuesday to Friday, and that the Air National Guard ramp needs prior permission; parking '
                      'there is extremely limited.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The airport is southwest of town, and the riverfront, museums and hotels are each a drive away. Ask the FBO about a courtesy '
                      'car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Highly rated chains and a downtown hotel.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('IHG · 4.7 stars',
                     'Staybridge Suites Sioux City Southeast',
                     '5410 Sergeant Rd, 712-244-5333. Google lists it at 4.7 stars from about 201 reviews.',
                     None),
                    ('IHG · 4.6 stars',
                     'Holiday Inn Express & Suites Sioux City - Southern Hills',
                     '4723 Southern Hills Dr, 712-274-0100. Google lists it at 4.6 stars from about 584 reviews.',
                     None),
                    ('Hilton · 4.4 stars',
                     'Hampton Inn & Suites Sioux City South',
                     '5555 Sergeant Rd, 712-587-6984. Google lists it at 4.4 stars from about 770 reviews.',
                     None),
                    ('Downtown · 4.4 stars',
                     'Stoney Creek Hotel Sioux City',
                     '300 3rd St, 712-234-1100. Google lists it at 4.4 stars from about 1,820 reviews.',
                     'https://www.stoneycreekhotels.com/hotel/sioux-city')]},
 'eat': {'title': 'A brewery, diners and a downtown bar and grill.',
         'intro': 'These have the best Google ratings among Sioux City restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Brewery · 4.6 stars',
                    'Marto Brewing Co.',
                    '930 4th St, 712-226-2337. Google lists it at 4.6 stars from about 1,220 reviews.',
                    'http://martobrewing.com/'),
                   ('Family diner · 4.6 stars',
                    'Johnnie Mars Family Restaurant',
                    '2401 5th St, 712-252-7802. Google lists it at 4.6 stars from about 1,860 reviews.',
                    None),
                   ('Bar and grill · 4.6 stars',
                    'The Diving Elk',
                    '1101 4th St, 712-234-0000. Google lists it at 4.6 stars from about 518 reviews.',
                    None),
                   ('Downtown · 4.5 stars',
                    'Buffalo Alice',
                    '1022 4th St, 712-255-4822. Google lists it at 4.5 stars from about 708 reviews.',
                    'http://www.buffaloalice.com/')]},
 'explore': {'title': 'The Lewis and Clark story on the Missouri.',
             'intro': 'Details are from each site as reported in December 2026; hours conflict across sources, so check before you go.',
             'items': [('Sioux City Lewis & Clark Interpretive Center',
                        'The center’s site says admission is free and lists closures on New Year’s Day, Easter, Thanksgiving, Christmas Eve and '
                        'Christmas Day. Listed hours vary between sources, so call 712-224-5242 before you go.',
                        'https://www.siouxcitylcic.com/',
                        'Interpretive Center'),
                       ('Sergeant Floyd Monument',
                        'A bluff-top monument to the only member of the Lewis and Clark expedition who died on the trip; it is in a city park, and '
                        'sources disagree on the address and hours, so check before you go.',
                        'https://www.nps.gov/places/sergeant-floyd-monument.htm',
                        'NPS'),
                       ('Sergeant Floyd River Museum & Welcome Center',
                        'A riverboat museum listed daily 10 a.m. to 4 p.m. with free admission, closed on major holidays.',
                        'https://siouxcitymuseum.org/sergeant-floyd-river-museum',
                        'Sioux City museum'),
                       ('Downtown Sioux City',
                        'Fourth Street has Marto Brewing, The Diving Elk and Buffalo Alice within a few blocks.',
                        'https://www.siouxcitytourism.com/',
                        'Sioux City tourism')]},
 'events': {'url': 'https://www.siouxcitytourism.com/',
            'button': 'See Sioux City events',
            'cards': [('Year round', 'Interpretive Center', 'Free admission; check holidays.'),
                      ('Spring and fall', 'Migratory birds', 'Waterfowl can affect airport operations; allow extra margin.'),
                      ('Winter', 'Cold', 'Northwest Iowa winters are hard; check the forecast.')]},
 'itinerary': {'intro': 'A sample Sioux City weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Lewis and Clark',
                         [('Morning', 'Land at KSUX, fuel up, pick up a car.'),
                          ('Afternoon', 'The Interpretive Center and the Sergeant Floyd Monument.'),
                          ('Evening', 'Dinner at Marto Brewing.')]),
                        ('SUNDAY',
                         'The riverboat museum and home',
                         [('Morning', 'The Sergeant Floyd River Museum, open daily 10 to 4.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered, shared field', 'Air National Guard operations; check NOTAMs and the tower hours (0600 to 2130).'),
          ('Birds', 'Migratory waterfowl can cause severe bird conditions in spring and fall.'),
          ('Landing fee', 'AirNav notes a landing fee.'),
          ('Car needed', 'The sights are spread out.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and the river · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
