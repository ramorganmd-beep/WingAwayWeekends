"""Generate docs/dallas/index.html: Dallas: Uptown & Downtown (KADS). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'dallas',
 'name': 'Dallas: Uptown & Downtown',
 'state': 'Texas',
 'number': 512,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KADS',
 'nm': 898,
 'flight_time': '~6 hr 7 <small>min</small>',
 'style': 'Car needed',
 'place': 'Dallas, Texas',
 'description': 'Dallas from Addison (KADS): Uptown, the Arts District, the Sixth Floor Museum, Klyde Warren Park and the Arboretum, plus which '
                'airport to use for the rest of the metro area.',
 'lede': 'Fly into Addison and skip the airline airports.',
 'intro': "Dallas has two big airline airports, Dallas Love Field (KDAL) and Dallas/Fort Worth International. We don't cover them; Love Field does "
          'have FBOs, but the fields below are easier for a private pilot. Addison Airport (KADS) is about nine miles north of Dallas and a good '
          'base for Uptown, the Arts District and Turtle Creek. For Frisco, Plano and McKinney use McKinney National (KTKI); for Arlington, the '
          'stadiums and Six Flags use Arlington Municipal (KGKY); for Fort Worth see our Fort Worth guide. Dallas Executive (KRBD) on the south side '
          'is another option.',
 'pills': ['Museums', 'Parks', 'Dining'],
 'flight': {'title': 'A busy towered field with three FBOs.',
            'intro': 'Addison (KADS) has a 7,203 x 100 ft runway (16/34) at about 644 ft elevation. Addison Tower is 126.0 and Ground 121.6, both '
                     'listed 0600-2200 on AirNav, with ATIS 133.4 and UNICOM 122.95. AirNav also lists the airport as a user-fee airport and notes '
                     'no touch-and-goes without airport manager approval, so ask about fees when you call. FBOs listed: Atlantic Aviation, Million '
                     'Air Dallas and Galaxy FBO. We did not verify fuel prices, crew cars or hours: call ahead.',
            'fbo': ['Atlantic Aviation',
                    '972-713-7000 · UNICOM 122.95',
                    'Also listed: Million Air Dallas 972-248-1600, Galaxy FBO 972-214-2002',
                    'https://www.airnav.com/airport/KADS'],
            'notes': ['Which airport? Uptown, the Arts District, Turtle Creek and Klyde Warren Park: KADS. Frisco, Plano and McKinney: KTKI (Frisco, '
                      'Plano & McKinney guide). Arlington, AT&T Stadium, Globe Life Field and Six Flags: KGKY (Arlington & Grand Prairie guide). '
                      'Fort Worth and the Stockyards: KFTW (Fort Worth guide).',
                      'Dallas sits under busy Class B airspace: brief the airspace and the tower procedures before you launch.',
                      'The tower is listed 0600-2200: confirm hours and the CTAF procedures for night arrivals.'],
            'around_title': 'Plan on a car or rideshare.',
            'around': 'AirNav lists the airport about nine miles north of Dallas. Uptown and the Arts District are a drive south; DART rail is also '
                      'an option for some trips, but we did not verify a station close to the airport. Ask the FBO about a courtesy car or a '
                      'rental.'},
 'stay': {'title': 'Where to stay in Uptown and Downtown.',
          'intro': 'Uptown and Turtle Creek are closest to Addison; the Arts District is next to the museums. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'The Ritz-Carlton, Dallas',
                     '2121 McKinney Ave, in the Arts District. Google lists it at 4.7 stars from about 2,121 reviews. 214-922-0200.',
                     'https://www.ritzcarlton.com/en/hotels/dalrz-the-ritz-carlton-dallas/overview/'),
                    ('Luxury · 4.7 stars',
                     'Rosewood Mansion on Turtle Creek',
                     '2821 Turtle Creek Blvd. Google lists it at 4.7 stars from about 1,108 reviews. 214-559-2100.',
                     'https://www.rosewoodhotels.com/en/mansion-on-turtle-creek-dallas'),
                    ('Boutique · 4.6 stars',
                     'Hotel ZaZa Dallas Uptown',
                     '2332 Leonard St. Google lists it at 4.6 stars from about 1,849 reviews. 214-468-8399.',
                     'https://www.hotelzaza.com/dallas'),
                    ('Hotel · 4.5 stars',
                     'The Joule',
                     '1530 Main St, Downtown. Google lists it at 4.5 stars from about 1,918 reviews. 214-748-1300.',
                     'https://www.thejouledallas.com/')]},
 'eat': {'title': 'Steak, Italian and a lunch counter with a line.',
         'intro': 'Uptown and Downtown restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Restaurant · 4.9 stars',
                    'The Woolworth',
                    '1520 Elm St #201. Google lists it at 4.9 stars from about 10,689 reviews. 214-814-0588.',
                    'https://www.thewoolworthdallas.com/'),
                   ('Restaurant · 4.9 stars',
                    'JOEY Maple',
                    '2508 Maple Ave. Google lists it at 4.9 stars from about 2,023 reviews. 469-368-5895.',
                    'https://joeyrestaurants.com/'),
                   ('Italian · 4.8 stars',
                    'La Stella Cucina Verace',
                    '2330 Flora St #150. Google lists it at 4.8 stars from about 2,744 reviews. 469-663-7800.',
                    'https://www.lastellatx.com/'),
                   ('Restaurant · 4.8 stars',
                    "Chet's Dallas",
                    '208 N Market St. Google lists it at 4.8 stars from about 3,106 reviews. 214-613-6500.',
                    'https://www.chetsdallas.com/')]},
 'explore': {'title': 'Museums, a deck park and a garden.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Dallas Museum of Art',
                        '1717 N Harwood St; Google lists it at 4.7 stars from about 13,252 reviews.',
                        'https://www.dma.org/',
                        'Dallas Museum of Art'),
                       ('The Sixth Floor Museum at Dealey Plaza',
                        '411 Elm St; Google lists it at 4.6 stars from about 11,079 reviews. Check the ticket rules.',
                        'https://www.jfk.org/',
                        'Sixth Floor Museum'),
                       ('Klyde Warren Park',
                        '2012 Woodall Rodgers Fwy, a park built over a freeway; Google lists it at 4.7 stars from about 19,197 reviews.',
                        'https://www.klydewarrenpark.org/',
                        'Klyde Warren Park'),
                       ('The Dallas Arboretum and Botanical Garden',
                        '8525 Garland Rd; Google lists it at 4.7 stars from about 27,851 reviews.',
                        'https://www.dallasarboretum.org/',
                        'Dallas Arboretum')]},
 'events': {'url': 'https://www.dallasarboretum.org/',
            'button': 'See the Dallas Arboretum',
            'cards': [('Spring', 'Gardens in bloom', 'The Arboretum is popular in spring; confirm what is in bloom.'),
                      ('Fall', 'Mild weather', 'A comfortable season for Klyde Warren Park and the Arts District.'),
                      ('Summer', 'Heat', 'Plan indoor museums for the afternoon.')]},
 'itinerary': {'intro': 'A sample Dallas weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Arts District and Downtown',
                         [('Morning', 'Fly in to KADS and take a car or rideshare to the Arts District.'),
                          ('Afternoon', 'Dallas Museum of Art, then Klyde Warren Park.'),
                          ('Evening', 'Dinner at La Stella or JOEY Maple.')]),
                        ('SUNDAY',
                         'History and gardens',
                         [('Morning', 'The Sixth Floor Museum at Dealey Plaza.'), ('Afternoon', 'The Dallas Arboretum before you fly home.')])]},
 'know': [('Airport', 'KADS is about nine miles north of Dallas.'),
          ('Airspace', 'Dallas Class B: brief it.'),
          ('Car', 'Car or rideshare needed.'),
          ('Season', 'Spring and fall are the most comfortable.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Museums and the metro airports · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
