"""Generate docs/flin-flon/index.html: Flin Flon & the Northern Lakes (CYFO).

Facts checked Dec 29, 2026 from: airport directories, the airfield directory listing and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'flin-flon',
 'name': 'Flin Flon & the Northern Lakes',
 'state': 'Manitoba',
 'number': 475,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYFO',
 'nm': 1582,
 'flight_time': '~10 hr 46 <small>min</small>',
 'style': 'Car needed',
 'place': 'Flin Flon, Manitoba',
 'description': 'A northern mining town on the Saskatchewan border, built on a rock, with a giant statue of its namesake, lake fishing and a lodge '
                'on the water, reached from a paved city airport open around the clock.',
 'lede': 'A northern mining town built on rock.',
 'intro': 'Flin Flon is a mining town in northern Manitoba, on the Saskatchewan border, with houses and streets built on the Canadian Shield rock '
          'and a statue of its fictional namesake. It is a gateway to northern lakes and fishing. The restaurant choices are limited, so this is a '
          'trip for lake and wilderness lovers. Canada is an international flight, so read the border box first.',
 'pills': ['Outdoors', 'Lake', 'Stays'],
 'flight': {'title': 'A paved city airport that is open around the clock.',
            'intro': 'CYFO is at about 998 ft, with an asphalt runway of about 5,000 x 150 ft; sources list it as 01/19 and as 18/36, so check the '
                     'designation. Fuel is listed as 100LL and Jet A-1. AWOS is on 128.7 and Winnipeg Radio on 122.0. The airport is listed as open '
                     '24 hours, with the terminal open 0600 to 2100 weekdays and 0600 to 1800 weekends. It is run by the City of Flin Flon '
                     '(204-687-7447). Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; we did not have FAA or '
                     'AirNav data for this field.',
            'fbo': ['Flin Flon Airport', 'City of Flin Flon · operator', '204-687-7447', ''],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Winnipeg (CYWG).',
                      'Runway designation differs between sources; check the Canada Flight Supplement.',
                      'We did not verify fuel prices or fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a ride or a car ahead. The lodge on the '
                      'water is a drive from town.'},
 'stay': {'title': 'Where to stay near Flin Flon.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.Lodging is limited.',
          'cards': [('Our pick · 4.6 stars',
                     'Bakers Narrows Lodge & Conference Centre',
                     'A lodge on the water outside town, known for fishing. Google lists it at 4.6 stars from about 197 reviews. 204-681-3250.',
                     'http://www.bakersnarrowslodge.com/'),
                    ('Hotel · 3.7 stars',
                     'Victoria Inn Flin Flon',
                     'Google lists it at 3.7 stars from about 431 reviews. 204-687-7555.',
                     'https://flinflon.vicinn.com/')]},
 'eat': {'title': 'A few local spots, and the lodge.',
         'intro': 'These have the best Google ratings among Flin Flon restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Local · 4.7 stars',
                    'The Orange Toad',
                    'A restaurant on Main Street. Google lists it at 4.7 stars from about 163 reviews. 204-687-5093.',
                    None),
                   ('Lodge dining · 4.6 stars',
                    'Bakers Narrows Lodge',
                    'Google also lists the lodge for dining; we did not verify what it serves. 204-681-3250.',
                    'http://www.bakersnarrowslodge.com/'),
                   ('Chicken · 4.2 stars',
                    'Chicken Chef',
                    'Google lists it at 4.2 stars from about 381 reviews. 204-687-3779.',
                    'http://www.chickenchef.ca/')]},
 'explore': {'title': 'A giant statue, northern lakes and mining history.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Flintabbatey Flonatin statue',
                        'A giant statue of the town’s fictional namesake.',
                        'https://www.google.com/maps/search/?api=1&query=Flintabbatey%20Flonatin%20statue%20Flin%20Flon',
                        'Map'),
                       ('Lake fishing',
                        'The lodge and nearby lakes are known for fishing; check licences and guides.',
                        'http://www.bakersnarrowslodge.com/',
                        'Lodge'),
                       ('Town on the rock',
                        'Streets and houses built on the Canadian Shield; take a walk or drive around town.',
                        'https://www.google.com/maps/search/?api=1&query=Flin%20Flon%20Manitoba',
                        'Map')]},
 'events': {'url': 'https://www.travelmanitoba.com/',
            'button': 'See Travel Manitoba',
            'cards': [('Summer', 'Fishing season', 'Summer is the main season for the lakes.'),
                      ('Winter', 'Very cold', 'Winters are very cold; plan for de-icing.'),
                      ('Year-round', 'Remote', 'Services are limited; carry what you need.')]},
 'itinerary': {'intro': 'A sample Flin Flon weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The lake',
                         [('Morning', 'Clear customs at Winnipeg, fly north and land.'),
                          ('Afternoon', 'The lodge and a lake outing.'),
                          ('Evening', 'Dinner at the lodge or The Orange Toad.')]),
                        ('SUNDAY',
                         'The statue and home',
                         [('Morning', 'See the statue and the town.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Remote', 'Services are limited.'),
          ('Cold', 'Winters are very cold.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A northern mining town built on rock · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
