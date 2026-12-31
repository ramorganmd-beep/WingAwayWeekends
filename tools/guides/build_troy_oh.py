"""Generate docs/troy-oh/index.html: Troy & the WACO Air Museum (1WF). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'troy-oh',
 'name': 'Troy & the WACO Air Museum',
 'state': 'Ohio',
 'number': 502,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': '1WF',
 'nm': 457,
 'flight_time': '~3 hr 7 <small>min</small>',
 'style': 'Car needed',
 'place': 'Troy, Ohio',
 'description': 'The town where WACO biplanes were built: the WACO Air Museum and its September fly-in, plus good restaurants in downtown Troy.',
 'lede': 'Where WACO biplanes were built, and a grass field to match.',
 'intro': 'Troy, Ohio is home to the WACO Air Museum and Waco Field (1WF), two miles south of town, and to the annual WACO Fly-In each September. '
          'Waco Field is a short turf strip (2,385 x 100 ft) with no fuel listed, so it suits light, short-field airplanes. Most pilots will want to '
          'land at a paved airport nearby, such as Dayton–Wright Brothers (KMGY, our Dayton guide, about 25 nm south), and drive. Downtown Troy has '
          'well-rated restaurants around Public Square and Market Street.',
 'pills': ['Aviation museums', 'History', 'Dining'],
 'flight': {'title': 'A grass strip, and a paved alternative.',
            'intro': 'Waco Field (1WF) has one runway, 18/36, 2,385 x 100 ft, turf, in good condition, at 817 ft, with no control tower. CTAF is '
                     '122.9. AirNav lists tiedowns, no fuel and no airframe or powerplant service. Attendance is listed as 0900 to 1330 Monday, '
                     'Tuesday, Thursday and Friday and 1200 to 1700 on weekends. Check your airplane’s performance before you plan to land here; it '
                     'is not suited to many high-performance singles. The nearest paved alternative we cover is Dayton–Wright Brothers (KMGY), about '
                     '25 nm south.',
            'fbo': ['WACO Air Museum and Waco Field',
                    'The museum is on the field; AirNav lists no FBO or fuel',
                    '937-335-9226',
                    'https://www.airnav.com/airport/1WF'],
            'notes': ['Turf, 2,385 ft: check your performance and the surface after rain.',
                      'No fuel listed: fuel at Dayton–Wright Brothers or another field first.',
                      'The phone number is from a directory; confirm it, and the museum hours, before you go.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Troy is about two miles from Waco Field. We did not verify a courtesy car or rental; arrange a ride ahead, or land '
                      'at Dayton–Wright Brothers and rent a car there.'},
 'stay': {'title': 'Where to stay in Troy.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'SpringHill Suites by Marriott Troy Dayton',
                     '1825 Towne Park Dr. Google lists it at 4.8 stars from about 184 reviews. 937-552-7920.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.4 stars',
                     'Residence Inn by Marriott Dayton Troy',
                     '87 Troy Town Dr. Google lists it at 4.4 stars from about 305 reviews. 937-440-9303.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.3 stars',
                     'Holiday Inn Express & Suites Troy',
                     '60 Troy Town Dr. Google lists it at 4.3 stars from about 592 reviews. 937-332-1700.',
                     'https://www.ihg.com/'),
                    ('Hotel · 4.3 stars',
                     'Fairfield by Marriott Inn & Suites Dayton Troy',
                     '83 Troy Town Dr. Google lists it at 4.3 stars from about 332 reviews. 937-332-1446.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Pizza, tacos and a bakery around Public Square.',
         'intro': 'These have the best Google ratings among Troy restaurants with a good number of reviews (December 2026). We did not verify hours, '
                  'so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Gary’s on Main by Bottle No. 121',
                    '1600 W Main St. Google lists it at 4.8 stars from about 195 reviews. 937-335-1210.',
                    'http://www.garysonmain.net/'),
                   ('Pizza · 4.7 stars',
                    'Old Scratch Pizza',
                    '19 E Race St. Google lists it at 4.7 stars from about 838 reviews. 937-552-7283.',
                    'https://www.oldscratchpizza.com/'),
                   ('Restaurant · 4.7 stars',
                    'Crafted & Cured',
                    '8 S Market St. Google lists it at 4.7 stars from about 678 reviews. 937-552-7553.',
                    'http://craftedncured.com/'),
                   ('Mexican · 4.6 stars',
                    'Agave & Rye Troy',
                    '2 N Market St. Google lists it at 4.6 stars from about 2,312 reviews. 937-741-8226.',
                    'https://www.agaveandrye.com/locations/agave-rye-troy')]},
 'explore': {'title': 'A museum, a fly-in and a walkable downtown.',
             'intro': 'We did not verify hours, so check before you go. Sources disagree on the museum’s hours.',
             'items': [('WACO Air Museum',
                        'A museum of WACO biplanes and the history of the company, on Waco Field at South County Road 25A. Sources give different '
                        'hours and addresses, so call 937-335-9226 or check its site first.',
                        'https://www.google.com/maps/search/?api=1&query=WACO%20Air%20Museum%2C%20Troy%2C%20OH',
                        'Map'),
                       ('The WACO Fly-In',
                        'The museum’s largest fundraiser, held in mid-to-late September (September 19 to 21 in 2025). We could not find 2027 dates; '
                        'confirm before you plan around it.',
                        'https://www.aviationtrailinc.org/post/annual-waco-fly-in-event',
                        'Aviation Trail'),
                       ('Downtown Troy',
                        'Public Square and Market Street have the restaurants and a bakery listed above.',
                        'https://www.google.com/maps/search/?api=1&query=Public%20Square%2C%20Troy%2C%20OH',
                        'Map'),
                       ('Dayton',
                        'The National Museum of the U.S. Air Force and the Wright brothers sites are a drive south; see our Dayton guide.',
                        '/dayton/',
                        'Dayton guide')]},
 'events': {'url': 'https://www.aviationtrailinc.org/post/annual-waco-fly-in-event',
            'button': 'See the WACO Fly-In',
            'cards': [('September', 'WACO Fly-In', 'Mid-to-late September; confirm 2027 dates.'),
                      ('Summer', 'Museum season', 'Check the museum’s hours.'),
                      ('Winter', 'Quiet season', 'Some places have shorter hours.')]},
 'itinerary': {'intro': 'A sample Troy weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'WACO and downtown',
                         [('Morning', 'Fly to Dayton–Wright Brothers (or Waco Field if your airplane suits turf) and drive to Troy.'),
                          ('Afternoon', 'The WACO Air Museum.'),
                          ('Evening', 'Dinner on Market Street.')]),
                        ('SUNDAY',
                         'Brunch and home',
                         [('Morning', 'Breakfast or pizza downtown.'), ('Afternoon', 'Drive back, fuel up and fly home.')])]},
 'know': [('Turf', 'Waco Field is 2,385 ft of grass.'),
          ('No fuel', 'None listed at 1WF.'),
          ('Car', 'You need a car.'),
          ('Fly-In', 'Mid-to-late September; confirm dates.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Where WACO biplanes were built · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
