"""Generate docs/winnipeg/index.html: Winnipeg & The Forks (CYWG).

Facts checked Dec 29, 2026 from: airport directories (airport), CBSA and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'winnipeg',
 'name': 'Winnipeg & The Forks',
 'state': 'Manitoba',
 'number': 474,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYWG',
 'nm': 1266,
 'flight_time': '~8 hr 37 <small>min</small>',
 'style': 'Car needed',
 'place': 'Winnipeg, Manitoba',
 'description': 'A prairie capital at the meeting of two rivers: The Forks, the Canadian Museum for Human Rights, the Exchange District and '
                'Assiniboine Park, reached from an international airport with two FBOs and on-site customs.',
 'lede': 'A river-city capital with a customs airport.',
 'intro': 'Winnipeg is the capital of Manitoba, built where the Red and Assiniboine rivers meet. The Forks, a riverside market and park, is the '
          'centre of the city’s visitor life, with the Canadian Museum for Human Rights, the Exchange District’s historic warehouses and Assiniboine '
          'Park nearby. James Armstrong Richardson International (CYWG) has general aviation FBOs and on-site customs. Canada is an international '
          'flight, so read the border box first.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'An international airport with two FBOs.',
            'intro': 'CYWG is a towered international airport at about 784 ft. Directories list Avflight Winnipeg (24-hour FBO services) and Fast '
                     'Air Jet Centre, with avgas and jet fuel. CBSA has designated customs controlled areas at the airport. We did not verify phone '
                     'numbers or fees. Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; we did not have FAA or '
                     'AirNav data for this field.',
            'fbo': ['Avflight Winnipeg and Fast Air Jet Centre',
                    'Directories list both; we did not verify phone numbers',
                    '',
                    'https://acejet.com/airports/cywg/fbos/'],
            'notes': ['CYWG has on-site customs per CBSA and directories; confirm hours and your CANPASS call with CBSA before you arrive.',
                      'This is a busy airline airport; expect a tower, ground control and instructions to the FBO ramp.',
                      'We did not verify fuel prices, handling or parking fees; ask the FBO ahead.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown and The Forks are a short drive from the airport. We did not verify a rental desk at the FBOs; ask when you call, or '
                      'take a taxi.'},
 'stay': {'title': 'Where to stay near Winnipeg.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.4 stars',
                     'Inn at the Forks',
                     'A hotel at The Forks market. Google lists it at 4.4 stars from about 1,840 reviews. 204-942-6555.',
                     'https://www.innforks.com/'),
                    ('Historic · 4.4 stars',
                     'The Fort Garry Hotel, Spa and Conference Centre',
                     'The city’s grand historic hotel. Google lists it at 4.4 stars from about 3,190 reviews. 800-665-8088.',
                     'http://www.fortgarryhotel.com/'),
                    ('Downtown · 4.6 stars',
                     'Hampton Inn by Hilton Winnipeg Downtown',
                     'Google lists it at 4.6 stars from about 211 reviews. 204-942-0101.',
                     'https://www.hilton.com/'),
                    ('Downtown · 4.4 stars',
                     'Delta Hotels Winnipeg',
                     'Google lists it at 4.4 stars from about 2,230 reviews. 204-942-0551.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Tea rooms, pubs and tasting menus in the Exchange District.',
         'intro': 'These have the best Google ratings among Winnipeg restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Tea room · 4.8 stars',
                    'Amsterdam Tea Room and Bar',
                    'Google lists it at 4.8 stars from about 1,170 reviews. 204-946-1777.',
                    'http://www.amsterdamtearoom.com/'),
                   ('Pub · 4.7 stars',
                    'LOCAL Public Eatery',
                    'Google lists it at 4.7 stars from about 2,170 reviews. 204-557-1729.',
                    'https://localpubliceatery.com/neighbourhoods'),
                   ('Dinner · 4.6 stars',
                    'Deer + Almond',
                    'Google lists it at 4.6 stars from about 855 reviews. 204-504-8562.',
                    'http://www.deerandalmond.com/'),
                   ('Italian · 4.6 stars',
                    'Borgo Antico',
                    'Google lists it at 4.6 stars from about 194 reviews. 204-942-3663.',
                    'https://borgoanticowpg.com/')]},
 'explore': {'title': 'A riverside market, a museum and a historic district.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('The Forks',
                        'A riverside market and park at the meeting of the rivers.',
                        'https://www.google.com/maps/search/?api=1&query=The%20Forks%20Winnipeg',
                        'Map'),
                       ('Canadian Museum for Human Rights',
                        'A national museum at The Forks.',
                        'https://www.google.com/maps/search/?api=1&query=Canadian%20Museum%20for%20Human%20Rights%20Winnipeg',
                        'Map'),
                       ('Exchange District',
                        'Historic warehouses, shops and restaurants.',
                        'https://www.google.com/maps/search/?api=1&query=Exchange%20District%20Winnipeg',
                        'Map'),
                       ('Assiniboine Park',
                        'A large park with a zoo and gardens.',
                        'https://www.google.com/maps/search/?api=1&query=Assiniboine%20Park%20Winnipeg',
                        'Map')]},
 'events': {'url': 'https://www.tourismwinnipeg.com/',
            'button': 'See Tourism Winnipeg',
            'cards': [('Summer', 'Festival season', 'Winnipeg has a busy summer of outdoor events; check dates.'),
                      ('Winter', 'Very cold', 'Winters are very cold; plan for de-icing.'),
                      ('Year-round', 'Weather', 'Prairie weather changes quickly.')]},
 'itinerary': {'intro': 'A sample Winnipeg weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The Forks and the museum',
                         [('Morning', 'Fly in, clear customs and check in.'),
                          ('Afternoon', 'The Forks and the Museum for Human Rights.'),
                          ('Evening', 'Dinner in the Exchange District.')]),
                        ('SUNDAY',
                         'The park and home',
                         [('Morning', 'Assiniboine Park.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs in advance.'),
          ('Busy airport', 'Expect airline traffic and a tower.'),
          ('Cold', 'Winters are very cold.'),
          ('Car', 'A taxi or car helps.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river-city capital with a customs airport · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
