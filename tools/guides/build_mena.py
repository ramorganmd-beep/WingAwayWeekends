"""Generate docs/mena/index.html: Mena & the Ouachita Mountains (KMEZ).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from AirNav and AOPA.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'mena',
 'name': 'Mena & the Ouachita Mountains',
 'state': 'Arkansas',
 'number': 464,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMEZ',
 'nm': 760,
 'flight_time': '~5 hr 10 <small>min</small>',
 'style': 'Car needed',
 'place': 'Mena, Arkansas',
 'description': 'A small mountain town on the Talimena Scenic Drive, with a state park lodge and Ouachita National Forest trails, from a 5,485-ft '
                'runway.',
 'lede': 'A mountain town on a scenic drive.',
 'intro': 'Mena is a small town in the Ouachita Mountains of western Arkansas, near Queen Wilhelmina State Park and the Talimena Scenic Drive, a '
          'ridge-top road through the Ouachita National Forest. Mena Intermountain Municipal (KMEZ) is a non-towered field about two miles southeast '
          'of town with two paved runways and Mena Air Center as the FBO.',
 'pills': ['Outdoors', 'Scenic views', 'Hiking'],
 'flight': {'title': 'A 5,485-ft runway with mountains north and south of the field.',
            'intro': 'KMEZ has no control tower; the CTAF and UNICOM are 122.8, with an AWOS-3 on 118.025. Field elevation is about 1,080 ft. Runway '
                     '9/27 is 5,485 by 100 ft and 17/35 is 5,001 by 75 ft, both asphalt, with PAPIs. AirNav lists 100LL and Jet A, major airframe '
                     'service and attendance from dawn to dusk. AirNav notes a 1,675-ft mountain about 13,000 ft west of the runway threshold, '
                     'mountains north and south-southwest of the airport, and migratory birds and deer. The FAA data was effective December 24, '
                     '2026.',
            'fbo': ['Mena Air Center', '269 Polk 52, per AirNav and AOPA', '479-394-5800', 'https://www.airnav.com/airport/KMEZ/MENA_AIR_CENTER'],
            'notes': ['AirNav notes a 1,675-ft mountain about 13,000 ft west of the runway threshold, and mountains north and south-southwest of the '
                      'airport; plan arrivals and departures with terrain in mind.',
                      'Migratory birds and deer are noted on and near the airport.',
                      'Fuel brands differ by source; call about fuel, prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Town is a short drive from the field. We did not confirm a courtesy car, so plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Mena.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Cabins · 5.0 stars',
                     'Bethesda Lake Resort & Cabins',
                     '989 Polk County Rd 42, 479-216-7030. Google lists it at 5.0 stars from about 894 reviews.',
                     'https://bethesdalakecabins.com/'),
                    ('State park lodge · 4.8 stars',
                     'Queen Wilhelmina Lodge',
                     'Queen Wilhelmina State Park, 479-394-2863. Google lists it at 4.8 stars from about 553 reviews.',
                     'https://www.arkansasstateparks.com/'),
                    ('Resort · 4.6 stars',
                     'Mena Mountain Resort',
                     '2817 US-71, 479-394-3110. Google lists it at 4.6 stars from about 218 reviews.',
                     'http://menamountainresort.com/'),
                    ('Motel · 4.2 stars',
                     'Sun Country Inn',
                     '1309 N US 71, 479-394-7477. Google lists it at 4.2 stars from about 470 reviews.',
                     'https://www.suncountryinn.com/')]},
 'eat': {'title': 'A gallery cafe, a drive-in and mountain-town dining.',
         'intro': 'These have the best Google ratings among Mena restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Cafe · 4.8 stars',
                    'American Artisans Eatery & Gallery',
                    '615 Mena St, 479-394-1112. Google lists it at 4.8 stars from about 220 reviews.',
                    None),
                   ('Restaurant · 4.7 stars',
                    'The Ouachitas',
                    '821 Mena St, 479-234-7305. Google lists it at 4.7 stars from about 526 reviews.',
                    'http://theouachitas.com/'),
                   ('Drive-in · 4.6 stars',
                    'Myers Cruizzers Drive-In',
                    '409 US-71, 479-394-5550. Google lists it at 4.6 stars from about 1,080 reviews.',
                    None),
                   ('Cafe · 4.5 stars', 'Skyline Cafe', '618 Mena St, 479-394-5152. Google lists it at 4.5 stars from about 1,130 reviews.', None)]},
 'explore': {'title': 'A mountain drive, a state park and a national forest.',
             'intro': 'We did not verify hours, lodge availability or road conditions, so check before you go.',
             'items': [('Queen Wilhelmina State Park',
                        'A mountaintop state park with a lodge and views; check the Arkansas State Parks site.',
                        'https://www.arkansasstateparks.com/',
                        'Arkansas State Parks'),
                       ('Talimena Scenic Drive',
                        'A scenic ridge road through the Ouachita National Forest; check road conditions.',
                        'https://www.fs.usda.gov/',
                        'USDA Forest Service'),
                       ('Ouachita National Forest',
                        'Trails and camping in the mountains around town; check conditions.',
                        'https://www.fs.usda.gov/',
                        'USDA Forest Service')]},
 'events': {'url': 'https://www.arkansasstateparks.com/',
            'button': 'See Arkansas State Parks',
            'cards': [('Fall', 'Color', 'Fall color along the ridge is the main draw.'),
                      ('Spring', 'Wildflowers and mild weather', 'Spring is mild and green.'),
                      ('Summer', 'Hot and humid', 'Summer is hot; storms are common.')]},
 'itinerary': {'intro': 'A sample Mena weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The mountain',
                         [('Morning', 'Land at KMEZ, fuel up, pick up a car.'),
                          ('Afternoon', 'Queen Wilhelmina State Park.'),
                          ('Evening', 'Dinner in town.')]),
                        ('SUNDAY', 'The drive and home', [('Morning', 'The Talimena Scenic Drive.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.8; check NOTAMs.'),
          ('Terrain', 'Mountains north and south-southwest of the airport and a 1,675-ft mountain west of the runway.'),
          ('Wildlife', 'Deer and migratory birds are noted on the field.'),
          ('Car needed', 'The sights are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A mountain town on a scenic drive · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
