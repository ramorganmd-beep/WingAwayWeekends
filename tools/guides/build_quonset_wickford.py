"""Generate docs/quonset-wickford/index.html: Quonset & Wickford (KOQU).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FlightLevel phone and address from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'quonset-wickford',
 'name': 'Quonset & Wickford',
 'state': 'Rhode Island',
 'number': 429,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KOQU',
 'nm': 594,
 'flight_time': '~4 hr 3 <small>min</small>',
 'style': 'Car needed',
 'place': 'North Kingstown, Rhode Island',
 'description': 'A harbor village of shops and restaurants and a former naval air station turned state airport, with a 7,000-ft runway, an approach '
                'lighting system and a FlightLevel FBO.',
 'lede': 'A harbor village and an old naval air station.',
 'intro': 'Wickford is a small harbor village in North Kingstown on Narragansett Bay, with shops, restaurants and a waterfront. Quonset State '
          'Airport (KOQU) is a towered former naval air station, now a state airport with a 7,000-ft runway, an approach lighting system and a '
          'FlightLevel Aviation FBO. The Quonset Air Museum is nearby.',
 'pills': ['Dining', 'History', 'Stays'],
 'flight': {'title': 'A towered state airport with a 7,000-ft runway and a FlightLevel FBO.',
            'intro': 'KOQU has a control tower; the CTAF is 126.35, the ATIS is 118.6 and UNICOM is 122.95. Field elevation is about 18 ft. Runway '
                     '16/34 is 7,000 by 150 ft of grooved asphalt with a MALSR on runway 16, and runway 5/23 is 4,000 by 75 ft. AirNav lists 100LL '
                     'and Jet A, and the field is unattended from 2200 to 0700. The FAA data was effective December 24, 2026.',
            'fbo': ['FlightLevel Aviation', '150 Airport Street, per airport directories', '401-295-5020', 'https://www.airnav.com/airport/KOQU'],
            'notes': ['AirNav notes deer, birds and waterfowl on and near the airport, and an Army National Guard ramp that needs prior permission '
                      'for transient military aircraft.',
                      'AirNav lists the field as unattended overnight.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; listed prices conflict and we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Wickford is a short drive from the field. Ask FlightLevel about a courtesy car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Wickford.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 4.8 stars',
                     'The Sea Breeze Inn',
                     '147 Aquidneck Ave, Middletown, 877-227-8400. About a half-hour drive. Google lists it at 4.8 stars from about 203 reviews.',
                     'http://www.theseabreezeinn.com/'),
                    ('Fairfield · 4.5 stars',
                     'Fairfield by Marriott Inn & Suites South Kingstown Newport Area',
                     '3 Fairfield Way, South Kingstown, 401-284-3311. Google lists it at 4.5 stars from about 310 reviews.',
                     None),
                    ('TownePlace · 4.3 stars',
                     'TownePlace Suites Providence North Kingstown',
                     '55 Gate Rd, North Kingstown, 401-667-7500. Google lists it at 4.3 stars from about 461 reviews.',
                     None),
                    ('Hampton · 4.2 stars',
                     'Hampton Inn South Kingstown - Newport Area',
                     '20 Hotel Dr, South Kingstown, 401-788-3500. Google lists it at 4.2 stars from about 561 reviews.',
                     None)]},
 'eat': {'title': 'Breakfast cafes and a harbor view.',
         'intro': 'These have the best Google ratings among Wickford restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Cafe · 4.7 stars',
                    'Karie’s Kitchen',
                    '640 Boston Neck Rd, 401-229-3950. Google lists it at 4.7 stars from about 237 reviews.',
                    'http://karieskitchen.com/'),
                   ('Restaurant · 4.6 stars',
                    'Press',
                    '30 W Main St, 401-602-0837. Google lists it at 4.6 stars from about 163 reviews.',
                    'https://pressri.com/'),
                   ('Deli · 4.6 stars',
                    'The Provisioner New York Deli',
                    '7669 Post Rd, 401-667-0663. Google lists it at 4.6 stars from about 473 reviews.',
                    'http://www.provisionerdeli.com/'),
                   ('Waterfront · 4.5 stars',
                    'Wickford on the Water',
                    '85 Brown St, 401-294-7900. Google lists it at 4.5 stars from about 1,300 reviews.',
                    'https://www.wickfordonthewater.com/')]},
 'explore': {'title': 'A village and an air museum.',
             'intro': 'We did not verify hours at any of these, so check before you go.',
             'items': [('Wickford Village',
                        'A walkable harbor village of shops, restaurants and historic buildings on Brown Street and Main Street.',
                        'https://wickfordvillage.org/',
                        'Wickford Village'),
                       ('Quonset Air Museum',
                        'A museum of aircraft on the former naval air station; we could not find current hours, so call or check its site first.',
                        'https://www.quonsetairmuseum.org/',
                        'Quonset Air Museum'),
                       ('Narragansett Bay',
                        'The bay and its coast are close; we did not verify specific outings.',
                        'https://www.visitrhodeisland.com/',
                        'Visit Rhode Island')]},
 'events': {'url': 'https://wickfordvillage.org/',
            'button': 'See Wickford events',
            'cards': [('Summer', 'Wickford Art Festival', 'A large art festival is held in the village each summer; confirm the date.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.'),
                      ('Winter', 'Quiet season', 'Many seasonal places keep reduced hours.')]},
 'itinerary': {'intro': 'A sample Wickford weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The village',
                         [('Morning', 'Land at KOQU, fuel up, pick up a car.'),
                          ('Afternoon', 'Walk Wickford’s shops and the waterfront.'),
                          ('Evening', 'Dinner on Brown Street.')]),
                        ('SUNDAY',
                         'Planes and home',
                         [('Morning', 'Breakfast at Karie’s Kitchen, then the Air Museum if open.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 118.6; when the tower is closed, use CTAF 126.35.'),
          ('Overnight', 'The field is unattended from 2200 to 0700.'),
          ('Wildlife', 'Deer, birds and waterfowl are on and near the airport.'),
          ('Car needed', 'Wickford is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A harbor village and an old naval air station · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
