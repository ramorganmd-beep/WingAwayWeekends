"""Generate docs/st-anthony/index.html: St. Anthony & L’Anse aux Meadows (CYAY).

Facts checked Dec 29, 2026 from: Transport Canada airport page, airport directories (airport), Parks Canada and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'st-anthony',
 'name': 'St. Anthony & L’Anse aux Meadows',
 'state': 'Newfoundland and Labrador',
 'number': 481,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYAY',
 'nm': 1455,
 'flight_time': '~9 hr 54 <small>min</small>',
 'style': 'Car needed',
 'place': 'St. Anthony, Newfoundland and Labrador',
 'description': 'The northern tip of Newfoundland: the Viking settlement at L’Anse aux Meadows, icebergs and whales in season, and the Grenfell '
                'Heritage Hotel, reached from the St. Anthony airport.',
 'lede': 'Viking history at the top of Newfoundland.',
 'intro': 'St. Anthony is a fishing town near the northern tip of Newfoundland, and the base for L’Anse aux Meadows National Historic Site, the only '
          'confirmed Viking settlement in North America. In spring and summer, icebergs and whales pass offshore. St. Anthony Airport (CYAY) has a '
          'paved 4,000-ft runway. Canada is an international flight, so read the border box first. It is a long flight with limited services, so '
          'plan fuel and weather carefully.',
 'pills': ['History', 'Scenic views', 'Stays'],
 'flight': {'title': 'A paved 4,000-ft runway, jet fuel only per one source.',
            'intro': 'CYAY is at about 108 ft, with an asphalt runway of about 4,000 x 100 ft (10/28), no control tower. One directory lists fuel as '
                     'jet only, with Shell as the brand, so a piston airplane should ask about avgas before it plans a landing. Transport Canada '
                     'says construction at the airport runs in phases through 2026, so read current NOTAMs. Confirm runway data, frequencies and '
                     'hours in the Canada Flight Supplement and NOTAMs; FAA data for Canadian fields is likely not complete or correct. We did not '
                     'verify fuel prices or FBO services.',
            'fbo': ['St. Anthony Airport',
                    'Owned by Transport Canada; we did not verify a phone number',
                    '',
                    'https://tc.canada.ca/en/aviation/operating-airports-aerodromes/list-airports-owned-transport-canada/st-anthony-airport'],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Gander (CYQX).',
                      'Avgas is not clearly available: ask before you plan to land in a piston airplane.',
                      'Construction is under way; read NOTAMs.'],
            'around_title': 'You will want a car.',
            'around': 'The airport is on the St. Anthony side; L’Anse aux Meadows is a drive north. We did not find a rental car desk or taxi we '
                      'could confirm at the airport; arrange a ride or a car ahead. A Parks Canada pass is required at the national historic site.'},
 'stay': {'title': 'Where to stay near St. Anthony.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Grenfell Heritage Hotel & Suites',
                     'Google lists it at 4.6 stars from about 180 reviews. 888-450-8398.',
                     'http://www.grenfellheritagehotel.ca/'),
                    ('Hotel · 4.2 stars',
                     'Hotel North',
                     'Google lists it at 4.2 stars from about 197 reviews. 709-454-3300.',
                     'https://www.hotelnorth.ca/st-anthony'),
                    ('Inn · 4.0 stars',
                     'Haven Inn',
                     'Google lists it at 4.0 stars from about 158 reviews. 709-454-9100.',
                     'http://www.haveninn.ca/')]},
 'eat': {'title': 'Seafood and café stops on the road to L’Anse aux Meadows.',
         'intro': 'These have the best Google ratings among St. Anthony restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Café · 4.8 stars',
                    'The Dark Tickle Company, Café Nymphe',
                    'In Saint Lunaire-Griquet, also known for boat tours. Google lists it at 4.8 stars from about 289 reviews. 709-623-2354.',
                    'http://www.darktickle.com/'),
                   ('Restaurant · 4.7 stars',
                    'The Norseman Restaurant',
                    'At L’Anse aux Meadows. Google lists it at 4.7 stars from about 344 reviews. 709-689-2126.',
                    'https://www.valhallabandb.com/dine-with-us'),
                   ('Seafood · 4.7 stars',
                    'Daily Catch Restaurant',
                    'In Saint Lunaire-Griquet. Google lists it at 4.7 stars from about 530 reviews. 709-623-2295.',
                    'http://www.dailycatchrestaurant.com/')]},
 'explore': {'title': 'A Viking site, icebergs and whales.',
             'intro': 'We did not verify hours, seasons or drive times, so check before you go.',
             'items': [('L’Anse aux Meadows National Historic Site',
                        'The only confirmed Viking settlement in North America, with reconstructed sod buildings; check Parks Canada for the season.',
                        'https://parks.canada.ca/lhn-nhs/nl/meadows',
                        'Parks Canada'),
                       ('Icebergs and whales',
                        'In spring and summer, icebergs and whales pass offshore; boat tours run in season.',
                        'https://www.google.com/maps/search/?api=1&query=Iceberg%20tours%20St.%20Anthony%20Newfoundland',
                        'Map'),
                       ('Grenfell Historic Properties',
                        'A museum and historic buildings in town on the work of Dr. Grenfell.',
                        'https://www.google.com/maps/search/?api=1&query=Grenfell%20Historic%20Properties%20St.%20Anthony',
                        'Map')]},
 'events': {'url': 'https://www.newfoundlandlabrador.com/',
            'button': 'See Newfoundland and Labrador tourism',
            'cards': [('May–July', 'Icebergs', 'Icebergs drift past in late spring and early summer; ask the tour operators.'),
                      ('Summer', 'Peak season', 'Lodging fills early; many sites are seasonal.'),
                      ('Winter', 'Closed season', 'Many sites close and the weather is severe.')]},
 'itinerary': {'intro': 'A sample St. Anthony weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The Viking site',
                         [('Morning', 'Clear customs at Gander, fly north and land; pick up a car.'),
                          ('Afternoon', 'L’Anse aux Meadows.'),
                          ('Evening', 'Dinner at the Norseman.')]),
                        ('SUNDAY',
                         'Icebergs and home',
                         [('Morning', 'A boat tour in season, or Grenfell properties.'),
                          ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Fuel', 'Avgas is not clearly available; ask first.'),
          ('Long flight', 'Plan fuel, weather and an alternate carefully.'),
          ('Pass', 'A Parks Canada pass is required at the site.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Viking history at the top of Newfoundland · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
