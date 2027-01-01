"""Generate docs/long-beach-south-bay/index.html: Long Beach & the South Bay (KLGB). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'long-beach-south-bay',
 'name': 'Long Beach & the South Bay',
 'state': 'California',
 'number': 522,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KLGB',
 'nm': 1946,
 'flight_time': '~13 hr 14 <small>min</small>',
 'style': 'Car needed',
 'place': 'Long Beach, California',
 'description': 'The Queen Mary, the Aquarium of the Pacific, Belmont Shore and the Palos Verdes coast from Long Beach Airport (KLGB), which has a '
                '10,000-ft runway.',
 'lede': 'A harbor, a historic liner and beach towns.',
 'intro': 'Long Beach Airport (KLGB) is 3 miles northeast of Long Beach. It has a 10,000-ft runway, a tower and two large FBOs, and it is a good '
          'base for the waterfront, the Queen Mary and the beach towns down the coast. Catalina Express also runs boats from Long Beach; see the '
          'Catalina Island guide for the island itself. This is a long flight from Myrtle Beach: the time shown is a great-circle estimate at 147 '
          'knots, about 1,946 nm.',
 'pills': ['Waterfront', 'Family', 'Dining'],
 'flight': {'title': 'A long runway and a late tower.',
            'intro': 'KLGB has three runways, the longest 12/30 at 10,000 x 200 ft, at about 60 ft elevation. Long Beach Tower is 119.4 and Ground '
                     '133.0, both listed 0615-2345, with ATIS 127.75. Atlantic Aviation (562-490-6200) and Signature Aviation (562-997-0700) are the '
                     'listed FBOs. We did not verify fuel prices, fees, noise rules, crew cars or hours: call ahead, and ask the FBO about local '
                     'noise procedures.',
            'fbo': ['Atlantic Aviation', '562-490-6200', 'Also Signature Aviation 562-997-0700', 'https://www.airnav.com/airport/KLGB'],
            'notes': ['Tower hours are listed 0615-2345.',
                      'Long Beach has local noise rules; ask the FBO before you plan a late departure (we did not verify the details).',
                      'The field sits under busy Los Angeles-area airspace: brief the arrival.'],
            'around_title': 'You will want a car or rideshare.',
            'around': 'AirNav lists the airport 3 miles northeast of Long Beach. The waterfront, Belmont Shore and the Queen Mary are a short drive. '
                      'We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Long Beach.',
          'intro': 'Downtown Long Beach is the best base for the waterfront and the aquarium. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Lumea by the Sea Long Beach Convention Center',
                     '63 Lime Ave, Long Beach. Google lists it at 4.8 stars from about 2,168 reviews. 562-436-5219.',
                     'https://www.lumeabythesea.com/'),
                    ('Hotel · 4.6 stars',
                     'Hotel Mai Downtown Long Beach',
                     '107 Long Beach Blvd. Google lists it at 4.6 stars from about 442 reviews. 562-337-8770.',
                     'https://hotelmai.com/'),
                    ('Inn · 4.6 stars',
                     'Inn at 50 Long Beach Convention Center',
                     '50 Atlantic Ave. Google lists it at 4.6 stars from about 772 reviews. 562-435-8369.',
                     'https://innat50.com/'),
                    ('Waterfront · 4.4 stars',
                     'Hyatt Centric The Pike Long Beach',
                     '285 Bay St. Google lists it at 4.4 stars from about 1,844 reviews. 562-432-1234.',
                     'https://www.hyatt.com/hyatt-centric/en-US/lgbrp-hyatt-centric-the-pike-long-beach')]},
 'eat': {'title': 'Steak, seafood and Belmont Shore.',
         'intro': 'Restaurants with the best Google ratings in Long Beach. These have the best Google ratings among restaurants with a good number '
                  'of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Steakhouse · 4.7 stars',
                    '555 East American Steakhouse',
                    '555 E Ocean Blvd. Google lists it at 4.7 stars from about 2,296 reviews. 562-437-0626.',
                    'http://www.555east.com/'),
                   ('Waterfront · 4.7 stars',
                    'Boathouse on the Bay',
                    '4100 E Donald Douglas Dr. Google lists it at 4.7 stars from about 2,144 reviews.',
                    'https://www.google.com/maps/search/?api=1&query=Boathouse%20on%20the%20Bay%20Long%20Beach'),
                   ('Second Street · 4.7 stars',
                    "Nick's on 2nd",
                    '4901 2nd St, Belmont Shore. Google lists it at 4.7 stars from about 2,364 reviews. 562-856-9000.',
                    'https://nicksrestaurants.com/nicks/on-2nd/'),
                   ('Mediterranean · 4.7 stars',
                    'Open Sesame Grill',
                    '5215 2nd St, Belmont Shore. Google lists it at 4.7 stars from about 2,768 reviews. 562-621-1698.',
                    'http://www.opensesamegrill.com/')]},
 'explore': {'title': 'A liner, an aquarium, a gondola and a lighthouse.',
             'intro': 'We did not verify hours, tickets or reservations, so check before you go.',
             'items': [('The Queen Mary',
                        '1126 Queens Hwy; Google lists it at 4.4 stars from about 29,351 reviews. Check which areas are open.',
                        'https://www.queenmary.com/',
                        'Queen Mary'),
                       ('Aquarium of the Pacific',
                        '100 Aquarium Way; Google lists it at 4.6 stars from about 36,205 reviews.',
                        'https://www.aquariumofpacific.org/',
                        'Aquarium of the Pacific'),
                       ('Gondola Getaway',
                        '5437 E Ocean Blvd, Naples Island; Google lists it at 4.8 stars from about 623 reviews. Reservations are usually needed (not '
                        'verified).',
                        'http://www.gondolagetawayinc.com/',
                        'Gondola Getaway'),
                       ('Point Vicente Lighthouse',
                        '31550 Palos Verdes Dr W, Rancho Palos Verdes; Google lists it at 4.8 stars from about 1,232 reviews. Check when the '
                        'lighthouse is open.',
                        'http://www.palosverdes.com/pvlight',
                        'Point Vicente Lighthouse')]},
 'events': {'url': 'https://www.aquariumofpacific.org/',
            'button': 'See the Aquarium of the Pacific',
            'cards': [('Summer', 'Beach days', 'Summer is the busiest beach season.'),
                      ('Winter', 'Whale watching', 'Winter and spring can bring gray whale migration; check the tour schedule.'),
                      ('Year round', 'Aquarium', 'The aquarium is an indoor option any time.')]},
 'itinerary': {'intro': 'A sample Long Beach weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The waterfront',
                         [('Morning', 'Fly in to KLGB and head to the Aquarium of the Pacific.'),
                          ('Afternoon', 'The Queen Mary.'),
                          ('Evening', 'Dinner at 555 East.')]),
                        ('SUNDAY',
                         'Belmont Shore',
                         [('Morning', 'Second Street and Naples Island by gondola.'),
                          ('Afternoon', 'Point Vicente on the way back before you fly home.')])]},
 'know': [('Airport', 'KLGB has a 10,000-ft runway and a tower open until 2345.'),
          ('Car', 'Car or rideshare needed.'),
          ('Catalina', 'Catalina Express boats run from Long Beach; see the Catalina Island guide.'),
          ('Other guides', 'See Los Angeles and Santa Monica.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A harbor, a liner and beach towns · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
