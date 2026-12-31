"""Generate docs/moncton/index.html: Moncton & Hopewell Rocks (CYQM).

Facts checked Dec 30, 2026 from: airport directories and Google listings. Canada Flight Supplement data was not available to us. Not verified, so left out: fuel prices, courtesy cars, attraction hours.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'moncton',
 'name': 'Moncton & Hopewell Rocks',
 'state': 'New Brunswick',
 'number': 500,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYQM',
 'nm': 991,
 'flight_time': '~6 hr 44 <small>min</small>',
 'style': 'Car needed',
 'place': 'Moncton, New Brunswick',
 'description': 'The flowerpot rocks of Hopewell Rocks at low tide, the Bay of Fundy’s tidal bore, Acadian restaurants and good hotels, from '
                'Moncton’s large airport of entry.',
 'lede': 'Fundy tides and Acadian dining from a large airport.',
 'intro': 'Moncton, in southeastern New Brunswick, is the gateway to the upper Bay of Fundy, where tides rise and fall by tens of feet. Hopewell '
          'Rocks, a short drive south, is famous for sea-stack “flowerpot” rocks that you can walk among at low tide and paddle around at high tide. '
          'The city has a lively downtown, Acadian culture and a strong restaurant scene. Greater Moncton Roméo LeBlanc International (CYQM) is a '
          'large airport that is listed as an airport of entry. Check tide times for Hopewell Rocks before you plan the day.',
 'pills': ['Scenic views', 'Outdoors', 'Dining'],
 'flight': {'title': 'Two long runways and an airport of entry.',
            'intro': 'CYQM has two runways: 06/24 is 10,001 x 200 ft and '
                     '11/29 is 8,000 x 200 ft, both asphalt (per ForeFlight; confirm in the Canada Flight Supplement). The airport is towered and handles airline traffic. Directories list Shell Aviation, run by Airport '
                     'Terminal Services, as the FBO, with AVGAS and Jet fuel and listed hours of about 0700 to 1900. Directories list the airport as '
                     'an airport of entry; confirm CBSA hours and the CANPASS call before you go. We did not verify fuel prices or fees.',
            'fbo': ['Airport Terminal Services',
                    'Listed as the FBO (Shell Aviation); phone not verified',
                    'Call ahead',
                    'https://acejet.com/airports/cyqm/fbos/airport-terminal-services/'],
            'notes': ['Airport of entry listed; confirm CBSA hours and call CANPASS 1-888-226-7277 before you arrive.',
                      'Large towered airport; expect airline traffic.',
                      'Call about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'We did not verify a courtesy car or rental desk; ask the FBO, and plan on a rental car or a taxi. Hopewell Rocks is a drive '
                      'south of the city.'},
 'stay': {'title': 'Where to stay near Moncton.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.5 stars',
                     'Chateau Moncton Hotel & Suites',
                     'Downtown. Google lists it at 4.5 stars from about 1,477 reviews. 506-870-4444.',
                     'http://chateaumoncton.ca/'),
                    ('Hotel · 4.5 stars',
                     'Crowne Plaza Moncton Downtown',
                     'Google lists it at 4.5 stars from about 2,668 reviews. 506-854-6340.',
                     'https://www.ihg.com/'),
                    ('Hotel · 4.5 stars',
                     'Residence Inn by Marriott Moncton',
                     'Google lists it at 4.5 stars from about 960 reviews. 506-854-7100.',
                     'https://www.marriott.com/'),
                    ('Hotel · 4.5 stars',
                     'Holiday Inn Express & Suites Moncton',
                     'Google lists it at 4.5 stars from about 768 reviews. 506-854-2929.',
                     'https://www.ihg.com/')]},
 'eat': {'title': 'Grill houses, Greek and Italian along Main Street.',
         'intro': 'These have the best Google ratings among Moncton restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Grillhouse · 4.8 stars',
                    'Bâton Rouge Grillhouse & Bar',
                    'Google lists it at 4.8 stars from about 2,994 reviews. 506-854-9001.',
                    'https://www.batonrouge.ca/'),
                   ('Greek · 4.8 stars',
                    'Taverna Greek Resto Bar & Grill',
                    'Google lists it at 4.8 stars from about 590 reviews. 506-857-1330.',
                    'https://www.tavernagrb.com/'),
                   ('Italian · 4.7 stars',
                    'Gusto Italian Grill & Bar',
                    'Google lists it at 4.7 stars from about 4,066 reviews. 506-204-7177.',
                    'https://gustoitaliangrill.ca/'),
                   ('Italian · 4.7 stars',
                    'Sophia & Spritz',
                    'Google lists it at 4.7 stars from about 1,046 reviews. 506-830-6954.',
                    'https://www.sophiaandspritz.ca/')]},
 'explore': {'title': 'Flowerpot rocks, tides and a downtown.',
             'intro': 'We did not verify hours, tide tables or ticket rules, so check before you go.',
             'items': [('Hopewell Rocks',
                        'Sea stacks you can walk among at low tide; the park posts tide times. Check hours and entry.',
                        'https://www.thehopewellrocks.ca/',
                        'Hopewell Rocks'),
                       ('Magnetic Hill',
                        'A well-known roadside attraction in Moncton; check what is open.',
                        'https://www.google.com/maps/search/?api=1&query=Magnetic%20Hill%20Moncton',
                        'Map'),
                       ('Petitcodiac River tidal bore',
                        'A bore of tidal water moves up the river twice a day.',
                        'https://www.google.com/maps/search/?api=1&query=Tidal%20Bore%20Viewing%20Centre%20Moncton',
                        'Map'),
                       ('Downtown Moncton',
                        'Shops, restaurants and Acadian culture along Main Street.',
                        'https://www.google.com/maps/search/?api=1&query=Downtown%20Moncton',
                        'Map')]},
 'events': {'url': 'https://www.tourismnewbrunswick.ca/',
            'button': 'See Tourism New Brunswick',
            'cards': [('Summer', 'Peak season', 'Warmest weather and full services.'),
                      ('Fall', 'Foliage', 'Autumn colours in the Maritimes.'),
                      ('Year-round', 'Tide times', 'Check tide times before visiting Hopewell Rocks.')]},
 'itinerary': {'intro': 'A sample Moncton weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Hopewell Rocks',
                         [('Morning', 'Fly in, clear customs and pick up a car.'),
                          ('Afternoon', 'Hopewell Rocks at low tide.'),
                          ('Evening', 'Dinner downtown.')]),
                        ('SUNDAY',
                         'Moncton',
                         [('Morning', 'Magnetic Hill or the tidal bore.'), ('Afternoon', 'Return, clear U.S. customs on your first landing.')])]},
 'know': [('International', 'Plan your CANPASS call and customs.'),
          ('Tides', 'Check tide times for Hopewell Rocks.'),
          ('Car', 'You need a car.'),
          ('Towered', 'Expect airline traffic.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Fundy tides and Acadian dining from a large airport · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
