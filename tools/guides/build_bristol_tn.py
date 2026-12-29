"""Generate docs/bristol-tn/index.html: Bristol & the Birthplace of Country Music (KTRI).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'bristol-tn',
 'name': 'Bristol & the Birthplace of Country Music',
 'state': 'Tennessee',
 'number': 462,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KTRI',
 'nm': 239,
 'flight_time': '~1 hr 38 <small>min</small>',
 'style': 'Car needed',
 'place': 'Bristol, Tennessee',
 'description': 'A state-line town where country music was first recorded, with a big speedway and a revived State Street, reached through a towered '
                'regional airport with an 8,000-ft runway.',
 'lede': 'A state-line town and the birthplace of country music.',
 'intro': 'Bristol straddles the Tennessee-Virginia line along State Street, and is known as the birthplace of country music, from the 1927 '
          'recording sessions, and for Bristol Motor Speedway. The closest airline-class field is Tri-Cities Airport (KTRI) in Blountville, a '
          'towered regional airport with an 8,000-ft runway and Tri-City Aviation as the FBO. The airport serves Bristol, Kingsport and Johnson '
          'City, so plan a drive from the field to Bristol.',
 'pills': ['History', 'Dining', 'Outdoors'],
 'flight': {'title': 'A towered regional field with an 8,000-ft runway and a full-service FBO.',
            'intro': 'KTRI has a control tower; the ATIS and ASOS are on 118.25 and the CTAF is 119.5. Field elevation is about 1,519 ft. Runway '
                     '5/23 is 8,000 by 150 ft of grooved asphalt and 9/27 is 4,443 by 150 ft; AirNav says runway 9/27 is unavailable when the tower '
                     'is closed. AirNav lists 100LL and Jet A, major airframe service and continuous attendance, and notes birds on and near the '
                     'airport. The FAA data was effective December 24, 2026.',
            'fbo': ['Tri-City Aviation',
                    'Full-service FBO; directories list 423-325-6261',
                    '423-325-6261',
                    'https://www.airnav.com/airport/KTRI/TRI_CITY_AV'],
            'notes': ['Runway 9/27 is not available when the tower is closed; check tower hours in the chart supplement.',
                      'Birds are noted on and near the airport. AirNav also restricts aircraft with wingspans over 79 feet from a portion of the '
                      'taxiway when others use runway 5/23.',
                      'Call about fuel prices, ramp fees and a courtesy car; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Bristol is a drive from the field; we did not verify the distance or drive time. Ask the FBO about a crew car, or plan on a '
                      'rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Bristol.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Historic · 4.8 stars',
                     'The Sessions Hotel, Bristol, a Tribute Portfolio Hotel',
                     '833 State St, Bristol, VA, 276-285-5040. Google lists it at 4.8 stars from about 577 reviews.',
                     'https://www.marriott.com/'),
                    ('Historic · 4.7 stars',
                     'The Bristol Hotel',
                     '115 Country Music Way, Bristol, VA, 276-696-3535. Google lists it at 4.7 stars from about 766 reviews.',
                     'https://www.bristolhotelva.com/'),
                    ('Fairfield · 4.5 stars',
                     'Fairfield by Marriott Inn & Suites Bristol',
                     '3285 W State St, Bristol, TN, 423-574-4500. Google lists it at 4.5 stars from about 914 reviews.',
                     None),
                    ('Tru · 4.5 stars',
                     'Tru by Hilton West Bristol TN',
                     '51 Center Pointe Dr, Bristol, TN, 423-340-3999. Google lists it at 4.5 stars from about 192 reviews.',
                     None)]},
 'eat': {'title': 'Barbecue, bistros and diners along the state line.',
         'intro': 'These have the best Google ratings among Bristol restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Diner · 4.8 stars',
                    'Janie’s Place',
                    '725 Bluff City Hwy, Bristol, TN, 423-764-6632. Google lists it at 4.8 stars from about 974 reviews.',
                    'https://janiesplace.top/'),
                   ('Barbecue · 4.7 stars',
                    'Delta Blues BBQ',
                    '724 State St, Bristol, TN, 423-573-3382. Google lists it at 4.7 stars from about 1,860 reviews.',
                    'https://www.deltablues-bbq.com/'),
                   ('Restaurant · 4.7 stars',
                    'Bristol Gardens and Grill',
                    '285 Vance St, Bristol, VA, 276-644-4244. Google lists it at 4.7 stars from about 501 reviews.',
                    'https://www.bristolgardensandgrill.com/'),
                   ('Bistro · 4.6 stars',
                    'Bistro on 6th',
                    '16 6th St, Bristol, TN, 423-573-4234. Google lists it at 4.6 stars from about 353 reviews.',
                    'http://bistroon6th.com/')]},
 'explore': {'title': 'Country-music history and a speedway.',
             'intro': 'We did not verify hours, race-weekend closures or tour schedules, so check before you go.',
             'items': [('Birthplace of Country Music Museum',
                        'A museum on State Street about the 1927 Bristol recording sessions; check hours.',
                        'https://www.birthplaceofcountrymusic.org/',
                        'Birthplace of Country Music'),
                       ('Bristol Motor Speedway',
                        'The speedway hosts NASCAR race weekends that fill hotels; check the schedule before you pick dates.',
                        'https://www.bristolmotorspeedway.com/',
                        'Bristol Motor Speedway'),
                       ('State Street',
                        'The street runs along the Tennessee-Virginia line, with the Bristol sign and murals; we did not verify individual hours.',
                        'https://www.visitbristol.com/',
                        'Visit Bristol')]},
 'events': {'url': 'https://www.visitbristol.com/',
            'button': 'See Visit Bristol',
            'cards': [('Race weekends', 'Hotels fill up', 'Bristol Motor Speedway race weekends fill hotels and raise prices; check the schedule.'),
                      ('Summer', 'Warm and humid', 'Summer is warm; afternoon storms are common.'),
                      ('Fall', 'Mountain color', 'Fall color in the nearby mountains is a draw.')]},
 'itinerary': {'intro': 'A sample Bristol weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'State Street',
                         [('Morning', 'Land at KTRI, fuel up, pick up a car.'),
                          ('Afternoon', 'The Birthplace of Country Music Museum and State Street.'),
                          ('Evening', 'Dinner at Delta Blues BBQ.')]),
                        ('SUNDAY',
                         'The speedway and home',
                         [('Morning', 'A look at the speedway, event schedule permitting.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'Use CTAF 119.5 when the tower is closed; runway 9/27 is closed then.'),
          ('Race weekends', 'Book early if your dates match a speedway event.'),
          ('Birds', 'Birds are noted on and near the field.'),
          ('Car needed', 'Bristol is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A state-line town and the birthplace of country music · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
