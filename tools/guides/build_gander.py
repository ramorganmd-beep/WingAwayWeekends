"""Generate docs/gander/index.html: Gander & the Aviation Crossroads (CYQX).

Facts checked Dec 29, 2026 from: the airport’s website, airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'gander',
 'name': 'Gander & the Aviation Crossroads',
 'state': 'Newfoundland and Labrador',
 'number': 479,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQX',
 'nm': 1419,
 'flight_time': '~9 hr 39 <small>min</small>',
 'style': 'Car needed',
 'place': 'Gander, Newfoundland and Labrador',
 'description': 'A town built around an airport that once served the transatlantic crossing, with an aviation museum, the story behind Come From '
                'Away and lakes and woods close by, reached from a 10,200-ft runway.',
 'lede': 'A crossroads of the North Atlantic.',
 'intro': 'Gander grew up around its airport, which was a key refuelling stop for transatlantic flights and took in many diverted airliners in '
          'September 2001, the story told in the musical Come From Away. It is a town of lakes and woods in central Newfoundland, with an aviation '
          'museum and a small set of hotels and restaurants. Gander International (CYQX) is an airport of entry with several FBOs. This is a long '
          'flight for a weekend, so plan fuel and weather carefully, and read the border box first.',
 'pills': ['History', 'Aviation museums', 'Lake'],
 'flight': {'title': 'A big transatlantic airport with three FBOs.',
            'intro': 'CYQX is at about 496 ft, with a longest runway listed at 10,200 x 200 ft (03/21). Directories list Gander Aviation, Irving '
                     'Aviation (ground 121.9 and ATIS 124.8 per its page) and Woodward Aviation as FBOs. Fuel is listed mainly as jet fuel, and one '
                     'directory lists the field as jet only, so a piston airplane should ask about avgas before it plans a landing here. Sources '
                     'disagree on whether there is a control tower. The airport’s own site describes customs and immigration clearance. Confirm '
                     'runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; FAA data for Canadian fields is likely not '
                     'complete or correct. We did not verify fuel prices or fees.',
            'fbo': ['Gander Aviation, Irving Aviation and Woodward Aviation',
                    'Directories list all three; we did not verify phone numbers',
                    '',
                    'https://www.google.com/maps/search/?api=1&query=Irving%20Aviation%20Services%20Gander%20Airport'],
            'notes': ['CYQX is listed as an airport of entry with customs on site; confirm hours and your CANPASS call before you arrive.',
                      'Avgas is not clearly available: ask the FBOs before you plan to land in a piston airplane.',
                      'We did not verify fuel prices, handling or parking fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'The town is a short drive from the airport. We did not verify a rental desk at the FBOs; ask when you call, or take a taxi.'},
 'stay': {'title': 'Where to stay near Gander.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.3 stars',
                     'Comfort Inn Gander',
                     'Google lists it at 4.3 stars from about 378 reviews. 709-256-3535.',
                     'https://comfortinngander.com/'),
                    ('Hotel · 4.0 stars',
                     'Quality Hotel & Suites',
                     'Google lists it at 4.0 stars from about 463 reviews. 709-256-3931.',
                     'http://www.qualityhotelgander.com/'),
                    ('Hotel · 4.0 stars',
                     'Sinbad’s Hotel & Suites',
                     'Google lists it at 4.0 stars from about 508 reviews. 709-651-2678.',
                     'http://www.steelehotels.com/'),
                    ('Inn · 4.0 stars',
                     'Country Inn',
                     'Google lists it at 4.0 stars from about 152 reviews. 709-256-4005.',
                     'http://countryinngander.ca/')]},
 'eat': {'title': 'Local diners and bakeries.',
         'intro': 'These have the best Google ratings among Gander restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Bakery · 4.5 stars', 'Rosie’s Restaurant & Bakery', 'Google lists it at 4.5 stars from about 993 reviews. 709-256-6087.', None),
                   ('Restaurant · 4.5 stars',
                    'Highlight Restaurant',
                    'Google lists it at 4.5 stars from about 161 reviews. 709-256-3347.',
                    'https://www.facebook.com/newhighlight/'),
                   ('Wings · 4.4 stars',
                    'Wing ’n It Gander',
                    'Google lists it at 4.4 stars from about 254 reviews. 709-651-0880.',
                    'http://www.wingnit.ca/'),
                   ('Pizza · 4.3 stars',
                    'Louis Gee’s Pizza',
                    'Google lists it at 4.3 stars from about 344 reviews. 709-256-8500.',
                    'https://louisgees.ca/')]},
 'explore': {'title': 'An aviation museum and a lake.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('North Atlantic Aviation Museum',
                        'A museum of the airport’s role in transatlantic flying, in town.',
                        'https://www.google.com/maps/search/?api=1&query=North%20Atlantic%20Aviation%20Museum%20Gander',
                        'Map'),
                       ('Gander International Airport terminal',
                        'The airport where many airliners landed on September 11, 2001; the town’s story is told in Come From Away.',
                        'https://www.google.com/maps/search/?api=1&query=Gander%20International%20Airport',
                        'Map'),
                       ('Gander Lake',
                        'A large lake beside the town.',
                        'https://www.google.com/maps/search/?api=1&query=Gander%20Lake%20Newfoundland',
                        'Map')]},
 'events': {'url': 'https://www.newfoundlandlabrador.com/',
            'button': 'See Newfoundland and Labrador tourism',
            'cards': [('Summer', 'Best season', 'Summer is the best season for the woods and lakes.'),
                      ('Winter', 'Cold and snow', 'Winters are cold and snowy; plan for de-icing.'),
                      ('Year-round', 'Weather', 'Fog and wind are common on the island.')]},
 'itinerary': {'intro': 'A sample Gander weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The aviation museum',
                         [('Morning', 'Fly in, clear customs and check in.'),
                          ('Afternoon', 'The North Atlantic Aviation Museum.'),
                          ('Evening', 'Dinner at Rosie’s or Highlight.')]),
                        ('SUNDAY',
                         'The lake and home',
                         [('Morning', 'Gander Lake and the airport terminal.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs in advance.'),
          ('Fuel', 'Avgas is not clearly available; ask first.'),
          ('Long flight', 'This is a long flight; plan fuel and weather.'),
          ('Weather', 'Fog and wind are common.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A crossroads of the North Atlantic · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
