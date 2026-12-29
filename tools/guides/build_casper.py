"""Generate docs/casper/index.html: Casper & the Oregon Trail (KCPR).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'casper',
 'name': 'Casper & the Oregon Trail',
 'state': 'Wyoming',
 'number': 460,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KCPR',
 'nm': 1402,
 'flight_time': '~9 hr 32 <small>min</small>',
 'style': 'Car needed',
 'place': 'Casper, Wyoming',
 'description': 'A North Platte River city on the emigrant trails, with a trails interpretive center and a fort museum, from a towered field with a '
                '10,165-ft runway.',
 'lede': 'A river city on the emigrant trails.',
 'intro': 'Casper is a North Platte River city in central Wyoming on the old Oregon, Mormon and California trails, with a national historic trails '
          'interpretive center, a reconstructed fort and mountain trails on Casper Mountain. Casper/Natrona County International (KCPR) is a towered '
          'field about seven miles northwest of town with a 10,165-ft runway and two FBOs, Aero Center and Atlantic Aviation.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A towered field with a 10,165-ft runway and two FBOs.',
            'intro': 'KCPR has a control tower; the ATIS is 126.15 and the CTAF is 118.3 when the tower is closed. Field elevation is 5,344 ft. '
                     'Runway 3/21 is 10,165 by 150 ft and 8/26 is 8,679 by 150 ft, both grooved asphalt, with approach lighting on runways 3 and 8 '
                     'when the tower is closed. AirNav lists 100LL and Jet A, major airframe service and continuous attendance, and notes a 225-ft '
                     'crane about a nautical mile northeast of the airport. The FAA data was effective December 24, 2026.',
            'fbo': ['Aero Center', 'Directories list 307-233-8420', '307-233-8420', 'https://www.airnav.com/airport/KCPR/AEROCENTER'],
            'notes': ['Atlantic Aviation is the other FBO; directories list 307-472-3400.',
                      'Density altitude matters at 5,344 ft, and Wyoming wind can be strong; check gusts.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Town is about seven miles from the field. Ask an FBO about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Casper.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Residence Inn · 4.6 stars',
                     'Residence Inn by Marriott Casper',
                     '4930 E 2nd St, 307-234-9008. Google lists it at 4.6 stars from about 499 reviews.',
                     None),
                    ('Hampton · 4.5 stars',
                     'Hampton Inn & Suites Casper',
                     '1100 N Poplar St, 307-235-6668. Google lists it at 4.5 stars from about 776 reviews.',
                     None),
                    ('Best Western · 4.5 stars',
                     'Best Western Plus Casper Inn & Suites',
                     '651 Granite Peak Dr, 307-472-1120. Google lists it at 4.5 stars from about 1,170 reviews.',
                     None),
                    ('Quality Inn · 4.4 stars',
                     'Quality Inn & Suites Casper near Event Center',
                     '821 N Poplar St, 307-458-1963. Google lists it at 4.4 stars from about 756 reviews.',
                     None)]},
 'eat': {'title': 'Breakfast spots and steakhouses.',
         'intro': 'These have the best Google ratings among Casper restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Sherrie’s Place',
                    '310 W Yellowstone Hwy, 307-235-3513. Google lists it at 4.8 stars from about 1,260 reviews.',
                    None),
                   ('Cafe · 4.8 stars',
                    'Eggington’s',
                    '229 E 2nd St, 307-265-8700. Google lists it at 4.8 stars from about 2,500 reviews.',
                    'http://www.eggingtons.com/'),
                   ('Restaurant · 4.7 stars',
                    'Sweet Zoey',
                    '632 CY Ave, 307-333-4307. Google lists it at 4.7 stars from about 853 reviews.',
                    'https://sweetzoey.com/'),
                   ('Steakhouse · 4.6 stars',
                    'Silver Fox Steakhouse',
                    '3422 Energy Ln, 307-235-3000. Google lists it at 4.6 stars from about 1,370 reviews.',
                    'http://www.silverfoxcasper.com/')]},
 'explore': {'title': 'Emigrant trails and a reconstructed fort.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('National Historic Trails Interpretive Center',
                        'A BLM center on the Oregon, Mormon, California and Pony Express trails; check hours.',
                        'https://www.blm.gov/',
                        'BLM'),
                       ('Fort Caspar Museum',
                        'A reconstructed fort and museum on the North Platte; check hours.',
                        'https://fortcasparwyoming.com/',
                        'Fort Caspar Museum'),
                       ('Casper Mountain', 'Trails and views above town; check conditions.', 'https://visitcasper.com/', 'Visit Casper')]},
 'events': {'url': 'https://visitcasper.com/',
            'button': 'See Visit Casper',
            'cards': [('Summer', 'Trails and the river', 'Summer is the main outdoor season.'),
                      ('Fall', 'Cool and clear', 'Fall is quiet and bright.'),
                      ('Winter', 'Cold and wind', 'Winter is cold and windy; check forecasts.')]},
 'itinerary': {'intro': 'A sample Casper weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The trails',
                         [('Morning', 'Land at KCPR, fuel up, pick up a car.'),
                          ('Afternoon', 'The trails center and Fort Caspar.'),
                          ('Evening', 'Dinner at Silver Fox.')]),
                        ('SUNDAY', 'The mountain and home', [('Morning', 'A drive up Casper Mountain.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'Use CTAF 118.3 when the tower is closed.'),
          ('Wind', 'Wyoming wind is common; check gusts.'),
          ('Density altitude', 'The field sits above 5,300 ft.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river city on the emigrant trails · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
