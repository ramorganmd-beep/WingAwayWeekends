"""Generate docs/morristown/index.html: Morristown & Washington’s Headquarters (KMMU).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories; park details from the National Park Service.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'morristown',
 'name': 'Morristown & Washington’s Headquarters',
 'state': 'New Jersey',
 'number': 420,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KMMU',
 'nm': 479,
 'flight_time': '~3 hr 15 <small>min</small>',
 'style': 'Car needed',
 'place': 'Morristown, New Jersey',
 'description': 'A Revolutionary War winter encampment park and a lively downtown, from a towered airport with two FBOs and a 5,998-ft runway.',
 'lede': 'Where Washington wintered, and a good dinner.',
 'intro': 'Morristown is a northern New Jersey town known for Morristown National Historical Park, where Washington’s army spent two winters. '
          'Morristown Municipal (KMMU) is a towered airport with a 5,998-ft runway and two FBOs, Signature and Atlantic Aviation. Downtown has a '
          'strong set of restaurants within a short walk of the green.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A towered field with a 5,998-ft runway and two FBOs.',
            'intro': 'KMMU has a control tower; the CTAF is 118.1 and the ATIS is 124.25. Field elevation is about 187 ft. Runway 5/23 is 5,998 by '
                     '150 ft of grooved asphalt with a MALSR on runway 23, and runway 13/31 is 3,997 by 150 ft. AirNav lists 100LL and Jet A, '
                     'attendance 0645 to 2230 and no airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Signature Aviation and Atlantic Aviation',
                    'Two FBOs on the field; Signature is listed at 1 Airport Road and Atlantic at 50 Airport Road',
                    '973-292-1300 (Signature) · 973-401-1900 (Atlantic)',
                    'https://www.airnav.com/airport/KMMU'],
            'notes': ['AirNav notes birds and deer on and near the airport, and quiet-operations procedures with a preferred Route 80 visual '
                      'approach to runway 23.',
                      'When the tower is closed, all aircraft and vehicles must state their intentions on the CTAF before using any runway.',
                      'Call the FBOs about fuel prices, ramp fees, hours and courtesy cars; the listed prices vary by source and we did not verify '
                      'them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Morristown is a short drive from the field. Ask either FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Morristown.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Hotel · 4.5 stars',
                     'Best Western Plus Morristown Inn',
                     '270 South St, Morristown, 973-540-1700. Google lists it at 4.5 stars from about 645 reviews.',
                     None),
                    ('Inn · 4.5 stars',
                     'Olde Mill Inn',
                     '225 US-202, Basking Ridge, 908-221-1100. Google lists it at 4.5 stars from about 1,560 reviews.',
                     'http://www.oldemillinn.com/'),
                    ('Downtown · 4.4 stars',
                     'The Madison Hotel',
                     '1 Convent Rd, Morristown, 973-285-1800. Google lists it at 4.4 stars from about 2,450 reviews.',
                     'https://www.themadisonhotel.com/'),
                    ('Hotel · 4.6 stars',
                     'Archer Hotel Florham Park',
                     '130 Park Ave, Florham Park, 862-286-7000. Google lists it at 4.6 stars from about 796 reviews.',
                     'https://archerhotel.com/florham-park')]},
 'eat': {'title': 'Greek, Italian and Mediterranean.',
         'intro': 'These have the best Google ratings among Morristown restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Greek · 4.9 stars',
                    'The Address Greek & Mediterranean',
                    '20 South St, 973-400-0200. Google lists it at 4.9 stars from about 1,790 reviews.',
                    'http://www.theaddressnj.com/'),
                   ('Italian · 4.8 stars',
                    'Enzo Restaurant + Pizzeria',
                    '5 Elm St, 973-993-6363. Google lists it at 4.8 stars from about 1,155 reviews.',
                    'http://eatatenzos.com/'),
                   ('Greek · 4.8 stars',
                    'Azure The Greek Mediterranean',
                    '3 Pine St, 973-998-9555. Google lists it at 4.8 stars from about 427 reviews.',
                    'https://www.azurethegreek.com/'),
                   ('Steakhouse · 4.6 stars',
                    'Masseria Italian Steakhouse',
                    '28 Headquarters Plaza Mall, 973-287-5007. Google lists it at 4.6 stars from about 699 reviews.',
                    'https://masseriamorristown.com/')]},
 'explore': {'title': 'Washington’s winter camp.',
             'intro': 'Hours change by season and the park has closure days, so check before you go.',
             'items': [('Morristown National Historical Park',
                        'Preserves the Ford Mansion, where Washington had his headquarters, and the Jockey Hollow encampment area. The park lists '
                        '973-539-2016; tour times and hours vary, and the park is closed on Thanksgiving, December 25 and January 1. Check its page '
                        'for current hours.',
                        'https://www.nps.gov/morr/',
                        'National Park Service'),
                       ('Downtown Morristown',
                        'The green and the streets around it hold most of the restaurants; we did not verify other attractions or hours.',
                        'https://www.morristownchamber.org/',
                        'Morristown'),
                       ('Nearby gardens and museums',
                        'The area has historic houses and an arboretum; we did not verify them, so ask locally.',
                        'https://www.nps.gov/morr/',
                        'National Park Service')]},
 'events': {'url': 'https://www.nps.gov/morr/',
            'button': 'See park information',
            'cards': [('Winter', 'Quiet season', 'Winter is quiet at the park; check hours and tour times.'),
                      ('Summer', 'Park programs', 'Ranger programs are more frequent in warm months; confirm.'),
                      ('Fall', 'Foliage', 'Fall color is the busy season; book rooms early.')]},
 'itinerary': {'intro': 'A sample Morristown weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'History and dinner',
                         [('Morning', 'Land at KMMU, fuel up, pick up a car.'),
                          ('Afternoon', 'The Ford Mansion and Jockey Hollow, as hours allow.'),
                          ('Evening', 'Dinner at The Address or Azure.')]),
                        ('SUNDAY',
                         'Downtown and home',
                         [('Morning', 'Breakfast and a walk around the green.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 124.25; when the tower is closed, use CTAF 118.1.'),
          ('Quiet operations', 'Follow noise-abatement procedures.'),
          ('Birds and deer', 'Birds and deer are on and near the airport.'),
          ('Car needed', 'The park and downtown are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Where Washington wintered, and a good dinner · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
