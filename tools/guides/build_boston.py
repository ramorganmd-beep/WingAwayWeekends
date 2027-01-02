"""Generate docs/boston/index.html: Boston: Freedom Trail, Museums & Back Bay (KBED). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'boston',
 'name': 'Boston: Freedom Trail, Museums & Back Bay',
 'state': 'Massachusetts',
 'number': 532,
 'reviewed': 'January 2, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KBED',
 'nm': 639,
 'flight_time': '~4 hr 21 <small>min</small>',
 'style': 'Car needed',
 'place': 'Boston, Massachusetts',
 'description': 'The Freedom Trail, the Museum of Fine Arts, Fenway Park and Back Bay from Hanscom Field (KBED), a towered field about 14 miles '
                'northwest of downtown.',
 'lede': 'History, museums and neighborhoods, from a quieter field outside the city.',
 'intro': 'Hanscom Field (KBED) in Bedford is a towered general aviation airport with a 7,011-foot runway and three full-service FBOs. It is about '
          '14 miles northwest of downtown Boston in a straight line, and it is a far easier arrival than Logan. The city is best with a car or '
          'rideshare plus the T. The time shown is a great-circle estimate at 147 knots, about 639 nm.',
 'pills': ['History', 'Museums', 'Dining'],
 'flight': {'title': 'A towered field with three FBOs.',
            'intro': 'KBED has runways 11/29 (7,011 x 150 ft) and 5/23 (5,107 x 150 ft) at about 132 ft elevation. Hanscom Tower is 118.5 and Ground '
                     '121.7, both listed 0700-2300, with ATIS 124.6 and Boston Approach 124.4. Jet Aviation Bedford (781-274-0030), Atlantic '
                     'Aviation (978-341-8400) and Signature Aviation (781-274-0010) are the listed FBOs. AirNav lists a landing fee with a surcharge '
                     'for each landing and departure between 2300 and 0700, voluntary noise abatement procedures (call the airport manager at '
                     '617-212-6592), and a noise-sensitive historic area south of the airport. We did not verify fees, crew cars or hours: call '
                     'ahead.',
            'fbos': [['Atlantic Aviation', 'Listed on AirNav', '978-341-8400', 'https://www.airnav.com/airport/KBED'],
                     ['Jet Aviation Bedford', 'Listed on AirNav', '781-274-0030', 'https://www.airnav.com/airport/KBED'],
                     ['Signature Aviation', 'Listed on AirNav', '781-274-0010', 'https://www.airnav.com/airport/KBED']],
            'notes': ['Landing fee: AirNav says yes, with a surcharge for each landing and departure between 2300 and 0700.',
                      'Tower hours are listed 0700-2300: confirm them for a late arrival.',
                      'Noise: AirNav lists voluntary abatement procedures and a noise-sensitive historic area south of the field; read them before '
                      'departure.'],
            'around_title': 'Car, rideshare and the T.',
            'around': 'AirNav lists Hanscom in Bedford, and downtown Boston is a drive or rideshare away (about 14 miles in a straight line; traffic '
                      'is heavy). We did not verify courtesy cars, rental desks or how to reach a train from the field, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Boston.',
          'intro': 'Back Bay is central for museums and shopping; the waterfront is quieter. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'The Eliot Hotel',
                     '370 Commonwealth Ave, Boston. Google lists it at 4.7 stars from about 880 reviews. 617-267-1607.',
                     'http://www.eliothotel.com/'),
                    ('Waterfront · 4.7 stars',
                     'Boston Harbor Hotel',
                     '70 Rowes Wharf, Boston. Google lists it at 4.7 stars from about 2,608 reviews. 617-439-7000.',
                     'https://www.bostonharborhotel.com/'),
                    ('Downtown · 4.6 stars',
                     'The Langham, Boston',
                     '250 Franklin St, Boston. Google lists it at 4.6 stars from about 2,009 reviews. 617-451-1900.',
                     'http://www.langhamhotels.com/en/the-langham/boston/'),
                    ('Back Bay · 4.6 stars',
                     'Hotel AKA Back Bay',
                     '154 Berkeley St, Boston. Google lists it at 4.6 stars from about 1,796 reviews. 617-266-7200.',
                     'https://www.stayaka.com/hotel-aka-backbay')]},
 'eat': {'title': 'The North End, the harbor and Back Bay.',
         'intro': 'Boston restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('North End · 4.7 stars',
                    'Mamma Maria',
                    '3 N Square, Boston. Google lists it at 4.7 stars from about 2,336 reviews. 617-523-0077.',
                    'http://www.mammamaria.com/'),
                   ('Seafood · 4.7 stars',
                    'Ostra',
                    '1 Charles St S, Boston. Google lists it at 4.7 stars from about 1,392 reviews. 617-421-1200.',
                    'https://ostraboston.com/'),
                   ('North End · 4.6 stars',
                    "Carmelina's",
                    '307 Hanover St, Boston. Google lists it at 4.6 stars from about 3,091 reviews. 617-742-0020.',
                    'http://carmelinasboston.com/'),
                   ('Waterfront · 4.6 stars',
                    'Boston Sail Loft',
                    '80 Atlantic Ave, Boston. Google lists it at 4.6 stars from about 6,958 reviews. 617-227-7280.',
                    'http://www.thebostonsailloft.com/')]},
 'explore': {'title': 'The Freedom Trail, two museums and Fenway.',
             'intro': 'We did not verify hours, tickets, tour schedules or timed-entry rules, so check before you go.',
             'items': [('The Freedom Trail',
                        "A walking route past the city's historic sites; the Freedom Trail Foundation runs the official site and tours.",
                        'https://www.thefreedomtrail.org/',
                        'Freedom Trail'),
                       ('Museum of Fine Arts, Boston',
                        '465 Huntington Ave; Google lists it at 4.8 stars from about 20,463 reviews.',
                        'https://www.mfa.org/',
                        'Museum of Fine Arts'),
                       ('Isabella Stewart Gardner Museum',
                        '25 Evans Way; Google lists it at 4.7 stars from about 11,653 reviews.',
                        'https://www.gardnermuseum.org/',
                        'Gardner Museum'),
                       ('Fenway Park',
                        '4 Jersey St; Google lists it at 4.8 stars from about 46,355 reviews. Check for tours or games.',
                        'https://www.mlb.com/redsox/ballpark',
                        'Fenway Park')]},
 'events': {'url': 'https://www.bostonusa.com/',
            'button': 'See Greater Boston events',
            'cards': [('Spring and fall', 'Comfortable', 'Good walking weather for the Freedom Trail; not verified.'),
                      ('Summer', 'Warm and busy', 'Book hotels early; not verified.'),
                      ('Year round', 'Museums', 'The MFA and the Gardner are indoor options in any season.')]},
 'itinerary': {'intro': 'A sample Boston weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'History',
                         [('Morning', 'Fly in to KBED and head into the city for the Freedom Trail.'),
                          ('Afternoon', 'The North End.'),
                          ('Evening', "Dinner at Mamma Maria or Carmelina's.")]),
                        ('SUNDAY',
                         'Museums',
                         [('Morning', 'The Museum of Fine Arts or the Gardner Museum.'),
                          ('Afternoon', 'Back Bay, then back to Hanscom before you fly home.')])]},
 'know': [('Airport', 'KBED is towered (listed 0700-2300) with a 7,011-ft runway.'),
          ('Car', 'Car or rideshare; traffic is heavy.'),
          ('Other guides', 'See Salem & Cape Ann, Lexington & Concord, Plymouth and Providence.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History, museums and neighborhoods · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
