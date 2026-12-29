"""Generate docs/red-deer/index.html: Red Deer & the Waskasoo Parks (CYQF).

Facts checked Dec 29, 2026 from: airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'red-deer',
 'name': 'Red Deer & the Waskasoo Parks',
 'state': 'Alberta',
 'number': 470,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQF',
 'nm': 1868,
 'flight_time': '~12 hr 42 <small>min</small>',
 'style': 'Car needed',
 'place': 'Red Deer, Alberta',
 'description': 'Alberta’s mid-way city, between Calgary and Edmonton, with river-valley parks, a sports hall of fame and plenty of restaurants, '
                'reached from Red Deer Regional.',
 'lede': 'A river-valley city halfway up Alberta.',
 'intro': 'Red Deer sits on the Red Deer River about midway between Calgary and Edmonton, with the Waskasoo park system running through the city and '
          'a large selection of hotels and restaurants. Red Deer Regional (CYQF) has an FBO and a paved runway. Canada is an international flight, '
          'so read the border box first.',
 'pills': ['Outdoors', 'Dining', 'Stays'],
 'flight': {'title': 'A regional airport with an FBO.',
            'intro': 'CYQF is at about 2,968 ft. Sources agree on a common traffic frequency of 118.5 and an ATIS on 124.0, but they disagree on '
                     'runway length: one lists about 5,500 ft and another lists 7,500 ft, which would match a planned extension. Directories name '
                     'Tucana Aviation as the FBO and list avgas and jet fuel. Confirm runway data, frequencies and hours in the Canada Flight '
                     'Supplement and NOTAMs; we did not have FAA or AirNav data for this field. We did not verify fuel prices.',
            'fbo': ['Tucana Aviation', 'FBO at Red Deer Regional per directories; we did not verify a phone number', '', ''],
            'notes': ['Directories list this as not an airport of entry, so from the U.S. clear Canadian customs first at an airport of entry, such '
                      'as Calgary/Springbank (CYBW).',
                      'Runway length conflicts between sources; check the Canada Flight Supplement and NOTAMs.',
                      'We did not verify fuel prices, parking or fees; ask the FBO ahead.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; ask the FBO about a ride, or arrange a car ahead. '
                      'The hotels and restaurants listed are in Red Deer.'},
 'stay': {'title': 'Where to stay near Red Deer.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Holiday Inn Express Red Deer North',
                     'Google lists it at 4.7 stars from about 700 reviews. 587-457-7829.',
                     'https://www.ihg.com/'),
                    ('Suites · 4.7 stars',
                     'Staybridge Suites Red Deer North',
                     'Google lists it at 4.7 stars from about 393 reviews. 587-457-5851.',
                     'https://www.ihg.com/'),
                    ('Hotel · 4.5 stars',
                     'Sandman Hotel Red Deer',
                     'Google lists it at 4.5 stars from about 1,830 reviews. 403-343-7400.',
                     'https://www.sandmanhotels.com/red-deer'),
                    ('Hotel · 4.5 stars',
                     'Best Western Plus Red Deer Inn & Suites',
                     'Google lists it at 4.5 stars from about 763 reviews. 403-346-3555.',
                     'https://www.bestwestern.com/')]},
 'eat': {'title': 'Bistros, grills and steaks downtown and along the avenues.',
         'intro': 'These have the best Google ratings among Red Deer restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Bistro · 4.8 stars',
                    'Sprouts Vine Bistro',
                    'Google lists it at 4.8 stars from about 467 reviews. 403-872-1614.',
                    'http://sproutsvinebistro.ca/'),
                   ('Mediterranean · 4.8 stars',
                    'Mediterranean Lava Grill',
                    'Google lists it at 4.8 stars from about 800 reviews. 403-406-3192.',
                    None),
                   ('Barbecue · 4.7 stars',
                    'Montana’s BBQ & Bar',
                    'Google lists it at 4.7 stars from about 5,170 reviews. 403-352-0030.',
                    'https://www.montanas.ca/en/locations/ab/red-deer'),
                   ('Restaurant · 4.7 stars',
                    '53 on Ross',
                    'Google lists it at 4.7 stars from about 256 reviews. 403-392-3046.',
                    'http://53onross.com/')]},
 'explore': {'title': 'River-valley trails and a sports hall of fame.',
             'intro': 'We did not verify hours or admission, so check before you go.',
             'items': [('Waskasoo Park',
                        'The trail and park system along the Red Deer River through the city.',
                        'https://www.google.com/maps/search/?api=1&query=Waskasoo%20Park%20Red%20Deer',
                        'Map'),
                       ('Alberta Sports Hall of Fame & Museum',
                        'A museum of Alberta sport on the Highway 2 corridor.',
                        'https://www.google.com/maps/search/?api=1&query=Alberta%20Sports%20Hall%20of%20Fame%20and%20Museum%20Red%20Deer',
                        'Map'),
                       ('Red Deer Rebels',
                        'The city’s junior hockey team plays at the ENMAX Centrium in season.',
                        'https://www.google.com/maps/search/?api=1&query=ENMAX%20Centrium%20Red%20Deer',
                        'Map')]},
 'events': {'url': 'https://www.travelalberta.com/',
            'button': 'See Travel Alberta',
            'cards': [('July', 'Westerner Days', 'The city’s summer fair is usually in July; check the dates.'),
                      ('Fall–spring', 'Hockey season', 'The Red Deer Rebels play in season.'),
                      ('Winter', 'Cold season', 'Winters are cold; check the forecast and de-icing.')]},
 'itinerary': {'intro': 'A sample Red Deer weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The river valley',
                         [('Morning', 'Fly in; check in at your hotel.'),
                          ('Afternoon', 'Waskasoo Park trails.'),
                          ('Evening', 'Dinner at Sprouts Vine Bistro.')]),
                        ('SUNDAY',
                         'A museum and home',
                         [('Morning', 'Alberta Sports Hall of Fame.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Runway', 'Length conflicts between sources; check the CFS.'),
          ('Car', 'A car makes the area easier.'),
          ('Winter', 'Cold; plan for de-icing.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A river-valley city halfway up Alberta · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
