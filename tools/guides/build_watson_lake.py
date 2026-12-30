"""Generate docs/watson-lake/index.html: Watson Lake & the Sign Post Forest (CYQH).

Facts checked Dec 29, 2026 from: AirNav (FAA-derived), airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'watson-lake',
 'name': 'Watson Lake & the Sign Post Forest',
 'state': 'Yukon',
 'number': 482,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQH',
 'nm': 2497,
 'flight_time': '~16 hr 59 <small>min</small>',
 'style': 'Car needed',
 'place': 'Watson Lake, Yukon',
 'description': 'The gateway to the Yukon on the Alaska Highway: the Sign Post Forest, a space and science centre and wilderness lodging, reached '
                'from a paved 5,500-ft runway five miles west of town.',
 'lede': 'A highway stop with a famous sign forest.',
 'intro': 'Watson Lake is a small town on the Alaska Highway, just inside the Yukon, famous for the Sign Post Forest, where travelers have posted '
          'thousands of signs since the 1940s. It is the kind of stop that Alaska-bound pilots may use for a night, with a paved 5,500-ft runway '
          'five miles west of town. This is a very long flight from the East, so read the border box first and plan fuel and weather carefully.',
 'pills': ['History', 'Outdoors', 'Stays'],
 'flight': {'title': 'A paved 5,500-ft runway, no tower.',
            'intro': 'CYQH is 5 miles west of Watson Lake, at about 2,255 ft by most sources (AirNav estimates 2,225). The runway is asphalt, about '
                     '5,500 x 150 ft, listed as 08/26 by AirNav and 09/27 by SkyVector. There is no control tower. SkyVector lists 100LL with credit '
                     'card and a note that fuel is stored by permit only, so contact the operator first, while other sources list fuel as none or as '
                     'avgas and jet. Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; FAA data for Canadian '
                     'fields is likely not complete or correct. We did not verify fuel prices.',
            'fbo': ['Watson Lake Airport', 'Fuel is listed by permit only; we did not verify a phone number', '', ''],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Whitehorse (CYXY).',
                      'Fuel is listed by permit only and sources conflict; call ahead before you rely on it.',
                      'Remote location: carry survival gear and plan an alternate.'],
            'around_title': 'You will want a car.',
            'around': 'The airport is five miles west of town. We did not find a rental car desk or taxi we could confirm at the airport; arrange a '
                      'ride ahead. The Sign Post Forest is in town beside the highway.'},
 'stay': {'title': 'Where to stay near Watson Lake.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.Lodging is limited.',
          'cards': [('Our pick · 4.7 stars',
                     'Air Force Lodge',
                     'Google lists it at 4.7 stars from about 212 reviews. 867-536-6789.',
                     'http://www.airforcelodge.com/'),
                    ('Motel · 4.6 stars',
                     'A Nicer Motel',
                     'Google lists it at 4.6 stars from about 294 reviews. 867-536-4639.',
                     'https://anicermotel.com/'),
                    ('Hotel · 3.7 stars',
                     'Big Horn Hotel',
                     'Google lists it at 3.7 stars from about 260 reviews. 867-536-2020.',
                     'http://www.bighornhotel.ca/')]},
 'eat': {'title': 'A couple of local restaurants.',
         'intro': 'These have the best Google ratings among Watson Lake restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 4.3 stars', 'Nugget Restaurant', 'Google lists it at 4.3 stars from about 300 reviews. 867-536-2233.', None),
                   ('Pub and restaurant · 4.0 stars',
                    'Tags',
                    'Google lists it at 4.0 stars from about 228 reviews. 867-536-7422.',
                    'https://www.facebook.com/watsonlaketags')]},
 'explore': {'title': 'A sign forest and the Alaska Highway.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Sign Post Forest',
                        'Thousands of signs posted by travelers along the Alaska Highway, a short walk from the visitor centre.',
                        'https://www.google.com/maps/search/?api=1&query=Sign%20Post%20Forest%20Watson%20Lake',
                        'Map'),
                       ('Northern Lights Space & Science Centre',
                        'A planetarium and science centre in town; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Northern%20Lights%20Space%20and%20Science%20Centre%20Watson%20Lake',
                        'Map'),
                       ('Alaska Highway',
                        'The historic highway runs through town; many travelers stop for fuel and lodging.',
                        'https://www.google.com/maps/search/?api=1&query=Alaska%20Highway%20Watson%20Lake',
                        'Map')]},
 'events': {'url': 'https://travelyukon.com/',
            'button': 'See Travel Yukon',
            'cards': [('Summer', 'Peak season', 'Summer is the main travel season; lodging fills.'),
                      ('Aug–Mar', 'Northern lights', 'The northern lights are visible on clear, dark nights.'),
                      ('Winter', 'Severe cold', 'Winters are severe and services are limited.')]},
 'itinerary': {'intro': 'A sample Watson Lake weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The sign forest',
                         [('Morning', 'Clear customs at Whitehorse, fly on and land.'),
                          ('Afternoon', 'The Sign Post Forest and the science centre.'),
                          ('Evening', 'Dinner at the Nugget.')]),
                        ('SUNDAY',
                         'Onward',
                         [('Morning', 'Fuel and weather check.'), ('Afternoon', 'Fly on to Whitehorse or Alaska, or return south.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Fuel', 'Fuel is by permit only; call ahead.'),
          ('Remote', 'Services are limited; carry survival gear.'),
          ('Cold', 'Winters are severe.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A highway stop with a famous sign forest · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
