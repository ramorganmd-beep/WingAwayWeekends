"""Generate docs/jamestown-nd/index.html: Jamestown & the Buffalo (KJMS).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); First Class Aviation phone from the AirNav after-hours remark and airport directories; Bison Discovery Center hours and prices from tourism sources that conflict on admission. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, Frontier Village hours, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'jamestown-nd',
 'name': 'Jamestown & the World’s Largest Buffalo',
 'state': 'North Dakota',
 'number': 419,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KJMS',
 'nm': 1198,
 'flight_time': '~8 hr 9 <small>min</small>',
 'style': 'Car needed',
 'place': 'Jamestown, North Dakota',
 'description': 'A giant concrete buffalo, a pioneer village and a bison discovery center on I-94, from a regional airport with a 6,502-ft runway, '
                'an approach lighting system and 24-hour self-serve 100LL.',
 'lede': 'A giant buffalo on the prairie.',
 'intro': 'Jamestown, on the James River along I-94, is known for the World’s Largest Buffalo, a concrete statue beside Frontier Village and the '
          'bison discovery center. Jamestown Regional (KJMS) is a non-towered airport with a 6,502-ft runway, a MALSR on runway 31 and First Class '
          'Aviation on the field. The attractions are close together on the east side of town.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A 6,502-ft runway, an approach lighting system and 24-hour 100LL.',
            'intro': 'KJMS has no control tower; the CTAF and UNICOM are 123.0, with an ASOS on 118.425. Field elevation is about 1,500 ft. Runway '
                     '13/31 is 6,502 by 100 ft of grooved asphalt with a MALSR on runway 31, and runway 4/22 is 5,750 by 75 ft. AirNav lists 100LL '
                     'and Jet A, attendance Monday to Friday 0800 to 1700, 100LL available 24 hours with a credit card, a 24-hour pilot lounge and '
                     'major airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['First Class Aviation',
                    '1600 21st Ave NE, per airport directories; the AirNav after-hours fueling number is the same',
                    '701-952-1515',
                    'https://www.airnav.com/airport/KJMS'],
            'notes': ['AirNav lists a 24-hour pilot lounge.',
                      'For a clearance, AirNav lists Minneapolis Center at 651-463-5588.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The buffalo and Frontier Village are a short drive from the field. Ask First Class Aviation about a courtesy car, or plan on '
                      'a rental car or a ride share.'},
 'stay': {'title': 'A country resort and in-town hotels.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Resort · 4.6 stars',
                     'Spiritwood Resort',
                     '435 Spirit Inn Rd, 701-952-4963. Google lists it at 4.6 stars from about 211 reviews.',
                     'https://www.spiritwoodresort.com/'),
                    ('Marriott · 4.3 stars',
                     'Fairfield by Marriott Inn & Suites Jamestown',
                     '930 25th St SW, 701-952-6300. Google lists it at 4.3 stars from about 604 reviews.',
                     None),
                    ('Hotel · 4.3 stars',
                     'My Place Hotel-Jamestown',
                     '502 24th St SW, 701-952-4400. Google lists it at 4.3 stars from about 230 reviews.',
                     'https://www.myplacehotels.com/'),
                    ('Downtown · 4.0 stars',
                     'Gladstone Inn & Suites',
                     '111 2nd St NE, 701-252-0700. Google lists it at 4.0 stars from about 407 reviews.',
                     'https://gladstoneinn.com/')]},
 'eat': {'title': 'Steak, a coffee house and a brickhouse.',
         'intro': 'These have the best Google ratings among Jamestown restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Local · 4.8 stars',
                    'Hondo’s Hideaway',
                    '3225 E Lakeside Rd, 701-952-4433. Google lists it at 4.8 stars from about 381 reviews.',
                    None),
                   ('Steak · 4.8 stars',
                    'Tapps Bar & Steak',
                    'Inside the Baymont hotel, 507 25th St SW, 701-252-3611. Google lists it at 4.8 stars from about 517 reviews.',
                    None),
                   ('Coffee · 4.5 stars',
                    'Babb’s Coffee House',
                    '100 1st Ave S, 701-251-2227. Google lists it at 4.5 stars from about 678 reviews.',
                    'https://www.babbscoffeehouse.com/'),
                   ('Sushi · 4.5 stars',
                    'Izumi Sushi & Hibachi',
                    '2612 8th Ave SW, 701-952-8988. Google lists it at 4.5 stars from about 436 reviews.',
                    'http://www.izumirestaurant.com/')]},
 'explore': {'title': 'The buffalo and the bison center.',
             'intro': 'Admission details conflict between sources, and the center closes around the holidays, so confirm before you go.',
             'items': [('North American Bison Discovery Center',
                        'Formerly the National Buffalo Museum, at 500 17th St SE, 701-252-8648. Listed winter hours are Tuesday to Saturday, 10 a.m. '
                        'to 5 p.m., closed December 25 to January 1. Admission was listed at $12 for adults and $10 for ages 5 to 14, but another '
                        'page gives different prices.',
                        'https://discoverjamestownnd.com/',
                        'Discover Jamestown'),
                       ('World’s Largest Buffalo and Frontier Village',
                        'The big concrete buffalo stands beside Frontier Village, a collection of pioneer-era buildings. A review says both are free '
                        'to see; we could not confirm that or the village’s hours.',
                        'https://discoverjamestownnd.com/',
                        'Discover Jamestown'),
                       ('Downtown Jamestown',
                        'Babb’s Coffee House and other shops are downtown; we did not verify other attractions.',
                        'https://discoverjamestownnd.com/',
                        'Discover Jamestown')]},
 'events': {'url': 'https://discoverjamestownnd.com/',
            'button': 'See Jamestown events',
            'cards': [('Summer', 'Frontier Village season', 'The village is most active in summer; confirm dates.'),
                      ('Winter', 'Cold and snow', 'Plan for snow and ice; check NOTAMs.'),
                      ('Year-round', 'Bison center', 'Open Tuesday to Saturday in winter, per its listing; confirm.')]},
 'itinerary': {'intro': 'A sample Jamestown weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Buffalo country',
                         [('Morning', 'Land at KJMS, fuel at First Class Aviation, pick up a car.'),
                          ('Afternoon', 'The big buffalo, Frontier Village and the Bison Discovery Center.'),
                          ('Evening', 'Dinner at Tapps Bar & Steak.')]),
                        ('SUNDAY',
                         'Coffee downtown and home',
                         [('Morning', 'Coffee at Babb’s, then a walk downtown.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 123.0; check NOTAMs.'),
          ('24-hour 100LL', 'Self-serve 100LL with a credit card, per AirNav.'),
          ('Holiday closures', 'The bison center closes around the holidays.'),
          ('Car needed', 'The attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A giant buffalo · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
