"""Generate docs/holmes-county/index.html: Holmes County & Amish Country (10G).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); phones from airport directories (listings differ).
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'holmes-county',
 'name': 'Holmes County & Amish Country',
 'state': 'Ohio',
 'number': 442,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': '10G',
 'nm': 436,
 'flight_time': '~2 hr 58 <small>min</small>',
 'style': 'Car needed',
 'place': 'Millersburg, Ohio',
 'description': 'The heart of Ohio’s Amish Country, with farm stays, bakeries, cheese and family-style restaurants, from a small field two miles '
                'from Millersburg.',
 'lede': 'Amish farm country, bakeries and family-style dinners.',
 'intro': 'Holmes County is the center of Ohio’s Amish Country, with farms, buggies on the back roads, bakeries, cheese houses and family-style '
          'restaurants in Berlin, Walnut Creek and Millersburg. Holmes County Airport (10G) is a small non-towered field with a 4,400-ft runway, '
          'about two miles from Millersburg.',
 'pills': ['Dining', 'Shopping', 'Stays'],
 'flight': {'title': 'A small field with a 4,400-ft runway about two miles from Millersburg.',
            'intro': 'Holmes County Airport has no control tower; the CTAF and UNICOM are 123.0, with an AWOS-3 on 128.325. Field elevation is about '
                     '1,227 ft. Runway 9/27 is 4,400 by 75 ft of asphalt with a PAPI on runway 27. AirNav lists 100LL and Jet A, major airframe '
                     'service, and attendance Monday to Friday 0800 to 1700, Saturday 0900 to 1700 and Sunday 1200 to 1700 except major holidays. '
                     'The FAA data was effective December 24, 2026.',
            'fbo': ['Holmes County Airport',
                    'Directories list Professionals Aviation Company and Holmes County Aviation; phones listed include 330-674-0674 and 330-674-2686',
                    '330-674-0674',
                    'https://www.airnav.com/airport/10G'],
            'notes': ['AirNav notes deer, birds and other wildlife on and near the airport.',
                      'Directories disagree on the operator and phone number; call before you land.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Millersburg is a short drive from the field and Berlin is farther. We did not confirm a courtesy car, so plan on a rental car '
                      'or a ride share.'},
 'stay': {'title': 'Where to stay near Millersburg.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.Buggies share the roads in Amish '
                   'country; drive slowly and give them room.',
          'cards': [('B&B · 4.9 stars',
                     'The Barn Inn Bed and Breakfast',
                     '6838 County Rd 203, Millersburg, 330-674-7600. Google lists it at 4.9 stars from about 383 reviews.',
                     'http://www.thebarninn.com/'),
                    ('Holiday Inn Express · 4.8 stars',
                     'Holiday Inn Express & Suites Millersburg',
                     '1005 S Washington St, 234-301-9005. Google lists it at 4.8 stars from about 516 reviews.',
                     None),
                    ('Hotel · 4.8 stars',
                     'Berlin Encore Hotel & Suites',
                     '4365 OH-39, Berlin, 888-988-2414. Google lists it at 4.8 stars from about 1,930 reviews.',
                     'https://www.berlinencorehotel.com/'),
                    ('Resort · 4.7 stars',
                     'Berlin Resort',
                     '5330 County Rd 201, Berlin, 330-893-3000. Google lists it at 4.7 stars from about 2,330 reviews.',
                     'https://www.berlinresort.net/')]},
 'eat': {'title': 'Family-style Amish cooking and a bistro.',
         'intro': 'These have the best Google ratings among Millersburg restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Olde House Cookery',
                    '4829 E Main St, Berlin, 330-641-3799. Google lists it at 4.9 stars from about 198 reviews.',
                    None),
                   ('Bistro · 4.8 stars',
                    'Rebecca’s Bistro',
                    '4986 Walnut St, Walnut Creek, 330-893-2668. Google lists it at 4.8 stars from about 1,300 reviews.',
                    'http://www.rebeccasbistro.com/'),
                   ('Restaurant · 4.7 stars',
                    'Boyd & Wurthmann Restaurant',
                    '4819 E Main St, Berlin, 330-893-4000. Google lists it at 4.7 stars from about 4,460 reviews.',
                    'http://boydandwurthmann.com/'),
                   ('Family style · 4.7 stars',
                    'Der Dutchman',
                    '4967 Walnut St, Walnut Creek, 330-893-2981. Google lists it at 4.7 stars from about 10,800 reviews.',
                    'https://dhgroup.com/restaurants/der-dutchman')]},
 'explore': {'title': 'Back roads, shops and bakeries.',
             'intro': 'We did not verify hours; many Amish businesses are closed on Sundays, so check before you go.',
             'items': [('Amish Country towns',
                        'Berlin, Walnut Creek and Millersburg have shops, bakeries and cheese houses; we did not verify individual hours.',
                        'https://visitamishcountry.com/',
                        'Visit Amish Country'),
                       ('Back-road drives',
                        'Scenic county roads wind through farms; drive slowly and share the road with buggies.',
                        'https://visitamishcountry.com/',
                        'Visit Amish Country'),
                       ('Local shops and markets',
                        'Furniture makers, quilt shops and produce stands are common; hours vary.',
                        'https://visitamishcountry.com/',
                        'Visit Amish Country')]},
 'events': {'url': 'https://visitamishcountry.com/',
            'button': 'See Amish Country',
            'cards': [('Fall', 'Foliage', 'Fall color and harvest stands are the busy season.'),
                      ('Winter', 'Quiet season', 'Many seasonal places keep reduced hours.'),
                      ('Spring', 'Fresh produce', 'Spring stands and bakeries reopen; confirm.')]},
 'itinerary': {'intro': 'A sample Amish Country weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Berlin and Walnut Creek',
                         [('Morning', 'Land at 10G, fuel up, pick up a car.'),
                          ('Afternoon', 'Shops and bakeries in Berlin.'),
                          ('Evening', 'Family-style dinner at Der Dutchman.')]),
                        ('SUNDAY',
                         'Back roads and home',
                         [('Morning', 'A drive on the back roads; many Amish businesses are closed Sundays.'),
                          ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('Wildlife', 'Deer and birds are on and near the airport.'),
          ('Sundays', 'Many Amish businesses are closed on Sundays.'),
          ('Car needed', 'Towns are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Amish farm country, bakeries and family-style dinners · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
