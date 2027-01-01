"""Generate docs/sault-ste-marie-on/index.html: Sault Ste. Marie, Ontario (CYAM). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'sault-ste-marie-on',
 'name': 'Sault Ste. Marie, Ontario',
 'state': 'Ontario',
 'number': 506,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': 'CYAM',
 'nm': 810,
 'flight_time': '~5 hr 31 <small>min</small>',
 'style': 'Car or taxi needed',
 'place': 'Sault Ste. Marie, Ontario',
 'description': 'The Canadian Soo: a St. Marys River boardwalk, the Agawa Canyon tour train, lock boat tours and good restaurants, from an airport '
                'listed as an airport of entry.',
 'lede': 'The Canadian side of the Soo, with a river boardwalk and a train into Agawa Canyon.',
 'intro': 'Sault Ste. Marie, Ontario, sits across the St. Marys River from Sault Ste. Marie, Michigan, and the two cities share the Soo Locks story. '
          'On the Canadian side there is a river boardwalk, lock boat tours, the Ermatinger Clergue National Historic Site and the Agawa Canyon tour '
          'train. The airport (CYAM) is about eight miles from the city and is listed by directories as a Canadian airport of entry, so you can '
          'clear customs here; confirm CBSA hours and the call-out before you go. Our Michigan guide covers the locks themselves.',
 'pills': ['Scenic views', 'History', 'Dining'],
 'flight': {'title': 'An airport of entry with two FBOs.',
            'intro': 'Sault Ste. Marie Airport (CYAM) has no tower and two runways listed at 6,000 x 200 ft (AirNav, estimated data; confirm in the '
                     'Canada Flight Supplement). Directories list two FBOs, Executive Aviation and JD Aero (Avjet), with fuel; fuel reporting '
                     'differs between directories, so call ahead. Most directories list CYAM as a Canadian airport of entry with CBSA service on a '
                     'call-out basis; one directory says it has no customs, so confirm with CBSA before you go. We did not verify fuel prices, fees '
                     'or phone numbers.',
            'fbo': ['Executive Aviation and JD Aero (Avjet)',
                    'Listed as the FBOs; phones not verified',
                    'Call ahead',
                    'https://acukwik.com/Airport-Info/CYAM'],
            'notes': ['Customs is listed on a call-out basis: arrange it with CBSA before you land.',
                      'Fuel reporting differs between directories: call the FBOs for fuel and hours.',
                      'No tower: use the published frequency and the Canada Flight Supplement for procedures.'],
            'around_title': 'You will want a car or a taxi.',
            'around': 'AirNav puts the airport about eight miles west-southwest of the city. We did not verify a crew car or rental desk; ask the '
                      'FBO, or arrange a rental car or taxi ahead.'},
 'stay': {'title': 'Where to stay in Sault Ste. Marie.',
          'intro': 'Most hotels are along Great Northern Road. Ratings and addresses are from Google listings in December 2026; confirm rates and '
                   'availability.',
          'cards': [('Our pick · 4.5 stars',
                     'Microtel Inn & Suites by Wyndham Sault Ste. Marie',
                     '724 Great Northern Rd. Google lists it at 4.5 stars from about 853 reviews. 705-910-0180.',
                     'https://www.wyndhamhotels.com/microtel/sault-sainte-marie-ontario/microtel-inn-suites-sault-ste-marie/overview'),
                    ('Motel · 4.5 stars',
                     'Ambassador Motel',
                     '1275 Great Northern Rd. Google lists it at 4.5 stars from about 360 reviews. 705-759-6199.',
                     'https://www.ambassadormotel.com/'),
                    ('Hotel · 4.4 stars',
                     'Fairfield by Marriott Inn & Suites Sault Ste. Marie',
                     '633 Great Northern Rd. Google lists it at 4.4 stars from about 617 reviews. 705-253-7378.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.4 stars',
                     'Quattro Hotel & Conference Centre',
                     '229 Great Northern Rd. Google lists it at 4.4 stars from about 1,680 reviews. 705-942-2500.',
                     'https://www.choicehotels.com/')]},
 'eat': {'title': 'Italian, tacos and a whisky bar.',
         'intro': 'These have the best Google ratings among Sault Ste. Marie restaurants with a good number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'Around the Corner Cantina',
                    '2200 Queen St E. Google lists it at 4.9 stars from about 118 reviews. 705-702-0160.',
                    'https://aroundthecornercantina.ca/'),
                   ('Restaurant · 4.8 stars',
                    'Blaster Power House',
                    '345 Queen St E. Google lists it at 4.8 stars from about 140 reviews. 705-450-0095.',
                    'https://www.blasterpowerhouse.com/'),
                   ('Italian · 4.8 stars',
                    'Arturo Ristorante',
                    '515 Queen St E. Google lists it at 4.8 stars from about 352 reviews. 705-253-0002.',
                    'http://arturoristorante.com/'),
                   ('Pub · 4.7 stars',
                    'The Whisky Barrel',
                    '113 Gore St. Google lists it at 4.7 stars from about 748 reviews. 705-450-6518.',
                    'https://www.thewhiskybarrel.ca/')]},
 'explore': {'title': 'A river, a train and a lock tour.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Agawa Canyon Tour Train',
                        'A day train into Agawa Canyon from the city; check the operating season and tickets. Google lists it at 4.2 stars from '
                        'about 1,308 reviews.',
                        'https://agawatrain.com/',
                        'Agawa Canyon Tour Train'),
                       ('Boardwalk on the St. Marys River',
                        'A waterfront boardwalk with views of the rapids and the International Bridge; Google lists the Sault Ste. Marie Boardwalk '
                        'at 4.6 stars from about 404 reviews.',
                        'https://www.google.com/maps/search/?api=1&query=Sault%20Ste.%20Marie%20Boardwalk%20Ontario',
                        'Map'),
                       ('Miss Marie Sault Lock Tours',
                        'Boat tours through the locks from the Roberta Bondar waterfront; Google lists it at 4.9 stars from about 170 reviews. Check '
                        'the season.',
                        'https://saultlocktours.ca/',
                        'Miss Marie Sault Lock Tours'),
                       ('Ermatinger Clergue National Historic Site',
                        'A historic site on Bay Street; Google lists it at 4.5 stars from about 141 reviews. Check hours.',
                        'http://www.ecnhs.com/',
                        'Ermatinger Clergue site')]},
 'events': {'url': 'https://agawatrain.com/',
            'button': 'See the Agawa Canyon train',
            'cards': [('Fall', 'Color season', 'The Agawa Canyon train is popular for fall color; confirm dates and book early.'),
                      ('Summer', 'Lock tours', 'Boat tours run in the shipping season; confirm dates.'),
                      ('Winter', 'Quiet season', 'Many attractions are closed or have shorter hours; check before you go.')]},
 'itinerary': {'intro': 'A sample Soo weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'River and downtown',
                         [('Morning', 'Fly in, clear customs and take a taxi or rental car to the city.'),
                          ('Afternoon', 'Walk the boardwalk and take a lock boat tour.'),
                          ('Evening', 'Dinner at Arturo Ristorante or The Whisky Barrel.')]),
                        ('SUNDAY',
                         'The canyon or home',
                         [('Morning', 'Breakfast, then the Agawa Canyon train if it is running.'),
                          ('Afternoon', 'Return to the airport and fly home. Plan your U.S. customs stop first.')])]},
 'know': [('Customs', 'Listed as an airport of entry; confirm CBSA call-out.'),
          ('Passports', 'Everyone aboard needs one.'),
          ('Car', 'Airport is about 8 miles from the city.'),
          ('Michigan side', 'See our Sault Ste. Marie & the Soo Locks guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Boardwalk, river and a canyon train · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
