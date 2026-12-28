"""Generate docs/minot/index.html: Minot & Scandinavian Heritage Park (KMOT).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Avflight Minot phone from the Avflight and CBP pages; AirNav lists customs service 24 hours at 701-838-6704. Attraction hours conflict or are seasonal, so none stated as fact. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, FBO hours, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'minot',
 'name': 'Minot & Scandinavian Heritage Park',
 'state': 'North Dakota',
 'number': 418,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMOT',
 'nm': 1330,
 'flight_time': '~9 hr 3 <small>min</small>',
 'style': 'Car needed',
 'place': 'Minot, North Dakota',
 'description': 'The Magic City of the northern prairie, with a Nordic heritage park, a zoo and an air museum, from a towered airport with a '
                '7,700-ft runway, an approach lighting system and 24-hour customs service.',
 'lede': 'The Magic City, with a Nordic park and a customs airport.',
 'intro': 'Minot is the largest city in northwestern North Dakota, a prairie hub on the Souris River. Minot International (KMOT) is a towered '
          'airport with a 7,700-ft runway, an Avflight FBO and customs service listed as available around the clock. The town has a 14-acre '
          'Scandinavian heritage park, a zoo and an air museum.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A 7,700-ft runway, an Avflight FBO and customs on the field.',
            'intro': 'KMOT has a control tower; the CTAF is 118.2 when the tower is closed and UNICOM is 122.95. Field elevation is about 1,716 ft. '
                     'Runway 13/31 is 7,700 by 150 ft of grooved concrete with a MALSR on runway 31, and runway 8/26 is 6,348 by 100 ft of grooved '
                     'asphalt. AirNav lists 100LL and Jet A, attendance continuous, major airframe service and customs service available 24 hours, '
                     'with the customs number 701-838-6704. The FAA data was effective December 24, 2026.',
            'fbo': ['Avflight Minot', 'Fuel and services, per Avflight and CBP listings', '701-857-4738', 'https://www.airnav.com/airport/KMOT'],
            'notes': ['Sources disagree about FBO hours: one lists 0400 to 2400 with call-out after hours, another 24 hours with call-out. Call '
                      'ahead.',
                      'AirNav notes deer and birds on and near the airport, and a standard traffic pattern altitude of 1,000 ft.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Minot and the attractions are a short drive from the field. Ask Avflight about a courtesy car, or plan on a rental '
                      'car or a ride share.'},
 'stay': {'title': 'An airport hotel and extended-stay options.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hampton · 4.7 stars',
                     'Hampton Inn & Suites Minot Airport',
                     '1400 N Broadway, 701-838-1400. Google lists it at 4.7 stars from about 560 reviews.',
                     None),
                    ('Staybridge · 4.5 stars',
                     'Staybridge Suites Minot',
                     '3009 S Broadway, 701-852-0852. Google lists it at 4.5 stars from about 514 reviews.',
                     None),
                    ('Hyatt · 4.4 stars',
                     'Hyatt House Minot',
                     '2301 Landmark Dr, 701-838-7300. Google lists it at 4.4 stars from about 619 reviews.',
                     None),
                    ('Holiday Inn Express · 4.3 stars',
                     'Holiday Inn Express & Suites Minot',
                     '300 37th Ave SW, 701-837-1200. Google lists it at 4.3 stars from about 287 reviews.',
                     None)]},
 'eat': {'title': 'Caribbean, hoagies and an Irish pub.',
         'intro': 'These have the best Google ratings among Minot restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Caribbean · 4.9 stars',
                    'Ziggy’s Caribbean Cuisine',
                    '813 N Broadway, 701-818-1546. Google lists it at 4.9 stars from about 198 reviews.',
                    'https://ziggyskitchennd.com/'),
                   ('Sandwiches · 4.8 stars',
                    'Magic City Hoagies & Sweets',
                    '123 Main St S, 701-839-4771. Google lists it at 4.8 stars from about 790 reviews.',
                    'https://www.magiccityhoagies.com/'),
                   ('Irish pub · 4.6 stars',
                    'Ebeneezer’s Eatery & Irish Pub',
                    '300 E Central Ave, 701-852-8110. Google lists it at 4.6 stars from about 2,370 reviews.',
                    'https://ebeneezersnd.com/'),
                   ('Cafe · 4.6 stars',
                    'Charlie’s Main Street Cafe',
                    '113 Main St S, 701-839-6500. Google lists it at 4.6 stars from about 1,155 reviews.',
                    'http://www.charliesmain.com/')]},
 'explore': {'title': 'A Nordic park, a zoo and an air museum.',
             'intro': 'The zoo is seasonal and the park’s programs are seasonal, so check before you go. We did not verify hours at any of these.',
             'items': [('Scandinavian Heritage Park',
                        'A 14-acre park honoring Denmark, Finland, Iceland, Norway and Sweden. It is described as open year-round for visitors to '
                        'explore; its seasonal programs vary.',
                        'https://www.scandinavianheritage.org/',
                        'Scandinavian Heritage Park'),
                       ('Roosevelt Park Zoo',
                        'The zoo lists adult admission of $7 and children $6 on its site, but one listing says it is seasonal, open May to October, '
                        'so it is probably closed now.',
                        'https://rooseveltparkzoo.com',
                        'Roosevelt Park Zoo'),
                       ('Dakota Territory Air Museum',
                        'Two hangars on the airport that show the history of flight in the Minot area. We could not find its hours or admission, so '
                        'call first.',
                        'https://www.ndtourism.com/minot',
                        'North Dakota Tourism')]},
 'events': {'url': 'https://visitminot.org/',
            'button': 'See Minot events',
            'cards': [('Late September', 'Norsk Høstfest', 'A large Scandinavian festival is held each fall in Minot; confirm dates.'),
                      ('Summer', 'Zoo and park season', 'The zoo is open in the warm months; confirm dates.'),
                      ('Winter', 'Cold and snow', 'Plan for snow and ice; check NOTAMs.')]},
 'itinerary': {'intro': 'A sample Minot weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Heritage and a hoagie',
                         [('Morning', 'Land at KMOT, fuel at Avflight, pick up a car.'),
                          ('Afternoon', 'Scandinavian Heritage Park, then the air museum.'),
                          ('Evening', 'Dinner at Ebeneezer’s Irish Pub.')]),
                        ('SUNDAY',
                         'Breakfast on Main Street and home',
                         [('Morning', 'Breakfast at Charlie’s Main Street Cafe.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'CTAF is 118.2 when the tower is closed; UNICOM is 122.95.'),
          ('Customs', 'AirNav lists customs service 24 hours; the number is 701-838-6704. Call ahead.'),
          ('Deer and birds', 'Deer and birds are on and near the airport.'),
          ('Car needed', 'Downtown and the attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The Magic City · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
