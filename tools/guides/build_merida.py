"""Generate docs/merida/index.html: Mérida & the Yucatán Heartland (MMMD).

Facts checked Dec 29, 2026 from: airport directories and Universal Aviation pages (FBO and customs), Wikipedia-derived data (airport), AOPA via our Mexico overview (rules). AirNav and FAA data do not cover Mexico.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'merida',
 'name': 'Mérida & the Yucatán Heartland',
 'state': 'Mexico',
 'number': 467,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'MMMD',
 'nm': 954,
 'flight_time': '~6 hr 29 <small>min</small>',
 'style': 'Car needed',
 'place': 'Mérida, Yucatán, Mexico',
 'description': 'A colonial city of mansions, markets and Yucatecan food, a base for Maya ruins and cenotes, in a state reported at the State '
                'Department’s lowest advisory level. International flying, so read the border box first.',
 'lede': 'A colonial city and a base for Maya ruins.',
 'intro': 'Mérida is the colonial capital of Yucatán, a city of restored mansions along Paseo de Montejo, a lively plaza and market, and Yucatecan '
          'food, and a base for Maya ruins such as Uxmal and for cenotes. As reported for the State Department’s May 2026 update, Yucatán was at '
          'Level 1, the lowest level, but check the current advisory. Mérida International (MMMD) is a military-run airport with a general aviation '
          'terminal. Mexico is an international flight, and the rules for private aircraft are in flux, so read the border box and our Mexico '
          'overview before you plan.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A large international airport with a general aviation terminal.',
            'intro': 'MMMD is a towered international airport; Universal Aviation lists ATIS 127.9 and tower 121.2. The FAA does not publish Mexico '
                     'airports, so we had no AirNav data; confirm runways, frequencies, fees and hours in Mexico’s AIP or with your handler. Sources '
                     'disagree on runway length, so we show none; check the AIP. Directories list Avgas and Jet A and a dedicated general aviation '
                     'terminal; we did not verify fuel grades, hours or whether the airport accepts private aircraft for entry. Confirm that with '
                     'your handler before you plan to clear customs here.',
            'fbo': ['Handled through Universal Aviation',
                    'Directories describe a general aviation terminal; we did not verify an FBO or phone numbers',
                    '',
                    'https://www.universalaviation.aero/?p=5879'],
            'notes': ['Mexico rules for private aircraft are changing and applied unevenly from airport to airport; see the border box and use a '
                      'handler if you can.',
                      'We could not confirm customs and entry procedures for private aircraft at MMMD; confirm that it is an airport of entry for '
                      'your flight and what hours apply.',
                      'We did not verify fuel prices, handling and landing fees or parking; budget for them and arrange ahead.'],
            'around_title': 'You will want a car.',
            'around': 'The old center is a short drive from the airport; arrange a transfer or a taxi ahead of time.'},
 'stay': {'title': 'Where to stay near Mérida.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Historic · 4.6 stars',
                     'Fiesta Americana Mérida',
                     'Paseo de Montejo, Av. Colón, 800-504-5000. Google lists it at 4.6 stars from about 9,740 reviews.',
                     None),
                    ('Grand hotel · 4.5 stars',
                     'Gran Hotel de Mérida',
                     'Calle 60 No. 496, 999-923-6963. Google lists it at 4.5 stars from about 837 reviews.',
                     'http://www.granhoteldemerida.com'),
                    ('Holiday Inn · 4.5 stars',
                     'Holiday Inn Mérida',
                     'Av. Colón 498, 999-942-8800. Google lists it at 4.5 stars from about 4,140 reviews.',
                     'https://www.ihg.com/'),
                    ('Hotel · 4.4 stars',
                     'Hotel El Conquistador',
                     'Paseo de Montejo 458, 999-940-6400. Google lists it at 4.4 stars from about 4,580 reviews.',
                     'http://www.elconquistador.com.mx/')]},
 'eat': {'title': 'Yucatecan food in the old center.',
         'intro': 'These have the best Google ratings among Mérida restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Cafe · 4.9 stars',
                    'Marmalade Centro',
                    'Calle 47 entre 56 y 54, 999-912-6319. Google lists it at 4.9 stars from about 3,880 reviews.',
                    None),
                   ('Restaurant · 4.8 stars',
                    'Ariadna Mérida',
                    'Calle 52 No. 450, 999-900-8324. Google lists it at 4.8 stars from about 2,610 reviews.',
                    'http://ariadna.mx/'),
                   ('Restaurant · 4.7 stars',
                    'Hacienda Teya Restaurant',
                    'Calle 60 No. 468, Parque Santa Lucía, 999-368-2726. Google lists it at 4.7 stars from about 3,010 reviews.',
                    'https://haciendateya.com/'),
                   ('Museum restaurant · 4.6 stars',
                    'Museo de la Gastronomía Yucateca',
                    'Calle 62 No. 466, 999-518-1645. Google lists it at 4.6 stars from about 12,800 reviews.',
                    'https://mugy.com.mx/')]},
 'explore': {'title': 'A grand avenue, a plaza and Maya sites nearby.',
             'intro': 'We did not verify hours, tour operators or entry fees, so check before you go.',
             'items': [('Paseo de Montejo',
                        'A wide avenue of old mansions; we did not verify individual hours.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico'),
                       ('Plaza Grande and the cathedral',
                        'The historic center around the main plaza; check opening hours for the cathedral and museums.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico'),
                       ('Uxmal and cenotes',
                        'The Maya site of Uxmal and cenotes are a drive from the city; check hours and entry rules.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico')]},
 'events': {'url': 'https://www.visitmexico.com/',
            'button': 'See Visit Mexico',
            'cards': [('Winter', 'Mild and dry', 'Winter is the pleasant, busy season.'),
                      ('Summer', 'Hot and humid', 'Summer is very hot.'),
                      ('Fall', 'Hurricane season', 'The Atlantic hurricane season runs through November; watch the forecasts.')]},
 'itinerary': {'intro': 'A sample Mérida weekend. Nothing is booked and no hours are confirmed; Mexico flights need lead time.',
               'days': [('SATURDAY',
                         'The old city',
                         [('Morning', 'Arrive, clear customs if applicable and transfer to the hotel.'),
                          ('Afternoon', 'Plaza Grande and Paseo de Montejo.'),
                          ('Evening', 'Dinner at Hacienda Teya.')]),
                        ('SUNDAY',
                         'A Maya site and home',
                         [('Morning', 'Uxmal or a cenote, if time allows.'), ('Afternoon', 'Return, fuel up, file eAPIS and fly home.')])]},
 'know': [('International', 'Plan weeks ahead: documents, insurance and handler arrangements.'),
          ('Entry', 'Confirm that MMMD accepts your private flight for entry.'),
          ('Heat', 'Summer is very hot.'),
          ('Overwater', 'The route crosses the Gulf of Mexico; carry life vests and plan fuel carefully.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A colonial city and a base for Maya ruins · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
