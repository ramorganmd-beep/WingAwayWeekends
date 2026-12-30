"""Generate docs/yarmouth/index.html: Yarmouth & Cape Forchu (CYQI).

Facts checked Dec 29, 2026 from: AirNav (FAA-derived), airport directories (airport) and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'yarmouth',
 'name': 'Yarmouth & Cape Forchu',
 'state': 'Nova Scotia',
 'number': 480,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQI',
 'nm': 854,
 'flight_time': '~5 hr 49 <small>min</small>',
 'style': 'Car needed',
 'place': 'Yarmouth, Nova Scotia',
 'description': 'A harbour town at the southwest tip of Nova Scotia: the Cape Forchu lighthouse, the county museum and Main Street cafés, reached '
                'from Yarmouth International with two long runways.',
 'lede': 'A harbour town at the end of the province.',
 'intro': 'Yarmouth sits at the southwest tip of Nova Scotia, the closest Nova Scotia town to Maine across the Gulf. It has a working harbour, a '
          'county museum, the Cape Forchu lighthouse and a small Main Street of cafés. Yarmouth’s airport (CYQI) has two long asphalt runways. '
          'Canada is an international flight, so read the border box first, and note that sources disagree on the airport’s status.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'Two long runways at the end of the province.',
            'intro': 'CYQI is at about 141 ft, with runway 06/24 at 6,000 x 150 ft and runway 15/33 at 5,000 x 150 ft, both asphalt, and no control '
                     'tower. Directories list Irving fuel with 100LL and Jet A-1. The Yarmouth Airport Commission runs it. AirNav’s FAA-derived '
                     'record lists the field as private use, permission required, which conflicts with other directories and looks like a data '
                     'error, so ask the airport before you plan to land. Confirm runway data, frequencies and hours in the Canada Flight Supplement '
                     'and NOTAMs; FAA data for Canadian fields is likely not complete or correct. We did not verify fuel prices.',
            'fbo': ['Yarmouth International Airport',
                    'Yarmouth Airport Commission · we did not verify a phone number',
                    '',
                    'https://townofyarmouth.ca/yarmouth-international-airport.html'],
            'notes': ['Two directories list CYQI as an airport of entry with customs on site, but AirNav’s FAA record says private use, permission '
                      'required. Confirm both with the airport and CBSA before you plan to clear customs here.',
                      'No tower; coastal fog is common, so plan an alternate.',
                      'We did not verify fuel prices, parking or fees; ask ahead.'],
            'around_title': 'You will want a car.',
            'around': 'The town is a short drive from the airport. We did not find a rental desk or taxi we could confirm at the airport; arrange a '
                      'ride or a car ahead.'},
 'stay': {'title': 'Where to stay near Yarmouth.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.5 stars',
                     'Tru by Hilton Yarmouth',
                     'Google lists it at 4.5 stars from about 535 reviews. 902-881-8787.',
                     'https://www.hilton.com/'),
                    ('Inn · 4.3 stars', 'New Age Inn', 'Google lists it at 4.3 stars from about 170 reviews. 902-742-7157.', 'https://newageinn.ca/'),
                    ('Hotel · 4.1 stars',
                     'Comfort Inn',
                     'Google lists it at 4.1 stars from about 374 reviews. 902-742-1119.',
                     'https://www.choicehotels.com/'),
                    ('B&B and motel · 4.1 stars',
                     'Lakelawn B&B and Motel',
                     'Google lists it at 4.1 stars from about 250 reviews. 902-742-3588.',
                     'https://lakelawnmotel.com/')]},
 'eat': {'title': 'Small cafés and family restaurants on Main Street.',
         'intro': 'These have the best Google ratings among Yarmouth restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 5.0 stars',
                    'Yoon’s Kitchen',
                    'Google lists it at 5.0 stars from about 160 reviews. 902-742-3000.',
                    'http://www.yoonskitchen.ca/'),
                   ('Café · 4.9 stars',
                    'Café Caye Mangé',
                    'Google lists it at 4.9 stars from about 247 reviews. 902-881-2197.',
                    'https://www.cafecayemange.ca/'),
                   ('Restaurant · 4.6 stars',
                    'Honey Bees Restaurant',
                    'Google lists it at 4.6 stars from about 506 reviews. 902-748-0900.',
                    'https://www.honeybeesorders.ca/'),
                   ('Café · 4.6 stars',
                    'The Shanty Café',
                    'Google lists it at 4.6 stars from about 395 reviews. 902-742-5918.',
                    'http://www.shantycafe.ca/')]},
 'explore': {'title': 'A lighthouse, a museum and the harbour.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Cape Forchu Lightstation',
                        'A lighthouse on the peninsula south of town; check the season and hours.',
                        'https://www.google.com/maps/search/?api=1&query=Cape%20Forchu%20Lightstation%20Yarmouth',
                        'Map'),
                       ('Yarmouth County Museum & Archives',
                        'The county’s museum on Collins Street.',
                        'https://www.google.com/maps/search/?api=1&query=Yarmouth%20County%20Museum%20Archives',
                        'Map'),
                       ('Main Street and the waterfront',
                        'Shops, cafés and the working harbour.',
                        'https://www.google.com/maps/search/?api=1&query=Main%20Street%20Yarmouth%20Nova%20Scotia',
                        'Map')]},
 'events': {'url': 'https://www.novascotia.com/',
            'button': 'See Nova Scotia tourism',
            'cards': [('Summer', 'Peak season', 'Summer is the busy season; book ahead.'),
                      ('Year-round', 'Fog', 'Coastal fog is common.'),
                      ('Winter', 'Quiet season', 'Winters are quiet and some places close.')]},
 'itinerary': {'intro': 'A sample Yarmouth weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The harbour',
                         [('Morning', 'Fly in and check in.'),
                          ('Afternoon', 'The county museum and Main Street.'),
                          ('Evening', 'Dinner at Yoon’s Kitchen.')]),
                        ('SUNDAY',
                         'The lighthouse and home',
                         [('Morning', 'Cape Forchu Lightstation.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs; status conflicts between sources.'),
          ('Fog', 'Coastal fog is common.'),
          ('No tower', 'Plan an alternate.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A harbour town at the end of the province · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
