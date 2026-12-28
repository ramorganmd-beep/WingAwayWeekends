"""Generate docs/grand-forks/index.html: Grand Forks (KGFK).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); Avflight Grand Forks phone from airport directories (sources also list 701-772-5504); hours conflict across sources so none are stated. Attractions from the Visit Grand Forks site; no hours verified. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, FBO hours, courtesy cars, museum hours, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'grand-forks',
 'name': 'Grand Forks & the Red River Greenway',
 'state': 'North Dakota',
 'number': 417,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KGFK',
 'nm': 1186,
 'flight_time': '~8 hr 4 <small>min</small>',
 'style': 'Car needed',
 'place': 'Grand Forks, North Dakota',
 'description': 'A university city on the Red River with a contemporary art museum, a riverside greenway and a restored downtown hotel, from a '
                'towered airport with a 7,351-ft runway and an Avflight FBO.',
 'lede': 'A Red River college town with art and a greenway.',
 'intro': 'Grand Forks is North Dakota’s third-largest city, on the Red River at the Minnesota line and home to the University of North Dakota. '
          'Grand Forks International (KGFK) is a towered airport with four runways, the longest 7,351 ft, and an Avflight FBO. The town has a '
          'contemporary art museum, a greenway along the river that is used for skiing and sledding in winter, and a downtown hotel in a restored '
          'building.',
 'pills': ['Dining', 'Stays', 'Outdoors'],
 'flight': {'title': 'A towered airport with four runways and an Avflight FBO.',
            'intro': 'KGFK has a control tower; the tower CTAF is 118.4, UNICOM is 122.95 and the ATIS is 119.4. Field elevation is about 845 ft. '
                     'Runway 17R/35L is 7,351 by 150 ft of grooved asphalt with a MALSR on runway 35L; runway 9L/27R is 6,701 ft of grooved '
                     'concrete, and two shorter runways, 17L/35R and 9R/27L, are 3,901 and 3,300 ft. AirNav lists 100LL and Jet A, attendance '
                     'continuous, and major airframe service. The FAA data was effective December 24, 2026.',
            'fbo': ['Avflight Grand Forks', 'Fuel and services, per airport directories', '844-383-5435', 'https://www.airnav.com/airport/KGFK'],
            'notes': ['Sources disagree about FBO hours and after-hours fueling, and one lists a different local number, 701-772-5504. Call ahead.',
                      'AirNav notes heavy student training activity within 15 miles of the airport, so keep a sharp lookout.',
                      'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown and the university are a short drive from the field. Ask Avflight about a courtesy car, or plan on a rental car or a '
                      'ride share.'},
 'stay': {'title': 'A restored downtown hotel and the usual chains.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Downtown · 4.8 stars',
                     'The Olive Ann Hotel, a Tribute Portfolio Hotel',
                     '14 N 4th St, 701-670-1354. Google lists it at 4.8 stars from about 162 reviews.',
                     'https://www.marriott.com/'),
                    ('Holiday Inn Express · 4.5 stars',
                     'Holiday Inn Express & Suites Grand Forks',
                     '4051 32nd Ave S, 701-772-7700. Google lists it at 4.5 stars from about 420 reviews.',
                     None),
                    ('Hampton · 4.4 stars',
                     'Hampton Inn & Suites Grand Forks',
                     '2985 S 42nd St, 701-757-2255. Google lists it at 4.4 stars from about 567 reviews.',
                     None),
                    ('Best Western · 4.4 stars',
                     'Best Western Harvest Inn & Suites',
                     '3350 32nd Ave S, 701-775-5000. Google lists it at 4.4 stars from about 801 reviews.',
                     None)]},
 'eat': {'title': 'Gyros, a beloved cafe and a steakhouse.',
         'intro': 'These have the best Google ratings among Grand Forks restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Gyros · 4.9 stars',
                    'The Shahs Bowl And Gyros',
                    '623 S Washington St, 701-757-0220. Google lists it at 4.9 stars from about 341 reviews.',
                    None),
                   ('Cafe · 4.8 stars',
                    'Darcy’s Cafe',
                    '1015 N Washington St, 701-775-4050. Google lists it at 4.8 stars from about 1,150 reviews.',
                    'https://www.darcyscafend.com/'),
                   ('Mexican · 4.7 stars',
                    'Charras & Tequila',
                    '3915 32nd Ave S, 701-757-3333. Google lists it at 4.7 stars from about 1,220 reviews.',
                    'http://charrasandtequila.com/'),
                   ('Steakhouse · 4.7 stars',
                    'Harry’s Steakhouse',
                    '421 Demers Ave, 701-757-2333. Google lists it at 4.7 stars from about 504 reviews.',
                    'http://www.harryssteakhousend.com/')]},
 'explore': {'title': 'The greenway, the art museum and winter fun.',
             'intro': 'We did not verify hours at any of these, so check before you go.',
             'items': [('Greenway',
                        'Greater Grand Forks’ greenway runs along the Red River, and Visit Grand Forks describes about 20 miles of groomed paths, '
                        'with sledding, skiing and snowshoeing in winter.',
                        'https://www.visitgrandforks.com/',
                        'Visit Grand Forks'),
                       ('North Dakota Museum of Art',
                        'Contemporary art on the University of North Dakota campus, with changing shows; in winter it also hosts a concert series, '
                        'per tourism sources.',
                        'https://www.visitgrandforks.com/',
                        'Visit Grand Forks'),
                       ('Myra Museum',
                        'The Grand Forks County Historical Society’s local-history museum; we did not verify its hours.',
                        'https://www.visitgrandforks.com/',
                        'Visit Grand Forks')]},
 'events': {'url': 'https://www.visitgrandforks.com/',
            'button': 'See Grand Forks events',
            'cards': [('February', 'Greenway Snow Day', 'Listed for February 7 in 2026; check for the 2027 date.'),
                      ('Winter', 'Hockey', 'The university’s hockey season runs through winter; check the schedule.'),
                      ('Summer', 'Greenway season', 'Paths are used for walking and biking in the warm months.')]},
 'itinerary': {'intro': 'A sample Grand Forks weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Art and the river',
                         [('Morning', 'Land at KGFK, fuel at Avflight, pick up a car.'),
                          ('Afternoon', 'The North Dakota Museum of Art, then the Greenway.'),
                          ('Evening', 'Dinner at Harry’s Steakhouse.')]),
                        ('SUNDAY',
                         'A cafe breakfast and home',
                         [('Morning', 'Breakfast at Darcy’s Cafe.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered field', 'Use ATIS 119.4; the tower closes at night, then use CTAF 118.4.'),
          ('Student training', 'Heavy student training activity within 15 miles of the airport.'),
          ('Cold winters', 'Plan for snow and ice; check NOTAMs.'),
          ('Car needed', 'Downtown and campus are a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A Red River college town · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
