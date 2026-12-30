"""Generate docs/riviere-du-loup/index.html: Rivière-du-Loup & the St. Lawrence Estuary (CYRI).

Facts checked Dec 30, 2026 from: AirNav (FAA-derived), airport directories (airport), AOPA and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'riviere-du-loup',
 'name': 'Rivière-du-Loup & the St. Lawrence Estuary',
 'state': 'Québec',
 'number': 491,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYRI',
 'nm': 945,
 'flight_time': '~6 hr 26 <small>min</small>',
 'style': 'Car needed',
 'place': 'Rivière-du-Loup, Québec',
 'description': 'A St. Lawrence waterfront town with a falls park, a lighthouse island and a ferry across the estuary, plus riverside inns and a '
                'good set of restaurants, from a 6,000-ft runway.',
 'lede': 'A river town on the estuary.',
 'intro': 'Rivière-du-Loup sits on the south shore of the St. Lawrence estuary, where the river is wide enough to look like the sea. The town has a '
          'waterfront park, a falls in the middle of town, a ferry across the river and a set of well-reviewed inns and restaurants, including some '
          'in the village of Notre-Dame-du-Portage. The airport (CYRI) is five miles south-southwest of town with a 6,000-ft asphalt runway. Canada '
          'is an international flight, so read the border box first. Most signs and menus are in French.',
 'pills': ['Scenic views', 'Stays', 'Dining'],
 'flight': {'title': 'A 6,000-ft runway with limited services.',
            'intro': 'CYRI is about five miles south-southwest of town at about 427 ft, with no control tower; use CTAF. It has one asphalt runway, '
                     '05/23, 6,000 x 150 ft. Fuel listings conflict: one lists 100LL and Jet A-1, others list none. AOPA lists no businesses on the '
                     'field, and Aviation MH appears as an FBO in older listings. Confirm runway data, frequencies and hours in the Canada Flight '
                     'Supplement and NOTAMs; directory data for Canadian fields is not always complete or correct. We did not verify fuel prices or '
                     'an FBO.',
            'fbo': ['Rivière-du-Loup Airport', 'Listings conflict on FBO and fuel; we did not verify a phone number', '', ''],
            'notes': ['We found no confirmation that CYRI is an airport of entry, so from the U.S. clear Canadian customs first at an airport of '
                      'entry, such as Québec City (CYQB).',
                      'Fuel and FBO listings conflict; call ahead before you rely on either.',
                      'No tower; use CTAF and check NOTAMs.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a car or a ride ahead. The waterfront and '
                      'town are a short drive.'},
 'stay': {'title': 'Where to stay near Rivière-du-Loup.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.6 stars',
                     'Auberge Du Portage',
                     'In Notre-Dame-du-Portage on the river. Google lists it at 4.6 stars from about 435 reviews. 418-862-3601.',
                     'http://aubergeduportage.qc.ca/'),
                    ('Hotel · 4.5 stars',
                     'Hôtel Levesque',
                     'Google lists it at 4.5 stars from about 1,851 reviews. 418-862-6927.',
                     'https://www.hotellevesque.com/'),
                    ('Inn · 4.5 stars',
                     'Auberge De La Pointe',
                     'On the waterfront. Google lists it at 4.5 stars from about 1,317 reviews. 418-862-3514.',
                     'http://www.aubergedelapointe.com/'),
                    ('Hostel · 4.5 stars',
                     'Auberge Internationale de Rivière-du-Loup',
                     'Google lists it at 4.5 stars from about 362 reviews. 418-862-7566.',
                     'http://aubergeriviere-du-loup.qc.ca/')]},
 'eat': {'title': 'Tapas, a brewpub and a riverside bistro.',
         'intro': 'These have the best Google ratings among Rivière-du-Loup restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'La Porte Arrière',
                    'Google lists it at 4.8 stars from about 335 reviews. 418-862-6262.',
                    None),
                   ('Bistro · 4.7 stars',
                    'Bistro de Saison',
                    'In Notre-Dame-du-Portage. Google lists it at 4.7 stars from about 252 reviews. 418-862-0642.',
                    'https://aubergesurmer.ca/'),
                   ('Restaurant · 4.6 stars',
                    'Restaurant Le Saint-Patrice',
                    'Google lists it at 4.6 stars from about 682 reviews. 418-862-9895.',
                    'http://www.lesaintpatrice.ca/'),
                   ('Brewpub · 4.6 stars',
                    'Aux Fous Brassant',
                    'Google lists it at 4.6 stars from about 1,040 reviews. 418-605-1644.',
                    'http://www.auxfousbrassant.com/')]},
 'explore': {'title': 'A falls, a lighthouse and a ferry.',
             'intro': 'We did not verify hours, seasons or sailing schedules, so check before you go.',
             'items': [('Parc des Chutes',
                        'A park around a falls in the middle of town.',
                        'https://www.google.com/maps/search/?api=1&query=Parc%20des%20Chutes%20Rivi%C3%A8re-du-Loup',
                        'Map'),
                       ('Pointe de Rivière-du-Loup',
                        'A waterfront park with a view over the estuary.',
                        'https://www.google.com/maps/search/?api=1&query=Parc%20de%20la%20Pointe%20Rivi%C3%A8re-du-Loup',
                        'Map'),
                       ('Île Verte',
                        'An island with a lighthouse, reached by a seasonal ferry; check the schedule.',
                        'https://www.google.com/maps/search/?api=1&query=%C3%8Ele%20Verte%20Qu%C3%A9bec%20traversier',
                        'Map'),
                       ('Whale watching',
                        'Cruises on the estuary run in season; check the operators.',
                        'https://www.google.com/maps/search/?api=1&query=croisi%C3%A8re%20baleines%20Rivi%C3%A8re-du-Loup',
                        'Map')]},
 'events': {'url': 'https://www.tourisme-riviere-du-loup.ca/',
            'button': 'See local tourism',
            'cards': [('Summer', 'Peak season', 'Summer is the main season; the Île Verte ferry runs seasonally.'),
                      ('Fall', 'Foliage', 'Fall colours along the river.'),
                      ('Winter', 'Quiet season', 'Winters are cold and some places close.')]},
 'itinerary': {'intro': 'A sample Rivière-du-Loup weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The waterfront',
                         [('Morning', 'Clear customs at Québec City, fly on and pick up a car.'),
                          ('Afternoon', 'Parc des Chutes and the Pointe.'),
                          ('Evening', 'Dinner at Notre-Dame-du-Portage.')]),
                        ('SUNDAY',
                         'The river and home',
                         [('Morning', 'A cruise or the Île Verte ferry in season.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Fuel', 'Listings conflict; ask first.'),
          ('French', 'Most signs and menus are in French.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river town on the estuary · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
