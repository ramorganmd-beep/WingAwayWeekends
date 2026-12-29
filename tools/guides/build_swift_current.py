"""Generate docs/swift-current/index.html: Swift Current & Cypress Hills (CYYN).

Facts checked Dec 29, 2026 from: the City of Swift Current airport page, airport directories and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'swift-current',
 'name': 'Swift Current & Cypress Hills',
 'state': 'Saskatchewan',
 'number': 472,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYYN',
 'nm': 1608,
 'flight_time': '~10 hr 56 <small>min</small>',
 'style': 'Car needed',
 'place': 'Swift Current, Saskatchewan',
 'description': 'A southwest Saskatchewan prairie city on the Trans-Canada, a gateway to Cypress Hills and the Great Sand Hills, with a city airport '
                'and 24-hour self-serve fuel.',
 'lede': 'A prairie stop near the Cypress Hills.',
 'intro': 'Swift Current is a city on the Trans-Canada Highway in southwest Saskatchewan, with prairie in every direction. It is a base for Cypress '
          'Hills Interprovincial Park, the highest point between the Rockies and Labrador, and the Great Sand Hills, both a drive away. Swift '
          'Current Airport (CYYN) has paved runways and a self-serve fuel facility. Canada is an international flight, so read the border box first.',
 'pills': ['Outdoors', 'Stays'],
 'flight': {'title': 'A city airport with self-serve fuel.',
            'intro': 'CYYN is at about 2,681 ft. Sources list a longest runway of 4,250 ft (13/31 in one place, 12/30 in another) and a shorter '
                     '2,500-ft runway. Touch N Go Aviation operates a 24-hour card-lock fuel facility, which the city says dispenses 100LL and Jet '
                     'A-1. One listing shows AWOS 124.7 and radio 123.275. Confirm runway data, frequencies and hours in the Canada Flight '
                     'Supplement and NOTAMs; we did not have FAA or AirNav data for this field. We did not verify fuel prices.',
            'fbo': ['Touch N Go Aviation',
                    'Self-serve fuel facility per the city',
                    '',
                    'https://www.swiftcurrent.ca/divisions/infrastructure-operations/swift-current-airport'],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Regina (CYQR).',
                      'Runway designations and frequencies differ between sources; check the Canada Flight Supplement.',
                      'The facility is self-serve with a card; ask ahead about how it works.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a ride or a car ahead. Cypress Hills and '
                      'the Great Sand Hills are a drive from the city.'},
 'stay': {'title': 'Where to stay near Swift Current.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars', 'Widus Inn', 'Google lists it at 4.6 stars from about 291 reviews. 306-816-1234.', None),
                    ('Home Inn · 4.3 stars',
                     'Home Inn & Suites Swift Current',
                     'Google lists it at 4.3 stars from about 596 reviews. 306-778-7788.',
                     'https://www.homehotels.ca/swift-current'),
                    ('Hotel · 4.3 stars',
                     'Coast Swift Current Hotel',
                     'Google lists it at 4.3 stars from about 377 reviews. 306-773-4643.',
                     'https://www.coasthotels.com/'),
                    ('Motel · 4.3 stars',
                     'Caravel Motel',
                     'Google lists it at 4.3 stars from about 190 reviews. 306-773-8385.',
                     'https://www.caravelmotel.com/')]},
 'eat': {'title': 'Indian, diner and grill in town.',
         'intro': 'These have the best Google ratings among Swift Current restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Indian · 4.8 stars',
                    'Curry Town',
                    'Google lists it at 4.8 stars from about 811 reviews. 306-971-0046.',
                    'https://currytown.ca/'),
                   ('Diner · 4.7 stars',
                    'Nightjar Diner Co.',
                    'Google lists it at 4.7 stars from about 282 reviews. 306-773-2749.',
                    'https://nightjardiner.co/'),
                   ('Grill · 4.7 stars',
                    'Sam’s Grill',
                    'Google lists it at 4.7 stars from about 239 reviews. 306-773-0399.',
                    'https://swiftcurrent.samsgrill.ca/'),
                   ('Greek · 4.5 stars',
                    'Akropol',
                    'Google lists it at 4.5 stars from about 657 reviews. 306-773-5454.',
                    'https://www.akropol.ca/')]},
 'explore': {'title': 'Hills, sand dunes and a small-city museum.',
             'intro': 'We did not verify hours, drive times or admission, so check before you go.',
             'items': [('Cypress Hills Interprovincial Park',
                        'A high, forested plateau on the Alberta border, a drive southwest of the city.',
                        'https://www.google.com/maps/search/?api=1&query=Cypress%20Hills%20Interprovincial%20Park%20Saskatchewan',
                        'Map'),
                       ('Great Sand Hills',
                        'A large area of sand dunes and prairie north of the city; check access.',
                        'https://www.google.com/maps/search/?api=1&query=Great%20Sand%20Hills%20Saskatchewan',
                        'Map'),
                       ('Swift Current Museum',
                        'The city’s museum.',
                        'https://www.google.com/maps/search/?api=1&query=Swift%20Current%20Museum%20Saskatchewan',
                        'Map')]},
 'events': {'url': 'https://www.swiftcurrent.ca/',
            'button': 'See the City',
            'cards': [('Summer', 'Peak season', 'Cypress Hills fills early in summer; book ahead.'),
                      ('Winter', 'Cold season', 'Winters are cold; plan for de-icing.'),
                      ('Year-round', 'Wind', 'The plains are windy.')]},
 'itinerary': {'intro': 'A sample Swift Current weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The hills',
                         [('Morning', 'Clear customs at Regina, fly on and land; pick up a car.'),
                          ('Afternoon', 'Drive to Cypress Hills.'),
                          ('Evening', 'Dinner at Sam’s Grill.')]),
                        ('SUNDAY',
                         'Sand and home',
                         [('Morning', 'Great Sand Hills.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Car', 'You need a car.'),
          ('Data', 'Airport data conflicts; check the CFS.'),
          ('Wind', 'The plains are windy.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A prairie stop near the Cypress Hills · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
