"""Generate docs/springfield-oh/index.html: Springfield, Ohio (KSGH). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'springfield-oh',
 'name': 'Springfield, Ohio',
 'state': 'Ohio',
 'number': 503,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': 'KSGH',
 'nm': 439,
 'flight_time': '~2 hr 59 <small>min</small>',
 'style': 'Car needed',
 'place': 'Springfield, Ohio',
 'description': 'A west-central Ohio city with a revived downtown of well-rated restaurants, a 9,010-ft runway and a September WWI fly-in.',
 'lede': 'A big runway, a lively downtown and a WWI fly-in.',
 'intro': 'Springfield-Beckley Municipal (KSGH) has a 9,010-ft runway and a 5,498-ft crosswind runway, with 100LL and Jet A, about five miles '
          'south-southwest of Springfield. Downtown, along Fountain Avenue, Limestone Street and Main Street, has some of the best-rated restaurants '
          'in the area. Each September the Dawn Patrol Rendezvous, a World War I fly-in, has been held at the airport. Dayton and the National '
          'Museum of the U.S. Air Force are a drive away.',
 'pills': ['Dining', 'History', 'Aviation museums'],
 'flight': {'title': 'A 9,010-ft runway with fuel.',
            'intro': 'KSGH is at 1,051 ft with no control tower; CTAF/UNICOM is 122.95 and AWOS-3PT is 134.975 (937-324-4532). Runway 6/24 is 9,010 '
                     'x 150 ft (asphalt and concrete, grooved, in fair condition) with an approach lighting system on runway 24, and runway 15/33 is '
                     '5,498 x 100 ft, asphalt, in excellent condition. Fuel is 100LL and Jet A+. Springfield-Beckley Municipal Airport is the fuel '
                     'provider, 937-323-5804, attended Monday to Friday 0730 to 1600. AirNav lists 100LL at $6.55 full service and $6.45 self '
                     'service, updated December 16, 2026. Columbus Approach is 118.85.',
            'fbo': ['Springfield-Beckley Municipal Airport',
                    'Fuel and ground handling, per AirNav',
                    '937-323-5804',
                    'https://www.airnav.com/airport/KSGH'],
            'notes': ['Attended Monday to Friday 0730 to 1600; call ahead for weekend fuel.',
                      'No tower; use CTAF 122.95.',
                      'Call about ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Springfield is about five miles from the airport. We did not verify a courtesy car or rental desk; ask the airport '
                      'office, or arrange a rental car or a ride.'},
 'stay': {'title': 'Where to stay near Springfield.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.5 stars',
                     'Simon Kenton Inn',
                     '4690 Urbana Rd, Springfield. Google lists it at 4.5 stars from about 402 reviews. 937-399-9950.',
                     'http://www.simonkentoninn.com/'),
                    ('Hotel · 4.3 stars',
                     'Hampton Inn Springfield',
                     '101 W Leffel Ln. Google lists it at 4.3 stars from about 776 reviews. 937-325-8480.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.2 stars',
                     'Courtyard by Marriott Springfield Downtown',
                     '100 S Fountain Ave. Google lists it at 4.2 stars from about 1,188 reviews. 937-322-3600.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.2 stars',
                     'Country Inn & Suites by Radisson, Springfield',
                     '1751 W 1st St. Google lists it at 4.2 stars from about 606 reviews. 937-322-2200.',
                     'https://www.choicehotels.com/')]},
 'eat': {'title': 'Downtown restaurants on Fountain Avenue and Limestone Street.',
         'intro': 'These have the best Google ratings among Springfield restaurants with a good number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Hi★Hat Social',
                    '28 S Limestone St. Google lists it at 4.8 stars from about 241 reviews. 937-550-3646.',
                    'https://www.hihatsocial.com/'),
                   ('Mexican · 4.7 stars',
                    'Casa Centro Modern Mexican',
                    '14 E Main St. Google lists it at 4.7 stars from about 237 reviews. 937-717-0033.',
                    'http://casacentromodernmex.com/'),
                   ('Eatery · 4.6 stars',
                    'Charlo’s Provisions & Eatery',
                    '45 N Fountain Ave. Google lists it at 4.6 stars from about 406 reviews. 937-505-1066.',
                    'https://www.eatatcharlos.com/'),
                   ('Ramen · 4.6 stars',
                    'Speakeasy Ramen',
                    '365 Ludlow Ave. Google lists it at 4.6 stars from about 1,295 reviews. 937-324-3722.',
                    'http://speakeasyramen.com/')]},
 'explore': {'title': 'A fly-in, a downtown and Dayton close by.',
             'intro': 'We did not verify hours or dates, so check before you go.',
             'items': [('Dawn Patrol Rendezvous',
                        'A World War I fly-in held at Springfield-Beckley Municipal; the 2024 event ran September 13 to 15, and a September 25 to '
                        '27, 2026 event was posted by a pilot forum. We could not find 2027 dates; check the event’s website.',
                        'https://dawnpatrolww1.com/',
                        'Dawn Patrol'),
                       ('Downtown Springfield',
                        'Fountain Avenue, Limestone Street and Main Street have the restaurants above; we did not verify other attractions.',
                        'https://www.google.com/maps/search/?api=1&query=Downtown%20Springfield%2C%20OH',
                        'Map'),
                       ('Dayton',
                        'The National Museum of the U.S. Air Force is in the Dayton area, a drive away; see our Dayton guide.',
                        '/dayton/',
                        'Dayton guide')]},
 'events': {'url': 'https://dawnpatrolww1.com/',
            'button': 'See the Dawn Patrol Rendezvous',
            'cards': [('September', 'Dawn Patrol', 'A WWI fly-in at KSGH; confirm 2027 dates.'),
                      ('Summer', 'Fly-in season', 'Ohio fly-ins are busiest late summer.'),
                      ('Winter', 'Quiet season', 'Check restaurant hours.')]},
 'itinerary': {'intro': 'A sample Springfield weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Downtown',
                         [('Morning', 'Fly in, fuel up and pick up a car.'),
                          ('Afternoon', 'Walk downtown Springfield.'),
                          ('Evening', 'Dinner at Hi★Hat Social or Casa Centro.')]),
                        ('SUNDAY',
                         'Dayton or home',
                         [('Morning', 'Breakfast downtown, then a drive to Dayton for the Air Force museum if you like.'),
                          ('Afternoon', 'Return, fuel up and fly home.')])]},
 'know': [('Car', 'You need a car.'),
          ('No tower', 'Use CTAF 122.95.'),
          ('Hours', 'Airport attended Monday to Friday 0730 to 1600.'),
          ('Runways', '9,010 ft and 5,498 ft.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A big runway and a revived downtown · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
