"""Generate docs/chicago-western-suburbs/index.html: Naperville, Wheaton & the Western Suburbs (KDPA). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'chicago-western-suburbs',
 'name': 'Naperville, Wheaton & the Western Suburbs',
 'state': 'Illinois',
 'number': 518,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KDPA',
 'nm': 662,
 'flight_time': '~4 hr 30 <small>min</small>',
 'style': 'Car needed',
 'place': 'Naperville, Illinois',
 'description': 'Naperville, Wheaton, Lisle and Geneva from DuPage Airport (KDPA): the Riverwalk, the Morton Arboretum, Cantigny Park and a big FBO '
                'with customs.',
 'lede': 'Gardens, a riverwalk and Fox River towns west of Chicago.',
 'intro': 'DuPage Airport (KDPA) is listed 29 miles west of the Chicago central business district, which puts it close to Naperville, Wheaton, Lisle '
          'and Geneva. It has a 7,571-ft runway, a tower and U.S. Customs by prior permission. It is a good fit for the Morton Arboretum, Cantigny '
          'Park and the Naperville Riverwalk. For the Loop and the lakefront use Chicago Executive (KPWK, main Chicago guide).',
 'pills': ['Outdoors', 'Dining', 'Family'],
 'flight': {'title': 'A towered field with a 7,571-foot runway.',
            'intro': 'KDPA has four runways, the longest 2L/20R at 7,571 x 150 ft, at about 759 ft elevation. DuPage Tower is 120.9 and Ground '
                     '121.8, with ATIS 132.075, clearance delivery 119.75 and UNICOM 122.95. AirNav does not list tower hours, so confirm them '
                     "before you go. AirNav's remarks say U.S. Customs service is available by prior permission, and the FBO advertises on-site "
                     'customs and 24/7 operations. DuPage Flight Center is the listed FBO. We did not verify fuel prices, fees, crew cars or hours: '
                     'call ahead.',
            'fbo': ['DuPage Flight Center', '630-208-5600 · UNICOM 122.95', 'Toll-free 800-208-5690', 'https://www.airnav.com/airport/KDPA'],
            'notes': ['Customs: AirNav lists U.S. Customs service here by prior permission: arrange it with the FBO before you arrive from abroad.',
                      'The field sits under the Chicago Class B: brief the airspace.',
                      'For the Loop and the lakefront use KPWK (main Chicago guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 29 miles west of the Chicago central business district. Naperville, Wheaton and Lisle are short '
                      'drives; the Metra commuter rail is also an option for getting downtown, but we did not verify a station close to the airport. '
                      'We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in the western suburbs.',
          'intro': 'Naperville is the most walkable base; Geneva is a quieter Fox River town. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Hotel Arista',
                     '2139 City Gate Ln, Naperville. Google lists it at 4.6 stars from about 1,886 reviews. 630-579-4100.',
                     'http://www.hotelarista.com/'),
                    ('Hotel · 4.6 stars',
                     'Hotel Indigo Naperville Riverwalk',
                     '120 Water St, Naperville. Google lists it at 4.6 stars from about 1,364 reviews. 630-778-9676.',
                     'https://www.ihg.com/hotelindigo/hotels/us/en/naperville/chins/hoteldetail'),
                    ('Inn and spa · 4.6 stars',
                     'Herrington Inn & Spa',
                     '15 S River Ln, Geneva. Google lists it at 4.6 stars from about 923 reviews. 630-208-7433.',
                     'http://www.herringtoninn.com/'),
                    ('Resort · 4.4 stars',
                     'Hilton Chicago/Oak Brook Hills Resort & Conference Center',
                     '3500 Midwest Rd, Oak Brook. Google lists it at 4.4 stars from about 3,383 reviews. 630-850-5555.',
                     'https://www.hilton.com/en/hotels/chibhhh-hilton-chicago-oak-brook-hills-resort-and-conference-center/')]},
 'eat': {'title': 'Mediterranean, Italian and steak downtown.',
         'intro': 'Naperville and Wheaton restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Mediterranean · 4.8 stars',
                    "Vasili's",
                    '135 Water St, Naperville. Google lists it at 4.8 stars from about 3,719 reviews. 630-328-0431.',
                    'https://www.vasilismediterranean.com/'),
                   ('Italian · 4.8 stars',
                    'La Sorella di Francesca',
                    '18 W Jefferson Ave, Naperville. Google lists it at 4.8 stars from about 3,025 reviews. 630-961-2706.',
                    'https://www.miafrancesca.com/location/mia-francesca-la-sorella-di-francesca/'),
                   ('Steakhouse · 4.8 stars',
                    "Sullivan's Steakhouse",
                    '244 S Main St, Naperville. Google lists it at 4.8 stars from about 6,903 reviews. 630-305-0230.',
                    'https://sullivanssteakhouse.com/naperville/'),
                   ('Burmese · 4.9 stars',
                    'Pa Lian Burmese Restaurant (BYOB)',
                    '254 E Geneva Rd, Wheaton. Google lists it at 4.9 stars from about 1,666 reviews. Bring your own drinks. 331-716-7905.',
                    'https://palianburmeserestaurant.dine.online/')]},
 'explore': {'title': 'An arboretum, a park, a riverwalk and a windmill.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('The Morton Arboretum',
                        '4100 IL-53, Lisle; Google lists it at 4.8 stars from about 14,736 reviews.',
                        'https://mortonarb.org/',
                        'Morton Arboretum'),
                       ('Cantigny Park',
                        '1 S 151 Winfield Rd, Wheaton; Google lists it at 4.8 stars from about 6,248 reviews.',
                        'https://cantigny.org/',
                        'Cantigny Park'),
                       ('The Naperville Riverwalk',
                        '400 S Eagle St, Naperville; Google lists it at 4.8 stars from about 1,620 reviews.',
                        'http://www.napervilleparks.org/',
                        'Naperville Riverwalk'),
                       ('Fabyan Forest Preserve',
                        '1925 S Batavia Ave, Geneva, on the Fox River; Google lists it at 4.7 stars from about 1,371 reviews.',
                        'https://kaneforest.com/fabyan-windmill',
                        'Fabyan Forest Preserve')]},
 'events': {'url': 'https://mortonarb.org/',
            'button': 'See the Morton Arboretum',
            'cards': [('Spring', 'Blossoms', 'The arboretum and Cantigny are popular in spring; confirm what is in bloom.'),
                      ('Fall', 'Color', 'The Morton Arboretum is known for fall color; check the peak dates.'),
                      ('Winter', 'Cold', 'Plan indoor stops; the Riverwalk and restaurants stay open.')]},
 'itinerary': {'intro': 'A sample western suburbs weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Naperville',
                         [('Morning', 'Fly in to KDPA and take a car to the Naperville Riverwalk.'),
                          ('Afternoon', 'Walk downtown Naperville.'),
                          ('Evening', "Dinner at Vasili's or La Sorella.")]),
                        ('SUNDAY',
                         'Gardens',
                         [('Morning', 'The Morton Arboretum.'), ('Afternoon', 'Cantigny Park in Wheaton before you fly home.')])]},
 'know': [('Airport', 'KDPA is listed 29 miles west of the Chicago central business district.'),
          ('Customs', 'AirNav lists customs service by prior permission.'),
          ('Car', 'Car needed.'),
          ('Other guide', 'For the Loop see the main Chicago guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Gardens and the Fox River towns · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
