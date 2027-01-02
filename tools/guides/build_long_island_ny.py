"""Generate docs/long-island-ny/index.html: Long Island: Aviation Museums, Jones Beach & the Gold Coast (KFRG). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'long-island-ny',
 'name': 'Long Island: Aviation Museums, Jones Beach & the Gold Coast',
 'state': 'New York / New Jersey',
 'number': 530,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KFRG',
 'nm': 498,
 'flight_time': '~3 hr 23 <small>min</small>',
 'style': 'Car needed',
 'place': 'Long Island, New York',
 'description': 'The American Airpower Museum, the Cradle of Aviation, Sagamore Hill and Jones Beach from Republic Airport (KFRG) in Farmingdale.',
 'lede': 'Two aviation museums, Jones Beach and Gold Coast mansions.',
 'intro': 'Republic Airport (KFRG) in Farmingdale is a towered field on central Long Island with a 6,833-foot runway and a tower listed 0700-2300. '
          'AirNav lists the American Airpower Museum as an attraction on or near the airport, and the Cradle of Aviation Museum is a short drive '
          'away. It is also a base for Jones Beach, Sagamore Hill and the North Shore. The time shown is a great-circle estimate at 147 knots, about '
          '498 nm.',
 'pills': ['Aviation museums', 'Beach', 'History'],
 'flight': {'title': 'A towered field with two FBOs.',
            'intro': 'KFRG has runways 14/32 (6,833 x 150 ft) and 1/19 (5,517 x 150 ft) at about 82 ft elevation. Republic Tower is 118.8 and Ground '
                     '121.6, both listed 0700-2300, with ATIS 126.65 and New York Approach. APP Jet Center (631-752-9022) and Modern Aviation '
                     '(631-843-9488) are the listed FBOs. AirNav lists a landing fee and voluntary noise abatement procedures for fixed wing and '
                     'helicopters. We did not verify fees, crew cars or hours: call ahead.',
            'fbos': [['APP Jet Center', 'Listed on AirNav', '631-752-9022', 'https://www.airnav.com/airport/KFRG'],
                     ['Modern Aviation', 'Listed on AirNav', '631-843-9488', 'https://www.airnav.com/airport/KFRG']],
            'notes': ['Landing fee: AirNav says yes for all aircraft except military and government.',
                      'Tower hours are listed 0700-2300: confirm them for a late arrival.',
                      'The airport sits under New York Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 1 mile east of Farmingdale. The museums, beaches and North Shore towns are drives, and AirNav says '
                      'rental cars are available on site at one FBO. We did not verify courtesy cars, so ask.'},
 'stay': {'title': 'Where to stay on Long Island.',
          'intro': 'A castle hotel on the North Shore, a spa hotel in Westbury and suites near Garden City. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Oheka Castle',
                     '135 W Gate Dr, Huntington. Google lists it at 4.6 stars from about 2,130 reviews. 631-659-1400.',
                     'http://www.oheka.com/'),
                    ('Hotel and spa · 4.5 stars',
                     'Viana Hotel and Spa',
                     '3998 Brush Hollow Rd, Westbury. Google lists it at 4.5 stars from about 2,122 reviews. 516-338-7777.',
                     'http://www.vianahotelandspa.com/'),
                    ('Inn · 4.5 stars',
                     'The Inn at Fox Hollow',
                     '7755 Jericho Tpke, Woodbury. Google lists it at 4.5 stars from about 1,162 reviews. 516-224-8100.',
                     'http://www.theinnatfoxhollow.com/'),
                    ('Suites · 4.5 stars',
                     'Residence Inn by Marriott Long Island Garden City',
                     '700 Garden City Plaza, Garden City. Google lists it at 4.5 stars from about 463 reviews. 516-742-2500.',
                     'https://www.marriott.com/en-us/hotels/ispgc-residence-inn-long-island-garden-city/overview/')]},
 'eat': {'title': 'Brunch, Italian and tacos.',
         'intro': 'Restaurants with the best Google ratings in Huntington, Farmingdale and Garden City. These have the best Google ratings among '
                  'restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Brunch · 4.8 stars',
                    'Hatch',
                    '286 Main St, Huntington. Google lists it at 4.8 stars from about 5,066 reviews. 631-424-0780.',
                    'https://hatchbrunch.com/'),
                   ('Tacos · 4.8 stars',
                    'bartaco',
                    '630 Old Country Rd, Garden City. Google lists it at 4.8 stars from about 1,295 reviews. 516-716-8226.',
                    'https://www.bartaco.com/'),
                   ('Italian · 4.7 stars',
                    'Absolutely Mario',
                    '10 Allen Blvd, Farmingdale. Google lists it at 4.7 stars from about 825 reviews. 631-694-7416.',
                    'https://absolutelymario.com/'),
                   ('Steakhouse · 4.6 stars',
                    'The Capital Grille',
                    '630 Old Country Rd, Garden City. Google lists it at 4.6 stars from about 2,145 reviews. 516-746-1675.',
                    'https://www.thecapitalgrille.com/')]},
 'explore': {'title': "Airplanes, a president's home and the beach.",
             'intro': 'We did not verify hours, tickets or seasonal schedules, so check before you go.',
             'items': [('American Airpower Museum',
                        '1230 New Hwy, Farmingdale; Google lists it at 4.8 stars from about 874 reviews. AirNav lists it as an attraction on or near '
                        'the airport.',
                        'https://americanairpowermuseum.com/',
                        'American Airpower Museum'),
                       ('Cradle of Aviation Museum',
                        'Charles Lindbergh Blvd, Garden City; Google lists it at 4.7 stars from about 953 reviews.',
                        'http://www.cradleofaviation.org/',
                        'Cradle of Aviation'),
                       ('Sagamore Hill National Historic Site',
                        '20 Sagamore Hill Rd, Oyster Bay; Google lists it at 4.7 stars from about 1,805 reviews.',
                        'http://www.nps.gov/sahi/',
                        'Sagamore Hill'),
                       ('Jones Beach State Park',
                        '1 Ocean Pkwy, Wantagh; Google lists it at 4.6 stars from about 21,663 reviews.',
                        'https://jonesbeach.com/',
                        'Jones Beach')]},
 'events': {'url': 'https://www.discoverlongisland.com/',
            'button': 'See Discover Long Island',
            'cards': [('Summer', 'Jones Beach', 'Beach season; expect traffic and parking fees (not verified).'),
                      ('Fall', 'Comfortable', 'Good touring weather for the North Shore; not verified.'),
                      ('Year round', 'Aviation museums', 'Indoor options in any season.')]},
 'itinerary': {'intro': 'A sample Long Island weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Aviation',
                         [('Morning', 'Fly in to KFRG and visit the American Airpower Museum.'),
                          ('Afternoon', 'The Cradle of Aviation Museum in Garden City.'),
                          ('Evening', 'Dinner in Garden City or Huntington.')]),
                        ('SUNDAY',
                         'North Shore or beach',
                         [('Morning', 'Sagamore Hill in Oyster Bay, or Jones Beach in season.'),
                          ('Afternoon', 'Back to Republic before you fly home.')])]},
 'know': [('Airport', 'KFRG is towered (listed 0700-2300) with a 6,833-ft runway.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See New York City and Westchester & Tarrytown.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Aviation museums and the beach · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
