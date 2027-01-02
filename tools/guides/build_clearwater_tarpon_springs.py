"""Generate docs/clearwater-tarpon-springs/index.html: Clearwater Beach & Tarpon Springs: Beaches, Sponge Docks & Dunedin (KCLW). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'clearwater-tarpon-springs',
 'name': 'Clearwater Beach & Tarpon Springs: Beaches, Sponge Docks & Dunedin',
 'state': 'Florida',
 'number': 544,
 'reviewed': None,
 'researched': 'January 2, 2027',
 'airport': 'KCLW',
 'nm': 395,
 'flight_time': '~2 hr 41 <small>min</small>',
 'style': 'Car needed',
 'place': 'Clearwater, Florida',
 'description': 'Clearwater Beach, the Tarpon Springs Sponge Docks, Honeymoon Island and Dunedin from Clearwater Executive Airport (KCLW), a small '
                'untowered field about 3 miles northeast of Clearwater.',
 'lede': 'White-sand beaches, Greek sponge docks and a walkable small town.',
 'intro': 'Clearwater Executive Airport (KCLW) is a small untowered field about 3 miles northeast of Clearwater per AirNav, with one 4,108-foot '
          'runway. St. Petersburg-Clearwater International (KPIE) is about 5 nm away with a tower and a 9,730-foot runway if you prefer more room. '
          'The time shown is a great-circle estimate at 147 knots, about 395 nm.',
 'pills': ['Beaches', 'Food', 'Outdoors'],
 'flight': {'title': 'A small field near the beach.',
            'intro': 'KCLW has one runway, 16/34 (4,108 x 75 ft), at about 71 ft elevation. It is untowered: CTAF/UNICOM is 123.0 and AWOS-3P is '
                     '119.225. AirNav lists attendance 0700-1900 and noise abatement procedures in effect (contact the FBO at 727-325-5957). The '
                     'listed FBO phone is 727-325-5957. The airport sits under Tampa Class B airspace. KPIE (towered 0600-2300, 9,730 ft) has two '
                     'FBOs with customs listed on their AirNav pages. We did not verify fees, crew cars or hours: call ahead.',
            'fbo': ['Clearwater Executive Airport FBO', 'Listed on AirNav', '727-325-5957', 'https://www.airnav.com/airport/KCLW'],
            'notes': ['Runway 16/34 is 4,108 x 75 ft: check performance in summer heat.',
                      'AirNav lists noise abatement procedures: call the FBO for details.',
                      'Attendance is listed 0700-1900: confirm hours before a late arrival.',
                      'KPIE (9,730 ft, tower listed 0600-2300) is the big-runway alternative about 5 nm away.'],
            'around_title': 'Car or rideshare.',
            'around': 'Clearwater Beach is a short drive across the causeway, and Tarpon Springs is north of the airport. Summer and holiday '
                      'weekends bring heavy traffic on the beach road. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay on Clearwater Beach.',
          'intro': 'Beach suites and resorts on Clearwater Beach; Dunedin is the quieter small-town option. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.9 stars',
                     'Ivory Sands Beach Suites',
                     '433 Coronado Dr, Clearwater. Google lists it at 4.9 stars from about 240 reviews. 727-446-5608.',
                     'https://ivorysandsclearwater.com/'),
                    ('Beach · 4.9 stars',
                     'East Shore Resort',
                     '473 E Shore Dr, Clearwater. Google lists it at 4.9 stars from about 123 reviews. 727-442-3636.',
                     'http://www.eastshoreresort.com/'),
                    ('Beach · 4.7 stars',
                     'Opal Sol Resort',
                     '400 Coronado Dr, Clearwater Beach. Google lists it at 4.7 stars from about 849 reviews. 727-229-8171.',
                     'https://www.opalcollection.com/opal-sol/'),
                    ('Beach · 4.6 stars',
                     'Opal Sands Resort',
                     '430 S Gulfview Blvd, Clearwater Beach. Google lists it at 4.6 stars from about 5,413 reviews. 727-450-0380.',
                     'https://www.opalcollection.com/opal-sands')]},
 'eat': {'title': 'Beach dining and Greek Tarpon Springs.',
         'intro': 'Restaurants with the best Google ratings on Clearwater Beach and in Tarpon Springs. These have the best Google ratings among '
                  'restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Clearwater Beach · 4.9 stars',
                    'Soul Mediterranean Cuisine',
                    '486 Poinsettia Ave, Clearwater Beach. Google lists it at 4.9 stars from about 608 reviews. 727-221-5299.',
                    'http://soulmediterranean.com/'),
                   ('Clearwater Beach · 4.9 stars',
                    "Evy's Terrace Bar & Bistro",
                    '635 S Gulfview Blvd, Clearwater Beach. Google lists it at 4.9 stars from about 981 reviews. 727-333-7944.',
                    'https://evysclearwater.com/'),
                   ('Clearwater Beach · 4.8 stars',
                    'Cabanas Coastal & Beachside Grill',
                    '655 S Gulfview Blvd, Clearwater Beach. Google lists it at 4.8 stars from about 2,736 reviews. 727-451-1134.',
                    'https://cabanasgrill.com/'),
                   ('Tarpon Springs · 4.7 stars',
                    'The Limani',
                    '776 Dodecanese Blvd, Tarpon Springs. Google lists it at 4.7 stars from about 873 reviews. 727-945-8100.',
                    'https://spongedocks.net/')]},
 'explore': {'title': 'Sponge docks, barrier islands and a marine aquarium.',
             'intro': 'We did not verify hours, tickets, ferry schedules or seasonal schedules, so check before you go.',
             'items': [('Tarpon Springs Sponge Docks',
                        '735 Dodecanese Blvd; Google lists it at 4.7 stars from about 18,131 reviews.',
                        'https://spongedocks.net/',
                        'Sponge Docks'),
                       ('Honeymoon Island State Park',
                        '1 Causeway Blvd, Dunedin; Google lists it at 4.7 stars from about 24,873 reviews.',
                        'https://www.floridastateparks.org/honeymoonisland',
                        'Honeymoon Island'),
                       ('Caladesi Island State Park',
                        'Reached by boat from Honeymoon Island; Google lists it at 4.8 stars from about 3,067 reviews.',
                        'https://www.floridastateparks.org/parks-and-trails/caladesi-island-state-park',
                        'Caladesi Island'),
                       ('Clearwater Marine Aquarium',
                        '249 Windward Passage; Google lists it at 4.2 stars from about 20,366 reviews.',
                        'https://www.cmaquarium.org/',
                        'Clearwater Marine Aquarium')]},
 'events': {'url': 'https://www.visitstpeteclearwater.com/',
            'button': 'See St. Pete-Clearwater events',
            'cards': [('Winter and spring', 'Comfortable', 'Dry, mild weather is the popular season on the Gulf Coast (not verified).'),
                      ('Summer', 'Hot and humid', 'Afternoon thunderstorms are common; plan flights for the morning (not verified).'),
                      ('Hurricane season', 'June to November', 'Check the forecast and keep the weekend flexible.')]},
 'itinerary': {'intro': 'A sample Clearwater weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The beach',
                         [('Morning', 'Fly in to KCLW and head to Clearwater Beach.'),
                          ('Afternoon', 'Beach time or the Marine Aquarium.'),
                          ('Evening', "Dinner on the beach at Evy's or Cabanas.")]),
                        ('SUNDAY',
                         'Greek Tarpon Springs',
                         [('Morning', 'The Tarpon Springs Sponge Docks and a Greek lunch.'),
                          ('Afternoon', 'Honeymoon Island, then back to KCLW before you fly home.')])]},
 'know': [('Airport', 'KCLW is untowered with a 4,108-ft runway and noise abatement; KPIE is the towered alternative.'),
          ('Car', 'Car or rideshare.'),
          ('Other guides', 'See St. Petersburg, Tampa, Sarasota & Siesta Key and Lakeland.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Beaches, sponge docks and Dunedin · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
