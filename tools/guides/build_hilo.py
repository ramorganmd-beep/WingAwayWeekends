"""Generate docs/hilo/index.html: Hilo, Volcanoes & Rainbow Falls (PHTO).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026), the National Park Service and Google listings. Not verified, so left out: fuel prices, courtesy cars, market and park hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'hilo',
 'name': 'Hilo, Volcanoes & Rainbow Falls',
 'state': 'Hawaii',
 'number': 492,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PHTO',
 'nm': 4081,
 'flight_time': '~27 hr 46 <small>min</small>',
 'style': 'Car needed',
 'place': 'Hilo, Hawaii',
 'description': 'The wet side of the Big Island: Rainbow Falls, Liliʻuokalani Gardens, a Saturday farmers market and the road to Hawaiʻi Volcanoes '
                'National Park, from a towered airport with a 9,803-ft runway.',
 'lede': 'The green side of the Big Island.',
 'intro': 'Hilo is the main town on the east side of the Big Island, on a wide bay with a mountain behind it. It is greener and wetter than the Kona '
          'side, with a farmers market, a waterfront park, waterfalls and a short drive to Hawaiʻi Volcanoes National Park. Hilo International '
          '(PHTO) is a towered airport with a 9,803-ft main runway and two FBOs. Most pilots reach Hawaii by shipping or flying across the Pacific, '
          'so treat this as a destination for pilots already in the islands.',
 'pills': ['Outdoors', 'Scenic views', 'Hiking'],
 'flight': {'title': 'A towered airport with two FBOs and a 9,803-ft runway.',
            'intro': 'PHTO is at about 38 ft with a control tower, 118.1, listed 0600 to 2200. Runway 8/26 is 9,803 x 150 ft and runway 3/21 is '
                     '5,601 x 150 ft, both grooved asphalt. Fuel is 100LL, Jet A and mogas. AirNav’s remarks list jet fuel Monday to Saturday 0800 '
                     'to 1700 and advance notice for 100LL, so call ahead. Atlantic Aviation (808-961-6601) and Signature Aviation (808-934-7757) '
                     'are the FBOs. AirNav also notes noise-abatement procedures that ask pilots to avoid overflying residential areas north, west '
                     'and southwest of the field. We did not verify fuel prices or fees.',
            'fbo': ['Atlantic Aviation and Signature Aviation',
                    'Two FBOs on the field, per AirNav',
                    '808-961-6601',
                    'https://www.airnav.com/airport/PHTO'],
            'notes': ['Call ahead for fuel: AirNav’s remarks list jet fuel hours and advance notice for 100LL.',
                      'Noise abatement: avoid overflying residential areas north, west and southwest of the field.',
                      'Tower hours are listed 0600 to 2200; otherwise use CTAF 118.1.'],
            'around_title': 'You will want a car.',
            'around': 'Signature Aviation lists rental car arrangements and courtesy transportation; ask both FBOs, and plan on a rental car, since '
                      'the sights are spread out.'},
 'stay': {'title': 'Where to stay near Hilo.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'The Inn at Kulaniapia Falls',
                     'A lodge beside a waterfall. Google lists it at 4.6 stars from about 421 reviews. 808-935-6789.',
                     'http://waterfall.net/'),
                    ('Guesthouse · 4.6 stars',
                     'Hāmākua Guesthouse',
                     'Google lists it at 4.6 stars from about 219 reviews. 808-339-6191.',
                     'http://www.hamakuahouse.com/'),
                    ('Hotel · 4.2 stars',
                     'SCP Hilo Hotel',
                     'Google lists it at 4.2 stars from about 1,294 reviews. 866-976-1415.',
                     'https://scphotel.com/hilo/'),
                    ('Hotel · 4.0 stars',
                     'Hilo Hawaiian Hotel',
                     'On the bay. Google lists it at 4.0 stars from about 2,590 reviews. 877-367-1912.',
                     'https://www.hilohawaiian.com/')]},
 'eat': {'title': 'Local cooking downtown and at the astronomy center.',
         'intro': 'These have the best Google ratings among Hilo restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.7 stars',
                    'Lehua Restaurant',
                    'Google lists it at 4.7 stars from about 235 reviews. 808-746-2226.',
                    'https://lehuarestaurant.com/'),
                   ('Restaurant · 4.7 stars',
                    'Moon and Turtle',
                    'Google lists it at 4.7 stars from about 748 reviews. 808-961-0599.',
                    'http://www.facebook.com/moonandturtle'),
                   ('Island cuisine · 4.6 stars',
                    'Pineapples Island Fresh Cuisine',
                    'Google lists it at 4.6 stars from about 5,866 reviews. 808-238-5324.',
                    'https://www.pineappleshilo.net/'),
                   ('Restaurant · 4.6 stars',
                    'The Temple Kitchen + Bar',
                    'Google lists it at 4.6 stars from about 309 reviews. 808-491-2337.',
                    'https://thetemple.bar/')]},
 'explore': {'title': 'A volcano, waterfalls and a waterfront park.',
             'intro': 'We did not verify hours, closures or conditions, so check before you go.',
             'items': [('Hawaiʻi Volcanoes National Park',
                        'A national park with active volcanic landscapes; conditions and open areas change, so check the National Park Service '
                        'before you go.',
                        'https://www.nps.gov/havo/',
                        'National Park Service'),
                       ('Rainbow Falls',
                        'A waterfall in a gorge just outside downtown Hilo.',
                        'https://www.google.com/maps/search/?api=1&query=Rainbow%20Falls%20Hilo%20Hawaii',
                        'Map'),
                       ('Liliʻuokalani Gardens',
                        'A Japanese-style waterfront park on Hilo Bay.',
                        'https://www.google.com/maps/search/?api=1&query=Liliuokalani%20Gardens%20Hilo',
                        'Map'),
                       ('Hilo Farmers Market',
                        'A large market in downtown Hilo, busiest on Wednesdays and Saturdays; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Hilo%20Farmers%20Market',
                        'Map'),
                       ('ʻImiloa Astronomy Center',
                        'A planetarium and exhibit center with a restaurant on site; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Imiloa%20Astronomy%20Center%20Hilo',
                        'Map')]},
 'events': {'url': 'https://www.gohawaii.com/islands/hawaii-big-island',
            'button': 'See Go Hawaii',
            'cards': [('Year-round', 'Rain', 'Hilo is one of the wettest cities in the U.S.; carry a rain jacket.'),
                      ('Wed & Sat', 'Farmers market', 'The market is busiest on Wednesdays and Saturdays.'),
                      ('Year-round', 'Volcano conditions', 'Park conditions change; check before you drive up.')]},
 'itinerary': {'intro': 'A sample Hilo weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Waterfalls and the market',
                         [('Morning', 'Fly in, pick up a car and visit the farmers market.'),
                          ('Afternoon', 'Rainbow Falls and Liliʻuokalani Gardens.'),
                          ('Evening', 'Dinner downtown at Moon and Turtle.')]),
                        ('SUNDAY',
                         'The volcano',
                         [('Morning', 'Drive up to Hawaiʻi Volcanoes National Park.'), ('Afternoon', 'Return, fuel up and fly on.')])]},
 'know': [('Fuel', 'Call ahead; jet and 100LL have notice and hours limits.'),
          ('Car', 'You need a car.'),
          ('Rain', 'Hilo is very wet.'),
          ('Noise', 'Follow noise-abatement procedures.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The green side of the Big Island · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
