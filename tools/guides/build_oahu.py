"""Generate docs/oahu/index.html: Oahu: Pearl Harbor & Waikiki (PHJR).

Facts checked Dec 30, 2026 from: AirNav (FAA data effective Dec 24, 2026) and Google listings. Not verified, so left out: fuel prices, courtesy cars, attraction hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'oahu',
 'name': 'Oahu: Pearl Harbor & Waikiki',
 'state': 'Hawaii',
 'number': 496,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'PHJR',
 'nm': 4182,
 'flight_time': '~28 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Oahu, Hawaii',
 'description': 'Pearl Harbor National Memorial, Waikiki Beach and Honolulu’s restaurants and museums, from the Kalaeloa airport in the island’s '
                'west, with two 8,000-ft runways and a full-service FBO.',
 'lede': 'Pearl Harbor and Waikiki from a general aviation field.',
 'intro': 'Oahu has the islands’ largest city and the sights most visitors come for: Pearl Harbor National Memorial and the USS Arizona Memorial, '
          'Waikiki Beach, Diamond Head and downtown Honolulu. Kalaeloa Airport (John Rodgers Field, PHJR), in the island’s west, is the general '
          'aviation field, with two long asphalt runways and a tower. Honolulu International is a large airline airport; most general aviation '
          'pilots prefer Kalaeloa. Waikiki and Pearl Harbor are a drive from the field, so plan on a rental car or a ride. Most pilots reach Hawaii '
          'by shipping or flying across the Pacific, so treat this as a destination for pilots already in the islands.',
 'pills': ['History', 'Beach', 'Scenic views'],
 'flight': {'title': 'Two long runways and a tower at the general aviation field.',
            'intro': 'PHJR is at about 32 ft with a control tower, 132.6, listed 0600 to 2200; ground is 123.8 and ATIS 119.8. Runway 11/29 is 8,365 '
                     'x 200 ft and runway 4/22 is 7,989 x 200 ft, both asphalt in fair condition. Fuel is 100LL, Jet A and Jet A-1. AirNav lists '
                     'attendance 0630 to 1430. Million Air is listed with 808-490-2400, and AirNav notes large aircraft requesting runway 11 can '
                     'expect right traffic. We did not verify fuel prices or fees.',
            'fbo': ['Million Air', 'Listed on AirNav; UNICOM 128.825', '808-490-2400', 'https://www.airnav.com/airport/PHJR'],
            'notes': ['Tower hours are listed 0600 to 2200; use CTAF 132.6 when it is closed.',
                      'Attendance is listed 0630 to 1430; call about after-hours service.',
                      'This is a busy, mixed-use field; read the notes in the Airport/Facility Directory before arriving.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or rental desk at the FBO; ask Million Air, and plan on a rental car or a ride. Waikiki and '
                      'Pearl Harbor are both a drive from the field.'},
 'stay': {'title': 'Where to stay near Honolulu.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.4 stars',
                     'Embassy Suites by Hilton Waikiki Beach Walk',
                     'Google lists it at 4.4 stars from about 2,498 reviews. 808-921-2345.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.4 stars',
                     'Hyatt Centric Waikiki Beach',
                     'Google lists it at 4.4 stars from about 1,765 reviews. 808-237-1234.',
                     'https://www.hyatt.com/'),
                    ('Beachfront · 4.3 stars',
                     'Sheraton Waikiki Beach Resort',
                     'Google lists it at 4.3 stars from about 10,690 reviews. 808-922-4422.',
                     'https://www.marriott.com/'),
                    ('Beachfront · 4.3 stars',
                     'Waikiki Beach Marriott Resort & Spa',
                     'Google lists it at 4.3 stars from about 8,650 reviews. 808-922-6611.',
                     'https://www.marriott.com/')]},
 'eat': {'title': 'Local restaurants downtown and by the water.',
         'intro': 'These have the best Google ratings among Honolulu restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.6 stars',
                    'Fête',
                    'Google lists it at 4.6 stars from about 1,744 reviews. 808-369-1390.',
                    'http://fetehawaii.com/'),
                   ('Restaurant · 4.6 stars',
                    'Senia',
                    'Google lists it at 4.6 stars from about 865 reviews. 808-200-5412.',
                    'http://www.restaurantsenia.com/'),
                   ('Seafood · 4.5 stars',
                    '53 By The Sea',
                    'Google lists it at 4.5 stars from about 1,432 reviews. 808-536-5353.',
                    'https://53bythesea.com/'),
                   ('Restaurant · 4.5 stars',
                    'Merriman’s Honolulu',
                    'Google lists it at 4.5 stars from about 1,111 reviews. 808-215-0022.',
                    'https://www.merrimanshawaii.com/honolulu/')]},
 'explore': {'title': 'A memorial, a beach and a palace.',
             'intro': 'We did not verify hours, tickets or reservations, so check before you go.',
             'items': [('Pearl Harbor National Memorial',
                        'The USS Arizona Memorial and related sites; tickets and reservations are required for some, so check the National Park '
                        'Service.',
                        'https://www.nps.gov/perl/',
                        'National Park Service'),
                       ('Waikiki Beach',
                        'Hotels, restaurants and beaches along Kalākaua Avenue.',
                        'https://www.google.com/maps/search/?api=1&query=Waikiki%20Beach',
                        'Map'),
                       ('Diamond Head State Monument',
                        'A crater hike with views; check reservation rules.',
                        'https://www.google.com/maps/search/?api=1&query=Diamond%20Head%20State%20Monument',
                        'Map'),
                       ('ʻIolani Palace',
                        'A royal palace museum in downtown Honolulu; check the hours.',
                        'https://www.google.com/maps/search/?api=1&query=Iolani%20Palace%20Honolulu',
                        'Map')]},
 'events': {'url': 'https://www.gohawaii.com/islands/oahu',
            'button': 'See Go Hawaii',
            'cards': [('Dec–Mar', 'Winter swells', 'North shore surf is biggest in winter.'),
                      ('Summer', 'Calmer water', 'Summer beaches are usually calmer.'),
                      ('Year-round', 'Reservations', 'Book Pearl Harbor and popular hikes ahead.')]},
 'itinerary': {'intro': 'A sample Oahu weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Pearl Harbor',
                         [('Morning', 'Fly in, pick up a car and drive to Pearl Harbor National Memorial.'),
                          ('Afternoon', 'The USS Arizona Memorial and the museum.'),
                          ('Evening', 'Dinner downtown at Fête or Senia.')]),
                        ('SUNDAY', 'Waikiki', [('Morning', 'Diamond Head or Waikiki Beach.'), ('Afternoon', 'Return, fuel up and fly on.')])]},
 'know': [('Car', 'You need a car.'),
          ('Reservations', 'Book Pearl Harbor ahead.'),
          ('Tower', 'Tower hours are limited.'),
          ('Far', 'Reachable by pilots already in the islands.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Pearl Harbor and Waikiki from a general aviation field · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
