"""Generate docs/regina/index.html: Regina & Wascana Centre (CYQR).

Facts checked Dec 29, 2026 from: the airport’s aviation-support page, airport directories, a 2020 CBSA airport list and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'regina',
 'name': 'Regina & Wascana Centre',
 'state': 'Saskatchewan',
 'number': 471,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQR',
 'nm': 1512,
 'flight_time': '~10 hr 17 <small>min</small>',
 'style': 'Car needed',
 'place': 'Regina, Saskatchewan',
 'description': 'The prairie capital: the domed Legislative Building and Wascana Centre, the RCMP Heritage Centre and the Royal Saskatchewan Museum, '
                'reached from Regina International, an airport of entry with a general aviation FBO.',
 'lede': 'Saskatchewan’s capital, with a customs airport.',
 'intro': 'Regina is the capital of Saskatchewan, a prairie city built around Wascana Centre, a large urban park with a lake, the domed Legislative '
          'Building and the Royal Saskatchewan Museum. The RCMP Heritage Centre tells the story of the Mounties, who train in Regina. Regina '
          'International (CYQR) is an airport of entry with a general aviation FBO. Canada is an international flight, so read the border box first.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A customs airport with two general aviation operators.',
            'intro': 'CYQR is Regina International, at about 1,895 ft, with a control tower. The airport’s own aviation-support page lists KREOS '
                     'Aviation (306-924-8322) and the Regina Flying Club (306-525-6194) for general aviation. A 2021 airport circular lists KREOS '
                     'with Jet A-1 and avgas and the flying club with avgas. We did not verify fuel prices. Confirm runway data, frequencies and '
                     'hours in the Canada Flight Supplement and NOTAMs; we did not have FAA or AirNav data for this field.',
            'fbo': ['KREOS Aviation',
                    'Also the Regina Flying Club · 306-525-6194',
                    '306-924-8322',
                    'https://www.yqr.ca/en/corporate/pilot-information/aviation-support'],
            'notes': ['CYQR appears as an airport of entry on a 2020 CBSA list and third-party sources; confirm hours and your CANPASS call with '
                      'CBSA.',
                      'Tower and ATIS frequencies and runway lengths are not given here; take them from the Canada Flight Supplement.',
                      'We did not verify fuel prices, parking or fees; ask the FBO ahead.'],
            'around_title': 'You will want a car.',
            'around': 'The city is a short drive from the airport. We did not find a confirmed rental desk at the FBO, so ask KREOS about a car or a '
                      'ride when you call.'},
 'stay': {'title': 'Where to stay near Regina.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.5 stars',
                     'The Hotel Saskatchewan, Autograph Collection',
                     'The grand downtown hotel near Wascana Centre. Google lists it at 4.5 stars from about 1,480 reviews. 306-522-7691.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.4 stars',
                     'The Atlas Hotel',
                     'Google lists it at 4.4 stars from about 2,580 reviews. 306-586-3443.',
                     'http://www.atlashotel.com/'),
                    ('Marriott · 4.5 stars',
                     'Fairfield by Marriott Regina',
                     'Google lists it at 4.5 stars from about 720 reviews. 306-545-9777.',
                     'https://www.marriott.com/'),
                    ('Home Inn · 4.4 stars',
                     'Home Inn & Suites Regina East',
                     'Google lists it at 4.4 stars from about 394 reviews. 306-522-4434.',
                     'https://www.homehotels.ca/regina-east')]},
 'eat': {'title': 'Persian, Japanese and a bar-and-grill downtown.',
         'intro': 'These have the best Google ratings among Regina restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Persian · 4.9 stars',
                    'Nik Persian Restaurant',
                    'Google lists it at 4.9 stars from about 434 reviews. 306-559-2070.',
                    'https://www.nikpersian.ca/'),
                   ('Japanese · 4.9 stars',
                    'Hana Kitchen',
                    'Google lists it at 4.9 stars from about 235 reviews. 306-559-5911.',
                    'https://hana-kitchen-regina.square.site/'),
                   ('Dining · 4.8 stars',
                    'Memories Dining & Bar',
                    'Google lists it at 4.8 stars from about 830 reviews. 306-522-1999.',
                    'https://www.memoriesdining.com/'),
                   ('Restaurant · 4.8 stars', '1919 Kitchen + Bar', 'Google lists it at 4.8 stars from about 247 reviews. 306-525-5255.', None)]},
 'explore': {'title': 'A park, a museum and the Mounties.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('Wascana Centre',
                        'A large urban park around a lake, with the Legislative Building and museum.',
                        'https://www.google.com/maps/search/?api=1&query=Wascana%20Centre%20Regina',
                        'Map'),
                       ('Saskatchewan Legislative Building',
                        'A domed building in the park; check tour hours.',
                        'https://www.google.com/maps/search/?api=1&query=Saskatchewan%20Legislative%20Building%20Regina',
                        'Map'),
                       ('Royal Saskatchewan Museum',
                        'The province’s natural history museum.',
                        'https://www.google.com/maps/search/?api=1&query=Royal%20Saskatchewan%20Museum%20Regina',
                        'Map'),
                       ('RCMP Heritage Centre',
                        'A museum of the Royal Canadian Mounted Police, which trains recruits in Regina.',
                        'https://www.google.com/maps/search/?api=1&query=RCMP%20Heritage%20Centre%20Regina',
                        'Map')]},
 'events': {'url': 'https://www.yqr.ca/en/corporate/pilot-information/aviation-support',
            'button': 'See the airport page',
            'cards': [('Summer', 'Prairie summer', 'Warm and long days; check events in the city.'),
                      ('Winter', 'Cold season', 'Winters are very cold; plan for de-icing.'),
                      ('Year-round', 'Wind', 'The plains are windy; check the forecast.')]},
 'itinerary': {'intro': 'A sample Regina weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The park and the museums',
                         [('Morning', 'Fly in, clear customs and check in.'),
                          ('Afternoon', 'Wascana Centre and the Legislative Building.'),
                          ('Evening', 'Dinner at Memories or Nik Persian.')]),
                        ('SUNDAY',
                         'The Mounties and home',
                         [('Morning', 'RCMP Heritage Centre.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs in advance.'),
          ('Wind', 'The plains are windy.'),
          ('Cold', 'Winters are very cold.'),
          ('Car', 'The city is spread out.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Saskatchewan’s capital, with a customs airport · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
