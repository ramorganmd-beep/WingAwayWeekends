"""Generate docs/anchorage/index.html: Anchorage & the Chugach Mountains (PAMR).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, attraction hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'anchorage',
 'name': 'Anchorage & the Chugach Mountains',
 'state': 'Alaska',
 'number': 499,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PAMR',
 'nm': 3116,
 'flight_time': '~21 hr 12 <small>min</small>',
 'style': 'Car needed',
 'place': 'Anchorage, Alaska',
 'description': 'Alaska’s largest city under the Chugach Mountains: the Anchorage Museum, the Tony Knowles Coastal Trail, Moose’s Tooth pizza and '
                'brewpubs, from Merrill Field, a general aviation airport two miles from downtown.',
 'lede': 'Alaska’s big city, from a field near downtown.',
 'intro': 'Merrill Field (PAMR) is a towered general aviation airport about two miles east of downtown Anchorage, with a 4,000-ft main runway and '
          'two FBOs. The city sits between Cook Inlet and the Chugach Mountains, with a coastal trail, museums, a lively brewpub scene and wildlife '
          'close by. Anchorage International is the large airline field; most general aviation pilots use Merrill. Alaska is a long way from the '
          'Lower 48, so treat this guide as one for pilots already in or heading to Alaska; check the weather and mountain routes carefully.',
 'pills': ['Scenic views', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered general aviation field near downtown.',
            'intro': 'PAMR is at about 144 ft with a tower (126.0, listed 0700 to 2200); ground is 121.7 and ATIS 124.25. Runway 8/26 is 4,000 x 100 '
                     'ft asphalt, and runway 17/35 is 2,640 x 75 ft asphalt in fair condition. A short seasonal ski strip is also listed. Fuel is '
                     '100LL and Jet A. AirNav lists attendance Monday to Friday 0730 to 1730, and Spernak Airways (907-272-9475) and Crowley '
                     '(907-777-5504) as fuel providers. We did not verify fuel prices or fees.',
            'fbo': ['Spernak Airways',
                    'Fuel and services listed on AirNav; Crowley at 907-777-5504 also lists fuel',
                    '907-272-9475',
                    'https://www.airnav.com/airport/PAMR'],
            'notes': ['Tower hours are listed 0700 to 2200; use CTAF 126.0 when it is closed.',
                      'Attendance is listed Monday to Friday 0730 to 1730; call about weekends.',
                      'Winter ice and snow are routine; check conditions and NOTAMs.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or rental desk; ask the FBOs, and plan on a rental car or a taxi. Downtown is about two '
                      'miles away.'},
 'stay': {'title': 'Where to stay near Anchorage.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.3 stars',
                     'Embassy Suites by Hilton Anchorage',
                     'Google lists it at 4.3 stars from about 1,223 reviews. 907-332-7000.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.3 stars',
                     'Home2 Suites by Hilton Anchorage/Midtown',
                     'Google lists it at 4.3 stars from about 856 reviews. 907-561-5618.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.2 stars',
                     'Hyatt Place Anchorage-Midtown',
                     'Google lists it at 4.2 stars from about 668 reviews. 907-562-1235.',
                     'https://www.hyatt.com/'),
                    ('Hotel · 4.2 stars',
                     'Residence Inn by Marriott Anchorage Midtown',
                     'Google lists it at 4.2 stars from about 661 reviews. 907-563-9844.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Pizza, brewpubs and a classic diner.',
         'intro': 'These have the best Google ratings among Anchorage restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Pizza and beer · 4.7 stars',
                    'Moose’s Tooth Pub & Pizzeria',
                    'Google lists it at 4.7 stars from about 12,309 reviews. 907-258-2537.',
                    'https://www.moosestoothak.com/'),
                   ('Family dining · 4.7 stars',
                    'Heidi’s Family Restaurant',
                    'Google lists it at 4.7 stars from about 731 reviews. 907-339-1970.',
                    'https://www.heidisak.com/'),
                   ('Brewpub · 4.6 stars',
                    '49th State Brewing',
                    'Downtown. Google lists it at 4.6 stars from about 11,885 reviews. 907-277-7727.',
                    'http://49thstatebrewing.com/'),
                   ('Diner · 4.6 stars', 'White Spot Cafe', 'Downtown. Google lists it at 4.6 stars from about 1,090 reviews. 907-279-3954.', None)]},
 'explore': {'title': 'A museum, a coastal trail and mountain views.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Anchorage Museum',
                        'Alaska art, history and science in the heart of downtown; check the hours.',
                        'https://www.anchoragemuseum.org/',
                        'Anchorage Museum'),
                       ('Tony Knowles Coastal Trail',
                        'A paved trail along Cook Inlet with views and wildlife.',
                        'https://www.google.com/maps/search/?api=1&query=Tony%20Knowles%20Coastal%20Trail%20Anchorage',
                        'Map'),
                       ('Alaska Aviation Museum',
                        'At Lake Hood, on the other side of town; check the hours.',
                        'https://www.alaskaairmuseum.org/',
                        'Museum'),
                       ('Flattop Mountain',
                        'A popular hike in Chugach State Park; check conditions.',
                        'https://www.google.com/maps/search/?api=1&query=Flattop%20Mountain%20Anchorage',
                        'Map')]},
 'events': {'url': 'https://www.anchorage.net/',
            'button': 'See Visit Anchorage',
            'cards': [('June–July', 'Long days', 'Daylight lasts most of the day and night in midsummer.'),
                      ('Winter', 'Snow and aurora', 'Cold and dark; the aurora is sometimes visible.'),
                      ('Aug–Sept', 'Fall colours', 'Hiking is best in late summer and early fall.')]},
 'itinerary': {'intro': 'A sample Anchorage weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Downtown',
                         [('Morning', 'Fly in and get to downtown.'),
                          ('Afternoon', 'Anchorage Museum and the coastal trail.'),
                          ('Evening', 'Dinner at a downtown brewpub.')]),
                        ('SUNDAY',
                         'Mountains and aviation',
                         [('Morning', 'Flattop Mountain or the Alaska Aviation Museum.'), ('Afternoon', 'Return, fuel up and fly on.')])]},
 'know': [('Car', 'Plan on a car or taxi.'),
          ('Weather', 'Mountain weather changes fast.'),
          ('Tower', 'Tower hours are limited.'),
          ('Far', 'Reachable by pilots already in Alaska.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Alaska’s big city, from a field near downtown · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
