"""Generate docs/summerside/index.html: Summerside & the Island’s West End (CYSU).

Facts checked Dec 29, 2026 from: AirNav (FAA-derived), airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'summerside',
 'name': 'Summerside & the Island’s West End',
 'state': 'Prince Edward Island',
 'number': 478,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYSU',
 'nm': 1030,
 'flight_time': '~7 hr 0 <small>min</small>',
 'style': 'Car needed',
 'place': 'Summerside, Prince Edward Island',
 'description': 'Prince Edward Island’s second city: a restored waterfront, brewing and dining on Water Street, and an 8,000-ft runway at the former '
                'air force base, four miles from town.',
 'lede': 'A harbour city with a very long runway.',
 'intro': 'Summerside is the second-largest city on Prince Edward Island, on the south shore, with a restored waterfront, an arts centre and a '
          'lobster carnival in summer. The airport sits on the former air force base at Slemon Park, four miles north-northwest of town, with a '
          'single 8,000-ft runway. Canada is an international flight, so read the border box first.',
 'pills': ['Beach', 'Dining', 'Stays'],
 'flight': {'title': 'A public airport with an 8,000-ft runway.',
            'intro': 'CYSU is 4 miles NNW of Summerside, at about 56 ft, with one asphalt runway, 06/24, 8,000 x 200 ft (older listings call it '
                     '05/23). It is open to the public, with no control tower. Directories list 100LL and Jet A-1, and one lists hours of 0800 to '
                     '1600. AirNav’s Canadian data is FAA-derived and likely incomplete. Confirm runway data, frequencies and hours in the Canada '
                     'Flight Supplement and NOTAMs; FAA data for Canadian fields is likely not complete or correct. We did not verify fuel prices or '
                     'an FBO.',
            'fbo': ['Summerside Airport', 'Directories describe an FBO; we did not verify a phone number', '', ''],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Charlottetown (CYYG).',
                      'Listed hours are limited; call ahead about fuel and any after-hours arrival.',
                      'We did not verify fuel prices, parking or fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a ride or a car ahead. The waterfront and '
                      'Water Street are a short drive from the airport.'},
 'stay': {'title': 'Where to stay near Summerside.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Cairns Motel',
                     'Google lists it at 4.7 stars from about 236 reviews. 877-224-7676.',
                     'http://www.cairnsmotel.ca/'),
                    ('Motel · 4.7 stars',
                     'Sunny Isle Motel',
                     'Google lists it at 4.7 stars from about 214 reviews. 902-436-5665.',
                     'http://www.sunnyislemotel.ca/'),
                    ('Hotel · 4.6 stars',
                     'Microtel Inn and Suites by Wyndham Summerside',
                     'Google lists it at 4.6 stars from about 258 reviews. 902-918-0410.',
                     'https://www.wyndhamhotels.com/'),
                    ('Inn · 4.2 stars',
                     'Quality Inn & Suites Garden of the Gulf',
                     'Google lists it at 4.2 stars from about 519 reviews. 902-970-5725.',
                     'https://www.choicehotels.com/')]},
 'eat': {'title': 'A book café, a brewery and a diner on the waterfront.',
         'intro': 'These have the best Google ratings among Summerside restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Book café · 4.7 stars',
                    'G&T Book Cafe',
                    'Google lists it at 4.7 stars from about 540 reviews. 902-436-7919.',
                    'https://gtbookcafe.netlify.app/'),
                   ('Brewery · 4.5 stars',
                    'Evermoore: Island Dining & Brewing',
                    'Google lists it at 4.5 stars from about 365 reviews. 902-436-7218.',
                    'http://www.evermoorebrewing.ca/'),
                   ('Diner · 4.4 stars',
                    'Starlite Diner and Dairy Bar',
                    'Google lists it at 4.4 stars from about 1,030 reviews. 902-436-9075.',
                    'https://www.facebook.com/StarliteDinerPEI'),
                   ('Restaurant · 4.3 stars',
                    'The Summerside Shipyard',
                    'Google lists it at 4.3 stars from about 391 reviews. 902-436-8050.',
                    'https://thesummersideshipyard.ca/')]},
 'explore': {'title': 'A waterfront, a gallery and a trail.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Spinnaker’s Landing',
                        'The restored waterfront with shops and a boardwalk.',
                        'https://www.google.com/maps/search/?api=1&query=Spinnakers%20Landing%20Summerside',
                        'Map'),
                       ('Eptek Art & Culture Centre',
                        'A gallery and arts centre on the waterfront.',
                        'https://www.google.com/maps/search/?api=1&query=Eptek%20Art%20and%20Culture%20Centre%20Summerside',
                        'Map'),
                       ('Wyatt Heritage Properties',
                        'Historic buildings in town.',
                        'https://www.google.com/maps/search/?api=1&query=Wyatt%20Heritage%20Properties%20Summerside',
                        'Map'),
                       ('Confederation Trail',
                        'A rail trail across the Island; check access near town.',
                        'https://www.google.com/maps/search/?api=1&query=Confederation%20Trail%20Summerside',
                        'Map')]},
 'events': {'url': 'https://www.tourismpei.com/',
            'button': 'See Tourism PEI',
            'cards': [('July', 'Lobster Carnival', 'The summer lobster carnival is usually in July; check the dates.'),
                      ('Summer', 'Peak season', 'Lodging fills early; book ahead.'),
                      ('Winter', 'Quiet season', 'Many seasonal places close.')]},
 'itinerary': {'intro': 'A sample Summerside weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The waterfront',
                         [('Morning', 'Clear customs at Charlottetown, fly on and land; pick up a car.'),
                          ('Afternoon', 'Spinnaker’s Landing and the Eptek Centre.'),
                          ('Evening', 'Dinner on Water Street.')]),
                        ('SUNDAY',
                         'A trail and home',
                         [('Morning', 'A walk on the Confederation Trail.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Hours', 'Listed airport hours are limited.'),
          ('Car', 'You need a car.'),
          ('Fog', 'Coastal fog and wind are common.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A harbour city with a very long runway · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
