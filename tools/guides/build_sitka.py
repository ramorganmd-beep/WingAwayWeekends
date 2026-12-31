"""Generate docs/sitka/index.html: Sitka & Baranof Island (PASI).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'sitka',
 'name': 'Sitka & Baranof Island',
 'state': 'Alaska',
 'number': 456,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PASI',
 'nm': 2660,
 'flight_time': '~18 hr 6 <small>min</small>',
 'style': 'Car needed',
 'place': 'Sitka, Alaska',
 'description': 'A Russian-colonial and Tlingit town on the outer coast, with a national historical park and a 7,200-ft runway, with an FBO about a '
                'mile from downtown across a bridge.',
 'lede': 'A Tlingit and Russian-era town on the outer coast.',
 'intro': 'Sitka sits on the west coast of Baranof Island, with a Tlingit heritage, the old Russian capital of Alaska, totem poles, a historic '
          'cathedral and mountains and water in every direction. Sitka Rocky Gutierrez (PASI) is a non-towered field with a 7,200-ft runway on '
          'Japonski Island, with Aero Services as the FBO.',
 'pills': ['History', 'Outdoors', 'Scenic views'],
 'flight': {'title': 'A 7,200-ft runway on an island about a mile from downtown.',
            'intro': 'PASI has no control tower; Sitka FSS provides communications on 122.2 and the CTAF is 123.6, with an ASOS on 135.9. Field '
                     'elevation is about 27 ft. Runway 11/29 is 7,200 by 150 ft of grooved asphalt with VASI on both ends. AirNav lists 100LL and '
                     'Jet A-1+ and major airframe service, with attendance from 0500 to 2300. AirNav asks arriving aircraft to contact Sitka Air 10 '
                     'minutes before landing on 121.05 or through flight service. The FAA data was effective December 24, 2026.',
            'fbo': ['Aero Services', '603 Airport Rd, per airport directories', '907-747-7222', 'https://www.airnav.com/airport/PASI/AERO_SVCS'],
            'notes': ['Alaska flying: weather changes quickly, terrain is close, and options are few. Carry survival gear, file a flight plan and '
                      'check the latest forecasts and NOTAMs. This guide is a planning aid, not a briefing.',
                      'The FBO name differs by source: some directories show Alaska Aero Services under another brand. Call to confirm fuel, hours '
                      'and ramp fees.',
                      'We did not verify fuel prices, which are high and change; call ahead.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown is about a mile from the field across the O’Connell Bridge per directories. Ask the FBO about a ride, or plan on a '
                      'taxi or a walk.'},
 'stay': {'title': 'Where to stay near Sitka.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Suites · 4.6 stars',
                     'Aspen Suites Hotel Sitka',
                     '210 Lake St, 907-747-3477. Google lists it at 4.6 stars from about 271 reviews.',
                     'http://www.aspenhotelsak.com/sitka/'),
                    ('Resort · 3.9 stars',
                     'Southeast Resort',
                     '330 Seward St, 907-747-6241. Google lists it at 3.9 stars from about 288 reviews.',
                     'http://www.southeastresort.com/'),
                    ('Historic · 3.8 stars',
                     'Sitka Hotel',
                     '118 Lincoln St, 907-738-3288. Google lists it at 3.8 stars from about 309 reviews.',
                     'http://www.sitkahotel.com/')]},
 'eat': {'title': 'Seafood, a small-town restaurant and pelmeni.',
         'intro': 'These have the best Google ratings among Sitka restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Seafood · 4.9 stars', 'Sea Daddy', '427 Katlian St, 907-738-7889. Google lists it at 4.9 stars from about 151 reviews.', None),
                   ('Restaurant · 4.7 stars',
                    'Beak Restaurant',
                    '2 Lincoln St, 907-966-2326. Google lists it at 4.7 stars from about 528 reviews.',
                    'https://www.beakrestaurant.com/'),
                   ('Crab shack · 4.6 stars',
                    'Sitka’s Burger & Crab Shack',
                    '327 Seward St, 907-623-2222. Google lists it at 4.6 stars from about 295 reviews.',
                    'https://www.sitkasburgerandcrab.com/'),
                   ('Pelmeni · 4.6 stars',
                    'Sitka Pel’Meni',
                    '303 Lincoln St, 907-623-0773. Google lists it at 4.6 stars from about 242 reviews.',
                    None)]},
 'explore': {'title': 'Totem poles, a historic cathedral and wildlife.',
             'intro': 'We did not verify hours or tour schedules, so check before you go.',
             'items': [('Sitka National Historical Park',
                        'A park with Tlingit totem poles along a coastal trail and a visitor center; check hours.',
                        'https://www.nps.gov/sitk/',
                        'NPS'),
                       ('Russian Bishop’s House',
                        'A restored Russian-era building, part of the park; check tour times.',
                        'https://www.nps.gov/sitk/',
                        'NPS'),
                       ('Alaska Raptor Center',
                        'A rehabilitation center for eagles and other raptors; check hours.',
                        'https://www.alaskaraptor.org/',
                        'Alaska Raptor Center')]},
 'events': {'url': 'https://visitsitka.org/',
            'button': 'See Visit Sitka',
            'cards': [('Summer', 'Long days and wildlife', 'Summer is the main visitor season.'),
                      ('Year-round', 'Rain', 'Sitka is rainy; bring rain gear.'),
                      ('Winter', 'Short days and storms', 'Winter is wet and windy with short days.')]},
 'itinerary': {'intro': 'A sample Sitka weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Old Sitka on foot',
                         [('Morning', 'Land at PASI, fuel up, walk or taxi into town.'),
                          ('Afternoon', 'The historical park and totem poles.'),
                          ('Evening', 'Dinner at Beak.')]),
                        ('SUNDAY', 'Wildlife and home', [('Morning', 'The Alaska Raptor Center.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Weather', 'Low ceilings and rain are common; check forecasts and alternates.'),
          ('Arrival call', 'AirNav asks arriving aircraft to contact Sitka Air 10 minutes before landing.'),
          ('Terrain', 'Mountains and water surround the field.'),
          ('Fuel', 'Fuel is expensive; confirm availability and hours.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A Tlingit and Russian-era town on the outer coast · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
