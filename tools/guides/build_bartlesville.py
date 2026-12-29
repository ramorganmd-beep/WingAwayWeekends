"""Generate docs/bartlesville/index.html: Bartlesville & Price Tower (KBVO).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phone from airport directories.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'bartlesville',
 'name': 'Bartlesville & Price Tower',
 'state': 'Oklahoma',
 'number': 443,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KBVO',
 'nm': 852,
 'flight_time': '~5 hr 48 <small>min</small>',
 'style': 'Car needed',
 'place': 'Bartlesville, Oklahoma',
 'description': 'A former oil town with a Frank Lloyd Wright skyscraper, a ranch museum and a good downtown, from a 6,850-ft runway with an approach '
                'lighting system.',
 'lede': 'An oil town with a Frank Lloyd Wright tower.',
 'intro': 'Bartlesville is a northeastern Oklahoma oil town with Price Tower, a Frank Lloyd Wright skyscraper that now houses a hotel and art '
          'center, and a revived downtown. Woolaroc, a ranch and museum founded by an oilman, is a short drive away. Bartlesville Municipal (KBVO) '
          'is a non-towered field with a 6,850-ft runway and an approach lighting system on runway 17.',
 'pills': ['History', 'Dining', 'Stays'],
 'flight': {'title': 'A 6,850-ft runway with an approach lighting system.',
            'intro': 'KBVO has no control tower; the CTAF is 122.825, with an ASOS on 132.675. Field elevation is about 717 ft. Runway 17/35 is '
                     '6,850 by 100 ft of grooved concrete with a MALSR on runway 17 and PAPIs on both ends. AirNav lists 100LL and Jet A+, major '
                     'airframe service and attendance Monday to Thursday 0700 to 1900 and Friday to Sunday 0700 to 1800. The FAA data was effective '
                     'December 24, 2026.',
            'fbo': ['Phillips Aviation Services',
                    'The FBO on the field; sources list 918-661-3121',
                    '918-661-3121',
                    'https://www.airnav.com/airport/KBVO'],
            'notes': ['AirNav notes that pilots using enhanced flight vision should be aware that an LED approach lighting system is in use on '
                      'runway 17.',
                      'Fuel prices in directories conflict; call the FBO for current prices, ramp fees and courtesy cars. We did not verify them.',
                      'For a clearance, contact Kansas City Center at 913-254-8508.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown Bartlesville is a short drive from the field. Ask the FBO about a courtesy car, or plan on a rental car or a ride '
                      'share.'},
 'stay': {'title': 'Where to stay near Bartlesville.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Inn · 5.0 stars',
                     'BarDew Valley Inn',
                     '393420 W 1400 Rd, 918-397-2404. Google lists it at 5.0 stars from about 175 reviews.',
                     'https://bardewvalleyinn.com/'),
                    ('Hampton · 4.5 stars',
                     'Hampton Inn Bartlesville',
                     '130 SE Washington Blvd, 918-333-4051. Google lists it at 4.5 stars from about 582 reviews.',
                     None),
                    ('Hilton Garden Inn · 4.3 stars',
                     'Hilton Garden Inn Bartlesville',
                     '205 SW Frank Phillips Blvd, 918-336-0808. Google lists it at 4.3 stars from about 951 reviews.',
                     None),
                    ('Fairfield · 4.1 stars',
                     'Fairfield by Marriott Inn & Suites Bartlesville',
                     '2107 SE Washington Blvd, 918-331-2100. Google lists it at 4.1 stars from about 465 reviews.',
                     None)]},
 'eat': {'title': 'Mediterranean, a steakhouse and a downtown bistro.',
         'intro': 'These have the best Google ratings among Bartlesville restaurants with a large number of reviews (December 2026). We did not '
                  'verify hours, so check before you go.',
         'cards': [('Mediterranean · 5.0 stars',
                    'Saffron Skies Mediterranean Grill',
                    '2517 SE Washington Blvd, 918-977-3341. Google lists it at 5.0 stars from about 165 reviews.',
                    'https://saffronskiesmg.com/'),
                   ('Steakhouse · 4.6 stars',
                    'Murphy’s Original Steak House',
                    '1625 SW Frank Phillips Blvd, 918-336-4789. Google lists it at 4.6 stars from about 2,620 reviews.',
                    None),
                   ('Wood-fired · 4.6 stars',
                    'Lollipops Woodfire & Grocery',
                    '311 Dewey Ave, 918-907-1908. Google lists it at 4.6 stars from about 382 reviews.',
                    'https://lollipopswoodfire.com/'),
                   ('Bar & grille · 4.5 stars',
                    'Painted Horse Bar & Grille',
                    '110 SW Frank Phillips Blvd, 918-336-1100. Google lists it at 4.5 stars from about 1,940 reviews.',
                    'http://painted-horse.com/')]},
 'explore': {'title': 'A tower and a ranch museum.',
             'intro': 'We did not verify hours, tours or admission, so check before you go.',
             'items': [('Price Tower',
                        'A Frank Lloyd Wright skyscraper with an arts center and a hotel; check its hours and tours.',
                        'https://www.pricetower.org/',
                        'Price Tower'),
                       ('Woolaroc',
                        'A ranch, wildlife preserve and museum a short drive southwest of town; check hours.',
                        'https://www.woolaroc.org/',
                        'Woolaroc'),
                       ('Downtown Bartlesville',
                        'Dewey Avenue and the surrounding blocks have restaurants and shops; we did not verify individual hours.',
                        'https://www.visitbartlesville.com/',
                        'Visit Bartlesville')]},
 'events': {'url': 'https://www.visitbartlesville.com/',
            'button': 'See Bartlesville',
            'cards': [('Fall', 'Foliage', 'Fall color is the busy season.'),
                      ('Spring', 'Mild weather', 'Spring is a pleasant time to visit.'),
                      ('Summer', 'Heat', 'Summer is hot; plan indoor stops.')]},
 'itinerary': {'intro': 'A sample Bartlesville weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'The tower and downtown',
                         [('Morning', 'Land at KBVO, fuel up, pick up a car.'), ('Afternoon', 'Price Tower.'), ('Evening', 'Dinner downtown.')]),
                        ('SUNDAY', 'Woolaroc and home', [('Morning', 'Woolaroc.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Non-towered', 'Use CTAF 122.825; check NOTAMs.'),
          ('Approach lights', 'An LED approach lighting system is in use on runway 17.'),
          ('Clearance', 'Contact Kansas City Center for an IFR clearance.'),
          ('Car needed', 'Downtown is a drive from the field.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · An oil town with a Frank Lloyd Wright tower · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
