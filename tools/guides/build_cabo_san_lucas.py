"""Generate docs/cabo-san-lucas/index.html: Cabo San Lucas & Los Cabos (MMSD).

Facts checked Dec 29, 2026 from: Wikipedia-derived airport data and SkyVector (runway), airport directories (FBO), AOPA via our Mexico overview (rules). AirNav and FAA data do not cover Mexico.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'cabo-san-lucas',
 'name': 'Cabo San Lucas & Los Cabos',
 'state': 'Mexico',
 'number': 461,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'MMSD',
 'nm': 1736,
 'flight_time': '~11 hr 49 <small>min</small>',
 'style': 'Car needed',
 'place': 'Cabo San Lucas, Baja California Sur, Mexico',
 'description': 'The tip of the Baja peninsula: the Arch at Land’s End, whale-watching in winter, beach resorts and an art-district town, reached '
                'through Los Cabos International. International flying, so read the border box first.',
 'lede': 'Land’s End, whales and beach resorts at the tip of Baja.',
 'intro': 'Cabo San Lucas sits at the southern tip of the Baja California peninsula, where the Pacific meets the Sea of Cortez. It is known for El '
          'Arco, the rock arch at Land’s End, marina dining, beaches and resorts, with whale watching in winter. Most private aircraft use Los Cabos '
          'International (MMSD), near San José del Cabo, about 30 to 50 minutes by road from Cabo San Lucas according to travel guides. Mexico is an '
          'international flight, and the rules for private aircraft are in flux, so read the border box and our Mexico overview before you plan.',
 'pills': ['Beach', 'Scenic views', 'Dining', 'Stays'],
 'flight': {'title': 'A long paved runway, a dedicated business-aviation FBO and on-site customs and immigration.',
            'intro': 'Los Cabos International (MMSD, also called SJD) is a towered airline airport near San José del Cabo. Wikipedia-derived sources '
                     'and SkyVector list runway 16/34 at roughly 3,000 m, about 9,850 ft, of asphalt, and field elevation at about 374 ft. The FAA '
                     'does not publish Mexico airports, so we had no AirNav data; confirm runways, frequencies, fees and hours in Mexico’s AIP or '
                     'with your handler. Directories list PrimeSky as the business-aviation FBO, with fuel including 100LL and Jet A-1 and on-site '
                     'customs and immigration. Cabo San Lucas also has its own small airport, MMSL, which we did not verify; sources often confuse '
                     'the two codes.',
            'fbo': ['PrimeSky',
                    'Business aviation FBO at Los Cabos International, per directories',
                    '+52 624 146 5111',
                    'https://www.loscabosairport.com/sjd-airport-fbo/'],
            'notes': ['Mexico rules for private aircraft are changing and applied unevenly from airport to airport; see the border box and use a '
                      'handler if you can.',
                      'Directories disagree on who runs general aviation at MMSD, and some label Los Cabos with the wrong code. Confirm the FBO, '
                      'fees and customs hours in advance. We did not verify the phone number.',
                      'We did not verify fuel prices, landing and handling fees or hangar space; budget for them and call ahead.'],
            'around_title': 'You will want a car.',
            'around': 'Cabo San Lucas is about 30 to 50 minutes by road from the airport per travel guides. Arrange a transfer or a rental car ahead '
                      'of time.'},
 'stay': {'title': 'Where to stay near Cabo San Lucas.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Luxury · 4.8 stars',
                     'Waldorf Astoria Los Cabos Pedregal',
                     'Cam. del Mar 1, Pedregal, 624-163-4300. Google lists it at 4.8 stars from about 2,070 reviews.',
                     'https://www.hilton.com/en/hotels/sjdwawa-waldorf-astoria-los-cabos-pedregal/'),
                    ('Adults only · 4.7 stars',
                     'ME Cabo by Meliá',
                     'El Medano Ejidal, 55-4161-1330. Google lists it at 4.7 stars from about 2,840 reviews.',
                     'https://www.melia.com/en/hotels/mexico/los-cabos/me-cabo'),
                    ('Resort · 4.7 stars',
                     'Hard Rock Hotel Los Cabos',
                     'Diamante Boulevard, 624-689-0300. Google lists it at 4.7 stars from about 11,600 reviews.',
                     'https://hotel.hardrock.com/los-cabos'),
                    ('Marina area · 4.6 stars',
                     'Mayan Monkey',
                     'Blvd. Paseo de la Marina 36, 624-143-4561. Google lists it at 4.6 stars from about 1,320 reviews.',
                     'https://mayanmonkey.com/')]},
 'eat': {'title': 'Beach tables, marina dining and Mexican fine dining.',
         'intro': 'Tres Sirenas and The Office on the Beach, both on Médano Beach, and the cliffside Sunset Monalisa are WingAway favorites. The others have the best Google ratings among Cabo San Lucas restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('WingAway favorite · 4.5 stars',
                    'Tres Sirenas',
                    'Av. del Pescador, Playa El Médano, 624-143-7884. A beachfront favorite; Google lists it at 4.5 stars from about 501 reviews.',
                    'http://www.tressirenascabo.mx/'),
                   ('WingAway favorite · cliffside · 4.4 stars',
                    'Sunset Monalisa',
                    'KM 6, Tourist Corridor, 624-105-8970. A cliffside spot known for sunset views; Google lists it at 4.4 stars from about 2,450 reviews.',
                    'https://www.sunsetmonalisa.com/'),
                   ('WingAway favorite · beach bar · 4.3 stars',
                    'The Office on the Beach',
                    'Playa El Médano, 624-143-4919. A casual spot with tables on the sand; Google lists it at 4.3 stars from about 5,800 reviews.',
                    'http://theofficeonthebeach.com/'),
                   ('Restaurant · 4.8 stars',
                    'San Lucero Restaurant & Wine Bar',
                    'C. Cabo San Lucas, 624-192-6776. Google lists it at 4.8 stars from about 1,350 reviews.',
                    'http://www.sanlucero.com/'),
                   ('Greek · 4.8 stars',
                    'Ilios',
                    'Carr. Transpeninsular Km 5, Tourist Corridor, 624-181-0874. Google lists it at 4.8 stars from about 2,710 reviews.',
                    'https://iliosrestaurante.com.mx/'),
                   ('Restaurant · 4.8 stars',
                    'Casa Martín Restaurante',
                    'Lienzo Charro, 624-243-4461. Google lists it at 4.8 stars from about 653 reviews.',
                    'http://www.casamartin.com.mx/'),
                   ('Restaurant · 4.9 stars',
                    'Mother Flower',
                    'Vicente Guerrero y Francisco I. Madero, 624-210-8876. Google lists it at 4.9 stars from about 944 reviews.',
                    'https://motherflower.mx/')]},
 'explore': {'title': 'The Arch, the whales and the beaches.',
             'intro': 'We did not verify tour operators, prices, hours or whale-season dates; the season is usually described as December through '
                      'April, so confirm with the operator.',
             'items': [('El Arco at Land’s End',
                        'The rock arch at the tip of the peninsula is reached by boat; tours from the marina typically take under an hour and some '
                        'combine whale watching in winter.',
                        'https://www.visitloscabos.travel/',
                        'Visit Los Cabos'),
                       ('Whale watching',
                        'Winter is the main whale season, usually December through April per tour operators; confirm dates and pick a licensed '
                        'operator.',
                        'https://www.visitloscabos.travel/',
                        'Visit Los Cabos'),
                       ('San José del Cabo',
                        'An older town near the airport with an art district and plaza; we did not verify individual hours.',
                        'https://www.visitloscabos.travel/',
                        'Visit Los Cabos')]},
 'events': {'url': 'https://www.visitloscabos.travel/',
            'button': 'See Visit Los Cabos',
            'cards': [('Winter', 'Whale season', 'Whales are offshore from about December to April per operators.'),
                      ('Summer', 'Hot and humid', 'Summer is hot, with hurricane risk late in the season; watch the forecasts.'),
                      ('Year-round', 'Sun', 'Los Cabos is dry and sunny much of the year.')]},
 'itinerary': {'intro': 'A sample Cabo weekend. Nothing is booked and no hours are confirmed; Mexico flights need a lot of lead time.',
               'days': [('SATURDAY',
                         'The Arch and the marina',
                         [('Morning', 'Clear customs at MMSD and transfer to Cabo San Lucas.'),
                          ('Afternoon', 'A boat tour to El Arco.'),
                          ('Evening', 'Dinner at San Lucero.')]),
                        ('SUNDAY',
                         'Beach and home',
                         [('Morning', 'A beach morning or a visit to San José del Cabo.'),
                          ('Afternoon', 'Transfer back, fuel up, file eAPIS and fly home.')])]},
 'know': [('International', 'Plan weeks ahead: documents, insurance and handler arrangements.'),
          ('Rules in flux', 'AOPA reports requirements are applied differently from airport to airport.'),
          ('Hurricanes', 'Late-summer storms can close the area; watch forecasts.'),
          ('Distance', 'This is a long trip; plan fuel stops and a multi-day itinerary.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Land’s End, whales and beach resorts at the tip of Baja · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
