"""Generate docs/hutchinson/index.html: Hutchinson, the Cosmosphere & Salt Mine (KHUT).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Wells Aircraft phone from airport directories; Strataca hours as reported across sources that disagree. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: Cosmosphere hours and admission, Strataca admission, FBO hours, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hutchinson',
 'name': 'Hutchinson, the Cosmosphere & the Salt Mine',
 'state': 'Kansas',
 'number': 405,
 'reviewed': 'December 28, 2026',
 'researched': 'December 28, 2026',
 'airport': 'KHUT',
 'nm': 956,
 'flight_time': '~6 hr 30 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hutchinson, Kansas',
 'description': 'A space museum and a salt mine 650 feet underground in central Kansas, from a towered airport with an ILS and a Wells Aircraft FBO.',
 'lede': 'A space museum and a salt mine 650 feet down.',
 'intro': 'Hutchinson sits in central Kansas, about 955 nm from Myrtle Beach, an overnight leg for most flights. Hutchinson Regional (KHUT) is a '
          'towered airport with an ILS and a 7,003-ft runway. The Cosmosphere, a space museum, and Strataca, a salt mine museum, are the reasons to '
          'come, and the restaurants below have some of the best Google ratings in town.',
 'pills': ['Aviation museums', 'History', 'Dining'],
 'flight': {'title': 'A towered airport with an ILS.',
            'intro': 'KHUT has a control tower: tower 118.5 and ground 121.9, both listed 0600 to 2200, with ATIS 124.25 and Wichita Approach 125.5. '
                     'Field elevation is about 1,540 ft. Runway 13/31 is 7,003 by 100 ft of asphalt with an ILS to runway 13; runway 4/22 is 4,405 '
                     'by 100 ft and runway 17/35 is 4,012 by 75 ft of concrete. AirNav lists 100LL and Jet A, with 100LL self-service north of the '
                     'transient apron, and attendance Monday to Friday 0800 to 1800 and weekends 0800 to 1700. The FAA data was effective December '
                     '24, 2026.',
            'fbo': ['Wells Aircraft', 'Fuel and services, per airport directories', '620-663-1546', 'https://www.airnav.com/airport/KHUT'],
            'notes': ['AirNav lists the attendant after hours at 620-663-1546.',
                      'AirNav’s remarks note migratory birds on and near the airport and crossing runways used for taxiing.',
                      'For clearance when the tower is closed, AirNav says to call Wichita Approach at 316-350-1520.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The Cosmosphere and Strataca are in and around town, a short drive from the field. Ask the FBO about a courtesy car, or plan '
                      'on a rental car or a ride share.'},
 'stay': {'title': 'Chain hotels and a country bed and breakfast.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Country inn · 4.7 stars',
                     'Hedrick’s Bed & Breakfast Inn',
                     '7910 N Roy L Smith Rd, Nickerson, 888-489-8039. Google lists it at 4.7 stars from about 170 reviews.',
                     'http://hedricks.com/'),
                    ('Hilton · 4.3 stars',
                     'Hampton Inn Hutchinson',
                     '1401 1/2 E 11th Ave, 620-665-9800. Google lists it at 4.3 stars from about 510 reviews.',
                     None),
                    ('Choice · 4.2 stars',
                     'Comfort Inn & Suites Hutchinson',
                     '1601 Super Plaza Ave, 620-669-5200. Google lists it at 4.2 stars from about 544 reviews.',
                     None),
                    ('IHG · 4.1 stars',
                     'Holiday Inn Express Hutchinson',
                     '911 Porter St, 620-259-8656. Google lists it at 4.1 stars from about 582 reviews.',
                     None)]},
 'eat': {'title': 'Steaks, a brewery and a local favorite.',
         'intro': 'These have the best Google ratings among Hutchinson restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Steak · 4.6 stars',
                    'Skaets Steak Shop',
                    '2300 N Main St, 620-662-9845. Google lists it at 4.6 stars from about 1,330 reviews.',
                    'http://skaetssteakshop.com/'),
                   ('American · 4.5 stars',
                    'Bogey’s',
                    '1718 N Plum St, 620-665-8189. Google lists it at 4.5 stars from about 2,160 reviews.',
                    'https://www.bogeysonline.com/'),
                   ('Brewery · 4.4 stars',
                    'Salt City Brewing Company',
                    '514 N Main St, 620-888-5326. Google lists it at 4.4 stars from about 881 reviews.',
                    'http://www.saltcitybrewing.com/'),
                   ('Italian · 4.5 stars',
                    'Roma’s Italian Restaurant',
                    '216 N Main St, 620-500-2222. Google lists it at 4.5 stars from about 286 reviews.',
                    None)]},
 'explore': {'title': 'A space museum and a salt mine.',
             'intro': 'We could not confirm the Cosmosphere’s hours or either museum’s current admission, so check the sites before you go.',
             'items': [('Cosmosphere',
                        'A space museum in Hutchinson; we found no reliable hours or admission, so check its site or call.',
                        'https://cosmo.org/',
                        'Cosmosphere'),
                       ('Strataca, the Kansas Underground Salt Museum',
                        'A salt mine museum 650 feet underground. Listed hours conflict between sources, with one listing Wednesday to Saturday 9 to '
                        '5 and Sunday 1 to 5 and others Tuesday to Saturday, so confirm on its site; the site also mentions seasonal summer hours.',
                        'https://underkansas.org/your-visit/',
                        'Strataca'),
                       ('Downtown Hutchinson',
                        'Main Street has Salt City Brewing and Roma’s within a few blocks.',
                        'https://www.visithutch.com/',
                        'Visit Hutch')]},
 'events': {'url': 'https://www.visithutch.com/',
            'button': 'See Hutchinson events',
            'cards': [('Year round', 'Cosmosphere and Strataca', 'Both are open year round; check holiday hours.'),
                      ('Early September', 'Kansas State Fair', 'The fair runs in Hutchinson each fall; confirm dates.'),
                      ('Winter', 'Cold', 'Check the forecast; plains winters are hard.')]},
 'itinerary': {'intro': 'A sample Hutchinson weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Space and salt',
                         [('Morning', 'Land at KHUT, fuel at Wells Aircraft, pick up a car.'),
                          ('Afternoon', 'The Cosmosphere, then Strataca.'),
                          ('Evening', 'Dinner at Skaets Steak Shop.')]),
                        ('SUNDAY',
                         'Downtown and home',
                         [('Morning', 'Brunch, then a walk on Main Street.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered airport', 'Tower hours are listed 0600 to 2200; check NOTAMs.'),
          ('Birds', 'AirNav notes migratory birds.'),
          ('Check hours', 'Cosmosphere and Strataca hours were not confirmed.'),
          ('Car needed', 'The museums are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Space and salt · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
