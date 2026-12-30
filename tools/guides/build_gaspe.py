"""Generate docs/gaspe/index.html: Gaspé & Forillon National Park (CYGP).

Facts checked Dec 30, 2026 from: airport directories (airport), Parks Canada and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'gaspe',
 'name': 'Gaspé & Forillon National Park',
 'state': 'Québec',
 'number': 486,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYGP',
 'nm': 1113,
 'flight_time': '~7 hr 34 <small>min</small>',
 'style': 'Car needed',
 'place': 'Gaspé, Québec',
 'description': 'The tip of the Gaspé Peninsula: Forillon National Park’s sea cliffs, lighthouses and seafood, and a short drive to Percé Rock, from '
                'a 5,488-ft runway at Michel-Pouliot Gaspé.',
 'lede': 'Sea cliffs at the end of the peninsula.',
 'intro': 'Gaspé is a small town on the east end of Québec’s Gaspé Peninsula. Forillon National Park, on the tip, has sea cliffs, trails and '
          'lighthouses, and Percé Rock, one of the best-known landmarks in eastern Canada, is a drive south. The local airport (CYGP) is owned by '
          'the town and has a paved runway of about 5,500 ft. Canada is an international flight, so read the border box first. Most signs and menus '
          'are in French.',
 'pills': ['Scenic views', 'Hiking', 'Dining'],
 'flight': {'title': 'A town-owned airport with a 5,488-ft runway.',
            'intro': 'Directories list CYGP at about 112 ft, with one asphalt runway of about 5,488 x 150 ft (listed as 10/28 by some sources, with '
                     'other headings elsewhere). Fuel is listed as avgas and jet by one database. The town of Gaspé owns and operates the airport. '
                     'Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; directory data for Canadian fields is '
                     'not always complete or correct. We did not verify fuel prices, an FBO or services.',
            'fbo': ['Michel-Pouliot Gaspé Airport', 'Owned by the Town of Gaspé; we did not verify an FBO or phone number', '', ''],
            'notes': ['Two directories say CYGP is not an airport of entry, while one page lists a customs phone number. Confirm with CBSA before '
                      'you plan to clear customs here; otherwise clear first at Québec City (CYQB).',
                      'Sources disagree on runway headings; check the Canada Flight Supplement.',
                      'We did not verify fuel prices, parking or fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a car or a ride ahead. Forillon and Percé '
                      'are both a drive from town.'},
 'stay': {'title': 'Where to stay near Gaspé.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Auberge sous les arbres',
                     'A small inn in Gaspé. Google lists it at 4.8 stars from about 296 reviews. 418-360-0060.',
                     'https://aubergesouslesarbres.com/'),
                    ('Cottages · 4.5 stars',
                     'Cottages Park (Chalets du Parc)',
                     'Cottages at the edge of Forillon. Google lists it at 4.5 stars from about 162 reviews. 866-892-5873.',
                     'http://www.chaletsduparc.com/'),
                    ('Hotel · 4.3 stars',
                     'Hôtel Plante',
                     'Google lists it at 4.3 stars from about 706 reviews. 418-368-2254.',
                     'http://www.hotelplante.com/'),
                    ('Hotel · 4.0 stars',
                     'Baker Hotel',
                     'Google lists it at 4.0 stars from about 770 reviews. 800-462-3355.',
                     'http://www.hotelbaker.ca/')]},
 'eat': {'title': 'Seafood, a microbrewery and a café.',
         'intro': 'These have the best Google ratings among Gaspé restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Café · 4.9 stars', 'Café de la Traverse', 'Google lists it at 4.9 stars from about 154 reviews. 418-360-0490.', None),
                   ('Microbrewery · 4.6 stars',
                    'Au Frontibus',
                    'Google lists it at 4.6 stars from about 857 reviews. 418-360-5153.',
                    'https://www.aufrontibus.com/'),
                   ('Seafood · 4.6 stars',
                    'Poissonnerie Marinard',
                    'Google lists it at 4.6 stars from about 260 reviews. 418-269-3921.',
                    'http://www.marinard.com/mariniere.html'),
                   ('Restaurant · 4.5 stars',
                    'Brise Bise',
                    'Google lists it at 4.5 stars from about 2,990 reviews. 418-368-1456.',
                    'https://brisebise.ca/?lang=en')]},
 'explore': {'title': 'Cliffs, a lighthouse and a famous rock.',
             'intro': 'We did not verify hours, seasons or drive times, so check before you go.',
             'items': [('Forillon National Park',
                        'Sea cliffs, trails and lighthouses at the tip of the peninsula; check Parks Canada for seasons and passes.',
                        'https://parks.canada.ca/pn-np/qc/forillon',
                        'Parks Canada'),
                       ('Percé Rock',
                        'The pierced rock off the village of Percé, a drive south of Gaspé; boat tours run in season.',
                        'https://www.google.com/maps/search/?api=1&query=Rocher%20Perc%C3%A9%20Qu%C3%A9bec',
                        'Map'),
                       ('Musée de la Gaspésie',
                        'A regional museum in Gaspé; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Mus%C3%A9e%20de%20la%20Gasp%C3%A9sie%20Gasp%C3%A9',
                        'Map')]},
 'events': {'url': 'https://www.tourisme-gaspesie.com/',
            'button': 'See Gaspésie tourism',
            'cards': [('Summer', 'Peak season', 'Summer is the main season; many sites and tours are seasonal.'),
                      ('Fall', 'Foliage', 'Fall colours are a draw; check which services are still open.'),
                      ('Winter', 'Closed season', 'Many sites close and winters are severe.')]},
 'itinerary': {'intro': 'A sample Gaspé weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The park',
                         [('Morning', 'Clear customs, fly in and pick up a car.'),
                          ('Afternoon', 'Forillon National Park, cliffs and lighthouse.'),
                          ('Evening', 'Dinner in Gaspé.')]),
                        ('SUNDAY',
                         'Percé Rock and home',
                         [('Morning', 'Drive to Percé Rock.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs; status conflicts between sources.'),
          ('French', 'Most signs and menus are in French.'),
          ('Pass', 'A Parks Canada pass is required in the park.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Sea cliffs at the end of the peninsula · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
