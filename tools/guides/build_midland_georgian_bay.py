"""Generate docs/midland-georgian-bay/index.html: Midland & Georgian Bay, Ontario (CYEE). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'midland-georgian-bay',
 'name': 'Midland & Georgian Bay, Ontario',
 'state': 'Ontario',
 'number': 507,
 'reviewed': 'December 31, 2026',
 'researched': 'December 31, 2026',
 'airport': 'CYEE',
 'nm': 662,
 'flight_time': '~4 hr 30 <small>min</small>',
 'style': 'Car needed',
 'place': 'Midland, Ontario',
 'description': "Georgian Bay from Huronia Airport: the Martyrs' Shrine, Wye Marsh, 30,000 Islands boat cruises and a lively little harbor town.",
 'lede': "Georgian Bay's southern shore, with boat cruises, a wildlife marsh and a harbor town.",
 'intro': 'Midland sits on the southern shore of Georgian Bay, the gateway to the 30,000 Islands. The town has a working harbor, murals, a brewery '
          "and good restaurants, and nearby are the Martyrs' Shrine and the Wye Marsh Wildlife Centre. Huronia Airport (CYEE) is about ten minutes "
          'from town by car, but it is not listed as a Canadian airport of entry in our sources, so from the U.S. plan to clear customs first at '
          'another airport, such as Muskoka (CYQA), where we have a guide.',
 'pills': ['Boating', 'Nature', 'Dining'],
 'flight': {'title': 'A small airport with a 4,000-foot runway.',
            'intro': 'Huronia Airport (CYEE) is at 20 Ed Connelly Drive in Tiny, Ontario, with a 4,000-foot runway and UNICOM 122.85. The airport '
                     'office lists hours of 8:00 am to 5:00 pm daily and can be reached at 705-526-8086. It posts 100LL and Jet A-1 prices online, '
                     'so check the current price and hours with the airport before you go. Customs is not listed for this airport in our sources: '
                     'clear Canadian customs at another airport of entry first (Muskoka, CYQA, is one we cover) and confirm the details with CBSA. '
                     'Runway length, surface and procedures are not verified here; check the Canada Flight Supplement.',
            'fbo': ['Huronia Airport office',
                    '705-526-8086 · UNICOM 122.85',
                    '8:00 am to 5:00 pm daily',
                    'https://www.google.com/maps/search/?api=1&query=Huronia%20Airport%20CYEE%20Tiny%20Ontario'],
            'notes': ['Not listed as an airport of entry: clear customs elsewhere in Canada first.',
                      'The airport lists a courtesy vehicle that can be reserved by phone; confirm before you count on it.',
                      'Fuel prices are posted online and change: call ahead.'],
            'around_title': 'You will want a car.',
            'around': 'The airport is in Tiny, a short drive from Midland. The airport lists a courtesy vehicle reservable by phone; otherwise '
                      'arrange a rental car or taxi ahead. We did not verify rental desks.'},
 'stay': {'title': 'Where to stay near Midland.',
          'intro': 'A B&B, a lakeside resort and two hotels. Ratings and addresses are from Google listings in December 2026; confirm rates and '
                   'availability.',
          'cards': [('Our pick · 4.9 stars',
                     'Dragonfly Dreams Inn B&B',
                     'Google lists it at 4.9 stars from about 155 reviews.',
                     'https://dragonflydreamsinn.ca/'),
                    ('Resort · 4.5 stars',
                     'Rawley Resort, Spa & Marina',
                     'In Severn. Google lists it at 4.5 stars from about 625 reviews. 705-538-2272.',
                     'https://www.rawleyresort.com/'),
                    ('Hotel · 4.3 stars',
                     'Hampton Inn by Hilton Midland',
                     'Google lists it at 4.3 stars from about 250 reviews. 705-540-9425.',
                     'https://www.hilton.com/'),
                    ('Hotel · 4.3 stars',
                     'Midland Inn & Suites',
                     'Google lists it at 4.3 stars from about 343 reviews. 705-245-1166.',
                     'http://www.midlandinn.com/')]},
 'eat': {'title': 'Indian, burgers, beer and steak.',
         'intro': 'These have the best Google ratings among Midland restaurants with a good number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Indian · 4.8 stars', 'Rani Sa', 'Google lists it at 4.8 stars from about 347 reviews. 705-985-7264.', 'https://www.ranisa.ca/'),
                   ('Restaurant · 4.8 stars',
                    'Let me be Frank',
                    'Google lists it at 4.8 stars from about 159 reviews. 705-614-9794.',
                    'https://letmebefrank.ca/'),
                   ('Brewery · 4.8 stars',
                    'Test Batches Brewery',
                    'Google lists it at 4.8 stars from about 281 reviews. 705-540-9448.',
                    'https://testbatchesbrewery.com/'),
                   ('Steakhouse · 4.6 stars',
                    'The Arch Steakhouse and Tavern',
                    'Google lists it at 4.6 stars from about 581 reviews. 705-526-7313.',
                    'http://www.thearchsteakhouse.ca/')]},
 'explore': {'title': 'A shrine, a marsh and the 30,000 Islands.',
             'intro': 'We did not verify hours or seasons, so check before you go.',
             'items': [("Martyrs' Shrine",
                        'A church and pilgrimage site near Midland; Google lists it at 4.8 stars from about 1,844 reviews. 705-526-3788.',
                        'http://www.martyrs-shrine.com/',
                        "Martyrs' Shrine"),
                       ('Wye Marsh Wildlife Centre',
                        'Trails and a boardwalk through a marsh; Google lists it at 4.8 stars from about 981 reviews. 705-526-7809.',
                        'http://www.wyemarsh.com/',
                        'Wye Marsh'),
                       ('30,000 Islands boat cruises',
                        'Cruises on Georgian Bay leave from Midland and Penetanguishene; Landmark Cruises in Penetanguishene is listed at 4.5 stars '
                        'from about 104 reviews. Check the season.',
                        'https://landmarkcruises.com/',
                        'Landmark Cruises'),
                       ('Midland waterfront and murals',
                        'A walk around the harbor and downtown is an easy way to spend an afternoon.',
                        'https://www.google.com/maps/search/?api=1&query=Midland%20Ontario%20harbour',
                        'Map')]},
 'events': {'url': 'https://landmarkcruises.com/',
            'button': 'See the cruises',
            'cards': [('Summer', 'Cruise season', 'Boat cruises run in the warm months; confirm dates.'),
                      ('Fall', 'Color season', 'Fall color on Georgian Bay is popular; check what is open.'),
                      ('Winter', 'Quiet season', 'Many attractions close or shorten hours; check before you go.')]},
 'itinerary': {'intro': 'A sample Midland weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Harbor and islands',
                         [('Morning', 'Fly in after clearing customs elsewhere in Canada, and pick up a car.'),
                          ('Afternoon', 'Take a 30,000 Islands cruise.'),
                          ('Evening', 'Dinner at Rani Sa or The Arch, or a beer at Test Batches.')]),
                        ('SUNDAY',
                         'Marsh and shrine',
                         [('Morning', 'Breakfast, then Wye Marsh.'),
                          ('Afternoon', "Martyrs' Shrine, then fly home. Plan your U.S. customs stop first.")])]},
 'know': [('Customs', 'CYEE is not listed as an airport of entry: clear elsewhere first.'),
          ('Passports', 'Everyone aboard needs one.'),
          ('Car', 'Rental or the courtesy car, by phone.'),
          ('Nearby', 'See our Muskoka guide for a customs airport.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Georgian Bay, a marsh and a harbor town · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
