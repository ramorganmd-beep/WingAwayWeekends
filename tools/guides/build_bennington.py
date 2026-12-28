"""Generate docs/bennington/index.html: Bennington & the Grandma Moses Museum (KDDH).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from the AirNav attendance remark (sources list two different numbers and operator names); Battle Monument and Bennington Museum seasons as reported by the state historic sites and museum sites (they are seasonal and winter hours were not confirmed). Hotel and restaurant ratings come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours, courtesy cars, restaurant hours, current admission.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'bennington',
 'name': 'Bennington & the Grandma Moses Museum',
 'state': 'Vermont',
 'number': 415,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KDDH',
 'nm': 614,
 'flight_time': '~4 hr 11 <small>min</small>',
 'style': 'Car needed',
 'place': 'Bennington, Vermont',
 'description': 'A Revolutionary War monument, a museum with Grandma Moses’s paintings and a covered-bridge countryside, from a state airport with a '
                '3,704-ft runway and 24-hour self-serve 100LL.',
 'lede': 'A battle monument, Grandma Moses and old Vermont.',
 'intro': 'Bennington sits in Vermont’s southwest corner, close to the New York and Massachusetts lines. William H. Morse State Airport (KDDH) is a '
          'non-towered field with a 3,704-ft runway, self-serve 100LL around the clock and an FBO on Walloomsac Road. The town has a Revolutionary '
          'War monument, a museum known for the paintings of Grandma Moses and old Bennington’s historic churchyard.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A single 3,704-ft runway with 24-hour self-serve 100LL.',
            'intro': 'KDDH has no control tower; the CTAF and UNICOM are 122.8, with an ASOS on 135.925. Field elevation is about 827 ft. The only '
                     'runway is 13/31, 3,704 by 75 ft of asphalt with REILs and PAPIs on both ends. AirNav lists 100LL and Jet A, with self-serve '
                     '100LL available 24 hours, and major airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Vermont Airport Services (also listed as Avid Aviation Vermont)',
                    '1563 Walloomsac Road, per the Vermont Agency of Transportation and airport directories',
                    '802-442-5503',
                    'https://www.airnav.com/airport/KDDH'],
            'notes': ['AirNav lists service Monday to Friday 0800 to 1600, with weekend and after-hours service on call at 888-649-5296.',
                      'Sources list two FBO numbers, 802-442-5503 and 802-447-5555; confirm which is current.',
                      'AirNav notes noise abatement: runway 13 is preferred, avoid flying over homes southeast of the airport, and traffic-pattern '
                      'operations south of the runway are prohibited.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'The monument, the museum and downtown are each a drive from the field. We did not confirm a courtesy car, so plan on a rental '
                      'car or a ride share.'},
 'stay': {'title': 'Inns and motels around Bennington.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.9 stars',
                     'Four Chimneys Inn',
                     '21 West Rd, 802-447-3500. Google lists it at 4.9 stars from about 214 reviews.',
                     'https://www.fourchimneys.com/'),
                    ('Motel · 4.8 stars',
                     'Harwood Hill Motel',
                     '864 Harwood Hill Rd, 802-442-6278. Google lists it at 4.8 stars from about 300 reviews.',
                     'http://www.theharwoodhill.com/'),
                    ('Motel · 4.6 stars',
                     'Catamount Motel',
                     '500 South St, 802-442-5977. Google lists it at 4.6 stars from about 190 reviews.',
                     'http://www.catamountmotel.com/'),
                    ('Motel · 4.4 stars',
                     'Knotty Pine Motel',
                     '130 Northside Dr, 802-442-5487. Google lists it at 4.4 stars from about 253 reviews.',
                     'https://knottypinemotel.com/')]},
 'eat': {'title': 'A famous diner, a supper club and a market.',
         'intro': 'These have the best Google ratings among Bennington restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Supper club · 4.8 stars',
                    'The Miller’s Toll Dinner Club & Lounge',
                    '716 Main St, 802-681-7963. Google lists it at 4.8 stars from about 181 reviews.',
                    'http://millerstoll.space/'),
                   ('Market · 4.7 stars',
                    'Elm Street Market',
                    '251 Elm St, 802-753-7366. Google lists it at 4.7 stars from about 289 reviews.',
                    'http://www.esmbennington.com/'),
                   ('Diner · 4.6 stars',
                    'Blue Benn',
                    '314 North St, 802-442-5140. Google lists it at 4.6 stars from about 1,550 reviews.',
                    'http://bluebenn.com/'),
                   ('Fine dining · 4.6 stars',
                    'Pangaea Restaurant',
                    '3 Prospect St, North Bennington, 802-442-4466. Google lists it at 4.6 stars from about 219 reviews.',
                    'http://www.vermontfinedining.com/')]},
 'explore': {'title': 'The monument, the museum and Old Bennington.',
             'intro': 'The monument and museum are seasonal, and we could not confirm winter hours at either, so check before you go.',
             'items': [('Bennington Battle Monument',
                        'A tall stone tower commemorating the 1777 battle. The state’s 2024 season ran from May 24 to October 31, open daily 10 a.m. '
                        'to 5 p.m., so it is likely closed in winter; check the state historic sites page.',
                        'https://historicsites.vermont.gov/',
                        'Vermont historic sites'),
                       ('Bennington Museum',
                        'Known for its collection of Grandma Moses paintings. The museum lists hours of 10 a.m. to 4 p.m. and adult admission of '
                        '$17, with youth 17 and under free, but a museum post says it is closed Tuesdays and Wednesdays and its galleries open April '
                        '1, so winter hours are unclear. Confirm first.',
                        'https://benningtonmuseum.org/visit/hours-admission/',
                        'Bennington Museum'),
                       ('Old Bennington',
                        'The village is known for its historic churchyard; we did not verify other attractions or hours.',
                        'https://www.bennington.com/',
                        'Bennington Area')]},
 'events': {'url': 'https://www.bennington.com/',
            'button': 'See Bennington events',
            'cards': [('Summer', 'Monument season', 'The Battle Monument is open late May to October 31 per the state’s listing.'),
                      ('Mid-August', 'Battle anniversary', 'The 1777 battle is commemorated in mid-August; confirm dates.'),
                      ('Early fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Bennington weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'A museum and a supper club',
                         [('Morning', 'Land at KDDH, self-serve 100LL, pick up a car.'),
                          ('Afternoon', 'The Bennington Museum, if open, and a walk through Old Bennington.'),
                          ('Evening', 'Dinner at The Miller’s Toll.')]),
                        ('SUNDAY',
                         'A diner breakfast and home',
                         [('Morning', 'Breakfast at the Blue Benn.'), ('Afternoon', 'The Battle Monument in season, then fly home.')])]},
 'know': [('Short runway', '3,704 ft; check performance and density altitude.'),
          ('Noise abatement', 'Runway 13 is preferred; avoid homes southeast of the field.'),
          ('Seasonal sites', 'The Battle Monument and museum have limited winter hours.'),
          ('Car needed', 'Attractions are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Battles and Grandma Moses · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
