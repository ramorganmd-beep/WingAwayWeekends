"""Generate docs/skagway/index.html: Skagway & the Klondike Trail (PAGY).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); fuel phone from AirNav and FlightAware remarks.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'skagway',
 'name': 'Skagway & the Klondike Trail',
 'state': 'Alaska',
 'number': 457,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PAGY',
 'nm': 2679,
 'flight_time': '~18 hr 14 <small>min</small>',
 'style': 'Car needed',
 'place': 'Skagway, Alaska',
 'description': 'A preserved gold-rush town at the head of the Inside Passage, with a narrow-canyon approach, for pilots comfortable with mountain '
                'flying.',
 'lede': 'A gold-rush town at the head of the Inside Passage.',
 'intro': 'Skagway is a preserved Klondike gold-rush town at the north end of the Inside Passage, with wooden boardwalks, a national historical park '
          'and the White Pass and Yukon Route railroad. Skagway Airport (PAGY) is an unattended 3,550-ft paved strip beside town. AirNav warns that '
          'the runway 20 approach is in a narrow canyon with turbulence and high obstructions, so this guide is for pilots with mountain and canyon '
          'experience.',
 'pills': ['History', 'Scenic views', 'Outdoors'],
 'flight': {'title': 'An unattended 3,550-ft strip with a canyon approach.',
            'intro': 'PAGY is unattended with no control tower; the CTAF is 122.9, with an ASOS on 135.8. Field elevation is about 44 ft. Runway '
                     '2/20 is 3,550 by 75 ft of asphalt with REIL at both ends. AirNav lists 100LL fuel from Petro Marine Services on weekdays 0800 '
                     'to 1700 at 907-983-2259, with an after-hours number of 907-612-0049. AirNav warns that the runway 20 approach is in a narrow '
                     'canyon with turbulence and high obstructions, with a school and playground near the approach end, and that runway 2 departures '
                     'require a high-performance climb due to terrain, with a possible dogleg to the east. The FAA data was effective December 24, '
                     '2026.',
            'fbo': ['Petro Marine Services', 'Fuel provider listed by AirNav; no staffed FBO', '907-983-2259', 'https://www.airnav.com/airport/PAGY'],
            'notes': ['Alaska flying: weather changes quickly, terrain is close, and options are few. Carry survival gear, file a flight plan and '
                      'check the latest forecasts and NOTAMs. This guide is a planning aid, not a briefing.',
                      'AirNav lists no on-field FBO. Fuel sources disagree on grades (100LL, with Jet A reported by one directory); call Petro '
                      'Marine Services before you rely on it.',
                      'AirNav says runway 20 approaches are in a narrow canyon with turbulence, and runway 2 departures need a high-performance '
                      'climb because of terrain; read the chart supplement remarks and get a local briefing.'],
            'around_title': 'You will want a car.',
            'around': 'Skagway is small and walkable; the airport is near town. Taxis and shuttles may meet flights; arrange a ride ahead.'},
 'stay': {'title': 'Where to stay near Skagway.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Historic · 4.2 stars',
                     'Holland America Skagway Inn',
                     'Third and Spring St, 907-983-6000. Google lists it at 4.2 stars from about 292 reviews.',
                     'https://hollandamericahotels.com/'),
                    ('Bistro and rooms · 4.5 stars',
                     'Olivia’s Bistro & Bar',
                     '655 Broadway, 907-531-7630. Google lists it at 4.5 stars from about 243 reviews, with our listing limited to what Google '
                     'returned; we did not verify that it offers rooms.',
                     'https://olivias-bistro.com/')]},
 'eat': {'title': 'A brewery, a fish house and coffee in a gold-rush town.',
         'intro': 'These have the best Google ratings among Skagway restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Brewery · 4.6 stars',
                    'Skagway Brewing Company',
                    '204 4th Ave, 907-983-2739. Google lists it at 4.6 stars from about 2,490 reviews.',
                    'http://www.skagwaybrewing.com/'),
                   ('Seafood · 4.6 stars',
                    'Skagway Fish Company',
                    '201 Congress Way, 907-983-3474. Google lists it at 4.6 stars from about 1,690 reviews.',
                    None),
                   ('Coffee · 4.6 stars',
                    'Glacial Coffeehouse',
                    '336 3rd Ave, 907-983-3223. Google lists it at 4.6 stars from about 494 reviews.',
                    'https://www.glacialcoffeehouse.com/'),
                   ('Bar and grill · 4.4 stars',
                    'The Station Bar & Grill',
                    '444 4th Ave, 907-983-2200. Google lists it at 4.4 stars from about 441 reviews.',
                    'https://www.skagwayhotelandrestaurant.com/')]},
 'explore': {'title': 'A railroad, a historical park and boardwalks.',
             'intro': 'We did not verify hours, cruise-ship-day crowds or train schedules, so check before you go.',
             'items': [('Klondike Gold Rush National Historical Park',
                        'A park preserving the gold-rush town and the Chilkoot and White Pass trails; check the visitor center hours.',
                        'https://www.nps.gov/klgo/',
                        'NPS'),
                       ('White Pass and Yukon Route Railroad', 'A scenic narrow-gauge railroad; check schedules.', 'https://wpyr.com/', 'WP&YR'),
                       ('Historic Broadway',
                        'Wooden boardwalks and gold-rush storefronts; we did not verify individual hours.',
                        'https://skagway.com/',
                        'Skagway')]},
 'events': {'url': 'https://skagway.com/',
            'button': 'See Skagway',
            'cards': [('Summer', 'Visitor season', 'Cruise ships crowd the town on summer days.'),
                      ('Winter', 'Quiet and cold', 'Winter is very quiet and some businesses close.'),
                      ('Year-round', 'Wind', 'Skagway is known for strong winds funneling down the canyon.')]},
 'itinerary': {'intro': 'A sample Skagway weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The historic town',
                         [('Morning', 'Land at PAGY, arrange a ride, walk into town.'),
                          ('Afternoon', 'The historical park and Broadway.'),
                          ('Evening', 'Dinner at the Fish Company.')]),
                        ('SUNDAY',
                         'The railroad and home',
                         [('Morning', 'The railroad, if the schedule fits.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Canyon approach', 'Runway 20 is in a narrow canyon with turbulence and high obstructions.'),
          ('Departures', 'Runway 2 departures need a high-performance climb because of terrain.'),
          ('Unattended', 'No staffed FBO; fuel by phone.'),
          ('Weather', 'Low ceilings, wind and rain are common.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A gold-rush town at the head of the Inside Passage · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
