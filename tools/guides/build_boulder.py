"""Generate docs/boulder/index.html: Boulder: Pearl Street, Chautauqua & the Flatirons (KBDU). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'boulder',
 'name': 'Boulder: Pearl Street, Chautauqua & the Flatirons',
 'state': 'Colorado',
 'number': 539,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KBDU',
 'nm': 1314,
 'flight_time': '~8 hr 56 <small>min</small>',
 'style': 'Car needed',
 'place': 'Boulder, Colorado',
 'description': 'Pearl Street Mall, Chautauqua Park and the Flatirons from Boulder Municipal Airport (KBDU), three miles northeast of town.',
 'lede': 'A college town under the Flatirons.',
 'intro': 'Boulder Municipal (KBDU) is an untowered field with a single 4,100-foot asphalt runway at 5,288 feet elevation, three miles northeast of '
          'Boulder, with one FBO. Pearl Street Mall and Chautauqua Park are a short drive. At about 1,314 nm from Myrtle Beach, most piston '
          'airplanes will want a fuel stop. The time shown is a great-circle estimate at 147 knots.',
 'pills': ['Outdoors', 'Dining', 'Shopping'],
 'flight': {'title': 'A short runway at altitude, shared with gliders.',
            'intro': 'KBDU has one runway, 8/26 (4,100 x 75 ft), at about 5,288 ft elevation, with a CTAF of 122.725 and AWOS-3 on 118.825. AirNav '
                     'also lists an adjacent glider area (glider operations 60 feet parallel to the runway, and a turf strip for gliders only), so '
                     'keep a careful lookout. Journeys Aviation (303-449-4210) is the listed FBO. AirNav lists noise abatement procedures in effect. '
                     'With a 4,100-foot runway at this elevation, check density altitude and performance before you go. If that is tight, Rocky '
                     'Mountain Metro (KBJC) has a 9,000-foot runway and a tower. We did not verify fees, crew cars or hours: call ahead.',
            'fbo': ['Journeys Aviation', 'Listed on AirNav', '303-449-4210', 'https://www.airnav.com/airport/KBDU'],
            'notes': ['Runway 8/26 is 4,100 ft at about 5,288 ft elevation: check density altitude and performance.',
                      'AirNav lists glider operations beside the runway; look out for them.',
                      'Noise abatement procedures are in effect; ask the airport.'],
            'around_title': 'Car or rideshare.',
            'around': 'AirNav lists the airport 3 miles northeast of Boulder. Pearl Street Mall and Chautauqua Park are a short drive. We did not '
                      'verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Boulder.',
          'intro': 'Downtown, near the foothills. Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.9 stars',
                     'The Bradley Boulder Inn',
                     '2040 16th St, Boulder. Google lists it at 4.9 stars from about 396 reviews. 303-545-5200.',
                     'https://www.thebradleyboulder.com/'),
                    ('Downtown · 4.8 stars',
                     'Limelight Boulder',
                     '1295 University Ave, Boulder. Google lists it at 4.8 stars from about 546 reviews. 303-547-9266.',
                     'https://www.limelighthotels.com/boulder'),
                    ('Foothills · 4.7 stars',
                     'Colorado Chautauqua',
                     '900 Baseline Rd, Boulder. Google lists it at 4.7 stars from about 442 reviews. 303-442-3282.',
                     'https://www.chautauqua.com/'),
                    ('Hotel & spa · 4.6 stars',
                     'St Julien Hotel & Spa',
                     '900 Walnut St, Boulder. Google lists it at 4.6 stars from about 1,853 reviews. 720-406-9696.',
                     'http://www.stjulien.com/')]},
 'eat': {'title': 'Pearl Street and Walnut.',
         'intro': 'Restaurants with the best Google ratings in Boulder. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Mexican · 4.8 stars',
                    'Cozobi Fonda Fina',
                    '909 Walnut St, Boulder. Google lists it at 4.8 stars from about 512 reviews. 303-953-2196.',
                    'https://cozobifondafina.com/'),
                   ('Pearl Street · 4.7 stars',
                    'Postino Boulder',
                    '1468 Pearl St, Boulder. Google lists it at 4.7 stars from about 1,368 reviews. 303-285-3755.',
                    'https://www.postino.com/locations/postino-boulder'),
                   ('Pearl Street · 4.6 stars',
                    'Gemini',
                    '1115 Pearl St, Boulder. Google lists it at 4.6 stars from about 468 reviews. 303-993-8358.',
                    'https://geminiboulder.com/'),
                   ('Pearl Street · 4.6 stars',
                    'VINCA on Pearl',
                    '1043 Pearl St, Boulder. Google lists it at 4.6 stars from about 208 reviews. 720-476-5942.',
                    'http://boulder.usavinca.com/')]},
 'explore': {'title': 'A pedestrian mall, a park and a tea factory.',
             'intro': 'We did not verify hours, tickets or tour schedules, so check before you go.',
             'items': [('Pearl Street Mall',
                        'A pedestrian shopping and dining street; Google lists it at 4.6 stars from about 10,702 reviews.',
                        'https://bouldercolorado.gov/',
                        'Pearl Street Mall'),
                       ('Chautauqua Park',
                        '900 Baseline Rd, with trails below the Flatirons; Google lists it at 4.8 stars from about 5,555 reviews.',
                        'https://bouldercolorado.gov/locations/chautauqua-park',
                        'Chautauqua Park'),
                       ('Celestial Seasonings',
                        '4600 Sleepytime Dr; Google lists it at 4.7 stars from about 1,517 reviews.',
                        'https://celestialseasonings.com/',
                        'Celestial Seasonings'),
                       ('NSF NCAR Mesa Laboratory',
                        '1850 Table Mesa Dr; Google lists it at 4.8 stars from about 317 reviews.',
                        'https://scied.ucar.edu/visit',
                        'NCAR Mesa Lab')]},
 'events': {'url': 'https://www.bouldercolorado.gov/',
            'button': 'See Boulder events',
            'cards': [('Summer', 'Warm days', 'Afternoon thunderstorms are common; plan flights for the morning (not verified).'),
                      ('Fall', 'Clear and mild', 'Good hiking weather (not verified).'),
                      ('Winter', 'Cold', 'Snow is possible; check forecasts (not verified).')]},
 'itinerary': {'intro': 'A sample Boulder weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Pearl Street',
                         [('Morning', 'Fly in to KBDU and walk Pearl Street Mall.'),
                          ('Afternoon', 'Celestial Seasonings.'),
                          ('Evening', 'Dinner at Cozobi Fonda Fina or Gemini.')]),
                        ('SUNDAY',
                         'The Flatirons',
                         [('Morning', 'Chautauqua Park and a short hike.'),
                          ('Afternoon', 'NCAR Mesa Laboratory, then back to KBDU before you fly home.')])]},
 'know': [('Airport', 'KBDU is untowered with a 4,100-ft runway at altitude, shared with gliders.'),
          ('Altitude', 'Field elevation is about 5,288 ft: check density altitude.'),
          ('Other guides', 'See Denver and Golden & Red Rocks.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Pearl Street and the Flatirons · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
