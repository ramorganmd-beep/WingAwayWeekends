"""Generate docs/saguenay/index.html: Saguenay & the Fjord Country (CYBG).

Facts checked Dec 30, 2026 from: the airport’s pilot page, airport directories (airport), Sépaq and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'saguenay',
 'name': 'Saguenay & the Fjord Country',
 'state': 'Québec',
 'number': 490,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYBG',
 'nm': 949,
 'flight_time': '~6 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Saguenay, Québec',
 'description': 'The Saguenay fjord and Chicoutimi’s riverfront, a pulp-mill museum and a serious restaurant scene, from a 10,000-ft runway shared '
                'with a Canadian Forces base.',
 'lede': 'A fjord country with a shared military field.',
 'intro': 'Saguenay is a city on the Saguenay River in the Saguenay–Lac-Saint-Jean region, with Chicoutimi at its centre. Its fjord is one of the '
          'longest in the world, and the region is known for its outdoors, its history and its restaurants. The airport (CYBG, Saguenay-Bagotville) '
          'shares a field with a Canadian Forces base, with a civil terminal run by the city. It is an airport of entry, but it requires prior '
          'permission and ground handling, so read the flight notes closely. Canada is an international flight; read the border box first. Most '
          'signs and menus are in French.',
 'pills': ['Scenic views', 'Outdoors', 'Dining'],
 'flight': {'title': 'A 10,000-ft runway shared with a military base.',
            'intro': 'CYBG has a runway of about 10,000 ft and a 24-hour tower; the Department of National Defence runs the aerodrome and the city’s '
                     'airport authority runs the civil side. The airport’s pilot page says prior permission is required at least 48 hours ahead, by '
                     'phone at 418-677-7342, and that ground handling is mandatory for arriving aircraft, with Trans-Sol Aviation at 418-677-2227 as '
                     'the authorized provider. Jet A and 100LL are listed, with AvJet as fuel provider. Old forum comments describe high fees for '
                     'general aviation, so ask for a quote first. Confirm runway data, frequencies and hours in the Canada Flight Supplement and '
                     'NOTAMs; directory data for Canadian fields is not always complete or correct. We did not verify fuel prices or fees.',
            'fbo': ['Trans-Sol Aviation',
                    'Authorized handler; fuel from AvJet, per the airport’s pilot page',
                    '418-677-2227',
                    'https://aeroport.saguenay.ca/en/pilot-and-airlines'],
            'notes': ['Prior permission is required at least 48 hours ahead (418-677-7342), and ground handling is mandatory; arrange both before '
                      'you go.',
                      'The airport lists itself as an airport of entry with customs on weekdays, 8:00 to 16:30; other directories disagree, so '
                      'confirm with CBSA and the airport.',
                      'Fees for general aviation may be high; ask for a quote.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm; arrange a car or a ride ahead through the handler. The city '
                      'centre is a short drive.'},
 'stay': {'title': 'Where to stay near Saguenay.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'OTL Gouverneur Saguenay',
                     'Google lists it at 4.6 stars from about 1,816 reviews. 888-910-1111.',
                     'http://www.otlhotelsaguenay.ca/'),
                    ('Hotel · 4.6 stars',
                     'Hôtel Château Cran Chaud Chicoutimi',
                     'Google lists it at 4.6 stars from about 478 reviews. 873-473-0873.',
                     'https://chateaucranchaud.com/'),
                    ('Hotel · 4.3 stars',
                     'Hôtel Le Montagnais Saguenay',
                     'Google lists it at 4.3 stars from about 3,270 reviews. 418-543-1521.',
                     'https://lemontagnais.qc.ca/'),
                    ('Guest house · 4.9 stars',
                     'Château Murdock Gîte',
                     'Google lists it at 4.9 stars from about 199 reviews. 418-592-8938.',
                     'http://www.chateaumurdock.com/')]},
 'eat': {'title': 'Grilled meats, seafood and a smokehouse.',
         'intro': 'These have the best Google ratings among Saguenay restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Grill · 5.0 stars',
                    'Grillades Torino',
                    'Google lists it at 5.0 stars from about 1,462 reviews. 418-602-1100.',
                    'http://grilladestorino.com/'),
                   ('Restaurant · 4.7 stars',
                    'Resto des Battures',
                    'Google lists it at 4.7 stars from about 306 reviews. 418-544-8234.',
                    'https://restosaguenay.ca/'),
                   ('Smokehouse · 4.6 stars',
                    'Restaurant Le Smokey',
                    'Google lists it at 4.6 stars from about 726 reviews. 418-973-6100.',
                    'http://www.lesmokey.com/'),
                   ('Restaurant · 4.6 stars',
                    'Restaurant La Cuisine',
                    'Google lists it at 4.6 stars from about 618 reviews. 418-698-2822.',
                    'http://www.restaurantlacuisine.ca/')]},
 'explore': {'title': 'A fjord, a riverfront and a pulp-mill museum.',
             'intro': 'We did not verify hours, seasons or drive times, so check before you go.',
             'items': [('Saguenay Fjord National Park',
                        'A national park along the fjord; check Sépaq for access, passes and seasons.',
                        'https://www.sepaq.com/pq/saf/',
                        'Sépaq'),
                       ('Chicoutimi riverfront and Old Port',
                        'The waterfront in the city centre.',
                        'https://www.google.com/maps/search/?api=1&query=Vieux-Port%20de%20Chicoutimi',
                        'Map'),
                       ('La Pulperie de Chicoutimi',
                        'A museum in a former pulp mill; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=La%20Pulperie%20de%20Chicoutimi',
                        'Map')]},
 'events': {'url': 'https://www.tourismesaguenaylacsaintjean.ca/',
            'button': 'See regional tourism',
            'cards': [('Summer', 'Peak season', 'Summer is the main season for the fjord.'),
                      ('Fall', 'Foliage', 'Fall colours are a draw.'),
                      ('Winter', 'Cold season', 'Winters are cold and snowy; plan for de-icing.')]},
 'itinerary': {'intro': 'A sample Saguenay weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The fjord',
                         [('Morning', 'Fly in, clear customs and meet your handler.'),
                          ('Afternoon', 'The Saguenay Fjord National Park.'),
                          ('Evening', 'Dinner at Grillades Torino.')]),
                        ('SUNDAY',
                         'The riverfront and home',
                         [('Morning', 'Chicoutimi and the Pulperie.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs.'),
          ('PPR', 'Prior permission 48 hours ahead; handling is mandatory.'),
          ('French', 'Most signs and menus are in French.'),
          ('Fees', 'Ask for a quote.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A fjord country with a shared military field · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
