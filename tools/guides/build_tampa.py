"""Generate docs/tampa/index.html: Tampa: Ybor City, Riverwalk & Busch Gardens (KTPF). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'tampa',
 'name': 'Tampa: Ybor City, Riverwalk & Busch Gardens',
 'state': 'Florida',
 'number': 543,
 'reviewed': None,
 'researched': 'January 2, 2027',
 'airport': 'KTPF',
 'nm': 391,
 'flight_time': '~2 hr 39 <small>min</small>',
 'style': 'Car needed',
 'place': 'Tampa, Florida',
 'description': 'Ybor City, the Tampa Riverwalk, the Florida Aquarium and Busch Gardens from Peter O. Knight Airport (KTPF), a small untowered field '
                'on Davis Islands, minutes from downtown.',
 'lede': 'Cigar-city history, a waterfront Riverwalk and a big theme park.',
 'intro': 'Peter O. Knight Airport (KTPF) is a small untowered field about 3 miles south of downtown Tampa per AirNav, with one FBO. Its runways are '
          'short, so check performance; Tampa Executive (KVDF) has a 5,000-foot runway and Tampa International (KTPA) has full airline-class '
          'services. The time shown is a great-circle estimate at 147 knots, about 391 nm.',
 'pills': ['Dining', 'History', 'Family'],
 'flight': {'title': 'A short, close-in runway.',
            'intro': 'KTPF has runways 4/22 (3,583 x 100 ft) and 18/36 (2,687 x 75 ft) at about 7 ft elevation. It is untowered: CTAF/UNICOM is '
                     '122.725 and AWOS-3PT is 118.925. Atlas Aviation (813-251-1752) is the listed FBO, and AirNav lists attendance 0700-1900. The '
                     'airport sits under Tampa Class B airspace; Tampa Approach is 120.475. If you want a longer runway, Tampa Executive (KVDF, '
                     '5,000 ft) and Tampa International (KTPA, 11,002 ft) are both within about 10 nm. We did not verify fees, crew cars or hours: '
                     'call ahead.',
            'fbo': ['Atlas Aviation', 'Listed on AirNav', '813-251-1752', 'https://www.airnav.com/airport/KTPF'],
            'notes': ['Runway 4/22 is 3,583 x 100 ft: check takeoff and landing performance, especially in summer heat.',
                      'AirNav lists attendance 0700-1900: confirm hours before a late arrival.',
                      'The airport sits under Tampa Class B airspace; brief the arrival and the TPA approach.',
                      'KVDF (5,000 ft) and KTPA (11,002 ft) are the longer-runway alternatives.'],
            'around_title': 'Car or rideshare.',
            'around': 'Davis Islands is close to downtown Tampa, and rideshares and taxis serve the area. For Busch Gardens and the Ybor City side '
                      'you will want a car or a rideshare. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay downtown and in Ybor City.',
          'intro': 'Water Street and the Channel District put you on the Riverwalk; Ybor City is the historic cigar district. Ratings and addresses '
                   'are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'JW Marriott Tampa Water Street',
                     '510 Water St, Tampa. Google lists it at 4.6 stars from about 1,678 reviews. 813-221-4950.',
                     'https://www.marriott.com/en-us/hotels/tpajd-jw-marriott-tampa-water-street/overview/'),
                    ('Downtown · 4.6 stars',
                     'ROOST Tampa',
                     '1050 Water St, Tampa. Google lists it at 4.6 stars from about 395 reviews. 813-945-4890.',
                     'https://www.myroost.com/hotel/tampa-florida'),
                    ('Downtown · 4.6 stars',
                     'Mint House Tampa Downtown by Kasa',
                     '801 E Whiting St, Tampa. Google lists it at 4.6 stars from about 185 reviews. 813-579-6852.',
                     'https://kasa.com/properties/mint-house-tampa-downtown-by-kasa'),
                    ('Ybor City · 4.5 stars',
                     'Hotel Haya',
                     '1412 E 7th Ave, Tampa. Google lists it at 4.5 stars from about 1,348 reviews. 813-462-9515.',
                     'https://hotelhaya.com/')]},
 'eat': {'title': 'Ybor City classics and South Tampa.',
         'intro': 'Restaurants with the best Google ratings in Ybor City, Hyde Park and the downtown waterfront. These have the best Google ratings '
                  'among restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Ybor City · 4.9 stars',
                    'Rosenheim Restaurant',
                    '2001 N 22nd St, Tampa. Google lists it at 4.9 stars from about 3,648 reviews. 813-442-8442.',
                    'https://rosenheimrestaurant.com/'),
                   ('South Tampa · 4.9 stars',
                    'Bulla Gastrobar Tampa',
                    '930 S Howard Ave, Tampa. Google lists it at 4.9 stars from about 21,324 reviews. 813-773-8626.',
                    'https://bullagastrobar.com/locations/tampa'),
                   ('Riverfront · 4.7 stars',
                    'Armature Works',
                    '1910 N Ola Ave, Tampa. Google lists it at 4.7 stars from about 16,387 reviews. 813-250-3725.',
                    'https://armatureworks.com/'),
                   ('Ybor City · 4.6 stars',
                    'Columbia Restaurant',
                    '2117 E 7th Ave, Tampa. Google lists it at 4.6 stars from about 22,848 reviews. 813-248-4961.',
                    'https://www.columbiarestaurant.com/ybor-city-tampa')]},
 'explore': {'title': 'The Riverwalk, the aquarium and a theme park.',
             'intro': 'We did not verify hours, tickets or seasonal schedules, so check before you go.',
             'items': [('Busch Gardens Tampa Bay',
                        '10165 McKinley Dr; Google lists it at 4.4 stars from about 99,565 reviews.',
                        'https://buschgardens.com/tampa',
                        'Busch Gardens'),
                       ('Tampa Riverwalk',
                        'Along the Hillsborough River downtown; Google lists it at 4.7 stars from about 5,687 reviews.',
                        'http://www.thetampariverwalk.com/',
                        'Tampa Riverwalk'),
                       ('The Florida Aquarium',
                        '701 Channelside Dr; Google lists it at 4.5 stars from about 22,637 reviews.',
                        'https://www.flaquarium.org/',
                        'Florida Aquarium'),
                       ('Henry B. Plant Museum',
                        '401 W Kennedy Blvd; Google lists it at 4.6 stars from about 1,495 reviews.',
                        'http://www.plantmuseum.com/',
                        'Henry B. Plant Museum')]},
 'events': {'url': 'https://www.visittampabay.com/',
            'button': 'See Tampa Bay events',
            'cards': [('Winter and spring', 'Comfortable', 'Dry, mild weather is the popular season on the Gulf Coast (not verified).'),
                      ('Summer', 'Hot and humid', 'Afternoon thunderstorms are common; plan flights for the morning (not verified).'),
                      ('Hurricane season', 'June to November', 'Check the forecast and keep the weekend flexible.')]},
 'itinerary': {'intro': 'A sample Tampa weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Ybor and the river',
                         [('Morning', 'Fly in to KTPF and walk or ride the Riverwalk.'),
                          ('Afternoon', 'The Florida Aquarium or the Plant Museum.'),
                          ('Evening', 'Dinner in Ybor City at Rosenheim or Columbia.')]),
                        ('SUNDAY',
                         'Busch Gardens',
                         [('Morning', 'Busch Gardens, or a slower brunch at Armature Works.'),
                          ('Afternoon', 'Head back to KTPF before you fly home.')])]},
 'know': [('Airport', 'KTPF is untowered with a 3,583-ft runway; KVDF and KTPA are longer.'),
          ('Car', 'Car or rideshare; Busch Gardens is a drive.'),
          ('Other guides', 'See St. Petersburg, Clearwater Beach & Tarpon Springs, Sarasota & Siesta Key and Lakeland.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Ybor City, the Riverwalk and Busch Gardens · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
