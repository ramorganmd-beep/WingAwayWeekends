"""Generate docs/cozumel/index.html: Cozumel & the Palancar Reef (MMCZ).

Facts checked Dec 29, 2026 from: airport directories and Universal Aviation pages (FBO and customs), Wikipedia-derived data (airport), AOPA via our Mexico overview (rules). AirNav and FAA data do not cover Mexico.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'cozumel',
 'name': 'Cozumel & the Palancar Reef',
 'state': 'Mexico',
 'number': 466,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'MMCZ',
 'nm': 897,
 'flight_time': '~6 hr 6 <small>min</small>',
 'style': 'Car needed',
 'place': 'Cozumel, Quintana Roo, Mexico',
 'description': 'A Caribbean island known for diving and snorkeling on the Palancar Reef, with a small international airport that is an airport of '
                'entry. International flying, so read the border box first.',
 'lede': 'A dive island with a small airport of entry.',
 'intro': 'Cozumel is a Caribbean island off the coast of the Yucatán, famous for clear water, diving and snorkeling on the reef, with a small town '
          'on the waterfront, Maya ruins and quiet beaches. Cozumel International (MMCZ) is a small international airport on the island that '
          'directories list as an airport of entry, with limited general aviation facilities. Mexico is an international flight, and the rules for '
          'private aircraft are in flux, so read the border box and our Mexico overview before you plan.',
 'pills': ['Beach', 'Outdoors', 'Dining', 'Stays'],
 'flight': {'title': 'A small island airport of entry with limited general aviation facilities.',
            'intro': 'MMCZ is a small international airport on Cozumel. The FAA does not publish Mexico airports, so we had no AirNav data; confirm '
                     'runways, frequencies, fees and hours in Mexico’s AIP or with your handler. Sources disagree on runway length, with figures '
                     'from about 8,860 to 10,370 ft, so we show none; check the AIP. Universal Aviation lists the airport as an airport of entry '
                     'with hours of 0700 to 2100 local, and describes limited general aviation facilities. Directories also list Island Aviation '
                     'Service. Fuel is listed as Avgas and Jet A; we did not verify grades or prices.',
            'fbo': ['Universal Aviation and Island Aviation Service',
                    'Directories list both; we did not verify phone numbers',
                    '',
                    'https://universalaviation.aero/?p=773'],
            'notes': ['Mexico rules for private aircraft are changing and applied unevenly from airport to airport; see the border box and use a '
                      'handler if you can.',
                      'Hours are listed as about 0700 to 2100 local, so plan arrivals and departures inside them. We did not verify them.',
                      'We did not verify fuel prices, handling and landing fees or parking; budget for them and arrange ahead.'],
            'around_title': 'You will want a car.',
            'around': 'The town and hotels are a short drive from the airport; arrange a taxi or a rental car ahead of time.'},
 'stay': {'title': 'Where to stay near Cozumel.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('All-inclusive · 4.7 stars',
                     'Grand Park Royal Cozumel',
                     'Playa Paraíso Km 3.5 Chankanaab Sur, 800-872-7275. Google lists it at 4.7 stars from about 22,100 reviews.',
                     'https://www.park-royalhotels.com/'),
                    ('Resort · 4.7 stars',
                     'Iberostar Waves Cozumel',
                     'Carr. Costera Sur Km 17, 987-872-9900. Google lists it at 4.7 stars from about 6,500 reviews.',
                     'https://www.iberostar.com/'),
                    ('Boutique · 4.7 stars',
                     'Villas El Encanto',
                     'Calle 21 entre Rafael E. Melgar y 5ta Av, 987-105-9657. Google lists it at 4.7 stars from about 239 reviews.',
                     'http://www.villaselencantocozumel.com/'),
                    ('Resort · 4.6 stars',
                     'InterContinental Presidente Cozumel Resort Spa',
                     'Carretera a Chankanaab Km 6.5, 987-872-9500. Google lists it at 4.6 stars from about 1,950 reviews.',
                     'https://www.ihg.com/')]},
 'eat': {'title': 'Seafood, grills and local kitchens in town.',
         'intro': 'These have the best Google ratings among Cozumel restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Fuego Restaurant Cozumel',
                    'Rafael Melgar entre calle 2 y 4, 987-871-9770. Google lists it at 4.8 stars from about 2,830 reviews.',
                    'http://fuegocozumel.com/'),
                   ('Restaurant · 4.8 stars',
                    'K’ooben Laab',
                    'Av. Pedro Joaquín Coldwell, 987-100-4726. Google lists it at 4.8 stars from about 1,470 reviews.',
                    None),
                   ('Restaurant · 4.8 stars',
                    'Ix Kool',
                    'Royal Village Shopping Center, 987-878-1494. Google lists it at 4.8 stars from about 961 reviews.',
                    'https://www.ixkoolcozumel.com/'),
                   ('Restaurant · 4.8 stars',
                    'Chela Nah',
                    'Calle 8 Norte, 987-146-6251. Google lists it at 4.8 stars from about 460 reviews.',
                    'http://www.lacocay.com/')]},
 'explore': {'title': 'Reefs, ruins and quiet beaches.',
             'intro': 'We did not verify dive operators, prices or hours, so check before you go and choose a licensed operator.',
             'items': [('Reef diving and snorkeling',
                        'The island’s reefs, including Palancar, are the main draw; choose a licensed operator and check conditions.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico'),
                       ('San Gervasio',
                        'A Maya site in the island’s interior; check hours and entry.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico'),
                       ('Waterfront and town',
                        'A short walk of shops and restaurants along the main waterfront; we did not verify individual hours.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico')]},
 'events': {'url': 'https://www.visitmexico.com/',
            'button': 'See Visit Mexico',
            'cards': [('Winter–spring', 'Dry season', 'Dry, warm weather makes this the busy season.'),
                      ('Summer–fall', 'Hurricane season', 'The Atlantic hurricane season runs through November; watch the forecasts.'),
                      ('Year-round', 'Warm water', 'The water is warm for most of the year.')]},
 'itinerary': {'intro': 'A sample Cozumel weekend. Nothing is booked and no hours are confirmed; Mexico flights need lead time.',
               'days': [('SATURDAY',
                         'On the reef',
                         [('Morning', 'Clear customs at MMCZ and get to the hotel.'),
                          ('Afternoon', 'A snorkel or dive trip.'),
                          ('Evening', 'Dinner at Fuego.')]),
                        ('SUNDAY',
                         'Ruins and home',
                         [('Morning', 'San Gervasio or the beach.'), ('Afternoon', 'Return, fuel up, file eAPIS and fly home.')])]},
 'know': [('International', 'Plan weeks ahead: documents, insurance and handler arrangements.'),
          ('Airport hours', 'Listed hours are about 0700 to 2100 local.'),
          ('Hurricanes', 'Storm season can close the area; watch forecasts.'),
          ('Overwater', 'The route crosses long stretches of water; carry life vests and plan fuel carefully.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A dive island with a small airport of entry · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
