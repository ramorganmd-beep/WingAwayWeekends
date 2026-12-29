"""Generate docs/cancun/index.html: Cancún & the Riviera Maya (MMUN).

Facts checked Dec 29, 2026 from: airport directories and Universal Aviation pages (FBO and customs), Wikipedia-derived data (airport), AOPA via our Mexico overview (rules). AirNav and FAA data do not cover Mexico.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'cancun',
 'name': 'Cancún & the Riviera Maya',
 'state': 'Mexico',
 'number': 465,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'MMUN',
 'nm': 869,
 'flight_time': '~5 hr 55 <small>min</small>',
 'style': 'Car needed',
 'place': 'Cancún, Quintana Roo, Mexico',
 'description': 'Beach resorts, the Isla Mujeres ferries and the Maya ruins of the Caribbean coast, reached through Cancún International with a '
                'private-aviation FBO and on-site customs. International flying, so read the border box first.',
 'lede': 'Caribbean beaches and Maya ruins, with a private-aviation FBO.',
 'intro': 'Cancún is a Caribbean beach city at the northeast tip of the Yucatán Peninsula, with a hotel zone on a narrow barrier island, the ferries '
          'to Isla Mujeres and the Maya ruins of the Riviera Maya within a drive. Cancún International (MMUN) is a large airline airport with a '
          'private-aviation terminal and on-site customs and immigration. Mexico is an international flight, and the rules for private aircraft are '
          'in flux, so read the border box and our Mexico overview before you plan.',
 'pills': ['Beach', 'Dining', 'Scenic views', 'Stays'],
 'flight': {'title': 'A large international airport with a private-aviation terminal and on-site customs.',
            'intro': 'MMUN is a busy towered airline airport in Quintana Roo. The FAA does not publish Mexico airports, so we had no AirNav data; '
                     'confirm runways, frequencies, fees and hours in Mexico’s AIP or with your handler. Directories list Universal Aviation as a '
                     'handler at the airport, with a general aviation terminal on the Cancún-Chetumal road and customs and immigration on site; '
                     'another listing shows an independent FBO beside Terminal 3. Universal’s guide warns that parking limits and longer customs '
                     'processing can occur in busy months. Fuel is listed as Avgas and Jet A; we did not verify grades or prices.',
            'fbo': ['Universal Aviation and an independent FBO',
                    'Directories list both; we did not verify phone numbers',
                    '',
                    'https://universalaviation.aero/locations/mexico/cancun-mmun'],
            'notes': ['Mexico rules for private aircraft are changing and applied unevenly from airport to airport; see the border box and use a '
                      'handler if you can.',
                      'Directories list more than one operator and the phone numbers conflict, so we left them out. Ask your handler which terminal '
                      'to use and what customs hours apply.',
                      'We did not verify fuel prices, handling and landing fees or parking; budget for them and arrange ahead. Busy months can bring '
                      'parking limits and longer customs waits.'],
            'around_title': 'You will want a car.',
            'around': 'The hotel zone is a drive from the airport; arrange a transfer or a rental car ahead of time.'},
 'stay': {'title': 'Where to stay near Cancún.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('All-inclusive · 4.7 stars',
                     'Grand Park Royal Cancún',
                     'Blvd. Kukulcan Km 10.5, 998-848-7800. Google lists it at 4.7 stars from about 24,700 reviews.',
                     'https://www.park-royalhotels.com/'),
                    ('All-inclusive · 4.7 stars',
                     'Iberostar Selection Cancún',
                     'Blvd. Kukulcan Km 17, 998-881-8000. Google lists it at 4.7 stars from about 31,000 reviews.',
                     'https://www.iberostar.com/'),
                    ('Resort · 4.6 stars',
                     'Kempinski Hotel Cancún',
                     'Retorno del Rey 36, 998-881-0808. Google lists it at 4.6 stars from about 3,040 reviews.',
                     'https://www.kempinski.com/'),
                    ('Resort · 4.6 stars',
                     'Marriott Cancun, An All-Inclusive Resort',
                     'Blvd. Kukulcan Km 14.5, 998-881-2000. Google lists it at 4.6 stars from about 6,500 reviews.',
                     None)]},
 'eat': {'title': 'Seafood, Greek and Italian along the hotel zone.',
         'intro': 'These have the best Google ratings among Cancún restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Greek · 4.9 stars',
                    'Ilios',
                    'Blvd. Kukulcan Km 13.5, 998-427-0558. Google lists it at 4.9 stars from about 11,100 reviews.',
                    'https://iliosrestaurante.com.mx/cancun/'),
                   ('Seafood · 4.8 stars',
                    'Fred’s',
                    'Blvd. Kukulcan Km 14.5, 998-251-6535. Google lists it at 4.8 stars from about 7,940 reviews.',
                    'http://fredshouserestaurant.com/'),
                   ('Italian · 4.8 stars',
                    'Nicoletta',
                    'Blvd. Kukulcan Km 13.5, 998-251-6513. Google lists it at 4.8 stars from about 4,690 reviews.',
                    'https://nicolettarestaurant.com/'),
                   ('Seafood · 4.7 stars',
                    'El Timón de Cancún',
                    'Blvd. Kukulcan Km 9.5, 998-484-2893. Google lists it at 4.7 stars from about 8,620 reviews.',
                    'https://eltimondecancun.com/')]},
 'explore': {'title': 'Beaches, an island ferry and the Maya ruins.',
             'intro': 'We did not verify tour operators, ferry schedules, entry fees or hours, so check before you go.',
             'items': [('Isla Mujeres',
                        'A small island reached by ferry from Cancún; check the ferry schedule.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico'),
                       ('Maya ruins',
                        'Tulum and other ruins are a drive down the Riviera Maya coast; Chichén Itzá is a long day trip. Check hours and entry '
                        'rules.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico'),
                       ('Cenotes and reefs',
                        'Snorkeling and swimming in cenotes and on the Caribbean reef are popular; choose a licensed operator.',
                        'https://www.visitmexico.com/',
                        'Visit Mexico')]},
 'events': {'url': 'https://www.visitmexico.com/',
            'button': 'See Visit Mexico',
            'cards': [('Winter–spring', 'Dry season', 'Dry, warm weather makes this the busy season.'),
                      ('Summer–fall', 'Hurricane season', 'The Atlantic hurricane season runs through November; watch the forecasts.'),
                      ('Summer', 'Sargassum', 'Seaweed can wash up on some beaches in warm months.')]},
 'itinerary': {'intro': 'A sample Cancún weekend. Nothing is booked and no hours are confirmed; Mexico flights need lead time.',
               'days': [('SATURDAY',
                         'Beach and the ferry',
                         [('Morning', 'Clear customs at MMUN and transfer to the hotel zone.'),
                          ('Afternoon', 'Ferry to Isla Mujeres.'),
                          ('Evening', 'Dinner at Ilios or Fred’s.')]),
                        ('SUNDAY',
                         'The ruins and home',
                         [('Morning', 'A drive to Tulum, if time allows.'), ('Afternoon', 'Return, fuel up, file eAPIS and fly home.')])]},
 'know': [('International', 'Plan weeks ahead: documents, insurance and handler arrangements.'),
          ('Rules in flux', 'AOPA reports requirements are applied differently from airport to airport.'),
          ('Hurricanes', 'Storm season can close the area; watch forecasts.'),
          ('Overwater', 'The route crosses long stretches of water; carry life vests and plan fuel carefully.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Caribbean beaches and Maya ruins, with a private-aviation FBO · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
