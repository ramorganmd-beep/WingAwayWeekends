"""Generate docs/trois-rivieres/index.html: Trois-Rivières & the Old Town on the St. Lawrence (CYRQ).

Facts checked Dec 30, 2026 from: AirNav (FAA-derived), airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'trois-rivieres',
 'name': 'Trois-Rivières & the Old Town on the St. Lawrence',
 'state': 'Québec',
 'number': 489,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYRQ',
 'nm': 813,
 'flight_time': '~5 hr 32 <small>min</small>',
 'style': 'Car needed',
 'place': 'Trois-Rivières, Québec',
 'description': 'One of Canada’s oldest cities, midway between Montréal and Québec City: an old town on the St. Lawrence, a pilgrimage basilica and '
                'a strong restaurant scene, from a 9,006-ft runway.',
 'lede': 'An old river city with a very long runway.',
 'intro': 'Trois-Rivières, founded in 1634, sits on the north shore of the St. Lawrence between Montréal and Québec City. It has an old town, a '
          'riverfront, a large pilgrimage sanctuary at Cap-de-la-Madeleine and a strong set of restaurants. The airport (CYRQ) has a 9,006-ft '
          'asphalt runway and is listed as an airport of entry. Canada is an international flight, so read the border box first. Most signs and '
          'menus are in French.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A 9,006-ft runway and a customs airport.',
            'intro': 'CYRQ is at about 199 ft with no control tower. AirNav lists one asphalt runway, 05/23, 9,006 x 150 ft, which the airport '
                     'extended in 2009 for larger aircraft, and notes a landing fee. Fuel listings conflict: one directory lists avgas and jet, '
                     'while others list none, so ask before you rely on it. FlightAware lists Cjet Aviation as an FBO; we did not verify a phone '
                     'number. Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; directory data for Canadian '
                     'fields is not always complete or correct. We did not verify fuel prices.',
            'fbo': ['Cjet Aviation', 'Listed as an FBO by FlightAware; we did not verify a phone number', '', 'https://www.airnav.com/airport/CYRQ'],
            'notes': ['Several directories list CYRQ as an airport of entry (AOE/15, 888-226-7277), with customs listed weekdays 1330 to 2130 UTC; '
                      'confirm hours and your CANPASS call before you arrive.',
                      'AirNav notes a landing fee; ask about it.',
                      'Fuel listings conflict; call ahead before you rely on fuel here.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a car or a ride ahead. The old town and '
                      'riverfront are a short drive.'},
 'stay': {'title': 'Where to stay near Trois-Rivières.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.4 stars',
                     'Hôtel Oui GO!',
                     'Google lists it at 4.4 stars from about 497 reviews. 819-840-2868.',
                     'http://www.hotelouigo.com/'),
                    ('Lakeside · 4.4 stars',
                     'L’Auberge du Lac Saint-Pierre',
                     'Google lists it at 4.4 stars from about 677 reviews. 819-377-5971.',
                     'http://www.aubergelacst-pierre.com/'),
                    ('Hotel · 4.3 stars',
                     'Delta Hotels Trois Rivieres Conference Centre',
                     'Google lists it at 4.3 stars from about 1,940 reviews. 819-376-1991.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.4 stars',
                     'Holiday Inn Express & Suites Trois-Rivières Ouest',
                     'Google lists it at 4.4 stars from about 739 reviews. 819-841-4774.',
                     'https://www.ihg.com/holidayinnexpress/')]},
 'eat': {'title': 'Fine dining, a pub and a crab house downtown.',
         'intro': 'These have the best Google ratings among Trois-Rivières restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 5.0 stars',
                    'Restaurant L’Hibiscus',
                    'Google lists it at 5.0 stars from about 386 reviews. 819-380-8415.',
                    'https://www.facebook.com/Restohibiscus/'),
                   ('Restaurant · 4.8 stars',
                    'Poivre Noir',
                    'Google lists it at 4.8 stars from about 1,028 reviews. 819-378-5772.',
                    'https://poivrenoir.com/'),
                   ('Restaurant · 4.8 stars',
                    'Le Bette',
                    'Google lists it at 4.8 stars from about 481 reviews. 819-841-3399.',
                    'http://lebette.com/'),
                   ('Pub · 4.7 stars',
                    'Le Temps d’une Pinte',
                    'Google lists it at 4.7 stars from about 1,837 reviews. 819-694-4484.',
                    'http://letempsdunepinte.ca/')]},
 'explore': {'title': 'An old town, a sanctuary and a riverfront.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Old Trois-Rivières and the riverfront',
                        'Historic streets, shops and the St. Lawrence waterfront.',
                        'https://www.google.com/maps/search/?api=1&query=Vieux%20Trois-Rivi%C3%A8res',
                        'Map'),
                       ('Sanctuaire Notre-Dame-du-Cap',
                        'A large pilgrimage sanctuary and basilica at Cap-de-la-Madeleine; check visiting hours.',
                        'https://www.google.com/maps/search/?api=1&query=Sanctuaire%20Notre-Dame-du-Cap%20Cap-de-la-Madeleine',
                        'Map'),
                       ('Forges du Saint-Maurice National Historic Site',
                        'An early iron-works site; check Parks Canada for seasons and hours.',
                        'https://parks.canada.ca/lhn-nhs/qc/saintmaurice',
                        'Parks Canada'),
                       ('Vieille Prison de Trois-Rivières',
                        'A former prison turned museum; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Vieille%20Prison%20de%20Trois-Rivi%C3%A8res',
                        'Map')]},
 'events': {'url': 'https://www.tourismetroisrivieres.com/',
            'button': 'See Trois-Rivières tourism',
            'cards': [('Summer', 'Festival season', 'Summer has festivals along the river; check the dates.'),
                      ('Fall', 'Foliage', 'Fall colours along the St. Lawrence.'),
                      ('Winter', 'Cold season', 'Winters are cold and snowy; plan for de-icing.')]},
 'itinerary': {'intro': 'A sample Trois-Rivières weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The old town',
                         [('Morning', 'Fly in, clear customs and pick up a car.'),
                          ('Afternoon', 'Old Trois-Rivières and the riverfront.'),
                          ('Evening', 'Dinner at L’Hibiscus or Poivre Noir.')]),
                        ('SUNDAY',
                         'The sanctuary and home',
                         [('Morning', 'Notre-Dame-du-Cap sanctuary.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs; hours are weekdays only.'),
          ('French', 'Most signs and menus are in French.'),
          ('Fuel', 'Listings conflict; ask first.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · An old river city with a very long runway · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
