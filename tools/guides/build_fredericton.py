"""Generate docs/fredericton/index.html: Fredericton & the Saint John River (CYFC).

Facts checked Dec 29, 2026 from: the airport’s customs page, airport directories (airport), CBSA and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'fredericton',
 'name': 'Fredericton & the Saint John River',
 'state': 'New Brunswick',
 'number': 477,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYFC',
 'nm': 926,
 'flight_time': '~6 hr 18 <small>min</small>',
 'style': 'Car needed',
 'place': 'Fredericton, New Brunswick',
 'description': 'New Brunswick’s riverside capital: the Beaverbrook Art Gallery, the Garrison District and the Boyce Farmers Market, reached from an '
                'international airport with customs from 8 a.m. to midnight.',
 'lede': 'A riverside capital with a customs airport.',
 'intro': 'Fredericton is the capital of New Brunswick, a small, walkable city on the Saint John River. Its centre has the Beaverbrook Art Gallery, '
          'the historic Garrison District and a Saturday farmers market, with a good selection of restaurants and hotels. Fredericton International '
          '(CYFC) has long runways, a general aviation FBO and customs service. Canada is an international flight, so read the border box first.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A customs airport with long runways.',
            'intro': 'CYFC is at about 67 ft, with two runways listed in the airport’s pilot’s guide, 09/27 at 8,010 ft and 15/33 at 7,000 ft. '
                     'Capital Airways appears as the FBO in several directories, with avgas and jet fuel listed. The airport says customs service is '
                     'available from 8 a.m. to midnight seven days a week, and gives 1-888-226-7277 for customs. SkyVector gives 506-460-0920 for '
                     'the airport authority. Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; FAA data for '
                     'Canadian fields is likely not complete or correct. We did not verify fuel prices or fees.',
            'fbo': ['Capital Airways',
                    'Listed as the FBO; the airport authority is 506-460-0920 per SkyVector',
                    '506-460-0920',
                    'https://yfcfredericton.ca/?p=223'],
            'notes': ['CYFC is a CBSA-staffed airport of entry; the airport lists customs hours of 8 a.m. to midnight. Make your CANPASS call and '
                      'confirm hours before you arrive.',
                      'We did not find general aviation customs details beyond the airport’s page; confirm with CBSA.',
                      'We did not verify fuel prices, ramp fees or parking; ask the FBO ahead.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown is a short drive from the airport. We did not verify a rental desk at the FBO; ask when you call, or take a taxi.'},
 'stay': {'title': 'Where to stay near Fredericton.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Château Fredericton',
                     'Google lists it at 4.6 stars from about 990 reviews. 506-300-1818.',
                     'https://www.wyndhamhotels.com/'),
                    ('Inn · 4.6 stars',
                     'Carriage House Inn',
                     'A small inn near the university. Google lists it at 4.6 stars from about 172 reviews. 506-452-9924.',
                     'http://carriagehouse-inn.net/'),
                    ('Hilton · 4.5 stars',
                     'Hilton Garden Inn Fredericton',
                     'Google lists it at 4.5 stars from about 678 reviews. 506-999-1551.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.4 stars',
                     'Delta Hotels Fredericton',
                     'Google lists it at 4.4 stars from about 2,170 reviews. 506-457-7000.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Small plates, Indian and bistro dining downtown.',
         'intro': 'These have the best Google ratings among Fredericton restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Bam Restaurant',
                    'Google lists it at 4.9 stars from about 171 reviews. 506-453-7374.',
                    'https://www.instagram.com/bam.fredericton/'),
                   ('Restaurant · 4.8 stars',
                    '11th Mile',
                    'Google lists it at 4.8 stars from about 329 reviews. 506-443-1187.',
                    'http://www.11thmile.ca/'),
                   ('Restaurant · 4.7 stars',
                    'Mantra Restaurant & Bar',
                    'Google lists it at 4.7 stars from about 1,125 reviews. 506-451-2280.',
                    'https://www.mformantra.ca/'),
                   ('Indian · 4.7 stars',
                    'Haveli Indian Bar & Grill',
                    'Google lists it at 4.7 stars from about 1,130 reviews. 506-370-0009.',
                    'https://havelibarandgrill.com/menu/')]},
 'explore': {'title': 'An art gallery, a garrison and a market.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Beaverbrook Art Gallery',
                        'The city’s art gallery on the river.',
                        'https://www.google.com/maps/search/?api=1&query=Beaverbrook%20Art%20Gallery%20Fredericton',
                        'Map'),
                       ('Garrison District',
                        'Historic buildings and a summer changing of the guard; check the schedule.',
                        'https://www.google.com/maps/search/?api=1&query=Garrison%20District%20Fredericton',
                        'Map'),
                       ('Boyce Farmers Market',
                        'A Saturday farmers market; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Boyce%20Farmers%20Market%20Fredericton',
                        'Map'),
                       ('Saint John River trails',
                        'Walking and cycling paths along the river.',
                        'https://www.google.com/maps/search/?api=1&query=Saint%20John%20River%20Trail%20Fredericton',
                        'Map')]},
 'events': {'url': 'https://www.tourismnewbrunswick.ca/',
            'button': 'See Tourism New Brunswick',
            'cards': [('Summer', 'Garrison season', 'The Garrison District is liveliest in summer; check the schedule.'),
                      ('Fall', 'Fall colours', 'Autumn colours along the river valley.'),
                      ('Winter', 'Cold season', 'Winters are cold and snowy; plan for de-icing.')]},
 'itinerary': {'intro': 'A sample Fredericton weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Market and gallery',
                         [('Morning', 'Fly in, clear customs and check in; the Boyce Farmers Market.'),
                          ('Afternoon', 'The Beaverbrook Art Gallery and the Garrison District.'),
                          ('Evening', 'Dinner downtown.')]),
                        ('SUNDAY',
                         'The river and home',
                         [('Morning', 'A walk along the Saint John River.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs in advance.'),
          ('Hours', 'Customs listed 8 a.m. to midnight.'),
          ('Cold', 'Winters are cold and snowy.'),
          ('Car', 'A short taxi ride gets you downtown.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A riverside capital with a customs airport · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
