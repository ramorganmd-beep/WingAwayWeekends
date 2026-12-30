"""Generate docs/sherbrooke/index.html: Sherbrooke & Magog on the Lake (CYSC).

Facts checked Dec 30, 2026 from: AirNav (FAA-derived), airport directories (airport), Sépaq and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'sherbrooke',
 'name': 'Sherbrooke & Magog on the Lake',
 'state': 'Québec',
 'number': 487,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYSC',
 'nm': 781,
 'flight_time': '~5 hr 19 <small>min</small>',
 'style': 'Car needed',
 'place': 'Sherbrooke, Québec',
 'description': 'The Eastern Townships: a university city with a strong restaurant scene, the lakeside town of Magog and Mont-Orford, from a '
                '6,000-ft runway north of the city.',
 'lede': 'A lake, a university and a long runway.',
 'intro': 'Sherbrooke is the main city of Québec’s Eastern Townships, with a university, a lively downtown and several well-rated restaurants. '
          'Magog, on Lake Memphrémagog, is a drive south-west, and Mont-Orford National Park is close by. The airport (CYSC) has a paved runway of '
          'about 6,000 ft. Canada is an international flight, so read the border box first. Most signs and menus are in French.',
 'pills': ['Lake', 'Dining', 'Outdoors'],
 'flight': {'title': 'One 6,000-ft asphalt runway, no tower.',
            'intro': 'CYSC is at about 792 ft, with one asphalt runway, about 6,000 x 150 ft (runway 13/31; lengths in directories range '
                     'from 5,900 to 6,000 ft). There is no control tower, so use CTAF. One directory lists 100LL and another lists '
                     'Jet A and avgas. The airport is run by a local development corporation. Confirm runway data, frequencies and hours in the '
                     'Canada Flight Supplement and NOTAMs; directory data for Canadian fields is not always complete or correct. We did not verify '
                     'fuel prices.',
            'fbo': ['CDAS Sherbrooke', '900 chemin de l’Aéroport, Cookshire-Eaton, per ForeFlight; UNICOM 123.5', '819-832-4314', 'https://www.airnav.com/airport/CYSC'],
            'notes': ['The FBO lists customs service available through CBSA at 888-226-7277. Confirm hours and your CANPASS call before you arrive.', 'FBO hours per ForeFlight: 0700 to 1900 May through September and 0700 to 1700 October through April, with 24/7 on-call service. Outside normal hours, give at least one hour’s notice.', 'The FBO lists de-ice and anti-ice services, WiFi and crew cars; ask about availability.', 'No tower; use CTAF/UNICOM 123.5 and check NOTAMs.'],
            'around_title': 'You will want a car.',
            'around': 'The airport is about nine miles from the city. The FBO lists crew cars; ask whether one is available, and plan on a rental car or a '
                      'ride for the rest of the weekend.'},
 'stay': {'title': 'Where to stay near Sherbrooke.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'OTL Gouverneur Sherbrooke',
                     'Google lists it at 4.7 stars from about 1,495 reviews. 888-910-1111.',
                     'http://www.otlhotelsherbrooke.ca/'),
                    ('Magog · 4.5 stars',
                     'Hôtel Versō',
                     'In Magog on the lake. Google lists it at 4.5 stars from about 334 reviews. 800-567-2727.',
                     'https://hotelverso.ca/'),
                    ('Hotel · 4.2 stars',
                     'Delta Hotels Sherbrooke Conference Centre',
                     'Google lists it at 4.2 stars from about 990 reviews. 819-822-1989.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.2 stars',
                     'Hôtel le Floral',
                     'Google lists it at 4.2 stars from about 786 reviews. 819-564-6812.',
                     'https://hotellefloral.com/')]},
 'eat': {'title': 'A food lab, a bistro and Belgian cooking.',
         'intro': 'These have the best Google ratings among Sherbrooke restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Antidote FoodLab',
                    'Google lists it at 4.9 stars from about 904 reviews. 819-791-9117.',
                    'http://www.antidotefoodlab.com/'),
                   ('Restaurant · 4.9 stars', 'Restaurant Olivia', 'Google lists it at 4.9 stars from about 228 reviews. 514-893-3921.', None),
                   ('Seafood · 4.7 stars',
                    'Boefish',
                    'Google lists it at 4.7 stars from about 1,419 reviews. 819-780-1444.',
                    'http://www.boefish.ca/'),
                   ('Belgian · 4.7 stars',
                    'Le Chou de Bruxelles',
                    'Google lists it at 4.7 stars from about 2,420 reviews. 819-564-1848.',
                    'http://www.restaurantlechoudebruxelles.com/')]},
 'explore': {'title': 'A lake, a mountain park and an abbey.',
             'intro': 'We did not verify hours, seasons or drive times, so check before you go.',
             'items': [('Magog and Lake Memphrémagog',
                        'A lakeside town with a waterfront, a beach and a marina; cruises and rentals run in season.',
                        'https://www.google.com/maps/search/?api=1&query=Magog%20Qu%C3%A9bec%20waterfront',
                        'Map'),
                       ('Mont-Orford National Park',
                        'A mountain park with trails and a ski hill; check Sépaq for passes and seasons.',
                        'https://www.sepaq.com/pq/mor/',
                        'Sépaq'),
                       ('Abbaye de Saint-Benoît-du-Lac',
                        'A Benedictine abbey on the lake; check visiting hours.',
                        'https://www.google.com/maps/search/?api=1&query=Abbaye%20de%20Saint-Beno%C3%AEt-du-Lac',
                        'Map')]},
 'events': {'url': 'https://www.cantonsdelest.com/',
            'button': 'See Eastern Townships tourism',
            'cards': [('Fall', 'Foliage', 'Fall colours in the Townships are the busy season.'),
                      ('Summer', 'Lake season', 'Summer is the main lake season.'),
                      ('Winter', 'Skiing', 'Winters are cold and snowy; plan for de-icing.')]},
 'itinerary': {'intro': 'A sample Sherbrooke weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The lake',
                         [('Morning', 'Clear customs, fly in and pick up a car.'),
                          ('Afternoon', 'Magog and the lake.'),
                          ('Evening', 'Dinner in Sherbrooke.')]),
                        ('SUNDAY',
                         'A mountain and home',
                         [('Morning', 'Mont-Orford National Park or the abbey.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs; hours are limited.'),
          ('French', 'Most signs and menus are in French.'),
          ('Car', 'You need a car.'),
          ('No tower', 'Use CTAF.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A lake, a university and a long runway · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
