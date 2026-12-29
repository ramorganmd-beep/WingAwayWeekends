"""Generate docs/medicine-hat/index.html: Medicine Hat & the Clay District (CYXH).

Facts checked Dec 29, 2026 from: airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'medicine-hat',
 'name': 'Medicine Hat & the Clay District',
 'state': 'Alberta',
 'number': 469,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYXH',
 'nm': 1707,
 'flight_time': '~11 hr 37 <small>min</small>',
 'style': 'Car needed',
 'place': 'Medicine Hat, Alberta',
 'description': 'A prairie city on the South Saskatchewan River with the Saamis Teepee, the Medalta pottery district and the Esplanade arts centre, '
                'close to its airport.',
 'lede': 'A prairie river city with a pottery past.',
 'intro': 'Medicine Hat is a city of about 60,000 on the South Saskatchewan River in southeastern Alberta, known for its sunshine, the giant Saamis '
          'Teepee beside the Trans-Canada Highway and the Medalta potteries in the Historic Clay District. Medicine Hat Regional (CYXH) is the '
          'city’s airport. Canada is an international flight, so read the border box first.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A city airport with a 5,000-ft runway.',
            'intro': 'CYXH is Medicine Hat Regional, at about 2,352 ft. Directories list a longest runway of about 5,000 ft (03/21) and a shorter '
                     'secondary runway, and list 100LL and Jet A. Sources disagree on frequencies: they show 122.2 as an advisory frequency and an '
                     'AWOS around 124.875. Confirm runway data, frequencies and hours in the Canada Flight Supplement and NOTAMs; we did not have '
                     'FAA or AirNav data for this field. We did not verify fuel prices or FBO services.',
            'fbo': ['Medicine Hat Regional Airport', 'Directories list an independent FBO; we did not verify phone numbers', '', ''],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Calgary/Springbank (CYBW).',
                      'Frequencies and any tower hours conflict between sources; check the Canada Flight Supplement before you fly.',
                      'We did not verify fuel prices, parking or fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a ride or a car ahead. The city is '
                      'compact, and the Medalta district and the Esplanade are in the downtown area.'},
 'stay': {'title': 'Where to stay near Medicine Hat.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Best Western Premier Executive Residency',
                     'Google lists it at 4.8 stars from about 730 reviews. 403-905-3202.',
                     'https://www.bestwestern.com/'),
                    ('Suites · 4.6 stars',
                     'TownePlace Suites by Marriott',
                     'Google lists it at 4.6 stars from about 360 reviews. 403-487-5131.',
                     'https://www.marriott.com/'),
                    ('Hilton · 4.5 stars',
                     'Hampton Inn & Suites by Hilton',
                     'Google lists it at 4.5 stars from about 915 reviews. 403-548-7818.',
                     'https://www.hilton.com/'),
                    ('Motel · 4.6 stars',
                     'Riverside Motel & Suites',
                     'Google lists it at 4.6 stars from about 227 reviews. 403-862-3220.',
                     'https://www.riversidemotel.info/')]},
 'eat': {'title': 'Pubs and kitchens around the city.',
         'intro': 'These have the best Google ratings among Medicine Hat restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Pub · 4.9 stars',
                    'Happy’s Restaurant & Pub',
                    'Google lists it at 4.9 stars from about 1,870 reviews. 403-326-0096.',
                    'https://happysrestaurantpub.ca/'),
                   ('Restaurant · 4.9 stars',
                    'Accents Kitchen',
                    'Google lists it at 4.9 stars from about 470 reviews. 403-487-0088.',
                    'http://accentskitchens.ca/'),
                   ('Restaurant · 4.7 stars',
                    'Blowers & Grafton',
                    'Google lists it at 4.7 stars from about 1,100 reviews. 587-801-4247.',
                    'https://blowersgrafton.com/'),
                   ('Restaurant · 4.9 stars',
                    'JJ Kitchen',
                    'Google lists it at 4.9 stars from about 263 reviews. 403-525-0289.',
                    'https://jjkitchenrestaurant.com/')]},
 'explore': {'title': 'A teepee, a clay district and a river valley.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('Saamis Teepee',
                        'A 65-m-tall teepee beside the Trans-Canada Highway, often called the city’s icon.',
                        'https://www.google.com/maps/search/?api=1&query=Saamis%20Teepee%20Medicine%20Hat',
                        'Map'),
                       ('Medalta, Historic Clay District',
                        'The old pottery buildings and museum on the river.',
                        'https://www.google.com/maps/search/?api=1&query=Medalta%20Historic%20Clay%20District%20Medicine%20Hat',
                        'Map'),
                       ('Esplanade Arts & Heritage Centre',
                        'The city’s museum, gallery and theatre downtown.',
                        'https://www.google.com/maps/search/?api=1&query=Esplanade%20Arts%20and%20Heritage%20Centre%20Medicine%20Hat',
                        'Map'),
                       ('Echo Dale Regional Park',
                        'A river-valley park for picnics and trails.',
                        'https://www.google.com/maps/search/?api=1&query=Echo%20Dale%20Regional%20Park%20Medicine%20Hat',
                        'Map'),
                       ('Red Rock Coulee',
                        'Large round sandstone boulders, a drive from the city.',
                        'https://www.google.com/maps/search/?api=1&query=Red%20Rock%20Coulee%20Natural%20Area%20Alberta',
                        'Map')]},
 'events': {'url': 'https://www.travelalberta.com/places-to-go/cities-towns/medicine-hat',
            'button': 'See Travel Alberta',
            'cards': [('July', 'Exhibition and Stampede', 'The city’s summer fair and rodeo is usually in July; check the dates.'),
                      ('Summer', 'Peak season', 'Summers are warm and sunny.'),
                      ('Winter', 'Cold season', 'Winters are cold; check the forecast and de-icing.')]},
 'itinerary': {'intro': 'A sample Medicine Hat weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The clay district',
                         [('Morning', 'Fly in; drive to the city.'), ('Afternoon', 'Medalta and the Esplanade.'), ('Evening', 'Dinner at Happy’s.')]),
                        ('SUNDAY',
                         'The teepee and home',
                         [('Morning', 'Saamis Teepee and Echo Dale.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Prairie weather', 'Wind and winter storms are common on the plains.'),
          ('Data', 'Airport data conflicts; check the CFS.'),
          ('Car', 'A car makes the area easier.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A prairie river city with a pottery past · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
