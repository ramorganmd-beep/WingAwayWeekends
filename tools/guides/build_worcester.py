"""Generate docs/worcester/index.html: Worcester & the Art Museum (KORH).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Atlantic Aviation phone from directories (the city names another operator).
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'worcester',
 'name': 'Worcester & the Art Museum',
 'state': 'Massachusetts',
 'number': 431,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KORH',
 'nm': 614,
 'flight_time': '~4 hr 10 <small>min</small>',
 'style': 'Car needed',
 'place': 'Worcester, Massachusetts',
 'description': 'New England’s second-largest city, with a major art museum, a nature and science center and a growing restaurant scene, from a '
                'towered airport with a 7,001-ft runway.',
 'lede': 'A big art museum in New England’s other big city.',
 'intro': 'Worcester is Massachusetts’ second-largest city, in the center of the state, with the Worcester Art Museum, a nature and science center '
          'and a revived downtown. Worcester Regional (KORH) is a towered airport with a 7,001-ft runway, arresting systems at both ends and an FBO '
          'on the field, a short drive from downtown.',
 'pills': ['Dining', 'History', 'Stays'],
 'flight': {'title': 'A towered airport with a 7,001-ft runway and an FBO.',
            'intro': 'KORH has a control tower; the CTAF is 120.5, the ATIS is 126.55 and UNICOM is 122.95. Field elevation is about 1,009 ft. '
                     'Runway 11/29 is 7,001 by 150 ft of grooved asphalt and runway 15/33 is 5,000 by 100 ft. AirNav lists 100LL and Jet A, major '
                     'airframe service and continuous attendance. The FAA data was effective December 24, 2026.',
            'fbo': ['Atlantic Aviation',
                    'Listed as the FBO by most sources; the city lists a different operator, so confirm',
                    '508-755-5870',
                    'https://www.airnav.com/airport/KORH'],
            'notes': ['AirNav lists engineered material arresting systems at the ends of runways 11 and 29, and says to give two hours’ notice for '
                      'customs.',
                      'Wildlife and birds are on and near the airport.',
                      'Sources disagree on the FBO’s name and hours; call before you land, and ask about fuel prices, ramp fees and courtesy cars.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Worcester is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Worcester.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Homewood · 4.5 stars',
                     'Homewood Suites by Hilton Worcester',
                     '1 Washington Sq, 508-755-1234. Google lists it at 4.5 stars from about 759 reviews.',
                     None),
                    ('AC Hotel · 4.4 stars',
                     'AC Hotel Worcester',
                     '125 Front St, 774-420-7555. Google lists it at 4.4 stars from about 823 reviews.',
                     None),
                    ('Hampton · 4.3 stars',
                     'Hampton Inn & Suites Worcester',
                     '65 Prescott St, 508-886-9005. Google lists it at 4.3 stars from about 626 reviews.',
                     None),
                    ('Boutique · 4.3 stars',
                     'Beechwood Hotel',
                     '363 Plantation St, 508-754-5789. Google lists it at 4.3 stars from about 730 reviews.',
                     'http://beechwoodhotel.com/')]},
 'eat': {'title': 'Steak, Brazilian and Italian.',
         'intro': 'These have the best Google ratings among Worcester restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    '1885',
                    '48 Green St, 774-670-0933. Google lists it at 4.9 stars from about 974 reviews.',
                    'http://1885worcester.com/'),
                   ('Brazilian · 4.9 stars',
                    'Alma Gaucha Worcester',
                    '526 Main St, 508-304-6775. Google lists it at 4.9 stars from about 1,510 reviews.',
                    'http://almagauchaw.com/'),
                   ('Bistro · 4.8 stars',
                    'Tasty Experience Bistro',
                    '162 Harding St, 508-459-0012. Google lists it at 4.8 stars from about 1,120 reviews.',
                    None),
                   ('Italian · 4.7 stars',
                    'Mare E Monti Trattoria',
                    '19 Wall St, 508-767-1800. Google lists it at 4.7 stars from about 1,375 reviews.',
                    'https://mareemontitrattoria.com/')]},
 'explore': {'title': 'Art and nature.',
             'intro': 'We did not verify hours or admission for any of these, so check before you go.',
             'items': [('Worcester Art Museum',
                        'A large art museum with a broad collection, including arms and armor; check its hours and admission.',
                        'https://www.worcesterart.org/',
                        'Worcester Art Museum'),
                       ('ECOTarium',
                        'A nature and science center on a wooded campus; check its hours and seasonal offerings.',
                        'https://www.ecotarium.org/',
                        'ECOTarium'),
                       ('Downtown and Shrewsbury Street',
                        'Worcester’s restaurant districts are downtown and along Shrewsbury Street; we did not verify hours.',
                        'https://www.discovercentralma.com/',
                        'Discover Central Mass')]},
 'events': {'url': 'https://www.discovercentralma.com/',
            'button': 'See Central Massachusetts',
            'cards': [('Year-round', 'Museum exhibits', 'Check the museum for current shows.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.'),
                      ('Winter', 'Snow', 'Plan for snow and ice; check NOTAMs.')]},
 'itinerary': {'intro': 'A sample Worcester weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Art and dinner',
                         [('Morning', 'Land at KORH, fuel up, pick up a car.'),
                          ('Afternoon', 'The Worcester Art Museum.'),
                          ('Evening', 'Dinner at 1885 or Alma Gaucha.')]),
                        ('SUNDAY',
                         'Nature and home',
                         [('Morning', 'Brunch downtown, then the ECOTarium.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 126.55; when the tower is closed, use CTAF 120.5.'),
          ('Arresting systems', 'Runways 11 and 29 have arresting systems at the ends.'),
          ('Elevation', 'The field sits at about 1,009 ft.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A big art museum in New England’s other big city · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
