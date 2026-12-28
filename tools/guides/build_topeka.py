"""Generate docs/topeka/index.html: Topeka & Brown v. Board of Education (KTOP).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the National Park Service Brown v. Board pages (free admission; hours conflict across NPS sources); fuel provider and after-hours phone from airport directories. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: park visitor center days, Kansas Museum of History hours, FBO hours and prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'topeka',
 'name': 'Topeka & Brown v. Board of Education',
 'state': 'Kansas',
 'number': 407,
 'reviewed': 'December 28, 2026',
 'researched': 'December 28, 2026',
 'airport': 'KTOP',
 'nm': 868,
 'flight_time': '~5 hr 55 <small>min</small>',
 'style': 'Car needed',
 'place': 'Topeka, Kansas',
 'description': 'The Brown v. Board of Education National Historical Park and a downtown restaurant scene, from Topeka’s towered Philip Billard '
                'Municipal airport near the Kansas River.',
 'lede': 'A landmark civil-rights park and downtown dinners.',
 'intro': 'Topeka, the capital of Kansas, sits on the Kansas River about 870 nm from Myrtle Beach. Philip Billard Municipal (KTOP) is a towered '
          'airport on the north side of the river, a short drive from downtown. The Brown v. Board of Education National Historical Park, in the '
          'former Monroe Elementary School, is the main draw, and its admission is free.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered municipal airport near downtown.',
            'intro': 'KTOP has a control tower: tower 118.7 and ground 121.9, both listed 0700 to 1900. Field elevation is about 881 ft. Runway '
                     '13/31 is 5,099 by 100 ft of asphalt with an ILS to runway 13, and runway 18/36 is 4,331 by 75 ft. AirNav lists 100LL and Jet A '
                     'with major airframe and powerplant service, and attendance 0700 to 2000. The FAA data was effective December 24, 2026.',
            'fbo': ['TOP Fuel Service',
                    'Fuel provider listed by AirNav; the after-hours number below comes from the chart supplement',
                    '785-234-2602',
                    'https://www.airnav.com/airport/KTOP'],
            'notes': ['AirNav says for fuel after hours to call 785-234-2602.',
                      'AirNav’s remarks note large and small migratory birds on and near the airport.',
                      'For clearance when the tower is closed, AirNav says to call Kansas City Center at 913-254-8508.',
                      'The field is Philip Billard Municipal, not Forbes Field south of town, which is a separate airport.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown and the park are a short drive across the river from the field. Ask about a courtesy car, or plan on a rental car or '
                      'a ride share.'},
 'stay': {'title': 'Highly rated chains on the west side.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hilton · 4.6 stars',
                     'Homewood Suites by Hilton Topeka',
                     '1519 SW Arrowhead Rd, 785-861-7840. Google lists it at 4.6 stars from about 708 reviews.',
                     None),
                    ('Marriott · 4.4 stars',
                     'SpringHill Suites by Marriott Topeka Southwest',
                     '2745 SW Fairlawn Rd, 785-596-9650. Google lists it at 4.4 stars from about 286 reviews.',
                     None),
                    ('Hilton · 4.3 stars',
                     'Hampton Inn Topeka',
                     '1515 SW Arrowhead Rd, 785-228-0111. Google lists it at 4.3 stars from about 883 reviews.',
                     None),
                    ('Hilton · 4.2 stars',
                     'Hilton Garden Inn Topeka',
                     '1351 SW Arvonia Pl, 785-350-2069. Google lists it at 4.2 stars from about 920 reviews.',
                     None)]},
 'eat': {'title': 'A downtown tavern, Thai and a local favorite.',
         'intro': 'These have the best Google ratings among Topeka restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Downtown · 4.7 stars',
                    'The Wheel Barrel',
                    '925 N Kansas Ave, 785-408-1278. Google lists it at 4.7 stars from about 1,500 reviews.',
                    'http://www.thewheelbarrel.com/'),
                   ('Thai · 4.6 stars',
                    'Tuptim Thai Restaurant',
                    '220 SW 29th St, 785-266-2299. Google lists it at 4.6 stars from about 1,350 reviews.',
                    'http://www.tuptimthaitopeka.com/'),
                   ('American · 4.5 stars',
                    'Jefferson’s',
                    '2915 SW Wanamaker Rd, 785-286-7113. Google lists it at 4.5 stars from about 1,760 reviews.',
                    'https://jeffersons.com/topeka/'),
                   ('Local · 4.4 stars',
                    'The Pennant',
                    '915 S Kansas Ave, 785-286-6808. Google lists it at 4.4 stars from about 3,080 reviews.',
                    'http://www.thepennanttopeka.com/')]},
 'explore': {'title': 'The Brown v. Board park and downtown.',
             'intro': 'Details are from the National Park Service pages in December 2026; its sources disagree on the open days, so call before you '
                      'go.',
             'items': [('Brown v. Board of Education National Historical Park',
                        'At 1515 SE Monroe St, 785-354-4273. The park’s FAQ says admission is free and no entrance pass is needed, with free parking '
                        'across the street. Visitor center hours are 9 a.m. to 5 p.m., but NPS sources differ on whether that is daily or Tuesday to '
                        'Saturday, and it closes January 1, Thanksgiving and December 25. Call to confirm.',
                        'https://www.nps.gov/brvb/planyourvisit/index.htm',
                        'NPS Plan Your Visit'),
                       ('Downtown Topeka',
                        'Kansas Avenue has The Wheel Barrel and The Pennant within a short drive; we did not verify other attractions.',
                        'https://www.visittopeka.com/',
                        'Visit Topeka')]},
 'events': {'url': 'https://www.visittopeka.com/',
            'button': 'See Topeka events',
            'cards': [('Year round', 'The park', 'Free admission; confirm the open days.'),
                      ('Spring and fall', 'Best weather', 'Mild days suit walking tours.'),
                      ('Winter', 'Cold', 'Check the forecast; plains winters are hard.')]},
 'itinerary': {'intro': 'A sample Topeka weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'A landmark and dinner',
                         [('Morning', 'Land at KTOP, fuel up, pick up a car.'),
                          ('Afternoon', 'The Brown v. Board of Education park; call ahead for open days.'),
                          ('Evening', 'Dinner at The Wheel Barrel.')]),
                        ('SUNDAY', 'Downtown and home', [('Morning', 'Brunch, then a walk downtown.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered airport', 'Tower hours are listed 0700 to 1900; check NOTAMs.'),
          ('Billard, not Forbes', 'KTOP is Philip Billard Municipal; Forbes Field is a different airport.'),
          ('Birds', 'AirNav notes migratory birds.'),
          ('Car needed', 'The hotels and park are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
