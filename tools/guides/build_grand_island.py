"""Generate docs/grand-island/index.html: Grand Island & the Stuhr Museum (KGRI).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Trego-Dugan phone from airport directories; the Stuhr Museum site winter hours and admission as reported in search results. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, courtesy cars, restaurant hours, crane-viewing sites.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'grand-island',
 'name': 'Grand Island & the Stuhr Museum',
 'state': 'Nebraska',
 'number': 407,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KGRI',
 'nm': 1020,
 'flight_time': '~6 hr 55 <small>min</small>',
 'style': 'Car needed',
 'place': 'Grand Island, Nebraska',
 'description': 'A railroad-town pioneer museum with a winter ice rink, Platte River cranes in season and a towered airport with a 7,002-ft runway '
                'and a Trego-Dugan FBO in central Nebraska.',
 'lede': 'A pioneer-town museum and the Platte River.',
 'intro': 'Grand Island is a central-Nebraska city on the Platte, about 1,020 nm from Myrtle Beach. Central Nebraska Regional (KGRI) is a towered '
          'airport with a 7,002-ft runway and Trego-Dugan Aviation on the field. The Stuhr Museum of the Prairie Pioneer is the main attraction, and '
          'in late winter the Platte River sandhill cranes are close by.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered airport with a Trego-Dugan FBO.',
            'intro': 'KGRI has a control tower: tower 118.2 and ground 121.9, both listed 0700 to 2000, with ATIS 127.4. Field elevation is about '
                     '1,847 ft. Runway 17/35 is 7,002 by 150 ft of grooved concrete and runway 13/31 is 6,608 by 100 ft of concrete. AirNav lists '
                     '100LL and Jet A, with major airframe and powerplant service. The FAA data was effective December 24, 2026.',
            'fbo': ['Trego-Dugan Aviation', 'Fuel and services, per airport directories', '308-382-5788', 'https://www.airnav.com/airport/KGRI'],
            'notes': ['AirNav asks inbound aircraft to contact operations 10 minutes before landing.',
                      'AirNav’s remarks note migratory waterfowl on and near the airport, and that the Army National Guard ramp needs prior '
                      'permission to park.',
                      'The airport authority’s number is 308-385-5170.',
                      'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The museum and the hotels are a drive from the field. Ask Trego-Dugan about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Highly rated chain hotels.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Choice · 4.6 stars',
                     'Comfort Suites Grand Island',
                     '228 Lake St, 308-833-7100. Google lists it at 4.6 stars from about 336 reviews.',
                     None),
                    ('IHG · 4.4 stars',
                     'Holiday Inn Express & Suites Grand Island',
                     '3404 W Faidley Ave, 308-675-1118. Google lists it at 4.4 stars from about 544 reviews.',
                     None),
                    ('Marriott · 4.4 stars',
                     'Fairfield by Marriott Inn & Suites Grand Island',
                     '805 Allen Dr, 308-381-8980. Google lists it at 4.4 stars from about 642 reviews.',
                     None),
                    ('IHG · 4.4 stars',
                     'Candlewood Suites Grand Island',
                     '859 Allen Dr, 308-381-7000. Google lists it at 4.4 stars from about 411 reviews.',
                     None)]},
 'eat': {'title': 'Indian, an Irish pub and a family restaurant.',
         'intro': 'These have the best Google ratings among Grand Island restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Indian · 4.8 stars',
                    'Everest Indian Kitchen',
                    '316 N Pine St, 308-395-7011. Google lists it at 4.8 stars from about 318 reviews.',
                    'https://everestindiankitchen.com/'),
                   ('Family · 4.5 stars',
                    'Tommy’s Family Restaurant',
                    '1325 S Locust St, 308-381-0440. Google lists it at 4.5 stars from about 2,770 reviews.',
                    'https://tommysfamilyrestaurant.shop/'),
                   ('Pub · 4.5 stars',
                    'McKinney’s Irish Pub',
                    '123 W 3rd St, 308-391-2953. Google lists it at 4.5 stars from about 829 reviews.',
                    'http://www.mckinneyspub.com/'),
                   ('Grill · 4.5 stars',
                    'Sin City Grill',
                    '410 W 3rd St, 308-675-0226. Google lists it at 4.5 stars from about 1,060 reviews.',
                    None)]},
 'explore': {'title': 'The Stuhr Museum and the Platte.',
             'intro': 'Hours and prices are from the Stuhr Museum’s site as reported in December 2026; sources differ, so call before you go.',
             'items': [('Stuhr Museum of the Prairie Pioneer',
                        'The museum’s hours page lists winter hours of Tuesday to Sunday, 10 a.m. to 4 p.m., November through February, closed '
                        'Monday, Thanksgiving, Christmas and New Year’s Day. Winter admission is listed at $14 for adults, $13 for seniors and $12 '
                        'for ages 6 to 12, free for 5 and under, and its site lists the Glaciarium ice rink from December 18 to January 3 with '
                        'skating included in admission (skating alone $5). Phone (308) 385-5316; another listing gives different hours and prices, '
                        'so confirm.',
                        'https://stuhrmuseum.org/visit/hours-and-admission',
                        'Stuhr Museum'),
                       ('Sandhill cranes',
                        'Cranes gather along the nearby Platte River in late winter and early spring; plan lodging and viewing well ahead. We did '
                        'not verify sites or dates.',
                        'https://www.visitgrandisland.com/',
                        'Visit Grand Island'),
                       ('Downtown Grand Island',
                        'Third Street has McKinney’s Irish Pub and Sin City Grill; we did not verify other attractions.',
                        'https://www.visitgrandisland.com/',
                        'Visit Grand Island')]},
 'events': {'url': 'https://www.visitgrandisland.com/',
            'button': 'See Grand Island events',
            'cards': [('Late December to early January', 'Ice rink', 'The Stuhr Museum’s skating season runs December 18 to January 3 per its site.'),
                      ('Late winter', 'Sandhill cranes', 'Cranes gather on the Platte; book early.'),
                      ('Early September', 'Nebraska State Fair', 'Held in Grand Island; confirm dates.')]},
 'itinerary': {'intro': 'A sample Grand Island weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The prairie museum',
                         [('Morning', 'Land at KGRI, fuel at Trego-Dugan, pick up a car.'),
                          ('Afternoon', 'The Stuhr Museum, open 10 to 4 in winter.'),
                          ('Evening', 'Dinner at Everest Indian Kitchen.')]),
                        ('SUNDAY', 'Downtown and home', [('Morning', 'Brunch downtown.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered airport', 'Tower hours are listed 0700 to 2000; check NOTAMs.'),
          ('Waterfowl', 'AirNav notes migratory waterfowl near the airport.'),
          ('Winter hours', 'The museum is closed Monday in winter.'),
          ('Car needed', 'The museum is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and the Platte · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
