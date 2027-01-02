"""Generate docs/new-york-city/index.html: New York City: Manhattan, Museums & the Waterfront (KTEB). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'new-york-city',
 'name': 'New York City: Manhattan, Museums & the Waterfront',
 'state': 'New York / New Jersey',
 'number': 529,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KTEB',
 'nm': 489,
 'flight_time': '~3 hr 20 <small>min</small>',
 'style': 'Car needed',
 'place': 'New York City',
 'description': 'The Met, the Intrepid, the High Line and the waterfront from Teterboro Airport (KTEB), the closest general aviation field to '
                'Manhattan.',
 'lede': 'Museums, skyline and the harbor from the closest GA field.',
 'intro': 'Teterboro (KTEB) is in New Jersey, about 7 to 8 miles in a straight line from Times Square, and it is a busy towered business-aviation '
          'airport with a 6,997-foot runway. It is the practical base for a Manhattan weekend, with fees and noise rules you should read first. The '
          'flight is over some of the busiest airspace in the country, so brief the New York Class B and the published Hudson River procedures. The '
          'time shown is a great-circle estimate at 147 knots, about 489 nm.',
 'pills': ['Museums', 'Dining', 'Aviation museums'],
 'flight': {'title': 'Busy, towered and close to Manhattan.',
            'intro': 'KTEB has runways 1/19 (6,997 x 150 ft) and 6/24 (6,014 x 150 ft) at about 8 ft elevation. Teterboro Tower is 119.5 (125.1 also '
                     'listed), Ground 121.9, and Newark Approach is 127.6. Jet Aviation (201-462-4000) and Signature Aviation South (201-288-3555) '
                     'are listed FBOs. AirNav lists a landing fee and says aircraft and helicopter noise abatement rules apply: call the airport '
                     'noise abatement office (201-393-0399 or 201-288-1775) for the procedures before you arrive, and it lists a noise limit of 80 '
                     'dB between 2200 and 0700 on Runway 24. We did not verify fees, crew cars or hours: call ahead.',
            'fbos': [['Jet Aviation', 'Listed on AirNav', '201-462-4000', 'https://www.airnav.com/airport/KTEB'],
                     ['Signature Aviation South', 'Listed on AirNav', '201-288-3555', 'https://www.airnav.com/airport/KTEB']],
            'notes': ['Landing fee: AirNav says yes. Ask each FBO about ramp, handling and parking fees.',
                      'Noise rules: read the airport noise procedures before arrival (see above).',
                      'Airspace: the approach and the city are under the New York Class B. The Hudson River and East River exclusions have their own '
                      'rules in <a href="https://www.law.cornell.edu/cfr/text/14/part-93/subpart-W" target="_blank" rel="noopener">14 CFR Part 93 '
                      'Subpart W</a>. We did not verify the details, so check the current regulation and the New York VFR Terminal Area Chart.'],
            'around_title': 'Rideshare or a car service.',
            'around': 'AirNav lists the airport 1 mile southwest of Teterboro, New Jersey. Manhattan is roughly a 20 to 40 minute drive depending on '
                      'traffic (our estimate), and parking in the city is expensive. We did not verify courtesy cars or rental desks, so ask the '
                      'FBO.'},
 'stay': {'title': 'Where to stay in Manhattan.',
          'intro': 'Lower Manhattan is calmer; Midtown puts you near the museums and theaters. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Downtown · 4.7 stars',
                     'Artezen Hotel',
                     '24 John St, New York. Google lists it at 4.7 stars from about 1,035 reviews. 212-566-5511.',
                     'https://www.artezenhotel.com/'),
                    ('Midtown · 4.6 stars',
                     'The Langham, New York, Fifth Avenue',
                     '400 5th Ave, New York. Google lists it at 4.6 stars from about 1,809 reviews. 212-695-4005.',
                     'http://www.langhamhotels.com/en/the-langham/new-york/'),
                    ('Downtown · 4.6 stars',
                     'Conrad New York Downtown',
                     '102 N End Ave, New York. Google lists it at 4.6 stars from about 4,463 reviews. 212-945-0100.',
                     'https://www.hilton.com/en/hotels/nyccici-conrad-new-york-downtown/'),
                    ('Central Park · 4.6 stars',
                     'The Ritz-Carlton New York, Central Park',
                     '50 Central Park S, New York. Google lists it at 4.6 stars from about 632 reviews. 212-308-9100.',
                     'https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/')]},
 'eat': {'title': 'Italian, French and a view from the 60th floor.',
         'intro': 'Manhattan restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Italian · 4.9 stars',
                    'Osteria La Baia',
                    '129 W 52nd St. Google lists it at 4.9 stars from about 9,201 reviews. 917-671-9898.',
                    'https://www.labaianyc.com/'),
                   ('French · 4.9 stars',
                    "L'Adresse NoMad",
                    '1184 Broadway. Google lists it at 4.9 stars from about 2,613 reviews. 212-221-2510.',
                    'https://www.ladressenyc.com/'),
                   ('French · 4.8 stars',
                    'Marseille',
                    '630 9th Ave. Google lists it at 4.8 stars from about 7,253 reviews. 212-333-2323.',
                    'https://marseillenyc.com/'),
                   ('View · 4.7 stars',
                    'Manhatta',
                    '28 Liberty St, 60th floor. Google lists it at 4.7 stars from about 4,221 reviews. 212-230-5788.',
                    'https://www.manhattarestaurant.com/')]},
 'explore': {'title': 'A great museum, an aircraft carrier and a park in the sky.',
             'intro': 'We did not verify hours, tickets or timed-entry rules, so check before you go.',
             'items': [('The Metropolitan Museum of Art',
                        '1000 5th Ave; Google lists it at 4.8 stars from about 96,357 reviews.',
                        'https://www.metmuseum.org/',
                        'The Met'),
                       ('Intrepid Sea, Air & Space Museum',
                        'Pier 86, W 46th St; Google lists it at 4.7 stars from about 48,053 reviews. A good stop for pilots.',
                        'https://intrepidmuseum.org/',
                        'Intrepid Museum'),
                       ('The High Line',
                        "A raised park on Manhattan's west side; Google lists it at 4.7 stars from about 69,567 reviews.",
                        'https://www.thehighline.org/',
                        'The High Line'),
                       ('Brooklyn Bridge Park',
                        'Brooklyn waterfront with skyline views; Google lists it at 4.8 stars from about 44,121 reviews.',
                        'https://www.brooklynbridgepark.org/',
                        'Brooklyn Bridge Park')]},
 'events': {'url': 'https://www.nyctourism.com/',
            'button': 'See NYC Tourism events',
            'cards': [('Winter', 'Holiday season', 'The city is busy in December; book hotels and tickets early.'),
                      ('Spring', 'Comfortable', 'Good walking weather; not verified.'),
                      ('Fall', 'Comfortable', 'Good walking weather; not verified.')]},
 'itinerary': {'intro': 'A sample New York weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Midtown and the Intrepid',
                         [('Morning', 'Fly in to KTEB and head into Manhattan.'),
                          ('Afternoon', 'The Intrepid Museum and Times Square.'),
                          ('Evening', 'Dinner at Osteria La Baia or Marseille.')]),
                        ('SUNDAY',
                         'Museum and the High Line',
                         [('Morning', 'The Metropolitan Museum of Art.'),
                          ('Afternoon', 'The High Line, then back to Teterboro before you fly home.')])]},
 'know': [('Airport', 'KTEB is a busy towered field: read the fees and noise rules.'),
          ('Airspace', 'New York Class B; see Subpart W for the Hudson and East River exclusions.'),
          ('Car', 'Rideshare or car service; traffic is heavy.'),
          ('Other guides', 'See Long Island, Westchester & Tarrytown, Morristown and the Hudson Valley.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Museums, skyline and the harbor · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
