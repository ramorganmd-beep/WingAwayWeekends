"""Generate docs/urbana-oh/index.html: Urbana & the Champaign Aviation Museum (I74). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'urbana-oh',
 'name': 'Urbana & the Champaign Aviation Museum',
 'state': 'Ohio',
 'number': 505,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': 'I74',
 'nm': 451,
 'flight_time': '~3 hr 4 <small>min</small>',
 'style': 'Car helpful',
 'place': 'Urbana, Ohio',
 'description': 'A B-17 restoration at the airport itself: the Champaign Aviation Museum on Grimes Field, the Airport Cafe, a historic Monument '
                'Square and Ohio Caverns nearby.',
 'lede': 'A B-17 restoration, a cafe and a courthouse square, all within a mile.',
 'intro': 'Grimes Field (I74) is a city-owned airport one mile north of Urbana, Ohio, and the Champaign Aviation Museum is right on it: free to '
          'visit, with a B-17G under restoration and other warbirds. The Airport Cafe is on the airport road, and Monument Square in downtown Urbana '
          'has well-rated restaurants. Ohio Caverns and Cedar Bog are a drive away. There are only two hotels in town, so book early for a weekend.',
 'pills': ['Aviation museums', 'History', 'Dining'],
 'flight': {'title': 'A 4,400-ft runway, with fuel around the clock.',
            'intro': 'I74 has no tower; CTAF/UNICOM is 122.7 and AWOS-3 is 118.325 (937-484-5863). Runway 2/20 is 4,400 x 100 ft, asphalt, in fair '
                     'condition, with PAPIs and medium-intensity lights. Runway 1/19 is 3,000 x 100 ft of turf. Fuel is 100LL and Jet A+, '
                     'self-service by credit card 24 hours a day, per AirNav. Columbus Approach is 134.45. The city of Urbana owns the airport. '
                     'AirNav lists a landing fee for aircraft of 6,000 lb or more, waived with a minimum fuel purchase. We did not verify fuel '
                     'prices.',
            'fbo': ['City of Urbana (airport owner)',
                    'Self-service fuel; no FBO is listed on AirNav',
                    '937-652-4304',
                    'https://www.airnav.com/airport/I74'],
            'notes': ['AirNav warns of birds and deer on and near the field, and a 125-ft water tower one nautical mile south.',
                      'Runway 2/20 is 4,400 ft; check your performance in summer.',
                      'Attendance is listed as Monday to Friday, irregular; call ahead for anything beyond self-service fuel.'],
            'around_title': 'The museum is on the airport.',
            'around': 'The Champaign Aviation Museum and the Airport Cafe are on the airport road, so you can walk or take a short ride. Downtown '
                      'Urbana is about a mile south. We did not verify a courtesy car or rental; ask the city, or plan on a ride.'},
 'stay': {'title': 'Where to stay in Urbana.',
          'intro': 'There are only two hotels in town. Ratings and addresses are from Google listings in December 2026; confirm rates and '
                   'availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Scioto Inn',
                     '205 Scioto St, Urbana. Google lists it at 4.8 stars from about 118 reviews. 937-897-9383.',
                     'http://sciotoinn.com/'),
                    ('Hotel · 4.4 stars',
                     'Cobblestone Hotel & Suites - Urbana',
                     '170 OH-55, Urbana. Google lists it at 4.4 stars from about 285 reviews. 937-652-7828.',
                     'https://www.staycobblestone.com/oh/urbana/')]},
 'eat': {'title': 'A cafe on the airport and a courthouse square downtown.',
         'intro': 'These have the best Google ratings among Urbana restaurants with a good number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.7 stars',
                    'Cafe Paradiso',
                    '13 Monument Sq. Google lists it at 4.7 stars from about 880 reviews. 937-653-8040.',
                    'https://www.cafeparadisourbana.com/'),
                   ('Burgers · 4.7 stars',
                    'Crabill’s Hamburger Shoppe',
                    '727 Miami St. Google lists it at 4.7 stars from about 1,520 reviews. 937-653-5133.',
                    'http://crabillburgers.com/'),
                   ('Restaurant · 4.6 stars',
                    'The Farmer’s Daughter',
                    '904 Miami St. Google lists it at 4.6 stars from about 1,999 reviews. 937-653-3276.',
                    'http://thefarmersdaughterllc.com/'),
                   ('Airport cafe · 4.5 stars',
                    'Airport Cafe',
                    '1636 N Main St, on the airport road. Google lists it at 4.5 stars from about 1,071 reviews. 937-652-2010.',
                    None)]},
 'explore': {'title': 'Warbirds, caves and a nature preserve.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Champaign Aviation Museum',
                        'On Grimes Field. Free admission, Tuesday to Saturday 10 am to 4 pm per its website; closed for the New Year holiday. A '
                        'B-17G, Champaign Lady, is under restoration, and the museum also shows other warbirds. Google lists it at 4.9 stars from '
                        'about 401 reviews.',
                        'https://www.champaignaviationmuseum.org/',
                        'Champaign Aviation Museum'),
                       ('Ohio Caverns',
                        'Cave tours in West Liberty, about 15 minutes (10 to 11 miles) by car from the airport per Google Maps; Google lists it at 4.8 stars from about 5,073 reviews.',
                        'https://www.ohiocaverns.com/',
                        'Ohio Caverns'),
                       ('Cedar Bog Nature Preserve',
                        'A nature preserve near Urbana; Google lists it at 4.7 stars from about 366 reviews. Check access and boardwalk rules.',
                        'http://cedarbognp.org/',
                        'Cedar Bog'),
                       ('The Gloria Theatre',
                        'A theatre on South Main Street in downtown Urbana; Google lists it at 4.7 stars from about 364 reviews. Check the schedule.',
                        'http://www.gloriatheatre.org/',
                        'The Gloria Theatre')]},
 'events': {'url': 'https://www.champaignaviationmuseum.org/',
            'button': 'See the museum’s events',
            'cards': [('Spring', 'Museum gala', 'The museum’s website lists a spring gala; confirm the date and tickets.'),
                      ('Summer', 'Fly-in season', 'Ohio fly-ins are busiest late summer; check the museum calendar.'),
                      ('Winter', 'Holiday hours', 'The museum closes for some holidays; check before you go.')]},
 'itinerary': {'intro': 'A sample Urbana weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Warbirds and downtown',
                         [('Morning', 'Fly in, self-fuel and walk to the Champaign Aviation Museum when it opens.'),
                          ('Afternoon', 'Lunch at the Airport Cafe, then Ohio Caverns.'),
                          ('Evening', 'Dinner at Cafe Paradiso on Monument Square.')]),
                        ('SUNDAY',
                         'Brunch and home',
                         [('Morning', 'Breakfast downtown or burgers at Crabill’s.'),
                          ('Afternoon', 'Fuel up and fly home. The museum is closed Sundays.')])]},
 'know': [('Fuel', 'Self-service 100LL and Jet A+, 24 hours, by credit card.'),
          ('No tower', 'Use CTAF 122.7.'),
          ('Museum', 'Free; open Tuesday to Saturday 10 am to 4 pm.'),
          ('Rooms', 'Only two hotels in town; book early.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A B-17 restoration at the airport · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
