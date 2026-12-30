"""Generate docs/digby/index.html: Digby & the Annapolis Valley (CYID).

Facts checked Dec 30, 2026 from: airport directories (airport), Parks Canada and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'digby',
 'name': 'Digby & the Annapolis Valley',
 'state': 'Nova Scotia',
 'number': 493,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYID',
 'nm': 892,
 'flight_time': '~6 hr 4 <small>min</small>',
 'style': 'Car needed',
 'place': 'Digby, Nova Scotia',
 'description': 'A scallop-fishing town on the Bay of Fundy: a harbour with a pier lighthouse, seafood on the waterfront and the historic Annapolis '
                'Royal a short drive, from a 3,950-ft runway.',
 'lede': 'Scallops and Fundy tides.',
 'intro': 'Digby is a fishing town on the Annapolis Basin, off the Bay of Fundy on Nova Scotia’s west side, known for its scallops. The waterfront '
          'has a pier lighthouse, a boardwalk and seafood restaurants, and Annapolis Royal, with its historic fort and gardens, is a drive up the '
          'valley. The airport (CYID) has a paved runway of about 3,950 ft. Canada is an international flight, so read the border box first.',
 'pills': ['History', 'Dining', 'Scenic views'],
 'flight': {'title': 'A paved 3,950-ft runway near the harbour.',
            'intro': 'CYID is a municipal airport with one asphalt runway, 06/24, about 3,950 x 75 ft. That is short and narrow for many airplanes, '
                     'so check your performance numbers carefully. Fuel listings differ (avgas and jet in some, 100LL and Jet A-1 in another, none '
                     'in a third). An airport office and dispatch number of 902-245-5885 appears in one directory. Confirm runway data, frequencies '
                     'and hours in the Canada Flight Supplement and NOTAMs; directory data for Canadian fields is not always complete or correct. We '
                     'did not verify fuel prices or an FBO.',
            'fbo': ['Digby Municipal Airport', 'Airport office number from a directory; we did not verify fuel services', '902-245-5885', ''],
            'notes': ['SkyVector lists CYID as an airport of entry; confirm hours and your CANPASS call before you arrive.',
                      'The runway is about 3,950 x 75 ft; check performance carefully.',
                      'Fuel listings conflict; call ahead before you rely on fuel.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a car or a ride ahead. The waterfront is a '
                      'short drive.'},
 'stay': {'title': 'Where to stay near Digby.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Bayside Inn Bed & Breakfast',
                     'Google lists it at 4.8 stars from about 166 reviews. 888-754-0555.',
                     'http://www.baysideinn.ca/'),
                    ('Inn · 4.8 stars',
                     'The Harbourview Inn',
                     'In Smiths Cove. Google lists it at 4.8 stars from about 193 reviews. 902-245-5686.',
                     'http://www.theharbourviewinn.com/'),
                    ('Motel · 4.5 stars',
                     'Seawinds Motel & Suites',
                     'Google lists it at 4.5 stars from about 163 reviews. 902-245-2573.',
                     'http://seawindsmotel.com/'),
                    ('Waterfront · 4.4 stars',
                     'Fundy Restaurant & Dockside Suites',
                     'Google lists it at 4.4 stars from about 1,348 reviews. 902-245-4950.',
                     'https://www.fundyrestaurant.com/')]},
 'eat': {'title': 'Scallops, seafood and a café on Water Street.',
         'intro': 'These have the best Google ratings among Digby restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Seafood · 4.7 stars',
                    'The Wheelhouse Seafood & Pasta',
                    'Google lists it at 4.7 stars from about 498 reviews. 902-245-2248.',
                    'https://digbywheelhouse.ca/'),
                   ('Café · 4.7 stars',
                    'The Sea Biscuit Cafe & Eatery',
                    'Google lists it at 4.7 stars from about 214 reviews. 902-245-1278.',
                    'https://www.facebook.com/theseabiscuitcafe/'),
                   ('Seafood · 4.6 stars',
                    'Carla’s Take Out & Seafood Market',
                    'Google lists it at 4.6 stars from about 363 reviews. 902-245-2002.',
                    None),
                   ('Pub · 4.5 stars',
                    'The Crow’s Nest',
                    'Google lists it at 4.5 stars from about 1,453 reviews. 902-245-5497.',
                    'https://www.facebook.com/CrowsNesttoo/')]},
 'explore': {'title': 'A harbour, a fort and a historic garden.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [('Digby waterfront and pier lighthouse',
                        'The harbour, boardwalk and a lighthouse on the pier.',
                        'https://www.google.com/maps/search/?api=1&query=Digby%20Pier%20Lighthouse',
                        'Map'),
                       ('Fort Anne National Historic Site',
                        'An old fort in Annapolis Royal; check Parks Canada for seasons.',
                        'https://parks.canada.ca/lhn-nhs/ns/fortanne',
                        'Parks Canada'),
                       ('Annapolis Royal Historic Gardens',
                        'Gardens in Annapolis Royal; check the season.',
                        'https://www.google.com/maps/search/?api=1&query=Annapolis%20Royal%20Historic%20Gardens',
                        'Map'),
                       ('Whale watching',
                        'Boat trips run in season from nearby Brier Island; check the operators.',
                        'https://www.google.com/maps/search/?api=1&query=Brier%20Island%20whale%20watching',
                        'Map')]},
 'events': {'url': 'https://www.novascotia.com/',
            'button': 'See Nova Scotia tourism',
            'cards': [('August', 'Scallop festival', 'Digby holds a scallop festival in summer; check the dates.'),
                      ('Summer', 'Peak season', 'Summer is the busy season; book ahead.'),
                      ('Winter', 'Quiet season', 'Winters are quiet and some places close.')]},
 'itinerary': {'intro': 'A sample Digby weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The waterfront',
                         [('Morning', 'Fly in, clear customs and pick up a car.'),
                          ('Afternoon', 'The waterfront and pier lighthouse.'),
                          ('Evening', 'Scallops at the Wheelhouse.')]),
                        ('SUNDAY',
                         'Annapolis Royal and home',
                         [('Morning', 'Fort Anne and the historic gardens.'), ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Plan your CANPASS call and customs.'),
          ('Runway', 'About 3,950 x 75 ft; check performance.'),
          ('Fog', 'Coastal fog is common.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Scallops and Fundy tides · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
