"""Generate docs/maui/index.html: Maui: Haleakalā & Road to Hana (PHOG).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, attraction hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'maui',
 'name': 'Maui: Haleakalā & Road to Hana',
 'state': 'Hawaii',
 'number': 498,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PHOG',
 'nm': 4114,
 'flight_time': '~27 hr 59 <small>min</small>',
 'style': 'Car needed',
 'place': 'Maui, Hawaii',
 'description': 'Haleakalā National Park above the clouds, the Road to Hana, ʻĪao Valley and Maui’s beaches and restaurants, from Kahului’s towered '
                'airport with two FBOs.',
 'lede': 'Volcano summit, waterfalls and beaches on one island.',
 'intro': 'Maui’s main airport at Kahului (PHOG, formerly OGG) is a towered, mixed airline and general aviation field with a 6,998-ft main runway, '
          'and two FBOs on the field. From it you can reach Haleakalā National Park, the Road to Hana’s waterfalls and sea cliffs, ʻĪao Valley State '
          'Monument in the West Maui Mountains, and the beaches and resorts at Wailea and Kāʻanapali. Wailuku and Kahului have the island’s everyday '
          'restaurants. Plan on a rental car. Getting a light airplane to Hawaii takes a long over-water flight or shipping, so treat this guide as '
          'one for pilots already based in the islands.',
 'pills': ['Scenic views', 'Hiking', 'Beach'],
 'flight': {'title': 'A towered airline field with two FBOs.',
            'intro': 'PHOG is at 55 ft with a tower (118.7, listed 0600 to 2300, or to 2400 in winter); ATIS is 128.6 and ground 121.9. Runway 2/20 '
                     'is 6,998 x 150 ft and runway 5/23 is 4,980 x 150 ft, both grooved asphalt. Fuel is 100LL and Jet A. AirNav lists attendance as '
                     'continuous and lists Atlantic Aviation (808-871-5572) and Signature Aviation (808-873-6060) as FBOs. AirNav notes 100-octane '
                     'self-service is available 24 hours. We did not verify fuel prices or fees.',
            'fbo': ['Atlantic Aviation',
                    'One of two FBOs, with Signature Aviation at 808-873-6060',
                    '808-871-5572',
                    'https://www.airnav.com/airport/PHOG'],
            'notes': ['Tower hours are listed 0600 to 2300; use CTAF 118.7 when it is closed.',
                      'This is an airline airport; expect jets and busy ground frequencies.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or rental desk at either FBO; ask when you call, and plan on a rental car. The airport is '
                      'about three miles from Kahului and Wailuku.'},
 'stay': {'title': 'Where to stay near Kahului.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'The Historic Wailuku Inn',
                     'In Wailuku. Google lists it at 4.7 stars from about 362 reviews. 808-244-5897.',
                     'https://www.mauiinn.com/'),
                    ('Hotel · 4.5 stars',
                     'Hampton Inn & Suites Maui North Shore',
                     'In Kahului. Google lists it at 4.5 stars from about 191 reviews. 808-736-3444.',
                     'https://www.hilton.com/'),
                    ('Resort · 4.5 stars',
                     'Maui Island Sands Resort',
                     'In Wailuku. Google lists it at 4.5 stars from about 157 reviews. 800-367-6084.',
                     'https://www.destinationmauivacations.com/'),
                    ('Hotel · 4.3 stars',
                     'Courtyard by Marriott Maui Kahului Airport',
                     'Google lists it at 4.3 stars from about 1,135 reviews. 808-871-1800.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Local plates in Kahului and a famous fish house.',
         'intro': 'These have the best Google ratings among Kahului restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Sparky’s Food Company',
                    'In Kahului. Google lists it at 4.8 stars from about 1,704 reviews. 808-871-7390.',
                    'https://sparkysfoodco.com/'),
                   ('Café · 4.8 stars',
                    'Acevedo’s Hawaicano Cafe',
                    'In Kahului. Google lists it at 4.8 stars from about 892 reviews. 808-385-3752.',
                    None),
                   ('Gastropub · 4.6 stars',
                    'Tin Roof Maui',
                    'In Kahului. Google lists it at 4.6 stars from about 3,433 reviews. 808-868-0753.',
                    'http://www.tinroofmaui.com/'),
                   ('Seafood · 4.8 stars',
                    'Mama’s Fish House',
                    'In Pāʻia. Google lists it at 4.8 stars from about 12,268 reviews. 808-579-8488. Reservations are usually needed.',
                    'http://www.mamasfishhouse.com/')]},
 'explore': {'title': 'A volcano, a waterfall road and a valley.',
             'intro': 'We did not verify hours, tickets or reservations. Check the National Park Service for Haleakalā rules, including any sunrise '
                      'reservations.',
             'items': [('Haleakalā National Park',
                        'A volcanic summit with cinder cones above the clouds; check the National Park Service for current access and reservations.',
                        'https://www.nps.gov/hale/',
                        'National Park Service'),
                       ('Road to Hana',
                        'A winding coastal road with waterfalls and sea cliffs; allow a full day and drive carefully.',
                        'https://www.google.com/maps/search/?api=1&query=Road%20to%20Hana%20Maui',
                        'Map'),
                       ('ʻĪao Valley State Monument',
                        'A green valley with the ʻĪao Needle, near Wailuku; check entry rules.',
                        'https://www.google.com/maps/search/?api=1&query=Iao%20Valley%20State%20Monument',
                        'Map'),
                       ('Wailea and Kāʻanapali',
                        'Resort beaches on the south and west shores.',
                        'https://www.google.com/maps/search/?api=1&query=Wailea%20Beach%20Maui',
                        'Map')]},
 'events': {'url': 'https://www.gohawaii.com/islands/maui',
            'button': 'See Go Hawaii',
            'cards': [('Dec–Mar', 'Whale season', 'Humpback whales visit Maui’s waters in winter.'),
                      ('Summer', 'Calmer water', 'South and west shores are usually calmer.'),
                      ('Year-round', 'Reservations', 'Book Haleakalā and popular tours ahead.')]},
 'itinerary': {'intro': 'A sample Maui weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Haleakalā',
                         [('Morning', 'Fly in, pick up a car and drive up to Haleakalā National Park.'),
                          ('Afternoon', 'Crater overlooks and a short walk.'),
                          ('Evening', 'Dinner in Kahului.')]),
                        ('SUNDAY',
                         'Hana or the beach',
                         [('Morning', 'The Road to Hana, or ʻĪao Valley and a beach.'), ('Afternoon', 'Return, fuel up and fly on.')])]},
 'know': [('Car', 'You need a car.'),
          ('Reservations', 'Book park and popular tours ahead.'),
          ('Tower', 'Tower hours are limited.'),
          ('Far', 'Reachable by pilots already in the islands.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Volcano summit, waterfalls and beaches on one island · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
