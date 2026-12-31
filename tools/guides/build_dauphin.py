"""Generate docs/dauphin/index.html: Dauphin & Riding Mountain (CYDN).

Facts checked Dec 29, 2026 from: the City of Dauphin airport page, airport directories and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'dauphin',
 'name': 'Dauphin & Riding Mountain',
 'state': 'Manitoba',
 'number': 476,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYDN',
 'nm': 1394,
 'flight_time': '~9 hr 29 <small>min</small>',
 'style': 'Car needed',
 'place': 'Dauphin, Manitoba',
 'description': 'A farm-country town on the edge of Riding Mountain National Park, home of the National Ukrainian Festival, with a city airport that '
                'has a 24-hour self-serve fuel facility.',
 'lede': 'A farm town at the foot of a national park.',
 'intro': 'Dauphin is a farm-country town in western Manitoba, a short drive from Riding Mountain National Park, with a strong Ukrainian heritage '
          'and a national Ukrainian festival each summer. Lt. Col. W.G. (Billy) Barker VC Airport (CYDN) has a 5,000-ft runway and 24-hour '
          'self-serve fuel. Dining is mostly casual chains, so this is a trip for the park and the festival. Canada is an international flight, so '
          'read the border box first.',
 'pills': ['Outdoors', 'History', 'Stays'],
 'flight': {'title': 'A paved city airport with 24-hour self-serve fuel.',
            'intro': 'CYDN is at about 999 ft. Sources list a main runway of about 5,000 ft (14/32) and shorter runways. The city says it has a '
                     '24-hour self-serve card-lock fuel system with 100LL and Jet A-1; for fuel questions it gives 204-648-3297. Confirm runway '
                     'data, frequencies and hours in the Canada Flight Supplement and NOTAMs; we did not have FAA or AirNav data for this field. '
                     'Sources conflict on whether the airport has any customs service, so we treat it as not an airport of entry.',
            'fbo': ['Dauphin Airport', 'City of Dauphin · fuel questions', '204-648-3297', 'https://www.google.com/maps/search/?api=1&query=Lt.%20Col.%20W.G.%20Billy%20Barker%20VC%20Airport%20Dauphin%20Manitoba'],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Winnipeg (CYWG).',
                      'Runway lengths differ between sources; check the Canada Flight Supplement.',
                      'The fuel facility is self-serve with a card; ask ahead about how it works.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a ride or a car ahead. Riding Mountain '
                      'National Park is a drive from town, and a Parks Canada pass is required in the park.'},
 'stay': {'title': 'Where to stay near Dauphin.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Best Western Plus Dauphin',
                     'Google lists it at 4.8 stars from about 294 reviews. 204-638-3000.',
                     'https://www.bestwestern.com/'),
                    ('Inn · 4.3 stars', 'Prairie Mountain Inn', 'Google lists it at 4.3 stars from about 151 reviews. 204-638-4233.', None),
                    ('Super 8 · 4.0 stars',
                     'Super 8 by Wyndham Dauphin',
                     'Google lists it at 4.0 stars from about 369 reviews. 204-638-0800.',
                     'https://www.wyndhamhotels.com/')]},
 'eat': {'title': 'Casual dining on Main Street.',
         'intro': 'These have the best Google ratings among Dauphin restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Local · 4.4 stars',
                    'Corrina’s on Main',
                    'Google lists it at 4.4 stars from about 399 reviews. 204-701-1100.',
                    'http://corrinas.ca/'),
                   ('Pizza · 4.6 stars',
                    'Jessy’s Pizza',
                    'Google lists it at 4.6 stars from about 177 reviews. 204-638-9200.',
                    'http://jessyspizza.ca/'),
                   ('Steakhouse · 4.0 stars',
                    'Mr. Mikes Steakhouse Casual',
                    'Google lists it at 4.0 stars from about 654 reviews. 204-701-6453.',
                    'https://mrmikes.ca/')]},
 'explore': {'title': 'A national park and a festival.',
             'intro': 'We did not verify hours, drive times or dates, so check before you go.',
             'items': [('Riding Mountain National Park',
                        'Forest, lakes and wildlife on the escarpment, a drive from town; check Parks Canada for what is open.',
                        'https://parks.canada.ca/pn-np/mb/riding',
                        'Parks Canada'),
                       ('Canada’s National Ukrainian Festival',
                        'A summer festival of Ukrainian music, food and dance held in Dauphin; check the dates.',
                        'https://www.google.com/maps/search/?api=1&query=Canada%20National%20Ukrainian%20Festival%20Dauphin',
                        'Map'),
                       ('Fort Dauphin Museum',
                        'A local history museum in town.',
                        'https://www.google.com/maps/search/?api=1&query=Fort%20Dauphin%20Museum%20Dauphin',
                        'Map')]},
 'events': {'url': 'https://parks.canada.ca/pn-np/mb/riding',
            'button': 'See Parks Canada',
            'cards': [('Summer', 'Ukrainian festival', 'The national festival is held in summer; hotels book up, so reserve early.'),
                      ('Summer', 'Park season', 'The park is busiest in summer.'),
                      ('Winter', 'Cold season', 'Winters are cold; plan for de-icing.')]},
 'itinerary': {'intro': 'A sample Dauphin weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The park',
                         [('Morning', 'Clear customs at Winnipeg, fly on and land; pick up a car.'),
                          ('Afternoon', 'Drive into Riding Mountain National Park.'),
                          ('Evening', 'Dinner at Corrina’s on Main.')]),
                        ('SUNDAY',
                         'The museum and home',
                         [('Morning', 'Fort Dauphin Museum.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Pass', 'A Parks Canada pass is required in the park.'),
          ('Car', 'You need a car.'),
          ('Festival', 'Hotels fill during the festival.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A farm town at the foot of a national park · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
