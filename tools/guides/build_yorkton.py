"""Generate docs/yorkton/index.html: Yorkton & the Parkland (CYQV).

Facts checked Dec 29, 2026 from: airport directories and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'yorkton',
 'name': 'Yorkton & the Parkland',
 'state': 'Saskatchewan',
 'number': 473,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQV',
 'nm': 1471,
 'flight_time': '~10 hr 0 <small>min</small>',
 'style': 'Car needed',
 'place': 'Yorkton, Saskatchewan',
 'description': 'An eastern Saskatchewan parkland city with Ukrainian heritage, a Western Development Museum branch and a long-running film '
                'festival, with a municipal airport just north of town.',
 'lede': 'A parkland city with Ukrainian roots.',
 'intro': 'Yorkton is a city in the parkland of eastern Saskatchewan, known for its Ukrainian heritage, a branch of the Western Development Museum '
          'and the Yorkton Film Festival. Yorkton Municipal (CYQV) is about 3 miles north of the city. Canada is an international flight, so read '
          'the border box first.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A municipal airport just north of town.',
            'intro': 'CYQV is at about 1,635 ft, about 2.8 NM north of Yorkton. Sources list runway 04/22 at about 4,800 ft and a second runway '
                     '13/31 at about 3,000 x 100 ft, asphalt, and one lists avgas and jet fuel. Confirm runway data, frequencies and hours in the '
                     'Canada Flight Supplement and NOTAMs; we did not have FAA or AirNav data for this field. We did not verify fuel or hours.',
            'fbo': ['Yorkton Municipal Airport', 'Directories list fuel; we did not verify a phone number', '', ''],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Regina (CYQR).',
                      'Hours and fuel availability are listed differently across sources; call ahead.',
                      'We did not verify fuel prices, parking or fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a ride or a car ahead. The city is about 3 '
                      'miles south of the airport.'},
 'stay': {'title': 'Where to stay near Yorkton.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Ranch stay · 4.7 stars',
                     'The Wayanad Ranch',
                     'A ranch stay outside town. Google lists it at 4.7 stars from about 153 reviews. 306-786-5050.',
                     'http://w-ranch.ca/'),
                    ('Holiday Inn Express · 4.1 stars',
                     'Holiday Inn Express Yorkton East',
                     'Google lists it at 4.1 stars from about 648 reviews. 306-782-9888.',
                     'https://www.ihg.com/'),
                    ('Days Inn · 4.1 stars',
                     'Days Inn & Suites Yorkton',
                     'Google lists it at 4.1 stars from about 533 reviews. 306-994-4325.',
                     'https://www.wyndhamhotels.com/'),
                    ('Home Inn · 4.0 stars',
                     'Home Inn & Suites Yorkton',
                     'Google lists it at 4.0 stars from about 443 reviews. 306-782-7829.',
                     'https://www.homehotels.ca/yorkton')]},
 'eat': {'title': 'Burritos, grills and sushi on Broadway.',
         'intro': 'These have the best Google ratings among Yorkton restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Burritos · 4.9 stars',
                    'EE Burritos',
                    'Google lists it at 4.9 stars from about 267 reviews. 306-783-0090.',
                    'https://eeburritossk.com/'),
                   ('Dining · 4.8 stars', 'Coco Yum', 'Google lists it at 4.8 stars from about 151 reviews.', 'https://cocoyum.ca/'),
                   ('Eatery · 4.6 stars',
                    'The Flats Eatery + Drink',
                    'Google lists it at 4.6 stars from about 337 reviews. 306-782-8822.',
                    'https://theflatseatery.com/yorkton/'),
                   ('Grill · 4.6 stars',
                    'Caraway Grill',
                    'Google lists it at 4.6 stars from about 437 reviews. 306-708-7888.',
                    'https://menu.carawaygrill.com/')]},
 'explore': {'title': 'A museum, a film festival and the prairie.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('Western Development Museum, Yorkton',
                        'A branch of the provincial museum, with exhibits on the region’s settlement.',
                        'https://www.google.com/maps/search/?api=1&query=Western%20Development%20Museum%20Yorkton',
                        'Map'),
                       ('Yorkton Film Festival',
                        'A long-running film festival held in the city; check the dates.',
                        'https://www.google.com/maps/search/?api=1&query=Yorkton%20Film%20Festival',
                        'Map'),
                       ('Downtown Broadway',
                        'The main street of shops and restaurants.',
                        'https://www.google.com/maps/search/?api=1&query=Broadway%20Street%20Yorkton',
                        'Map')]},
 'events': {'url': 'https://www.yorkton.ca/',
            'button': 'See the City',
            'cards': [('Spring', 'Film festival', 'The Yorkton Film Festival is usually in spring; check the dates.'),
                      ('Winter', 'Cold season', 'Winters are cold; plan for de-icing.'),
                      ('Year-round', 'Wind', 'The plains are windy.')]},
 'itinerary': {'intro': 'A sample Yorkton weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The museum and Broadway',
                         [('Morning', 'Clear customs at Regina, fly on and land; pick up a car.'),
                          ('Afternoon', 'Western Development Museum.'),
                          ('Evening', 'Dinner on Broadway.')]),
                        ('SUNDAY',
                         'The ranch and home',
                         [('Morning', 'A walk or a ranch visit.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Car', 'You need a car.'),
          ('Data', 'Airport data conflicts; check the CFS.'),
          ('Wind', 'The plains are windy.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A parkland city with Ukrainian roots · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
